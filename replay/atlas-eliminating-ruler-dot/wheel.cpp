#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
constexpr int V=4161,K=65,N=8;
array<uint64_t,(V+63)/64> mask{};
vector<vector<int>> small,large;
uint64_t total=0,H[2][1<<N]{};
vector<int> examples[2][1<<N];
uint32_t S[V]{},T[V]{},F[V]{},serial=0;
void flip(const vector<int>& B){for(int x:B)mask[x>>6]^=1ull<<(x&63);}
bool have(int x){return (mask[x>>6]>>(x&63))&1ull;}
bool uniqueSupplier(const int* a,int d){
 int c=0;for(int i=0;i<K;i++){int y=a[i]+d;if(y>=V)y-=V;if(have(y)&&++c>1)return false;}return c==1;
}
void test(){
 total++;
 int a[K],g[K],G=0,n=0;
 for(int i=0;i<(int)mask.size();i++)for(auto w=mask[i];w;w&=w-1)a[n++]=64*i+__builtin_ctzll(w);
 assert(n==K);
 for(int i=0;i<K;i++){g[i]=(i+1<K?a[i+1]:V+a[0])-a[i];G=max(G,g[i]);}
 if(G>185)return;
 uint32_t id=++serial;
 int m=0;
 for(int d:g){if(S[d]==id)m|=1;S[d]=id;}
 for(int i=0;i<K;i++){
  const int d=g[i]+g[(i+1)%K];
  if(T[d]==id)m|=2;
  if(S[d]==id)m|=4;
  T[d]=id;
 }
 if(!uniqueSupplier(a,71))m|=8;
 if(!uniqueSupplier(a,135))m|=16;
 if(!uniqueSupplier(a,1)||!uniqueSupplier(a,3)||!uniqueSupplier(a,5))m|=32;
 for(int i=0;i<K;i++){
  int d=0;for(int j=0;j<5;j++)d+=g[(i+j)%K];
  if(d<17){m|=64;break;}
 }
 bool duplicate=false;
 for(int i=0;i<K&&!duplicate;i++)for(int j=i+1;j<K;j++){
  int d=a[j]-a[i];d=min(d,V-d);
  if(F[d]==id){duplicate=true;break;}F[d]=id;
 }
 if(duplicate)m|=128;
 const int band=(G==185);if(band==0&&!(m&4)){cerr<<"residual "<<m<<" "<<G;for(int x:a)cerr<<' '<<x;cerr<<'\n';}
 H[band][m]++;
 if(examples[band][m].empty())examples[band][m].assign(a,a+K);
}
void choose(const vector<vector<int>>& O,int i,int n,void(*next)()){
 if(!n){next();return;}
 for(int j=i;j<=(int)O.size()-n;j++){flip(O[j]);choose(O,j+1,n-1,next);flip(O[j]);}
}
int sN;
void shortPass(){choose(small,0,sN,test);}
int main(){
 array<bool,V> seen{};
 for(int i=0;i<V;i++)if(!seen[i]){
  vector<int>B;for(int y=i;!seen[y];y=y*2%V){seen[y]=true;B.push_back(y);}
  if(B.size()==18)large.push_back(B);if(B.size()==9)small.push_back(B);if(B.size()==2)flip(B);
 }
 for(int L=0;L<=3;L++){sN=7-2*L;choose(large,0,L,shortPass);}
 cout<<total<<"\n";
 for(int j=0;j<2;j++)for(int m=0;m<(1<<N);m++)if(H[j][m]){
  cout<<j<<" "<<m<<" "<<H[j][m];
  for(int x:examples[j][m])cout<<" "<<x;
  cout<<"\n";
 }
}

