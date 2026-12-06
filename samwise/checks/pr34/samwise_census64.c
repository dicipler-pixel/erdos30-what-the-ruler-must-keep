// SCRIPT: samwise_census64.c -- samwise's own q=64 orbit-union census: DP count + pruned incremental difference DFS
#include <stdio.h>
#include <string.h>
#define V 4161
#define K 65
int orb[V][64], osz[V], no=0; int used[V]; int marks[K]; int nm=0;
long long planar=0; int best=V;
static int cmp(const void*a,const void*b){return *(int*)a-*(int*)b;}
#include <stdlib.h>
int try_add(int x, int *added){ /* add mark x, record differences; return 0 on repeat */
  int n=0; for(int i=0;i<nm;i++){int d1=(x-marks[i]+V)%V,d2=(marks[i]-x+V)%V; if(used[d1]||used[d2]||d1==d2){for(int j=0;j<n;j++)used[added[j]]=0;return -1;} used[d1]=1;added[n++]=d1;used[d2]=1;added[n++]=d2;}
  marks[nm++]=x; return n;}
void undo(int *added,int n){for(int j=0;j<n;j++)used[added[j]]=0; nm--;}
void dfs(int from,int n){
  if(n==K){ int s[K]; memcpy(s,marks,sizeof s); qsort(s,K,sizeof(int),cmp); int g=s[0]+V-s[K-1]; for(int i=1;i<K;i++) if(s[i]-s[i-1]>g) g=s[i]-s[i-1]; planar++; if(g<best)best=g; return; }
  for(int i=from;i<no;i++){ if(n+osz[i]>K) continue; int added[64][2*K]; int cnt[64]; int j; int ok=1;
    for(j=0;j<osz[i];j++){ cnt[j]=try_add(orb[i][j],added[j]); if(cnt[j]<0){ok=0;break;} }
    if(ok) dfs(i+1,n+osz[i]);
    for(int t=j-1;t>=0;t--) undo(added[t],cnt[t]);
  }
}
int main(){ char hit[V]={0}; for(int x=0;x<V;x++) if(!hit[x]){int y=x; osz[no]=0; while(!hit[y]){hit[y]=1;orb[no][osz[no]++]=y;y=2*y%V;} no++;}
  long long dp[K+1]={0}; dp[0]=1; for(int i=0;i<no;i++) for(int s=K;s>=osz[i];s--) dp[s]+=dp[s-osz[i]];
  int hist[65]={0}; for(int i=0;i<no;i++) hist[osz[i]]++; printf("orbits=%d sizes:",no); for(int s=1;s<65;s++) if(hist[s]) printf(" %dx%d",hist[s],s); printf("\n");
  printf("q=64 candidates(DP)=%lld\n",dp[K]); dfs(0,0); printf("q=64 planar=%lld exact_floor=%d\n",planar,best); return 0; }
