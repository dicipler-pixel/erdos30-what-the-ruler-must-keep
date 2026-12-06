// SCRIPT: KIMI_HALVING_KNAPSACK_03
// Reconstructs the halving-chain knapsack optimum M(G) at the critical cap and tests whether it
// already satisfies the planar forced-short-gap rank bound g_(j) <= 1 + C(j,2).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static long long v_of(int k){ return (long long)k*k - k + 1; }
// returns M(G); if ms!=NULL stores the chosen lengths (k of them)
static long long Mval(long long G,int k,long long *ms){
    int choices_cap=4096;
    long long *dp=malloc(sizeof(long long)*(k+1)), *nd=malloc(sizeof(long long)*(k+1));
    int8_t *ch=malloc((size_t)choices_cap*(k+1)); long long *roots=malloc(sizeof(long long)*choices_cap);
    int nc=0;
    for(int t=0;t<=k;t++) dp[t]=-1; dp[0]=0;
    for(long long o=1;o<=G;o+=2){
        int mo=0; long long p=o; while(p*2<=G){ p*=2; mo++; }
        int J=mo+1;
        long long osum[32]; osum[0]=0; { long long s=0,q=o; for(int j=1;j<=J;j++){ s+=q; q*=2; osum[j]=s; } }
        for(int t=0;t<=k;t++) nd[t]=dp[t];
        for(int t=0;t<=k;t++){ if(dp[t]<0) continue;
            for(int j=1;j<=J && t+j<=k;j++){ long long cand=dp[t]+osum[j];
                if(cand>nd[t+j]){ nd[t+j]=cand; } } }
        // record layer choices: recompute best j per target
        int8_t *layer = ch + (size_t)nc*(k+1);
        for(int t=0;t<=k;t++){
            int bestj=0; long long best=dp[t];
            for(int j=1;j<=J && t-j>=0;j++){ if(dp[t-j]<0) continue; long long cand=dp[t-j]+osum[j]; if(cand>best){ best=cand; bestj=j; } }
            layer[t]=(int8_t)bestj;
        }
        roots[nc]=o; nc++;
        for(int t=0;t<=k;t++) dp[t]=nd[t];
    }
    long long M=dp[k];
    if(ms){
        int t=k, idx=0;
        for(int c=nc-1;c>=0 && t>0;c--){
            int j=ch[(size_t)c*(k+1)+t];
            long long o=roots[c], q=o;
            for(int i=0;i<j;i++){ ms[idx++]=q; q*=2; }
            t-=j;
        }
    }
    free(dp); free(nd); free(ch); free(roots); return M;
}
int main(int argc,char**argv){
    int kmin=9, kmax=2100;
    if(argc>1){ kmin=atoi(argv[1]); kmax=atoi(argv[2]); }
    int bad=0, tested=0;
    for(int k=kmin;k<=kmax;k++){
        if(k>40 && k%1!=0) continue;
        if(k>40 && (k%97)!=0 && k!=1025 && k!=257 && k!=513) continue;   // sample every 97th k above 40 (plus all small k)
        long long v=v_of(k);
        long long lo=1,hi=4*(long long)k+10,G=-1;
        while(lo<=hi){ long long mid=(lo+hi)/2; if(Mval(mid,k,NULL)>=v){ G=mid; hi=mid-1;} else lo=mid+1; }
        if(G<0){ printf("k=%d no threshold\n",k); continue; }
        long long *ms=malloc(sizeof(long long)*k);
        long long M=Mval(G,k,ms);
        // sort descending then check rank bound on ascending order
        for(int a=0;a<k;a++) for(int b=a+1;b<k;b++) if(ms[b]<ms[a]){ long long t=ms[a]; ms[a]=ms[b]; ms[b]=t; }
        int ok=1; long long tight_at=0;
        for(int j=1;j<=k;j++){ long long b=1+(long long)j*(j-1)/2; if(ms[j-1]>b){ ok=0; break; } if(ms[j-1]==b) tight_at=j; }
        // distinctness + chain closure sanity
        int distinct=1; for(int a=0;a+1<k;a++) if(ms[a]==ms[a+1]) distinct=0;
        tested++;
        if(!ok) bad++;
        printf("smallest6:");
        for(int a=0;a<6 && a<k;a++) printf(" %lld",ms[a]);
        printf("  ");
        printf("k=%4d q=%4d v=%lld G=%lld M=%lld slack=%lld distinct=%d rank_ok=%d tight_j=%lld %s\n",
               k,k-1,v,G,M,M-v,distinct,ok,tight_at, ok?"":"<== RANK VIOLATION");
        free(ms);
    }
    printf("# tested=%d rank_violations=%d\n",tested,bad);
    return 0;
}
