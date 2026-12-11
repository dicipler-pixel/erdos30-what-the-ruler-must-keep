// SCRIPT: pilot.cpp -- frozen q=32768 pilot, separate positive control, bounded screen trial.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <iterator>
#include <numeric>
#include <string>
#include <vector>
using namespace std; using U=uint64_t;
constexpr int Q=32768,V=Q*Q+Q+1,N=45,FULL=Q+1; constexpr U ord=(1ull<<N)-1, bit=1ull<<N;
U step(U a,U f){a<<=1;return a&bit?a^f:a;}
U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
bool primitive(U f){if(power(2,ord,f)!=1)return false; U n=ord;for(U d=2;d*d<=n;d+=(d==2?1:2))if(n%d==0){if(power(2,ord/n,f)==1)return false;while(n%d==0)n/=d;}return n==1||power(2,ord/n,f)!=1;}
struct Tbl{U v[6][256];Tbl(U a,U f){for(int k=0;k<6;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}U operator()(U x)const{U y=0;for(int k=0;k<6;k++)y^=v[k][(x>>(8*k))&255];return y;}};

// Verbatim generator core of anchor32768.cpp at the recorded coordinator source.
void generate(vector<int>&D) {
 U f=0;
 for(int i=1;i<N&&!f;i++)for(int j=1;j<i&&!f;j++)for(int k=1;k<j&&!f;k++){
    U t=bit|(1ull<<i)|(1ull<<j)|(1ull<<k)|1;
    if(primitive(t))f=t;
 }
 assert(f);cerr<<"field "<<hex<<f<<dec<<endl;
 assert(f==0x20000000001b);
 Tbl tw(power(2,Q,f),f),tz(power(2,U(Q)*Q,f),f);
 for(U j=0;j<V;j++){
   static U a=1,b=1,c=1;
   if(!(a^b^c))D.push_back(j);
   a=step(a,f);b=tw(b);c=tz(c);
 }
 assert(D.size()==FULL&&D.front()>0);
 for(int d:D)assert(binary_search(D.begin(),D.end(),U(2)*d%V));
 vector<bool> seen(V);
 for(int a:D)for(int b:D)if(a!=b){
    int d=a-b;if(d<0)d+=V;assert(!seen[d]);seen[d]=1;
 }
 assert(count(seen.begin(),seen.end(),true)==V-1);
}
U sort_comparisons=0;
struct CountingLess {
    bool operator()(int a,int b)const{sort_comparisons++;return a<b;}
};
vector<int>sorted_dial(const vector<int>&base,U u){
    vector<int>x=base;
    for(int&a:x)a=int(a*u%U(V));
    sort(x.begin(),x.end(),CountingLess{});
    return x;
}
struct Gap {
  int gap=0,left=0,right=0;
  U unit=0;
};
Gap scan_sorted(const vector<int>&x,U u,bool boundary){
    Gap z;z.unit=u;
    for(int i=1;i<int(x.size());i++)if(x[i]-x[i-1]>z.gap){
        z.gap=x[i]-x[i-1];z.left=x[i-1];z.right=x[i];
    }
    if(boundary&&x.front()-1>z.gap){z.gap=x.front()-1;z.left=0;z.right=x.front();}
    if(boundary&&V-1-x.back()>z.gap){z.gap=V-1-x.back();z.left=x.back();z.right=V;}
    return z;
}
Gap sorted_gap(const vector<int>&base,U u){return scan_sorted(sorted_dial(base,u),u,true);}
Gap sorted_nonwrapping_gap(const vector<int>&base,U u){return scan_sorted(sorted_dial(base,u),u,false);}
vector<int>sample(const vector<int>&base,U u,int size,bool stride){
    vector<int>x;
    for(int i=0;i<size;i++){
      int index=stride?int(U(i)*(Q/2)%FULL):i;
      x.push_back(U(base[index])*u%V);
    }
    sort(x.begin(),x.end(),CountingLess{});
    return x;
}
struct Parents {int A=0,B=0,a=0,b=0;};
Parents parent_gaps(const vector<int>&x,int modulus=V){
    assert(!x.empty());
    Parents p;p.A=modulus+x.front()-x.back();p.a=x.front();p.b=x.back();
    for(int i=1;i<int(x.size());i++)p.B=max(p.B,x[i]-x[i-1]);
    return p;
}
int off_zero_bound(const Parents&p){return max({p.B,p.a-1,p.A-p.a-1});}
int bound_points(const vector<int>&x){
    // The two boundary pieces account for both children of the wrapping parent.
    // B accounts for every ordinary parent. All sampled marks are nonzero
    // residues, so a smaller nonzero address can lie before the first sample.
    return off_zero_bound(parent_gaps(x));
}
int bound_prefix(const vector<int>&base,U u,int size,bool stride=false){
    return bound_points(sample(base,u,size,stride));
}
void negative_control(){
    vector<int>a={7,12,17,22,25},full={1,7,12,17,22,25};
    Parents p=parent_gaps(a,31);
    int B=p.B,coarse=max(p.A,p.B),fine=off_zero_bound(p);
    assert(B==5&&p.A==13&&coarse==13&&fine==6);
    assert((B>=6)==false); // B alone loses the child of the wrapping parent.
    Parents added=parent_gaps(full,31);
    assert(off_zero_bound(added)==6);
    vector<int>singleton={7},single_full={1,7,30};
    assert(parent_gaps(singleton,31).B==0&&off_zero_bound(parent_gaps(single_full,31))==23);
    vector<int>right={1,10,12,14,30};
    assert(off_zero_bound(parent_gaps(right,31))==16);
    vector<int>ordinary={7,17,25};
    assert(off_zero_bound(parent_gaps(ordinary,31))==10);
    vector<int>has_zero={0,7,12,17,22,25};
    assert(scan_sorted(has_zero,1,false).gap==7&&fine==6); // 0 is outside the theorem's domain.
    cout<<"NEGATIVE B_before=5 wrapping_parent=13 safe_coarse=13 safe_full_bound=6 "
        <<"off_zero_after_adding_1=6 full_wrap_not_used=13 "
        <<"singleton=23 right_child=16 ordinary_children=10 zero_mark_excluded=1\n";
}
vector<U>read_units(){
    ifstream input("units.input");assert(input);
    vector<U>units;U unit;while(input>>unit)units.push_back(unit);
    assert(units.size()==64);
    return units;
}
void positive_control(const vector<int>&D){
    constexpr U unit=19613435;
    int at=600111,above=600112;
    int bound=bound_prefix(D,unit,FULL);
    auto off=sorted_nonwrapping_gap(D,unit),completed=sorted_gap(D,unit);
    cout<<"POSITIVE_CONTROL unit="<<unit<<" off_zero="<<off.gap
        <<" completed_bound="<<bound<<" before="<<off.left<<" after="<<off.right<<"\n";
    assert(bound==1125722&&completed.gap==bound);
    assert(off.gap==at&&off.left==536850047&&off.right==537450158);
    cout<<"POSITIVE_HIT threshold="<<at<<" hit="<<(off.gap>=at)
        <<" POSITIVE_MISS threshold="<<above<<" hit="<<(off.gap>=above)<<"\n";
    // Recompute the parent from the same sorted dial; no historical endpoints are imported.
    vector<int>x=sorted_dial(D,unit);Parents p=parent_gaps(x);
    cout<<"POSITIVE_DIAGNOSTIC completed="<<bound<<" wrapping_parent="<<p.A
        <<" left_child="<<p.a-1<<" right_child="<<V-1-p.b<<"\n";
    assert(p.A==1200222&&p.a-1==1125722&&V-1-p.b==74498);
    cout<<"POSITIVE_PREFIX_BOUNDS";
    for(int size:{256,1024,4096,16384,FULL}){
      int b=bound_prefix(D,unit,size,size!=FULL);
      assert(b>=at); // At 600111, every proper sample must retain the control.
      cout<<" "<<size<<":"<<b;
    }
    cout<<"\n";
}
void pilot(const vector<int>&D){
    const auto units=read_units();
    constexpr int threshold=1200222;
    int survivors=0,above=0;
    Gap best;
    auto screen_start=chrono::steady_clock::now();
    vector<int>bounds;
    for(U unit:units){
      int bound=bound_prefix(D,unit,FULL);
      bounds.push_back(bound);
      if(bound>=threshold){survivors++;auto exact=sorted_gap(D,unit);if(exact.gap>=threshold)above++;}
    }
    auto screen_end=chrono::steady_clock::now();
    auto baseline_start=chrono::steady_clock::now();
    string fresh;
    for(size_t i=0;i<units.size();i++){
        auto exact=sorted_gap(D,units[i]);
        assert(exact.gap==bounds[i]);
        if(exact.gap>best.gap)best=exact;
        fresh+="unit="+to_string(units[i])+" gap="+to_string(exact.gap)
              +" before="+to_string(exact.left)+" after="+to_string(exact.right)+"\n";
    }
    auto baseline_end=chrono::steady_clock::now();
    string delivered((istreambuf_iterator<char>(ifstream("frozen_results.txt").rdbuf())),{});
    assert(!delivered.empty());
    filesystem::create_directories(".scratch");
    ofstream(".scratch/frozen_results.replay")<<fresh;
    assert(fresh==delivered);
    auto cost=[](auto x,auto y){return chrono::duration_cast<chrono::microseconds>(y-x).count();};
    cout<<"PILOT q=32768 frozen=64 survivors="<<survivors<<" pruned="<<64-survivors
        <<" exact_at_or_above_threshold="<<above<<'\n';
    cout<<"COST screen_us="<<cost(screen_start,screen_end)
        <<" baseline_sort_us="<<cost(baseline_start,baseline_end)<<'\n';
    cout<<"BEST unit="<<best.unit<<" gap="<<best.gap
        <<" before="<<best.left<<" after="<<best.right
        <<" above_threshold="<<(best.gap>=threshold)<<'\n';
    cout<<"FROZEN_RESULTS unchanged="<<(fresh==delivered)<<" replay=.scratch/frozen_results.replay\n";
    negative_control();
}
struct Trial {
    U projections=0,sort_inputs=0,comparison_calls=0,reused_full_sorts=0;
    array<U,5>retained_at_stage{},projected_at_stage{};
    vector<unsigned char>retained;
    vector<int>full_off_value;
};
Trial cheap_trial(const vector<int>&D,const vector<U>&units,int target){
    constexpr int stages[]={256,1024,4096,16384,FULL};
    sort_comparisons=0;
    Trial t;t.retained.assign(units.size(),0);t.full_off_value.assign(units.size(),-1);
    for(size_t i=0;i<units.size();i++){
      int previous_bound=V;
      for(int stage_index=0;stage_index<5;stage_index++){
        int size=stages[stage_index];
        // sample constructs and projects the entire prefix afresh; earlier
        // prefixes are not cached. Do not count only the new stride indices.
        t.projections+=size;
        t.projected_at_stage[stage_index]+=size;
        t.sort_inputs+=size;
        auto x=sample(D,units[i],size,true);
        int bound=bound_points(x);
        assert(bound<=previous_bound);
        previous_bound=bound;
        if(bound<target)break;
        t.retained_at_stage[stage_index]++;
        if(size==FULL){
          t.reused_full_sorts++;
          auto completed=scan_sorted(x,units[i],true);
          t.full_off_value[i]=scan_sorted(x,units[i],false).gap;
          assert(completed.gap==bound);
          // A boundary child may dominate, so this is retention for refinement,
          // not necessarily a strict-off-zero hit. The sorted full scan is reused.
          t.retained[i]=1;
        }
      }
    }
    t.comparison_calls=sort_comparisons;
    return t;
}
U median(vector<U>x){sort(x.begin(),x.end());return x[x.size()/2];}
void screen_trial(const vector<int>&D,int repetitions){
    const auto units=read_units();assert(repetitions%2==1&&repetitions>=3&&repetitions<=101);
    constexpr int target=1200222;
    vector<Gap>direct;
    sort_comparisons=0;
    for(U u:units)direct.push_back(sorted_nonwrapping_gap(D,u));
    U direct_comparisons=sort_comparisons;
    auto correct=[&](const Trial&t,int threshold){
      assert(t.retained.size()==units.size());
      U false_negatives=0,false_positives=0;
      for(size_t i=0;i<units.size();i++){
        if(direct[i].gap>=threshold&&!t.retained[i])false_negatives++;
        if(direct[i].gap<threshold&&t.retained[i])false_positives++;
      }
      assert(false_negatives==0);
      return pair<U,U>{false_negatives,false_positives};
    };
    // These validation-only runs are outside the timed 64-dial cost totals.
    array<pair<U,U>,3>validation{};
    int validation_index=0;
    for(int threshold:{target,498115,498116})validation[validation_index++]=correct(cheap_trial(D,units,threshold),threshold);
    auto tie=cheap_trial(D,vector<U>{19613435},600111);
    auto above=cheap_trial(D,vector<U>{19613435},600112);
    assert(tie.retained[0]&&tie.full_off_value[0]==600111);
    assert(above.full_off_value[0]==600111&&above.full_off_value[0]<600112);
    Trial expected=cheap_trial(D,units,target);
    vector<U>screen_times,direct_times;volatile U sink=0;
    auto direct_once=[&](){
      sort_comparisons=0;
      auto begin=chrono::steady_clock::now();
      for(U u:units){auto g=sorted_nonwrapping_gap(D,u);sink+=g.gap;}
      auto end=chrono::steady_clock::now();
      direct_times.push_back(chrono::duration_cast<chrono::microseconds>(end-begin).count());
      assert(sort_comparisons==direct_comparisons);
    };
    auto screen_once=[&](){
      auto begin=chrono::steady_clock::now();Trial t=cheap_trial(D,units,target);
      auto end=chrono::steady_clock::now();
      screen_times.push_back(chrono::duration_cast<chrono::microseconds>(end-begin).count());
      assert(t.projections==expected.projections&&t.sort_inputs==expected.sort_inputs
          &&t.comparison_calls==expected.comparison_calls&&t.retained==expected.retained);
    };
    for(int r=0;r<repetitions;r++){
      if(r%2){direct_once();screen_once();}
      else{screen_once();direct_once();}
    }
    (void)sink;
    U direct_projections=U(units.size())*FULL,direct_sort_inputs=direct_projections;
    U screen_num=median(screen_times),direct_num=median(direct_times);
    bool fewer=expected.projections<direct_projections&&expected.sort_inputs<direct_sort_inputs
            &&expected.comparison_calls<direct_comparisons;
    cout<<"SCREEN_TRIAL dials=64 target="<<target<<" field_generation=excluded repetitions="<<repetitions<<"\n";
    cout<<"SCREEN_WORK projections="<<expected.projections<<" sorted_inputs="<<expected.sort_inputs
        <<" comparison_calls="<<expected.comparison_calls<<" reused_full_sorts="<<expected.reused_full_sorts<<"\n";
    cout<<"DIRECT_WORK projections="<<direct_projections<<" sorted_inputs="<<direct_sort_inputs
        <<" comparison_calls="<<direct_comparisons<<"\n";
    cout<<"SCREEN_STAGES 256 1024 4096 16384 32769\nSCREEN_RETAINED";
    for(U n:expected.retained_at_stage)cout<<" "<<n;
    cout<<"\nSCREEN_PROJECTIONS_BY_STAGE";
    for(U n:expected.projected_at_stage)cout<<" "<<n;
    cout<<"\n";
    cout<<"SCREEN_NO_FALSE_NEGATIVE validation_targets=1200222,498115,498116 false_negatives=0";
    for(auto counts:validation)cout<<" false_positives_by_target="<<counts.second;
    cout<<"\n";
    cout<<"POSITIVE_SCREEN keep_600111=1 exact_miss_600112=1 upper_bounds_are_not_exact=1\n";
    cout<<"SCREEN_MEDIAN_US "<<screen_num<<" DIRECT_MEDIAN_US "<<direct_num
        <<" SCREEN_TIMES_US";for(U n:screen_times)cout<<" "<<n;
    cout<<"\nDIRECT_TIMES_US";for(U n:direct_times)cout<<" "<<n;cout<<"\n";
    cout<<"SCREEN_STRICTLY_LESS_WORK="<<fewer<<" WIDER_SCAN=NOT_STARTED\n";
    if(!fewer){cout<<"SCREEN_VERDICT=FAIL_LESS_WORK STOP\n";return;}
    cout<<"SCREEN_VERDICT="<<(screen_num<direct_num?"PASS_COST_AND_TIME":"PASS_WORK_NOT_TIME")<<" STOP\n";
}
int main(int argc,char**argv){
    assert((argc==2&&string(argv[1])==string("pilot"))
         ||(argc==2&&string(argv[1])==string("positive-control"))
         ||(argc==3&&string(argv[1])==string("screen")));
    vector<int>D;generate(D);
    if(string(argv[1])=="pilot")pilot(D);
    else if(string(argv[1])=="positive-control")positive_control(D);
    else screen_trial(D,stoi(argv[2]));
}
