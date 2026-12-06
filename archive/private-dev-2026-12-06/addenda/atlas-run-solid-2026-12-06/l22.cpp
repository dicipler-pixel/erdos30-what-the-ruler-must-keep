// SCRIPT: L22_LABELLED_EXCLUSION_01 (args: L run sizes...)

#include <cstdio>
#include <cstdlib>
#include <cstdint>
typedef unsigned long long u64;
int L, H; long long nodes=0; int found=0; int g[16]; int best[16];
u64 FULL;
// run-level DFS: build one run gap by gap; mask = labels used so far (all runs); sufs = sums of suffixes ending at current end
bool dfs(int pos, u64 mask, int nRunsLeftSizes[], int ri, int inRun){
  nodes++;
  // pos: gaps placed so far; ri: index of current run; inRun: gaps placed in current run
  if (inRun==nRunsLeftSizes[ri]) { ri++; inRun=0; if (nRunsLeftSizes[ri]==0) { if (mask==FULL){ for(int i=0;i<pos;i++)best[i]=g[i]; return true;} return false; } }
  int start = pos-inRun;
  // capacity prune: remaining pairs available
  long long rem=0; { int r = nRunsLeftSizes[ri]-inRun; rem += (long long)r*(r+1)/2 + (long long)r*inRun; for(int j=ri+1; nRunsLeftSizes[j]; j++){ int t=nRunsLeftSizes[j]; rem += (long long)t*(t+1)/2; } }
  if (__builtin_popcountll(mask) + rem < L) return false;
  for (int x=1; x<=L; x++){
    u64 add=0; int s=x; bool ok=true;
    if (mask>>s &1ULL) continue; add |= 1ULL<<s;
    for (int j=pos-1; j>=start; j--){ s += g[j]; if (s>L) break; if ((mask>>s&1ULL) || (add>>s&1ULL)) { ok=false; break; } add |= 1ULL<<s; }
    if (!ok) continue;
    g[pos]=x;
    if (dfs(pos+1, mask|add, nRunsLeftSizes, ri, inRun+1)) return true;
  }
  return false;
}
int main(int argc, char** argv){
  L = atoi(argv[1]); int k = argc-2; int sizes[16]={0};
  for (int i=0;i<k;i++) sizes[i]=atoi(argv[2+i]);
  FULL = 0; for (int d=1; d<=L; d++) FULL |= 1ULL<<d;
  bool r = dfs(0, 0, sizes, 0, 0);
  printf("L=%d runs=", L); for(int i=0;i<k;i++) printf("%d%s", sizes[i], i+1<k?"+":""); printf(" exists=%d nodes=%lld", r?1:0, nodes);
  if (r){ printf(" witness="); int tot=0; for(int i=0;i<k;i++) tot+=sizes[i]; for (int i=0;i<tot;i++) printf("%d%s", best[i], i+1<tot?",":""); }
  printf("\n"); return 0; }
