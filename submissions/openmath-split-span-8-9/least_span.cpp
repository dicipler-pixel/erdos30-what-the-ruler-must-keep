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
// Check:  ./least_span --check <k> <D> <A0> <A1> ... <Ak-1>
//         Verifies a claimed witness independently of the search: strictly
//         increasing from 0 to D with all C(k,2) differences distinct. Prints one
//         line and exits 0 when valid, 1 when not.
//
// The receipt was produced by run.sh; see README.md.

#include <bits/stdc++.h>
using namespace std;
int K,D; long long nodes=0; bool found=false; vector<int> cur; vector<int> best;
// distinct-difference check via bitset of used differences
vector<char> used;

// Independent verification of a witness handed in on the command line. This does
// not run the search: it is the check that the printed witness really is a ruler.
static int checkRuler(int argc, char** argv){
  if (argc < 4) { printf("RULER CHECK: usage: %s --check <k> <D> <marks...>\n", argv[0]); return 1; }
  int k = atoi(argv[2]), D = atoi(argv[3]);
  int have = argc - 4;
  vector<int> a;
  for (int i=0;i<have;i++) a.push_back(atoi(argv[4+i]));
  int np = k*(k-1)/2;
  bool ok = (have == k);
  if (!ok) printf("RULER CHECK: %d marks declared, %d given\n", k, have);
  if (ok && a[0] != 0)      { printf("RULER CHECK: first mark is %d, not 0\n", a[0]); ok = false; }
  if (ok && a[k-1] != D)    { printf("RULER CHECK: last mark is %d, not %d\n", a[k-1], D); ok = false; }
  for (int i=1; ok && i<k; i++) if (a[i] <= a[i-1]) { printf("RULER CHECK: not strictly increasing at position %d\n", i); ok = false; }
  int distinct = 0;
  if (ok){
    vector<int> d; d.reserve(np);
    for (int i=0;i<k;i++) for (int j=i+1;j<k;j++) d.push_back(a[j]-a[i]);
    vector<int> s(d); sort(s.begin(), s.end());
    s.erase(unique(s.begin(), s.end()), s.end());
    distinct = (int)s.size();
    ok = (distinct == np);
  }
  printf("RULER CHECK k=%d D=%d: %d marks, %d differences, %d distinct -- %s\n",
         k, D, k, np, distinct, ok ? "VALID" : "INVALID");
  return ok ? 0 : 1;
}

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
  if(argc>=2 && string(argv[1])=="--check") return checkRuler(argc,argv);
  K=atoi(argv[1]); D=atoi(argv[2]);
  used.assign(D+2,0); cur={0};
  dfs(0);
  printf("k=%d D<=%d: %s  nodes=%lld", K, D, found?"RULER EXISTS":"NO RULER", nodes);
  if(found){ printf("  witness: "); for(int x:best) printf("%d ",x); }
  printf("\n");
  return 0;
}
