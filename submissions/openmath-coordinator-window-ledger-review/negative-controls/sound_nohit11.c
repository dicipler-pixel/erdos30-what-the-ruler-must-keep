// SCRIPT: SOUND_NOHIT11
// SCRIPT: SOUND_NOHIT11
/* Sound no-hit search: does a 10-mark Golomb ruler cover [1,38]?
   Sound caps: single near-cluster (proven: 2 components give <= C(9,2)=36 < 38 close
   pairs; a singleton gives <= L_max(9)=28) => every gap <= 38; gaps distinct (Sidon)
   => span <= 30+31+...+38 = 306.  Prunes: Sidon bitset, uncovered <= remaining pairs,
   wasted budget (#differences > 38 <= 7). */
/* NOTE (recorded, not fixed): this header comment is STALE — it was copied from
   sound_nohit.c and describes the 10-mark search.  This program's actual constants
   are the 11-mark search: #define Q 11, T 46, MAXS 415 (verified by the receipt
   re-run lane and by the audit swarm).  This file differs from the as-run source
   by comment lines only (the SCRIPT header and this note); the as-run source's
   SHA-256 is recorded in as-run-source-hashes.txt, and the run receipts (the DONE
   lines) were produced by those as-run bytes. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define Q 11
#define T 46
#define MAXS 415
static int marks[Q];
static uint64_t dif[(MAXS>>6)+2];
static long long nodes=0, hits=0;
static int uncovered;                      /* current |[1,T] \ diffs| */
static int farcnt;                         /* differences > T so far */

static inline int bit(int d){ return (dif[d>>6]>>(d&63))&1ULL; }
static inline void setb(int d){ dif[d>>6]|=1ULL<<(d&63); }
static inline void clrb(int d){ dif[d>>6]&=~(1ULL<<(d&63)); }

static void dfs(int depth, int last, int span){
    nodes++;
    int remaining = (Q*(Q-1))/2 - (depth*(depth-1))/2;   /* pairs not yet created */
    if(uncovered > remaining) return;
    if(depth == Q){
        if(uncovered==0){
            hits++;
            printf("HIT:");
            for(int i=0;i<Q;i++) printf(" %d", marks[i]);
            printf("\n"); fflush(stdout);
        }
        return;
    }
    for(int g=1; g<=T && span+g<=MAXS; g++){
        if(bit(g)) continue;                 /* the gap itself must be a new difference */
        int nm = last + g;
        int ok = 1, newd[Q], nt = 0, unc2 = uncovered, far2 = farcnt;
        for(int i=0;i<depth;i++){
            int d = nm - marks[i];
            if(bit(d)){ ok=0; break; }
        }
        if(!ok) continue;
        for(int i=0;i<depth;i++){
            int d = nm - marks[i];
            if(!bit(d)){ setb(d); newd[nt++]=d; if(d<=T) unc2--; else far2++; }
        }
        if(!bit(g)){ setb(g); newd[nt++]=g; if(g<=T) unc2--; else far2++; }
        if(far2 > (Q*(Q-1))/2 - T){
            for(int j=0;j<nt;j++) clrb(newd[j]);
            continue;
        }
        int su=uncovered; uncovered=unc2; int sf=farcnt; farcnt=far2;
        marks[depth]=nm;
        dfs(depth+1, nm, span+g);
        uncovered=su; farcnt=sf;
        for(int j=0;j<nt;j++) clrb(newd[j]);
        if(hits) return;
    }
}
int main(){
    memset(dif,0,sizeof dif);
    uncovered = T; farcnt = 0;
    marks[0]=0;
    for(int g=1; g<=T; g++){
        setb(g); uncovered--; 
        marks[1]=g;
        dfs(2, g, g);
        clrb(g); uncovered++;
        if(hits) break;
        fprintf(stderr,"g=%d done nodes=%lld hits=%lld\n", g, nodes, hits);
    }
    printf("DONE nodes=%lld hits=%lld\n", nodes, hits);
    return hits==0 ? 0 : 1;
}
