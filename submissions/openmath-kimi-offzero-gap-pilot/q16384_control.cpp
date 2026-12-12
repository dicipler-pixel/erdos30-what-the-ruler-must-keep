// SCRIPT: q16384_control.cpp -- exact q=16384 record control.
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
 auto direct=[&](int u){vector<int> d;for(int a:D)d.push_back(U(a)*u%V);sort(d.begin(),d.end());int mx=0,lo=0;for(int i=1;i<=Q;i++)if(d[i]-d[i-1]>mx){mx=d[i]-d[i-1];lo=d[i-1];} return array<int,5>{V+d[0]-d.back(),mx,d.back()-V,d[0],lo};};

 auto screen_bound=[&](int u){vector<int> d;for(int a:D)d.push_back(U(a)*u%V);sort(d.begin(),d.end());int B=0;for(int i=1;i<=Q;i++)B=max(B,d[i]-d[i-1]);return max({B,d.front()-1,V-1-d.back()});};
 int unit=3877387, expected=398076;
 auto actual=direct(unit);
 int screen=screen_bound(unit);
 assert(actual[1]==expected);
 assert(screen==expected);
 cout<<"CONTROL q="<<Q<<" unit="<<unit<<" direct="<<actual[1]<<" screen="<<screen<<"\n";
}
