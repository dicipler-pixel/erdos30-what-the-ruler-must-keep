// SCRIPT: LEAST_SPAN_01
//
// Least span carrying a genuine ruler, by exhaustive depth-first search over
// Sidon sequences. For (k, D) it answers: does any k-mark set inside
// {0, ..., D} starting at 0 have all its positive differences distinct?
//
// The search enumerates every increasing sequence from 0 whose span is at most D
// and whose differences are pairwise distinct, pruning only on the span bound.
// A "NO RULER" answer is therefore an exhaustive negative for that span bound,
// not a failed search.
//
// Build:  g++ -O3 -std=c++17 least_span.cpp -o least_span
// Run:    ./least_span <k> <D>
//
// The receipt was produced by run.sh; see README.md.

#include <bits/stdc++.h>
using namespace std;
int K,D; long long nodes=0; bool found=false; vector<int> cur; vector<int> best;
// distinct-difference check via bitset of used differences
vector<char> used;
void dfs(int last){
  if(found) return;
  nodes++;
  if((int)cur.size()==K){ found=true; best=cur; return; }
  int need = K-(int)cur.size();
  for(int v=last+1; v<=D-need+1; v++){
    // v must keep all differences distinct
    bool ok=true;
    for(int i=0;i<(int)cur.size() && ok;i++){ int d=v-cur[i]; if(used[d]) ok=false; }
    if(!ok) continue;
    vector<int> added;
    for(int i=0;i<(int)cur.size();i++){ int d=v-cur[i]; used[d]=1; added.push_back(d); }
    vector<int> diff2;
    // also differences among previously used stay; nothing new needed
    cur.push_back(v);
    dfs(v);
    cur.pop_back();
    for(int d: added) used[d]=0;
    if(found) return;
  }
}
int main(int argc,char**argv){
  K=atoi(argv[1]); D=atoi(argv[2]);
  used.assign(D+2,0); cur={0};
  dfs(0);
  printf("k=%d D<=%d: %s  nodes=%lld", K, D, found?"RULER EXISTS":"NO RULER", nodes);
  if(found){ printf("  witness: "); for(int x:best) printf("%d ",x); }
  printf("\n");
  return 0;
}
