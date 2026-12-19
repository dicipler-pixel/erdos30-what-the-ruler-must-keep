// SCRIPT: L62_RECON_01
// Reconciliation: corrected duplicate test (all pairs whose span has no free gap),
// order a,b,c,d ascending, counting every dfs call.
#include <cstdio>
#include <cstring>
#include <cstdint>
static const int L=62,NM=14,NG=13;
static int G[NG]={-1,-1,11,2,4,21,7,5,10,8,1,-1,-1};
static int FP[4]={0,1,11,12};
static int PI[91][2];
static long long NODES=0,LEAVES=0,EX=0;
static int g[NG];
static void dfs(int depth){
  NODES++;
  int cnt[64]; memset(cnt,0,sizeof cnt);
  for(int k=0;k<91;k++){
    int i=PI[k][0],j=PI[k][1],s=0; bool det=true;
    for(int t=i;t<j;t++){ if(g[t]<0){det=false;break;} s+=g[t]; }
    if(det && s<=L) cnt[s]++;
  }
  for(int t=1;t<=L;t++) if(cnt[t]>1) return;
  if(depth==4){
#ifdef TRACE_CLEAN
    std::fprintf(stderr,"%d %d %d %d\n",g[0],g[1],g[11],g[12]);
#endif
    LEAVES++; int full=0; for(int t=1;t<=L;t++) if(cnt[t]==1) full++; if(full==L) EX++; return; }
  for(int v=1;v<=L+1;v++){ g[FP[depth]]=v; dfs(depth+1); g[FP[depth]]=-1; }
}
int main(){
  int p=0; for(int i=0;i<NM;i++) for(int j=i+1;j<NM;j++){ PI[p][0]=i;PI[p][1]=j;p++; }
  memcpy(g,G,sizeof g); dfs(0);
  printf("order abcd, every call counted: nodes=%lld leaves=%lld exactly_once=%lld\n",NODES,LEAVES,EX);
  return 0;
}
