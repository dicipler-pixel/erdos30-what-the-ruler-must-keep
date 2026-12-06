/* Independent census of Golomb rulers (oriented, reflections counted separately) by exact span.
   usage: golomb_span_census k Dmax  -> prints "k span count" for span<=Dmax (count only spans with >=0 shown).
   Pruning uses minimum spans of smaller rulers computed on the fly (opt[j]); no table of known optima is assumed:
   opt[] is filled by running the same program for j=2..k-1 first (see run_census.sh). */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 U;
static int K,DM; static int opt[40]; static long long cnt[256]; static int x[40]; static long long nodes;
static void dfs(int j,U used){ /* j marks placed, x[j-1] last */
  nodes++;
  if(j==K){ cnt[x[K-1]]++; return; }
  int r=K-j;               /* marks still to place */
  int lim=DM-(r>=1? opt[r]:0); /* new mark y>=x_last+1; the r new marks plus x_last span >= opt[r+1]; so y_{r}.. */
  /* simple bound: after placing y, r-1 more marks remain; y + opt[r] <= DM  (the last r marks incl. y span >= opt[r]) */
  for(int y=x[j-1]+1; y+opt[r]<=DM; y++){
    U nu=used; int ok=1;
    for(int i=0;i<j;i++){ int d=y-x[i]; if((nu>>d)&1){ok=0;break;} nu|=((U)1)<<d; }
    if(!ok) continue;
    x[j]=y; dfs(j+1,nu);
  }
}
int main(int argc,char**argv){
  K=atoi(argv[1]); DM=atoi(argv[2]);
  for(int i=3;i<argc;i++) opt[i-1]=atoi(argv[i]); /* args: opt[2],opt[3],... in order */
  opt[1]=0;
  x[0]=0; dfs(1,0);
  for(int s=0;s<=DM;s++) if(cnt[s]) printf("%d %d %lld\n",K,s,cnt[s]);
  fprintf(stderr,"k=%d Dmax=%d nodes=%lld\n",K,DM,nodes);
  return 0;
}
