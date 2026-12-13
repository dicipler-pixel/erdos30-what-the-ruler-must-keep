// SCRIPT: q8192_one_dial.cpp -- certified generator mapping and all-mark one-dial comparison.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr int Q=8192,V=Q*Q+Q+1,N=39;
constexpr U ord=(U(1)<<N)-1,top=U(1)<<N;
constexpr U oldpoly=0x8000000011,baseline=0x8000000093;
constexpr U oldunit=1664655,beta=0x22416fddcc,exponent=46322905,newunit=20925234;
U step(U a,U f){a<<=1;return a&top?a^f:a;}
U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
void check_primitive_x(U f){
 assert(power(2,ord,f)==1);
 for(U p:{7ULL,79ULL,8191ULL,121369ULL})assert(power(2,ord/p,f)!=1);
}
struct Tbl{U v[6][256];Tbl(U a,U f){for(int k=0;k<6;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,U(j)<<(8*k),f);}U operator()(U x)const{U y=0;for(int k=0;k<6;k++)y^=v[k][(x>>(8*k))&255];return y;}};
vector<int> generate(U f){
 assert(f==oldpoly||f==baseline);
 Tbl tw(power(2,Q,f),f),tz(power(2,U(Q)*Q,f),f);
 vector<int>D;U a=1,b=1,c=1;
 for(U j=0;j<U(V);j++){
  if(!(a^b^c))D.push_back(j);
  a=step(a,f);b=tw(b);c=tz(c);
 }
 assert(D.size()==Q+1&&D.front()>0&&is_sorted(D.begin(),D.end()));
 for(int d:D)assert(binary_search(D.begin(),D.end(),U(2)*d%V));
 return D;
}
array<int,4>direct(const vector<int>&D,U u){
 vector<int>x;for(int d:D)x.push_back(d*u%V);sort(x.begin(),x.end());
 int gap=0,left=0,right=0;
 for(int i=1;i<=Q;i++)if(x[i]-x[i-1]>gap){gap=x[i]-x[i-1];left=x[i-1];right=x[i];}
 return {gap,left,right,max({gap,x.front()-1,V-1-x.back()})};
}
vector<int>marks(const vector<int>&D,U u){vector<int>x;for(int d:D)x.push_back(d*u%V);sort(x.begin(),x.end());return x;}
int main(){
 check_primitive_x(oldpoly);check_primitive_x(baseline);
 U root_value=power(beta,39,baseline)^power(beta,4,baseline)^1;
 assert(root_value==0);
 assert(power(beta,ord,baseline)==1);
 for(U p:{7ULL,79ULL,8191ULL,121369ULL})assert(power(beta,ord/p,baseline)!=1);
 constexpr U full_log=448388263665,inverse_exponent=38152295;
 // The supplied exponent is modulo V. D_old=t^{-1}D_new, because t*D_old=D_new.
 assert(power(2,full_log,baseline)==beta);
 assert(full_log%V==exponent);
 assert(exponent*inverse_exponent%V==1);
 U mapped=oldunit*inverse_exponent%V;
 assert(mapped==newunit);
 cout<<hex<<"root=0x"<<beta<<" old_polynomial_at_root=0x"<<root_value<<dec<<"\n";
 cout<<"full_log="<<full_log<<" exponent_mod_V="<<exponent<<" inverse_exponent="<<inverse_exponent<<"\n";
 cout<<"old_unit="<<oldunit<<" mapped_unit="<<mapped<<" certificate=pass\n";
 vector<int>oldD=generate(oldpoly),newD=generate(baseline);
 vector<int>oldmarks=marks(oldD,oldunit),newmarks=marks(newD,newunit);
 size_t mismatches=0;
 for(size_t i=0;i<oldmarks.size();i++)mismatches+=oldmarks[i]!=newmarks[i];
 assert(oldmarks.size()==newmarks.size()&&mismatches==0);
 auto oldg=direct(oldD,oldunit),newg=direct(newD,newunit);
 assert(oldg==newg);
 cout<<"MARK_COMPARISON count="<<oldmarks.size()<<" mismatches="<<mismatches<<" sha_input=ordered_integers\n";
 auto report=[&](string label,array<int,4>g){
  cout<<label<<" gap="<<g[0]<<" screen="<<g[3]<<" before="<<g[1]<<" after="<<g[2]<<'\n';
 };
 report("OLD",oldg);report("MAPPED_BASELINE",newg);
 assert(oldg[0]==184060&&newg[0]==184060);
 assert(oldg[1]==44668203&&oldg[2]==44852263);
 assert(newg[1]==44668203&&newg[2]==44852263);
 assert(oldg[3]==184060&&newg[3]==184060);
 auto negative=direct(newD,oldunit);
 assert(negative[0]==68512&&negative[3]==68512);
 report("UNCHANGED_UNIT_NEGATIVE",negative);
}
