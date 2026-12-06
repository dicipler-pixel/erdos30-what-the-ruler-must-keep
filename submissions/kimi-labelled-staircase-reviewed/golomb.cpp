// SCRIPT: golomb.cpp
// Exhaustive: does a k-mark Golomb ruler (all pairwise distances distinct) with
// span <= S exist?  Also reports the minimum span found (search truncated at S).
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int K; long long S; int x[64]; unsigned long long used[4]; long long nodes; int best=-1; int bestx[64];
static inline bool getb(int d){ return (used[d>>6]>>(d&63))&1ULL; }
static inline void setb(int d,int v){ if(v) used[d>>6]|=1ULL<<(d&63); else used[d>>6]&=~(1ULL<<(d&63)); }
void dfs(int n){
  nodes++;
  if(n==K){ if(best<0||x[K-1]<best){best=x[K-1]; for(int i=0;i<K;i++)bestx[i]=x[i];} return; }
  int lo=x[n-1]+1;
  for(int y=lo;y<=S;y++){
    bool ok=true; int d; int j;
    for(j=n-1;j>=0;j--){ d=y-x[j]; if(getb(d)){ok=false;break;} setb(d,1); }
    if(ok){ x[n]=y; dfs(n+1); }
    for(int j2=n-1;j2>j;j2--){ setb(y-x[j2],0); }
  }
}
int main(int argc,char**argv){ K=atoi(argv[1]); S=atoll(argv[2]); nodes=0; x[0]=0; dfs(1);
  printf("golomb K=%d S=%lld exists=%d bestSpan=%d nodes=%lld",K,S,best>=0,best,nodes);
  if(best>=0){printf(" wit:"); for(int i=0;i<K;i++)printf(" %d",bestx[i]);}
  printf("\n"); return 0; }
