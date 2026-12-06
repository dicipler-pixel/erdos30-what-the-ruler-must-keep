// SCRIPT: labcover.cpp
// Exact labelled-cover solver for the "runs of short gaps" relaxation.
//
// Problem (labelled relaxation, as used in
// atlas-labelled-integer-floor-dot): find a family of runs (each run is a
// sequence of positive integer gaps) such that the multiset of all interval
// sums that are <= L is exactly {1,2,...,L} (each exactly once).
// WLOG every gap is <= L: a gap > L creates no label, and deleting it only
// removes intervals whose sum exceeds L, so a cover with s gaps and a gap > L
// yields a cover with s-1 gaps.  Hence restricting gaps to [1,L] is sound for
// "does a cover with at most s gaps exist".
//
// Modes:
//   count  L H   : enumerate (no early stop) all single-run H-gap covers of 1..L
//   first  L H   : stop at first single-run cover (existence)
//   multi  L S   : all partitions of S gaps into runs, existence
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;
typedef unsigned long long u64;

static int L, H;
static int c_[64];
static u64 umask;
static int ucnt;
static long long nodes, found;
static int need;
static bool stopFirst;
static int wit[64];
static long long nodeCap;
static bool capped;
static vector<int> witnessShown;

static inline int popc(u64 x){ return __builtin_popcountll(x); }

// upper bound on the number of *new* labels still obtainable.
// state: n gaps placed in a run of length H (marks c_[0..n]).
static inline int capBound(int n){
  int r = H - n;
  int cap = r*(r-1)/2;                    // future-future pairs
  int cn = c_[n];
  for(int j=0;j<=n;j++){
    int room = L - (cn - c_[j]);          // # integers in (c_n, c_j+L]
    if(room > 0) cap += min(r, room);
  }
  return cap;
}

// number of uncovered labels that cannot be produced from an old mark any more
// (must come from a future-future pair) -- sound extra pruning power is C(r,2)
static int unreachableCount(int n){
  // a label d is reachable from an old mark iff exists j<=n with c_j + d > c_n
  int cnt=0; int cn=c_[n];
  int best = cn - c_[0];  // for d > cn - c_0 every old mark works; for smaller d fewer
  // just loop over labels
  for(int d=1; d<=L; d++){
    if(umask & (1ULL<<(d-1))) continue;
    bool ok=false;
    for(int j=0;j<=n;j++){ if(c_[j]+d > cn){ ok=true; break; } }
    if(!ok) cnt++;
  }
  return cnt;
}

static void dfs(int n){
  if(capped) return;
  if(++nodes > nodeCap){ capped=true; return; }
  if(stopFirst && found) return;
  int r = H - n;
  if(ucnt + capBound(n) < need) return;
  if(r == 0){
    if(ucnt == need){
      found++;
      if(found==1){ for(int i=0;i<=H;i++) wit[i]=c_[i]; }
      if(found<=40 && !stopFirst){
        printf("  cover:"); for(int i=0;i<=H;i++) printf(" %d",c_[i]); printf("\n");
      }
    }
    return;
  }
  int base = c_[n];
  for(int g=1; g<=L; g++){
    int y = base + g;
    u64 add=0; int addc=0; bool ok=true;
    for(int j=n;j>=0;j--){
      int d = y - c_[j];
      if(d > L) break;
      u64 b = 1ULL<<(d-1);
      if((umask|add) & b){ ok=false; break; }
      add |= b; addc++;
    }
    if(!ok) continue;
    c_[n+1]=y; umask|=add; ucnt+=addc;
    dfs(n+1);
    umask&=~add; ucnt-=addc;
    if(capped) return;
    if(stopFirst && found) return;
  }
}

