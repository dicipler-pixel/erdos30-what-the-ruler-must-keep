// SCRIPT: check_cap200.cpp
// Zero-slack equality case. Enumerate the ten-mark short core directly.
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using U64 = uint64_t;
int core[10]{};
unsigned long long cores=0, tried[5]{}, solutions[5]{}, at55=0, smaller=0;
bool literal(const std::array<int,13>& a,int cutoff){
 bool d[205]{};
 for(int j=1;j<13;++j) {
  if (a[j]<=a[j-1]) return false;
  for(int i=0;i<j;++i){
   int v=a[j]-a[i]; if(d[v]) return false; d[v]=true;
  }
 }
 for(int v=1;v<=cutoff;++v)if(!d[v])return false;
 return true;
}
void test(){
 ++cores;
 std::printf("CORE"); for(int v:core) std::printf(" %d",v); std::puts("");
 if (core[9]==55) ++at55;
 if (core[9]<55) ++smaller;
 for(int S=200;S<=204;++S) {
  // At least one member of the right window remains in the core.
  for(int t=S-56-core[9];t<=S-1-core[9];++t)
   for(int x=1;x<=56;++x) {
    ++tried[S-200];
    std::array<int,13> a{};
    a[1]=x; a[12]=S;
    for(int j=0;j<10;++j) a[j+2]=t+core[j];
    if(literal(a,56)){++solutions[S-200]; for(int v:a)std::printf("%d ",v);std::puts("");}
   }
 }
}
void walk(int n,U64 used){
 if(n==10){test();return;}
 for(int x=core[n-1]+1;x<=56-(9-n);++x){
  // Consecutive suffix n..9 must fit the requisite number of distinct differences.
  const int rest=9-n;
  if(56-x<rest*(rest+1)/2)break;
  U64 add=0;
  for(int j=0;j<n;++j)add|=U64{1}<<(x-core[j]);
  if(used&add)continue;
  core[n]=x;walk(n+1,used|add);
 }
}
int main(){
 assert(literal({0,2,26,60,81,92,95,99,100,112,122,128,137},42));
 assert(!literal({0,2,26,60,81,92,95,99,100,112,122,128,137},43));
 for(int S=200;S<=204;++S){
  const U64 N=S+1, middle=81*N*N*N, lo=113, hi=115;
  assert(4*lo*lo*lo*lo<=middle && middle<4*hi*hi*hi*hi);
  assert(S>3*56);
 }
 walk(1,0);
 std::printf("Ten-mark cores through 56: %llu; below 55: %llu; at 55: %llu\n",cores,smaller,at55);
 for(int i=0;i<5;++i)std::printf("S=%d assembled candidates=%llu solutions=%llu\n",200+i,tried[i],solutions[i]);
 for(int i=0;i<5;++i) if(solutions[i] || tried[i]!=6272) return 1;
 return !(cores==2 && at55==2 && smaller==0);
}
