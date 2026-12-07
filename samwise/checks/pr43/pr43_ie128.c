// SCRIPT: pr43_ie128.c -- Samwise independent include/exclude DFS: does the window have a cover with <= B marks?
// Different method from the PR's cover_search2 (indexed subsets) and bls2 (branch on least-covered address + memo).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u64;
static int v,k,L,g,st,D[80],W[400],B,NA;
static u64 T[400][80]; static int nt[400];
static long long nodes=0; static u64 found=0;
static int pc(u64 x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
static void dfs(u64 inc,u64 exc){
  nodes++;
  int ninc=pc(inc), rem=B-ninc; if(rem<0) return;
  int best=-1,bestalive=1<<30; int allcov=1;
  for(int a=0;a<NA;a++){
    int alive=0,cov=0,need=99;
    for(int t=0;t<nt[a];t++){ u64 m=T[a][t]; if(m&exc) continue; alive++;
      int n=pc(m&~inc); if(n==0){cov=1;break;} if(n<need) need=n; }
    if(cov) continue;
    allcov=0;
    if(alive==0||need>rem) return;
    if(alive<bestalive){bestalive=alive;best=a;}
  }
  if(allcov){found=inc;return;}
  // choose most frequent free mark among alive triples of best address
  int cnt[80]={0};
  for(int t=0;t<nt[best];t++){u64 m=T[best][t]; if(m&exc) continue; u64 f=m&~inc; while(f){int i=((uint64_t)f)?__builtin_ctzll((uint64_t)f):64+__builtin_ctzll((uint64_t)(f>>64)); cnt[i]++; f&=f-1;}}
  int mi=-1,mc=0; for(int i=0;i<k;i++) if(cnt[i]>mc){mc=cnt[i];mi=i;}
  dfs(inc|(((u64)1)<<mi),exc); if(found) return;
  dfs(inc,exc|(((u64)1)<<mi));
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); B=atoi(argv[2]);
  if(fscanf(f,"%d %d %d %d %d",&v,&k,&L,&g,&st)!=5) return 2;
  for(int i=0;i<k;i++) if(fscanf(f,"%d",&D[i])!=1) return 2;
  for(int i=0;i<L;i++) if(fscanf(f,"%d",&W[i])!=1) return 2;
  NA=L; if(k>128) return 3;
  for(int a=0;a<L;a++){ nt[a]=0;
    for(int i=0;i<k;i++) for(int j=0;j<k;j++){ int d=((D[i]+D[j]-W[a])%v+v)%v;
      for(int l=0;l<k;l++) if(D[l]==d){ u64 m=(((u64)1)<<i)|(((u64)1)<<j)|(((u64)1)<<l); int dup=0;
        for(int t=0;t<nt[a];t++) if(T[a][t]==m) dup=1; if(!dup) T[a][nt[a]++]=m; } } }
  dfs(0,0);
  if(found){printf("FOUND %d:",pc(found)); for(int i=0;i<k;i++) if(found>>i&1) printf(" %d",D[i]); printf("\n");}
  else printf("NONE\n");
  fprintf(stderr,"nodes=%lld\n",nodes); return 0;
}
