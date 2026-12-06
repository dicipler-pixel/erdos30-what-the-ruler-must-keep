// SCRIPT: addrmap.c
// The exact address-support map of the dilation orbit:
//    M[a] = max over all unit dials u of (length of the gap of uD through address a)
// (M[a] = 0 when a is a mark of every dial that is visited, which happens only if
//  a = 0 never; a is never in a gap only if a is a mark of the dial).
// The global maximum of all gaps over the whole family is max_a M[a];
// max_{a != 0} M[a] is the exact best "gap avoiding 0" over the whole family.
// Addresses are grouped by gcd(a,V), the orbit of a under multiplication by units.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U; typedef long long I;
static int N, Q, V; static U BIT;
static U step(U a,U f){a<<=1;return (a&BIT)?(a^f):a;}
static U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
static U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
static bool primitive(U f){U ord=(1ull<<N)-1;if(power(2,ord,f)!=1)return false;U n=ord;
  for(U p=2;p*p<=n;p+=(p==2?1:2))if(n%p==0){if(power(2,ord/p,f)==1)return false;while(n%p==0)n/=p;}
  if(n>1&&power(2,ord/n,f)==1)return false;return true;}
struct Tbl{U v[8][256];Tbl(U a,U f){for(int k=0;k<8;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}
  U operator()(U x)const{U y=0;for(int k=0;k<8;k++)y^=v[k][(x>>(8*k))&255];return y;}};
int main(int argc,char**argv){
  int m=atoi(argv[1]); N=3*m;Q=1<<m;V=Q*Q+Q+1;BIT=1ull<<N;
  U f=0; for(int i=1;i<N&&!f;i++)for(int j=1;j<i&&!f;j++)for(int k=1;k<j&&!f;k++){U t=BIT|(1ull<<i)|(1ull<<j)|(1ull<<k)|1;if(primitive(t))f=t;}
  if(!f){fprintf(stderr,"no field\n");return 1;}
  Tbl tw(power(2,Q,f),f),tz(power(2,(U)Q*Q,f),f);
  vector<int> D;{U a=1,b=1,c=1;for(int j=0;j<V;j++){if(!(a^b^c))D.push_back(j);a=step(a,f);b=tw(b);c=tz(c);}}
  vector<char> seen(V,0); vector<int> reps;
  for(int u=1;u<V;u++){if(__gcd(u,V)!=1||seen[u])continue;reps.push_back(u);
    int x=u;while(!seen[x]){seen[x]=1;x=(int)((2LL*x)%V);seen[x]=1;x=(V-x)%V;}}
  vector<int> M(V,0), marks(Q+1);
  vector<int> gs, ge;  // gap start, gap length
  for(int u:reps){
    for(int i=0;i<=Q;i++)marks[i]=(int)(((long long)u*D[i])%V);
    sort(marks.begin(),marks.end());
    gs.clear(); ge.clear();
    for(int i=0;i<=Q;i++){int s=marks[i],e=(i==Q)?marks[0]+V:marks[i+1];gs.push_back(s);ge.push_back(e-s);}
    for(size_t i=0;i<gs.size();i++){
      int s=gs[i], L=ge[i];
      // interior addresses s+1 .. s+L-1 mod V
      int a0=(s+1)%V, cnt=L-1, pos=a0;
      while(cnt>0){int run=min(cnt,V-pos); int* p=M.data()+pos;
        for(int t=0;t<run;t++) if(p[t]<L) p[t]=L;
        cnt-=run; pos=0;}
    }
  }
  int Gstar=0, GstarNonzero=0, nstar=0, nstarNonzero=0;
  for(int a=0;a<V;a++){Gstar=max(Gstar,M[a]); if(a)GstarNonzero=max(GstarNonzero,M[a]);}
  for(int a=0;a<V;a++){if(M[a]==Gstar)nstar++; if(a&&M[a]==GstarNonzero)nstarNonzero++;}
  printf("{\"m\":%d,\"q\":%d,\"V\":%d,\"classes\":%zu,\"field\":\"%llx\",\"M0\":%d,\"Gstar\":%d,\"Gstar_nonzero\":%d,\"n_addr_at_Gstar\":%d,\"n_nonzero_at_Gstar_nonzero\":%d,\"addr_at_Gstar\":[",
         m,Q,V,reps.size(),f,M[0],Gstar,GstarNonzero,nstar,nstarNonzero);
  bool first=true; int shown=0;
  for(int a=0;a<V && shown<24;a++) if(M[a]==Gstar){printf("%s%d",first?"":",",a);first=false;shown++;}
  printf("],\"class_of_those\":[");
  first=true; shown=0;
  for(int a=0;a<V && shown<24;a++) if(M[a]==Gstar){printf("%s%d",first?"":",",__gcd(a,V));first=false;shown++;}
  printf("],\"offzero_winners\":[");
  first=true; shown=0;
  for(int a=0;a<V && shown<12;a++) if(a&&M[a]==GstarNonzero){printf("%s[%d,%d]",first?"":",",a,M[a]);first=false;shown++;}
  printf("]}\n");
  return 0;
}
