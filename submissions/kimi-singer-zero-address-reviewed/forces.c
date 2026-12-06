// SCRIPT: forces.c
// Measures, exactly, the forces behind the zero-address bias in the trace-zero
// Singer family over all unit dials u in Z_v^* (classes mod <2,-1>):
//   * the histogram of every gap length over the whole family, split into
//     "interior contains address 0" (the through-0 gap) versus not;
//   * for each dial: L0 (gap through 0), L1 (gap through 1), the largest gap,
//     the second largest gap, and sum of g^2 (so sum_g g^2 / v is the mean gap
//     through a uniformly random address of that dial);
//   * exact sums over the family, so means are exact rationals (printed as
//     numerator/denominator plus decimal for reading only).
// No floating point is used for any decisive quantity.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
typedef long long I;
static int N, Q, V; static U BIT;
static U step(U a, U f){a<<=1;return (a&BIT)?(a^f):a;}
static U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
static U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
static bool primitive(U f){U ord=(1ull<<N)-1;if(power(2,ord,f)!=1)return false;U n=ord;
  for(U p=2;p*p<=n;p+=(p==2?1:2))if(n%p==0){if(power(2,ord/p,f)==1)return false;while(n%p==0)n/=p;}
  if(n>1&&power(2,ord/n,f)==1)return false;return true;}
struct Tbl{U v[8][256];Tbl(U a,U f){for(int k=0;k<8;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}
  U operator()(U x)const{U y=0;for(int k=0;k<8;k++)y^=v[k][(x>>(8*k))&255];return y;}};

int main(int argc,char**argv){
  int m=atoi(argv[1]);
  N=3*m;Q=1<<m;V=Q*Q+Q+1;BIT=1ull<<N;
  U f=0;
  for(int i=1;i<N&&!f;i++)for(int j=1;j<i&&!f;j++)for(int k=1;k<j&&!f;k++){
    U t=BIT|(1ull<<i)|(1ull<<j)|(1ull<<k)|1; if(primitive(t))f=t;}
  if(!f){fprintf(stderr,"no field\n");return 1;}
  Tbl tw(power(2,Q,f),f),tz(power(2,(U)Q*Q,f),f);
  vector<int> D; {U a=1,b=1,c=1;for(int j=0;j<V;j++){if(!(a^b^c))D.push_back(j);a=step(a,f);b=tw(b);c=tz(c);}}
  if((int)D.size()!=Q+1){fprintf(stderr,"|D|\n");return 1;}
  vector<char> seen(V,0); vector<int> reps;
  for(int u=1;u<V;u++){ if(__gcd(u,V)!=1||seen[u])continue; reps.push_back(u);
    int x=u; while(!seen[x]){seen[x]=1;x=(int)((2LL*x)%V);seen[x]=1;x=(V-x)%V;} }
  // histogram over gap lengths: [through0][len], [offzero][len]
  vector<long long> h0(V+2,0), ho(V+2,0);
  I sumL0=0, sumL1=0, sumG=0, sumG2nd=0, sumSq2=0, maxL0=0, maxL1=0;
  long long nL0eqG=0, nL1eqG=0;
  vector<int> marks(Q+1), gapbuf(Q+1);
  for(int u:reps){
    for(int i=0;i<=Q;i++)marks[i]=(int)(((long long)u*D[i])%V);
    sort(marks.begin(),marks.end());
    for(int i=0;i<=Q;i++){int s=marks[i],e=(i==Q)?marks[0]+V:marks[i+1];gapbuf[i]=e-s;}
    int L0=0,L1=0,mx=0,mx2=0;
    for(int i=0;i<=Q;i++){
      int s=marks[i],L=gapbuf[i];
      bool thru0=(s+L>V);
      if(thru0)h0[L]++; else ho[L]++;
      mx=max(mx,L);
      // gap through address 1: interior contains 1
      if((1-s+V)%V>0 && (1-s+V)%V<L) L1=L;
      if(thru0) L0=L;                 // at most one gap contains 0
      sumSq2 += (I)L*L;
    }
    for(int i=0;i<=Q;i++){ if(gapbuf[i]==mx){ if(mx2==mx){} } }
    {int best=0,second=0; for(int i=0;i<=Q;i++){int L=gapbuf[i]; if(L>best){second=best;best=L;} else if(L>second)second=L;}
     sumG+=best; sumG2nd+=second;}
    sumL0+=L0; sumL1+=L1; maxL0=max<I>(maxL0,L0); maxL1=max<I>(maxL1,L1);
    if(L0==mx)nL0eqG++; if(L1==mx)nL1eqG++;
  }
  long long n=reps.size();
  // tail table: for thresholds, count through-0 and off-zero gaps at least that long
  printf("{\"m\":%d,\"q\":%d,\"v\":%d,\"k\":%d,\"classes\":%lld,\"field\":\"%llx\",\n",m,Q,V,Q+1,(long long)n,f);
  printf(" \"sumL0\":%lld,\"sumL1\":%lld,\"maxL0\":%lld,\"maxL1\":%lld,\"sumG\":%lld,\"sumG2nd\":%lld,\"sumSq2\":%lld,\n",
         (long long)sumL0,(long long)sumL1,(long long)maxL0,(long long)maxL1,(long long)sumG,(long long)sumG2nd,(long long)sumSq2);
  printf(" \"nL0eqG\":%lld,\"nL1eqG\":%lld,\n",nL0eqG,nL1eqG);
  // exact rational means as num/den
  auto pr=[&](const char*name, I num, long long den){ printf(" \"%s\":\"%lld/%lld\",\n",name,(long long)num,den); };
  pr("meanL0",sumL0,n); pr("meanL1",sumL1,n);
  pr("meanG",sumG,n); pr("meanAddressGap",sumSq2,V*(I)n);
  // tail split
  printf(" \"tail\":[");
  long long c0=0,co=0; bool first=true;
  vector<int> lens; for(int L=V;L>=1;L--) if(h0[L]||ho[L]) lens.push_back(L);
  for(int L:lens){ c0+=h0[L]; co+=ho[L];
    if(!first)printf(","); first=false;
    printf("[%d,%lld,%lld]",L,c0,co);
  }
  printf("]}\n");
  return 0;
}
