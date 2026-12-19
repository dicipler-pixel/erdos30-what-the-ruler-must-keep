// SCRIPT: L62_ORDER_SWEEP_01
#include <cstdio>
#include <cstring>
#include <algorithm>
static const int L=62,NM=14,NG=13;
static int G[NG]={-1,-1,11,2,4,21,7,5,10,8,1,-1,-1};
static int PI[91][2]; static int g[NG]; static long long NODES;
static void dfs(const int*ord,int depth,int nf){
  NODES++;
  int cnt[64]; memset(cnt,0,sizeof cnt);
  for(int k=0;k<91;k++){ int i=PI[k][0],j=PI[k][1],s=0; bool det=true;
    for(int t=i;t<j;t++){ if(g[t]<0){det=false;break;} s+=g[t]; }
    if(det&&s<=L) cnt[s]++; }
  for(int t=1;t<=L;t++) if(cnt[t]>1) return;
  if(depth==nf) return;
  for(int v=1;v<=L+1;v++){ g[ord[depth]]=v; dfs(ord,depth+1,nf); g[ord[depth]]=-1; }
}
int main(){
  int p=0; for(int i=0;i<NM;i++) for(int j=i+1;j<NM;j++){PI[p][0]=i;PI[p][1]=j;p++;}
  int ord[4]={0,1,11,12};
  printf("order            nodes\n");
  do{ memcpy(g,G,sizeof g); NODES=0; dfs(ord,0,4);
      printf("%2d,%2d,%2d,%2d  %8lld\n",ord[0],ord[1],ord[2],ord[3],NODES);
  } while(std::next_permutation(ord,ord+4));
  return 0;
}
