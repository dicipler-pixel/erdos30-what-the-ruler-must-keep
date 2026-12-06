// SCRIPT: L22_LABELLED_EXCLUSION_02 (unpruned right-to-left leaf enumeration)

#include <cstdio>
#include <cstdlib>
typedef unsigned long long u64;
const int L=22, H=7; int g[H]; long long leaves=0, covers=0, nodes=0; u64 FULL;
void dfs(int pos, u64 mask){   // pos counts down from H-1; g[pos..H-1] filled
  nodes++;
  if (pos<0){ leaves++; if (mask==FULL) covers++; return; }
  for (int x=1;x<=L;x++){
    u64 add=0; int s=x; bool ok=true;
    if (mask>>s&1ULL) continue; add|=1ULL<<s;
    for (int j=pos+1;j<H;j++){ s+=g[j]; if (s>L) break; if ((mask>>s&1ULL)||(add>>s&1ULL)){ok=false;break;} add|=1ULL<<s; }
    if(!ok) continue; g[pos]=x; dfs(pos-1, mask|add);
  }
}
int main(){ FULL=0; for(int d=1;d<=L;d++) FULL|=1ULL<<d; dfs(H-1,0);
  printf("one run of 7, L=22: vectors with distinct short sums = %lld, exact covers of 1..22 = %lld, nodes = %lld\n", leaves, covers, nodes); }
