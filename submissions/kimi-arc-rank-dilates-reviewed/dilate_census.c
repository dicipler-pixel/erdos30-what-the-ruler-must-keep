// SCRIPT: KIMI_DILATE_CENSUS_02
// Exact largest-gap census over ALL unit dilates of the trace-zero Singer set of order q=2^m.
// D = { i mod v : Tr_{GF(q^3)/GF(q)}(omega^i) = 0 }, v = q^2+q+1, |D| = q+1, omega = x in GF(2^n), n=3m.
// For every unit t mod v: gaps of tD, largest gap; exact min/max over all t; witness.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "polyutils.h"

static int n;
static uint64_t poly;
typedef uint64_t elt;
static elt mul(elt a, elt b){
    elt r = 0;
    while(b){ if(b&1) r ^= a; b >>= 1; a <<= 1; if((a>>n)&1) a ^= poly; }
    return r;
}
static int cmpu64(const void*A,const void*B){
    uint64_t a=*(const uint64_t*)A, b=*(const uint64_t*)B;
    return (a<b)?-1:((a>b)?1:0);
}
static int is_primitive_poly(uint64_t p, int deg, const uint64_t*pr, int np, uint64_t order){
    int saven=n; uint64_t savep=poly; n=deg; poly=p;
    int ok=1; elt x=2;
    for(int i=0;i<np;i++){
        uint64_t e = order/pr[i];
        elt a=1,b=x; while(e){ if(e&1) a=mul(a,b); b=mul(b,b); e>>=1; }
        if(a==1){ ok=0; break; }
    }
    n=saven; poly=savep; return ok;
}
int main(int argc,char**argv){
    if(argc<2){ fprintf(stderr,"usage: %s m\n",argv[0]); return 1; }
    int m = atoi(argv[1]); n = 3*m;
    uint64_t q = 1ULL<<m, v = q*q+q+1, k = q+1;
    uint64_t order = (1ULL<<n)-1;
    // factor n (for Rabin) and order (for primitivity)
    uint64_t pd_n[8]; int npn=0; { uint64_t t=n; for(uint64_t d=2; d*d<=t; d++){ if(t%d==0){ pd_n[npn++]=d; while(t%d==0)t/=d; } } if(t>1) pd_n[npn++]=t; }
    uint64_t pr[64]; int np=0; { uint64_t t=order; for(uint64_t d=2; d*d<=t; d++){ if(t%d==0){ pr[np++]=d; while(t%d==0)t/=d; } } if(t>1) pr[np++]=t; }
    int found=0;
    for(uint64_t c=1;c<(1ULL<<n);c+=2){
        uint64_t p = (1ULL<<n)|c;
        if(!is_irreducible(p,n,pd_n,npn)) continue;
        if(is_primitive_poly(p,n,pr,np,order)){ poly=p; found=1; break; }
    }
    if(!found){ fprintf(stderr,"no primitive poly for n=%d\n",n); return 1; }
    printf("# m=%d q=%llu v=%llu k=%llu n=%d poly=0x%llx\n",m,(unsigned long long)q,(unsigned long long)v,(unsigned long long)k,n,(unsigned long long)poly);
    // Frobenius F(y)=y^q : m-fold squaring on basis
    elt *F=malloc(sizeof(elt)*n);
    for(int j=0;j<n;j++) F[j]=(elt)1<<j;
    for(int it=0;it<m;it++) for(int j=0;j<n;j++) F[j]=mul(F[j],F[j]);
    uint64_t *D=malloc(sizeof(uint64_t)*(k+8)); uint64_t nd=0;
    elt z=1;
    for(uint64_t i=0;i<v;i++){
        elt y=z, f1=0, f2=0;
        for(int j=0;j<n;j++) if((y>>j)&1) f1 ^= F[j];
        for(int j=0;j<n;j++) if((f1>>j)&1) f2 ^= F[j];
        elt tr = y ^ f1 ^ f2;
        if(tr==0){ if(nd<k+8) D[nd]=i; nd++; }
        z<<=1; if((z>>n)&1) z^=poly;
    }
    printf("# |D|=%llu (expect %llu)\n",(unsigned long long)nd,(unsigned long long)k);
    if(nd!=k){ fprintf(stderr,"bad size\n"); return 2; }
    // planarity of D
    int32_t *stamp=calloc(v,sizeof(int32_t));
    int planar=1; long long dc=0;
    for(uint64_t a=0;a<k&&planar;a++) for(uint64_t b=0;b<k;b++){
        if(a==b) continue;
        uint64_t d=(D[a]+v-D[b])%v;
        if(d==0||stamp[d]){ planar=0; break; }
        stamp[d]=1; dc++;
    }
    printf("# D planar=%d differences=%lld (expect %llu)\n",planar,dc,(unsigned long long)(k*(k-1)));
    free(stamp);
    // distinct-gap check on D itself and gap word
    uint64_t *pos=malloc(sizeof(uint64_t)*k);
    for(uint64_t a=0;a<k;a++) pos[a]=D[a];
    qsort(pos,k,sizeof(uint64_t),cmpu64);
    // gaps of D
    uint64_t *gw=malloc(sizeof(uint64_t)*k);
    for(uint64_t a=0;a<k;a++) gw[a]=(pos[(a+1)%k]+v-pos[a])%v;
    { int ok=1; for(int32_t *seen=calloc(v,sizeof(int32_t)),a=0;a<(int)k;a++){ if(seen[gw[a]]){ok=0;break;} seen[gw[a]]=1; } printf("# D gaps distinct=%d, max=%llu\n", ok, (unsigned long long)({uint64_t M=0; for(uint64_t a=0;a<k;a++) if(gw[a]>M) M=gw[a]; M;})); }
    // all-gap-sum identity check
    { uint64_t s=0; for(uint64_t a=0;a<k;a++) s+=gw[a]; printf("# sum of gaps=%llu (v=%llu)\n",(unsigned long long)s,(unsigned long long)v); }
    // arc-sum identity check on D: #{arcs with sum <= L} == L for a few L
    {
        int good=1;
        for(uint64_t L=1; L<=5; L++){
            // count arcs: all (start,len) proper
            uint64_t cnt=0;
            for(uint64_t a=0;a<k;a++){ uint64_t s=0; for(uint64_t len=1;len<k;len++){ s+=gw[(a+len-1)%k]; if(s<=L) cnt++; } }
            if(cnt!=L) { good=0; printf("# ARCSUM FAIL L=%llu cnt=%llu\n",(unsigned long long)L,(unsigned long long)cnt); }
        }
        printf("# arc-sum identity (L<=5): %s\n", good?"holds":"FAILS");
    }
    // census over all unit dilates
    uint64_t gmin=UINT64_MAX, gmax=0, argmin_t=0;
    uint64_t *best=malloc(sizeof(uint64_t)*k);
    unsigned long long nfix=0, nunits=0;
    uint64_t *memD=calloc(v,sizeof(uint64_t)); for(uint64_t a=0;a<k;a++) memD[D[a]]=1;
    uint8_t *visited=calloc(v,1);
    for(uint64_t t=1;t<v;t++){
        uint64_t x=t,y=v; while(y){ uint64_t r=x%y; x=y; y=r; }
        if(x!=1) continue;
        nunits++;
        if(visited[t]) continue;                     // one representative per <2>-dilate class
        { uint64_t u=t; for(int j=0;j<3*m;j++){ visited[u]=1; u=(2*u)%v; } }
        for(uint64_t a=0;a<k;a++) pos[a]=(t*D[a])%v;
        qsort(pos,k,sizeof(uint64_t),cmpu64);
        uint64_t mx=0;
        for(uint64_t a=0;a<k;a++){ uint64_t g=(pos[(a+1)%k]+v-pos[a])%v; gw[a]=g; if(g>mx) mx=g; }
        if(mx<gmin){ gmin=mx; argmin_t=t; memcpy(best,pos,sizeof(uint64_t)*k); }
        if(mx>gmax) gmax=mx;
    }
    printf("# units=%llu  |{t: tD=D}|=%llu (expect ord_v(2)=%d)  distinct dilate sets=units/ord\n",nunits,nfix,3*m);
    printf("RESULT m=%d q=%llu v=%llu k=%llu min_max_gap=%llu (at t=%llu) max_max_gap=%llu\n",m,(unsigned long long)q,(unsigned long long)v,(unsigned long long)k,(unsigned long long)gmin,(unsigned long long)argmin_t,(unsigned long long)gmax);
    printf("WITNESS_MARKS m=%d:",m);
    for(uint64_t a=0;a<k;a++) printf(" %llu",(unsigned long long)best[a]);
    printf("\n");
    printf("WITNESS_GAPS m=%d:",m);
    for(uint64_t a=0;a<k;a++) printf(" %llu",(unsigned long long)((best[(a+1)%k]+v-best[a])%v));
    printf("\n");
    return 0;
}
