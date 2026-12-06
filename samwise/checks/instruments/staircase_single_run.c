/* Independent re-derivation of single-run cases of the labelled staircase.
   Single run of h gaps g1..gh (positive ints); the C(h+1,2) block sums are the distances.
   Question: can distances <= L be all distinct and cover 1..L exactly once? (distances > L free)
   DFS appends gaps left to right; prune on repeated label <= L and on
   covered + (pairs still to form) < L.  Written fresh, not a port of staircase.js / independent.cpp. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int L,H; static unsigned char used[512]; static int gaps[32]; static long long nodes; static int found;
static int pre[32]; /* prefix sums */
static void dfs(int n,int covered){
  nodes++;
  if(found) return;
  if(n==H){ if(covered==L){ found=1; printf("  cover: "); for(int i=0;i<H;i++)printf("%d ",gaps[i]); printf("\n"); } return; }
  /* after adding gap n+1 we form n+1 new blocks; remaining new blocks over all future gaps: sum_{j=n+1}^{H} j */
  for(int g=1; g<=L+ (n? 0:0) ; g++){
    /* new block sums: g, g+gaps[n-1], ... ending at each suffix; also > L allowed */
    int s=0, ok=1, add=0, i, touched[32], nt=0;
    for(i=n;i>=0;i--){ s += (i==n)? g : gaps[i]; if(s<=L){ if(used[s]){ok=0;break;} used[s]=1; touched[nt++]=s; add++; } }
    if(!ok){ for(int t=0;t<nt;t++) used[touched[t]]=0; if(nt==0) {} ; 
      /* if even the single gap g collides, larger g may not; continue */
      continue; }
    gaps[n]=g;
    int rem=0; for(int j=n+2;j<=H;j++) rem+=j;
    if(covered+add+rem>=L) dfs(n+1,covered+add);
    for(int t=0;t<nt;t++) used[touched[t]]=0;
    if(found) return;
    if(nt==0) break; /* all blocks > L: larger g gives nothing new and only shrinks options */
  }
}
int main(int argc,char**argv){
  L=atoi(argv[1]); H=atoi(argv[2]);
  dfs(0,0);
  printf("L=%d h=%d single-run exists=%d nodes=%lld\n",L,H,found,nodes);
  return 0;
}