int main(int argc,char**argv){
  if(argc<2){ printf("usage: count|first L H [cap] / multi L S [cap]\n"); return 1;}
  string mode=argv[1];
  nodeCap = 4000000000LL;
  if(!strcmp(argv[1],"count")||!strcmp(argv[1],"first")||!strcmp(argv[1],"near")||!strcmp(argv[1],"ncount")){
    L=atoi(argv[2]); H=atoi(argv[3]);
    need = L;
    if(!strcmp(argv[1],"near")||!strcmp(argv[1],"ncount")){ need = L - atoi(argv[4]); if(argc>5) nodeCap=atoll(argv[5]); }
    else { if(argc>4) nodeCap=atoll(argv[4]); }
    stopFirst = (strcmp(argv[1],"count")!=0)&&(strcmp(argv[1],"ncount")!=0);
    c_[0]=0; umask=0; ucnt=0; nodes=0; found=0; capped=false;
    dfs(0);
    printf("%s L=%d H=%d need=%d found=%lld nodes=%lld capped=%d\n",mode.c_str(),L,H,need,found,nodes,(int)capped);
    if(found && H<60){ printf("  first witness:"); for(int i=0;i<=H;i++) printf(" %d",wit[i]); printf("\n"); }
  } else if(mode=="multi"){
    L=atoi(argv[2]); int S=atoi(argv[3]);
    if(argc>4) nodeCap=atoll(argv[4]);
    printf("multi L=%d S=%d  (partitions with capacity>=L only)\n",L,S);
    // enumerate partitions of S in nonincreasing order
    vector<int> p;
    long long total=0, totNodes=0;
    // iterative recursive partition generator
    vector<vector<int>> parts;
    {
      vector<int> cur;
      struct Rec { static void go(int rem,int mx,vector<int>&cur,vector<vector<int>>&out){
        if(rem==0){ out.push_back(cur); return; }
        for(int v=min(rem,mx);v>=1;v--){ cur.push_back(v); go(rem-v,v,cur,out); cur.pop_back(); }
      }};
      Rec::go(S,S,cur,parts);
    }
    for(auto &pp: parts){
      int cap=0; for(int q: pp) cap += q*(q+1)/2;
      if(cap<L) continue;
      // run the sequential-run search
      int nr=pp.size();
      // DFS over runs
      vector<int> coords; // per-run
      // We will do a recursive lambda over runs using explicit state.
      // state: run index, marks of current run (vector), used mask/count
      struct State { int run; vector<int> marks; u64 mask; int cnt; };
      // simple recursion
      struct Runner {
        vector<int> &pp; int L; int &cap; long long &nodes; long long &found;
        vector<vector<int>> sols;
        static int capRun(int n,int H,int L,const vector<int>&m){
          int r=H-n; int c=r*(r-1)/2; int cn=m[n];
          for(int j=0;j<=n;j++){ int room=L-(cn-m[j]); if(room>0) c+=min(r,room); }
          return c;
        }
        void dfsRun(int ri,int n,vector<int>&m,u64 mask,int cnt){
          nodes++;
          if(nodes>nodeCap) return;
          if(found && stopFirst) return;
          int H=pp[ri];
          if(n==H){
            // move to next run or finish
            if(ri+1==(int)pp.size()){ if(cnt==L){ found++; if(found<=20){ vector<int> mx; for(auto&M:sols) {} sols.push_back(m); printf("  solution partition:"); for(int q:pp)printf(" %d",q); printf("\n"); } } return; }
            vector<int> nm(1,0);
            dfsRun(ri+1,0,nm,mask,cnt);
            return;
          }
          int r=H-n;
          int capHere=capRun(n,H,L,m);
          for(int k=ri+1;k<(int)pp.size();k++) capHere += pp[k]*(pp[k]+1)/2;
          if(cnt+capHere<L) return;
          int base=m[n];
          for(int g=1;g<=L;g++){
            int y=base+g; u64 add=0; int addc=0; bool ok=true;
            for(int j=n;j>=0;j--){ int d=y-m[j]; if(d>L)break; u64 b=1ULL<<(d-1); if((mask|add)&b){ok=false;break;} add|=b; addc++; }
            if(!ok)continue;
            m.push_back(y);
            dfsRun(ri,n+1,m,mask|add,cnt+addc);
            m.pop_back();
            if(nodes>nodeCap) return;
            if(found && stopFirst) return;
          }
        }
      } runner{pp,L,cap,nodes,found};
      runner.sols.clear();
      vector<int> m(1,0);
      runner.dfsRun(0,0,m,0ULL,0);
      totNodes+=nodes; nodes=0;
      if(found && stopFirst) { printf("  partition found:"); for(int q:pp)printf(" %d",q); printf("\n"); break; }
    }
    printf("multi L=%d S=%d found=%lld nodes=%lld\n",L,S,found,totNodes);
  }
  return 0;
}
