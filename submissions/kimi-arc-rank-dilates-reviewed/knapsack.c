// SCRIPT: KIMI_HALVING_KNAPSACK_02
// Exact halving-chain knapsack M(G) = max sum of k DISTINCT positive integers <= G,
// chain-closed under halving (each odd root o contributes a prefix o,2o,4o,...,2^j o).
// Reports the inventory-only threshold FLOOR_inv(k) = min{G : M(G) >= v}
// and the rank-only threshold min{G : sum_j min(G, 1+C(j,2)) >= v}, v = k^2-k+1.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static long long Mval(long long G,int k){
    long long *dp=malloc(sizeof(long long)*(k+1)), *nd=malloc(sizeof(long long)*(k+1));
    for(int t=0;t<=k;t++) dp[t]=-1; dp[0]=0;
    for(long long o=1;o<=G;o+=2){
        int mo=0; long long p=o; while(p*2<=G){ p*=2; mo++; }      // max index i with o*2^i <= G
        int J=mo+1;                                                // can take 0..J elements of this chain
        for(int t=0;t<=k;t++) nd[t]=dp[t];
        for(int t=0;t<=k;t++){ if(dp[t]<0) continue;
            long long s=0,q=o;
            for(int j=1;j<=J && t+j<=k;j++){ s+=q; q*=2;          // prefix sum o(2^j-1)
                long long cand=dp[t]+s; if(cand>nd[t+j]) nd[t+j]=cand; } }
        for(int t=0;t<=k;t++) dp[t]=nd[t];
    }
    long long r=dp[k]; free(dp); free(nd); return r;
}
static long long Brank(long long G,int k){  // sum_j min(G, 1+C(j,2))
    long long s=0;
    for(int j=1;j<=k;j++){ long long b=1+(long long)j*(j-1)/2; s += (b<G?b:G); }
    return s;
}
int main(){
    int ks[6]={33,65,129,257,513,1025};
    for(int i=0;i<6;i++){
        int k=ks[i]; long long v=(long long)k*k-k+1;
        long long lo=1,hi=4*k+10, Gm=-1;
        while(lo<=hi){ long long mid=(lo+hi)/2; if(Mval(mid,k)>=v){ Gm=mid; hi=mid-1; } else lo=mid+1; }
        long long lo2=1,hi2=4*k+10, Gr=-1;
        while(lo2<=hi2){ long long mid=(lo2+hi2)/2; if(Brank(mid,k)>=v){ Gr=mid; hi2=mid-1; } else lo2=mid+1; }
        printf("k=%4d q=%4d v=%lld  FLOOR_inv(k)=%lld  M(FLOOR_inv)=%lld  rank_only_threshold=%lld  M_rankbound_at_FLOOR=%lld\n",
               k,k-1,v,Gm,Mval(Gm,k),Gr,Brank(Gm,k));
    }
    return 0;
}
