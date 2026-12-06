#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std; using U=uint64_t;
constexpr int Q=16384,V=Q*Q+Q+1,N=42; constexpr U ord=(1ull<<N)-1, bit=1ull<<N;
U step(U a,U f){a<<=1;return a&bit?a^f:a;}
U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
bool primitive(U f){if(power(2,ord,f)!=1)return false; U n=ord;for(U d=2;d*d<=n;d+=(d==2?1:2))if(n%d==0){if(power(2,ord/d,f)==1)return false;while(n%d==0)n/=d;}return n==1||power(2,ord/n,f)!=1;}
struct Tbl{U v[6][256];Tbl(U a,U f){for(int k=0;k<6;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}U operator()(U x)const{U y=0;for(int k=0;k<6;k++)y^=v[k][(x>>(8*k))&255];return y;}};
int main(){
 U f=0;for(int i=1;i<N&&!f;i++)for(int j=1;j<i&&!f;j++)for(int k=1;k<j&&!f;k++){U t=bit|(1ull<<i)|(1ull<<j)|(1ull<<k)|1;if(primitive(t))f=t;}
 assert(f);cerr<<"field "<<hex<<f<<dec<<endl;
 Tbl tw(power(2,Q,f),f),tz(power(2,U(Q)*Q,f),f);
 vector<int> D;for(int j=0;U(j)<V;j++){static U a=1,b=1,c=1;if(!(a^b^c))D.push_back(j);a=step(a,f);b=tw(b);c=tz(c);}
 assert(D.size()==Q+1&&D.front()>0);
 vector<bool> seen(V);for(int a:D)for(int b:D)if(a!=b){int d=a-b;if(d<0)d+=V;assert(!seen[d]);seen[d]=1;}
 assert(count(seen.begin(),seen.end(),true)==V-1);fill(seen.begin(),seen.end(),false);
 for(int d:D)assert(binary_search(D.begin(),D.end(),2*d%V));
 auto direct=[&](int u){vector<int> d;for(int a:D)d.push_back(U(a)*u%V);sort(d.begin(),d.end());int mx=0,lo=0,hi=0;for(int i=1;i<=Q;i++)if(d[i]-d[i-1]>mx){mx=d[i]-d[i-1];lo=d[i-1];hi=d[i];} return array<int,5>{V+d[0]-d.back(),mx,d.back()-V,d[0],lo};};
 int aBest=0,bBest=0,ua=0,ub=0,aLo=0,aHi=0,bLo=0;
 for(int u=1;u<=5500;u++)if(gcd(u,V)==1){auto r=direct(u);if(r[0]>aBest){aBest=r[0];ua=u;aLo=r[2];aHi=r[3];}if(r[1]>bBest){bBest=r[1];ub=u;bLo=r[4];}}
 cerr<<"seeds "<<aBest<<" "<<ua<<" "<<bBest<<" "<<ub<<endl;
 constexpr int shift=18,W=1<<shift,B=((V-1)>>shift)+1;assert(min(aBest,bBest)>=W);
 vector<int> marks;for(int i=0;i<=Q;i++)marks.push_back(D[U(i)*(Q/2)%(Q+1)]);
 const int stages[]={1024,2048,3072,4096,6144,8192,Q+1};
 U reps=0,units=0,projections=0,fin=0,at=0,bt=0;array<U,7> surv{};
 array<int,B> l,h;
 for(int u=1;u<V;u++)if(!seen[u]&&gcd(u,V)==1){
  int w=u,sz=0;do{if(!seen[w]){seen[w]=1;sz++;}if(!seen[V-w]){seen[V-w]=1;sz++;}w=2*w%V;}while(w!=u);reps++;units+=sz;
  l.fill(V);h.fill(-1);int prev=0;
  for(int s=0;s<7;s++){
   int t=stages[s];projections+=t-prev;
   for(int i=prev;i<t;i++){int x=U(u)*marks[i]%V, j=x>>shift;l[j]=min(l[j],x);h[j]=max(h[j],x);}prev=t;
   int first=-1,last=-1,off=0;
   for(int i=0;i<B;i++)if(h[i]>=0){if(first<0)first=l[i];else off=max(off,l[i]-last);last=h[i];}
   int anc=V+first-last;
   // A new off-anchor gap can be produced by splitting an anchored sample gap.
   if(anc<aBest && max(anc,off)<bBest)break;
   surv[s]++;
   if(t==Q+1){
    fin++; auto r=direct(u);assert(anc==r[0]);assert(off==r[1]||r[1]<W);
    if(anc>aBest){aBest=anc;ua=u;aLo=r[2];aHi=r[3];at=0;cerr<<"anchor "<<aBest<<" "<<ua<<endl;}
    if(off>bBest){bBest=off;ub=u;bLo=r[4];bt=0;cerr<<"off "<<bBest<<" "<<ub<<endl;}
    if(anc==aBest)at+=sz;
    if(off==bBest)bt+=sz;
   }
  }
  if(reps%400000==0)cerr<<"progress "<<reps<<" "<<projections<<endl;
 }
 cout<<"q "<<Q<<" modulus "<<V<<" reps "<<reps<<" units "<<units<<" projections "<<projections<<" full "<<reps*(Q+1)<<" finals "<<fin<<endl;
 cout<<"anchor "<<aBest<<" "<<ua<<" "<<aLo<<" "<<aHi<<" tied units "<<at<<endl;
 cout<<"off "<<bBest<<" "<<ub<<" "<<bLo<<" "<<bLo+bBest<<" tied units "<<bt<<endl;
 for(auto x:surv)cout<<x<<" ";cout<<endl;
}
