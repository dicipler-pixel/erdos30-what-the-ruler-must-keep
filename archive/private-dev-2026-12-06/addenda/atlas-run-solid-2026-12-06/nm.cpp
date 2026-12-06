// SCRIPT: RUN_SOLID_NEARMISS_02 (census of 7-gap runs at L=22; writes near.txt)

#include <cstdio>
typedef unsigned long long u64;
const int L=22,H=7; int g[H]; long long hist[64]; u64 FULL; FILE* out;
void dfs(int pos,u64 mask){
  if(pos==H){ int c=__builtin_popcountll(mask); hist[c]++;
    if(c>=20){ fprintf(out,"%d",c); for(int i=0;i<H;i++) fprintf(out," %d",g[i]); fprintf(out," %llu\n",(FULL&~mask)); }
    return; }
  for(int x=1;x<=L;x++){ u64 add=0; int s=x; bool ok=true;
    if(mask>>s&1ULL) continue; add|=1ULL<<s;
    for(int j=pos-1;j>=0;j--){ s+=g[j]; if(s>L)break; if((mask>>s&1ULL)||(add>>s&1ULL)){ok=false;break;} add|=1ULL<<s; }
    if(!ok)continue; g[pos]=x; dfs(pos+1,mask|add); } }
int main(){ FULL=0; for(int d=1;d<=L;d++)FULL|=1ULL<<d; out=fopen("near.txt","w"); dfs(0,0); fclose(out);
  for(int c=0;c<=L;c++) if(hist[c]) printf("%d %lld\n",c,hist[c]); }
