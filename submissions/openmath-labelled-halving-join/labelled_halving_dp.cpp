// SCRIPT: labelled_halving_dp.cpp -- exact odd-root prefix inventory DP.
// Independent exact integer DP joining odd-root halving prefixes and rank caps.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using Key = std::uint64_t;
using Value = std::int32_t;
using Mask = __uint128_t;
constexpr int MAX_R = 20;
struct Solver {
  int k, cap, r = 0;
  std::string mode;
  std::vector<int> threshold;
  std::array<Key, MAX_R + 1> radix{};
  std::unordered_map<Key, Value> dp, next;
  std::unordered_map<Key, Mask> bits, next_bits;
  std::vector<std::array<int,MAX_R>> remaining;
  bool keep_bits;
  Solver(int kk, int cc, std::string mm) : k(kk), cap(cc), mode(std::move(mm)), keep_bits(cc <= 127) {
    const std::array<int, 12> proved11{0,1,2,4,7,10,14,19,22,29,38,46};
    for (int j = 1;; ++j) {
      int t = 1 + j * (j - 1) / 2;
      if ((mode == "labelled11" || mode == "labelled12") && j <= 11) t = proved11[j];
      if (mode == "labelled12" && j == 12) t = 48;
      if (t > cap) break;
      if (r == MAX_R) { std::cerr << "too many thresholds\n"; std::exit(2); }
      threshold.push_back(t); ++r;
    }
    radix[0] = 1;
    for (int i = 0; i < r; ++i) {
      radix[i+1] = radix[i] * static_cast<Key>(i+2);
      if (radix[i+1] / static_cast<Key>(i+2) != radix[i]) { std::cerr << "radix overflow\n"; std::exit(2); }
    }
    if (radix[r] > UINT64_MAX / static_cast<Key>(k+1)) { std::cerr << "count radix overflow\n"; std::exit(2); }
  }
  Key encode(const std::array<unsigned char,MAX_R>& d,int count) const {
    Key key=static_cast<Key>(count)*radix[r];
    for(int i=0;i<r;++i) key+=static_cast<Key>(d[i])*radix[i];
    return key;
  }
  void decode(Key key,std::array<unsigned char,MAX_R>& d,int& count) const {
    count=static_cast<int>(key/radix[r]); key%=radix[r];
    for(int i=r-1;i>=0;--i){d[i]=static_cast<unsigned char>(key/radix[i]);key%=radix[i];}
    if(key!=0||count>k){std::cerr<<"bad key\n";std::exit(3);}
  }
  int run(){
    // remaining[odd][i]: most future selections below threshold i, ignoring shared count.
    remaining.resize(cap+3);
    for(int odd=1;odd<=cap;odd+=2)for(int i=0;i<r;++i){
      int total=0;
      for(int future=odd+2;future<=threshold[i];future+=2){
        int count=0;
        while((1LL<<count)*future<=threshold[i]&&(1LL<<count)*future<=cap)++count;
        total+=count;
      }
      remaining[odd][i]=total;
    }
    std::array<unsigned char,MAX_R> initial{};
    for(int i=0;i<r;++i) initial[i]=static_cast<unsigned char>(i+1);
    dp.emplace(encode(initial,0),0); std::uint64_t peak=1;
    if(keep_bits) bits.emplace(encode(initial,0),0);
    for(int odd=1;odd<=cap;odd+=2){
      next.clear(); next.reserve(dp.size()*2+1); next_bits.clear();

      int max_prefix=0;while((1LL<<max_prefix)*odd<=cap)++max_prefix;
      for(const auto& entry:dp){
        std::array<unsigned char,MAX_R> deficit{};int count;decode(entry.first,deficit,count);
        for(int s=0;s<=max_prefix&&count+s<=k;++s){
          auto out=deficit;
          for(int i=0;i<r;++i){
            int supplied=0;
            for(int t=0;t<s;++t)if((1LL<<t)*odd<=threshold[i])++supplied;
            out[i]=static_cast<unsigned char>(std::max(0,static_cast<int>(out[i])-supplied));
          }
          bool viable=true;
          for(int i=0;i<r;++i)if(out[i]>remaining[odd][i]||out[i]>k-count-s){viable=false;break;}
          if(!viable)continue;
          Value sum=entry.second+odd*((1<<s)-1);Key key=encode(out,count+s);
          auto [it,inserted]=next.emplace(key,sum);bool improve=inserted||sum>it->second;
          if(improve){
            if(!inserted)it->second=sum;
            if(keep_bits){
              Mask mask=bits.at(entry.first);
              for(int t=0;t<s;++t)mask|=Mask(1)<<((1LL<<t)*odd);
              next_bits[key]=mask;
            }
          }
        }
      }
      dp.swap(next);if(keep_bits)bits.swap(next_bits);
      peak=std::max<std::uint64_t>(peak,dp.size());if(dp.empty())break;
    }
    std::array<unsigned char,MAX_R> zero{};auto it=dp.find(encode(zero,k));
    std::cout<<"mode="<<mode<<" k="<<k<<" cap="<<cap<<" R="<<r<<" thresholds=";
    for(int i=0;i<r;++i)std::cout<<(i?",":"")<<threshold[i];
    if(it==dp.end()){std::cout<<" status=infeasible states="<<dp.size()<<" peak="<<peak<<"\n";return 1;}
    int target=k*(k-1)+1;
    std::cout<<" max_sum="<<it->second<<" target="<<target<<" slack="<<it->second-target
             <<" target_feasible="<<(it->second>=target)<<" states="<<dp.size()<<" peak="<<peak;
    if(keep_bits){
      Mask mask=bits.at(encode(zero,k));std::cout<<" raw_gaps=";
      bool first=true;for(int g=1;g<=cap;++g)if((mask>>g)&1){if(!first)std::cout<<",";first=false;std::cout<<g;}
    }
    std::cout<<"\n";
    return it->second>=target?0:1;
  }
};
int main(int argc,char**argv){
  if(argc!=4){std::cerr<<"usage: labelled_halving_dp MODE k CAP; MODE=generic|labelled11|labelled12\n";return 2;}
  std::string mode=argv[1];if(mode!="generic"&&mode!="labelled11"&&mode!="labelled12")return 2;
  Solver solver(std::atoi(argv[2]),std::atoi(argv[3]),mode);return solver.run();
}
