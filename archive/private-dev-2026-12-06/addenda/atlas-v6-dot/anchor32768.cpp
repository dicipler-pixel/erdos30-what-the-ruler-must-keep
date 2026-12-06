#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std; using U=uint64_t;
constexpr int Q=32768,V=Q*Q+Q+1,N=45; constexpr U ord=(1ull<<N)-1, bit=1ull<<N;
U step(U a,U f){a<<=1;return a&bit?a^f:a;}
U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
bool primitive(U f){if(power(2,ord,f)!=1)return false; U n=ord;for(U d=2;d*d<=n;d+=(d==2?1:2))if(n%d==0){if(power(2,ord/d,f)==1)return false;while(n%d==0)n/=d;}return n==1||power(2,ord/n,f)!=1;}
struct Tbl{U v[6][256];Tbl(U a,U f){for(int k=0;k<6;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}U operator()(U x)const{U y=0;for(int k=0;k<6;k++)y^=v[k][(x>>(8*k))&255];return y;}};

#include <fstream>
int main(){
 U f=0;
 for(int i=1;i<N&&!f;i++)for(int j=1;j<i&&!f;j++)for(int k=1;k<j&&!f;k++){
    U t=bit|(1ull<<i)|(1ull<<j)|(1ull<<k)|1;
    if(primitive(t))f=t;
 }
 assert(f);cerr<<"field "<<hex<<f<<dec<<endl;
 Tbl tw(power(2,Q,f),f),tz(power(2,U(Q)*Q,f),f);
 vector<int> D;
 for(U j=0;j<V;j++){
   static U a=1,b=1,c=1;
   if(!(a^b^c))D.push_back(j);
   a=step(a,f);b=tw(b);c=tz(c);
 }
 assert(D.size()==Q+1&&D.front()>0);
 for(int d:D)assert(binary_search(D.begin(),D.end(),U(2)*d%V));
 vector<bool> seen(V);
 for(int a:D)for(int b:D)if(a!=b){
    int d=a-b;if(d<0)d+=V;assert(!seen[d]);seen[d]=1;
 }
 assert(count(seen.begin(),seen.end(),true)==V-1);
 fill(seen.begin(),seen.end(),false);
 vector<int> marks;for(int i=0;i<=Q;i++)marks.push_back(D[U(i)*(Q/2)%(Q+1)]);
 int best=0,winner=0,left=0,right=0;U ties=0,reps=0,units=0,visits=0;
 auto inspect=[&](int u,int incumbent,bool early){
   int a=V,b=V,i=0;
   for(int d:marks){
     int x=U(u)*d%V;a=min(a,x);b=min(b,V-x);i++;
     if(early&&a+b<incumbent)break;
   }
   return array<int,3>{a,b,i};
 };
 for(int u=1;u<=6000;u++)if(gcd(u,V)==1){
   auto [a,b,i]=inspect(u,best,true);if(i==Q+1&&a+b>best){best=a+b;winner=u;left=-b;right=a;}
 }
 cerr<<"seed "<<best<<" "<<winner<<endl;
 for(int u=1;u<V;u++)if(!seen[u]&&gcd(u,V)==1){
   int w=u,sz=0;do{
      if(!seen[w]){seen[w]=1;sz++;}
      if(!seen[V-w]){seen[V-w]=1;sz++;}
      w=U(2)*w%V;
   }while(w!=u);
   reps++;units+=sz;
   auto [a,b,i]=inspect(u,best,true);visits+=i;
   if(i==Q+1){
      if(a+b>best){best=a+b;winner=u;left=-b;right=a;ties=0;cerr<<"new "<<best<<" "<<winner<<endl;}
      if(a+b==best)ties+=sz;
   }
   if(reps%2000000==0)cerr<<"progress "<<reps<<" "<<visits<<endl;
 }
 vector<int> d;for(int x:D)d.push_back(U(winner)*x%V);sort(d.begin(),d.end());
 assert(d.front()==right&&d.back()-V==left);
 int largest=V+d.front()-d.back(),off=0;for(int i=1;i<=Q;i++)off=max(off,d[i]-d[i-1]);
 auto [a,b,i]=inspect(winner,best,false);assert(i==Q+1&&a+b==best);
 cout<<"q "<<Q<<" modulus "<<V<<" classes "<<reps<<" units "<<units<<" projections "<<visits<<" full "<<reps*(Q+1)<<endl;
 cout<<"best anchored "<<best<<" unit "<<winner<<" endpoints "<<left<<" "<<right<<" ties "<<ties<<" max nonwrap in winning dial "<<off<<endl;
 ofstream o("anchor32768_marks.txt");for(int x:d)o<<x<<'\n';
}
