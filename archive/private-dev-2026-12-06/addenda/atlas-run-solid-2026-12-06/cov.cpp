// SCRIPT: RUN_SOLID_COVERS_06 (all 8-gap covers of 1..22)

#include <cstdio>
typedef unsigned long long u64;
const int L=22,H=8; int g[H]; u64 FULL; long long covers=0, nodes=0; FILE* out;
void dfs(int pos,u64 mask){ nodes++;
  if(pos==H){ if(mask==FULL){covers++; for(int i=0;i<H;i++) fprintf(out,"%d%c",g[i],i+1<H?' ':'\n');} return; }
  long long rem=(long long)(H-pos)*(H-pos+1)/2+(long long)(H-pos)*pos; if(__builtin_popcountll(mask)+rem<L) return;
  for(int x=1;x<=L;x++){ u64 add=0; int s=x; bool ok=true; if(mask>>s&1ULL) continue; add|=1ULL<<s;
    for(int j=pos-1;j>=0;j--){ s+=g[j]; if(s>L)break; if((mask>>s&1ULL)||(add>>s&1ULL)){ok=false;break;} add|=1ULL<<s; }
    if(ok){ g[pos]=x; dfs(pos+1,mask|add);} } }
int main(){ FULL=0; for(int d=1;d<=L;d++)FULL|=1ULL<<d; out=fopen("covers22.txt","w"); dfs(0,0); fclose(out); printf("%lld %lld\n",covers,nodes); }
