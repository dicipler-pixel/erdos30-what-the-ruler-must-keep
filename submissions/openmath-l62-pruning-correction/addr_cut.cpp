// SCRIPT: L62_ADDRESS_TEST_01
// Bounded test: do supplier addresses cut the joint-placement search?
// One frozen input (the m5 case, sha 82643c5f), same DFS, one pruning rule toggled.
//   ADDRESSED=0 : prune only when two determined distances repeat a label <= 62  (baseline)
//   ADDRESSED=1 : also prune when some unsurveyed label has no surviving supplier address
// Both count every recursive call and stop at the first exactly-once completion (there is none).
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <chrono>
using namespace std;
#ifndef ADDRESSED
#define ADDRESSED 0
#endif
static const int L=62, NM=14, NG=13;
static int G[NG] = {-1,-1,11,2,4,21,7,5,10,8,1,-1,-1};   // -1 = free
static int FP[4] = {0,1,11,12};
static int PI[91][2]; static int NFREE_GAP[NG];
static long long NODES=0, LEAVES=0; static int FOUND=0;
// the filtered-Hall matching of the frozen case (from case_m5/receipt.out), label -> pair index
static const int MD[19]={3,14,16,20,26,29,35,36,40,41,42,44,46,48,53,54,59,61,62};
static const int MPI_[19][3]={{0,1,2},{0,1,3},{0,1,4},{0,1,5},{0,12,13},{0,0,2},{0,11,12},{0,10,12},{0,0,3},{0,1,6},{0,0,4},{0,9,12},{0,0,5},{0,1,7},{0,1,8},{0,8,12},{0,7,12},{0,11,13},{0,0,1}};
static int MP[19]; static const int NLAB=19;

// supplier feasibility: can label d still be realised by some pair, given assigned gaps?
static inline bool label_alive(int d, const int *g, int assigned){
  for(int k=0;k<91;k++){
    int i=PI[k][0], j=PI[k][1];
    int s=0; bool pending=false;
    for(int t=i;t<j;t++){
      if(g[t]<0){ pending=true; s+=1; }        // unassigned gap contributes at least 1
      else s+=g[t];
    }
    if(!pending){ if(s==d) return true; }
    else if(s<=d) return true;                  // can still reach d by growing a free gap
  }
  return false;
}

static void dfs(int *g, int depth){
  NODES++;
  // duplicate check over determined distances
  int marks[NM]; marks[0]=0;
  for(int i=1;i<NM;i++){ if(g[i-1]<0){ marks[i]=-1; } else if(marks[i-1]<0) marks[i]=-1; else marks[i]=marks[i-1]+g[i-1]; }
  int cnt[64]; memset(cnt,0,sizeof cnt);
  for(int i=0;i<NM;i++){ if(marks[i]<0) continue;
    for(int j=i+1;j<NM;j++){ if(marks[j]<0) break; int d=marks[j]-marks[i]; if(d<=L) cnt[d]++; } }
  for(int t=1;t<=L;t++) if(cnt[t]>1) return;
#if ADDRESSED==2
  // The strong rule: each label is bound to the pair the filtered-Hall matching gave it.
  if(depth<4){
    for(int k=0;k<NLAB;k++){
      int d=MD[k], pi=MP[k]; int i=PI[pi][0], j=PI[pi][1];
      int sum=0; bool pending=false;
      for(int t=i;t<j;t++){ if(g[t]<0){pending=true; sum+=1;} else sum+=g[t]; }
      if(!pending){ if(sum!=d) return; } else if(sum>d) return;
    }
  }
#endif
#if ADDRESSED==1
  // A label not yet realised must keep at least one supplier address -- but only while a
  // free gap remains. At depth 4 the suppliers are all fixed, so "alive" is just cnt>0.
  if(depth<4)
    for(int t=1;t<=L;t++) if(cnt[t]==0) if(!label_alive(t,g,depth)) return;
#endif
  if(depth==4){
    LEAVES++;
    int full=0; for(int t=1;t<=L;t++) if(cnt[t]==1) full++;
    if(full==L) FOUND++;
    return;
  }
  for(int v=1; v<=L+1; v++){ g[FP[depth]]=v; dfs(g,depth+1); g[FP[depth]]=-1; }
}

int main(){
  int p=0; for(int i=0;i<NM;i++) for(int j=i+1;j<NM;j++){ PI[p][0]=i; PI[p][1]=j; p++; }
  for(int k=0;k<NLAB;k++){ int i=MPI_[k][1], j=MPI_[k][2]; MP[k]=i*NM - i*(i+1)/2 + (j-i-1); }
  int g[NG]; memcpy(g,G,sizeof g);
  auto t0=chrono::steady_clock::now();
  dfs(g,0);
  auto t1=chrono::steady_clock::now();
  double ms=chrono::duration<double,milli>(t1-t0).count();
  printf("ADDRESSED=%d nodes=%lld leaves=%lld exactly_once=%d\n",ADDRESSED,NODES,LEAVES,FOUND);
  (void)ms;   // wall-clock stays out of the receipt: it would break the exact diff
  return 0;
}
