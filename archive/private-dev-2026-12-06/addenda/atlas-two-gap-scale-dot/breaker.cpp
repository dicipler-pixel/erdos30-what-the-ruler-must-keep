#include <algorithm>
#include <cstdint>
#include <vector>
#include <array>
#include <iostream>
using namespace std;
constexpr int v=4161,k=65;
array<uint64_t,(v+63)/64> mask{};
array<uint32_t,v> used{};
uint32_t tested=0,below=0,already=0,adj=0,width=0;
int base=185, one=185;
vector<vector<int>> small,large;
void flip(const vector<int>& B){
 for(const int x:B)mask[x>>6]^=uint64_t(1)<<(x&63);
}
void test(){
 const uint32_t id=++tested;
 int g[k],G=0,first=-1,last=-1,n=0;
 for(int i=0;i<(int)mask.size();i++){
  auto w=mask[i];
  while(w){
   const int x=64*i+__builtin_ctzll(w);w&=w-1;
   if(last>=0){const int d=x-last;g[n++]=d;G=max(G,d);}else first=x;
   last=x;
  }
 }
 const int d=first+v-last;G=max(G,d);g[n++]=d;
 base=min(base,G);
 bool repeat=false;
 for(int x:g){repeat|=used[x]==id;used[x]=id;}
 if(!repeat){one=min(one,G);already++;}
 if(G>=185)return;
 below++;
 if(repeat){adj++;return;}
 for(int i=0;i<k;i++){
  const int y=g[i]+g[(i+1)%k];
  if(used[y]==id){width++;return;}
  used[y]=id;
 }
 cerr<<"unrejected\n";exit(1);
}
void choose(const vector<vector<int>>& O,int start,int rem,void(*next)()){
 if(!rem){next();return;}
 for(int i=start;i<=(int)O.size()-rem;i++){
  flip(O[i]);choose(O,i+1,rem-1,next);flip(O[i]);
 }
}
int sN;
void shortPass(){choose(small,0,sN,test);}
int main(){
 std::array<bool,v> seen{};
 for(int x=0;x<v;x++)if(!seen[x]){
  vector<int>B;for(int y=x;!seen[y];y=2*y%v){seen[y]=true;B.push_back(y);}
  if(B.size()==18)large.push_back(B);if(B.size()==9)small.push_back(B);if(B.size()==2)flip(B);
 }
 for(int L=0;L<=3;L++){sN=7-2*L;choose(large,0,L,shortPass);}
 cout<<tested<<" "<<below<<" "<<already<<" "<<base<<" "<<one<<" "<<adj<<" "<<width<<"\n";
}
