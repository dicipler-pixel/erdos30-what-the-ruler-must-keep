#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <set>
using namespace std;
constexpr int v=4161,k=65,target=185;
vector<vector<int>> orbits;
array<array<int,k>,10> marks;
uint32_t occ[v+1]{};
uint64_t nc=0,below=0,ndist=0,under[66]{};
int best[66], maxInitialRepeat=0;
vector<int> deepest;
void inspect(const array<int,k>& x) {
 const auto epoch=uint32_t(++nc);
 int g[k],G=0; bool ds=true;
 for(int i=0;i<k;i++){
   int d=(i+1<k?x[i+1]:v+x[0])-x[i];
   g[i]=d;G=max(G,d);
   if(occ[d]==epoch)ds=false;
   occ[d]=epoch;
 }
 best[0]=min(best[0],G);
 ndist+=ds;
 if(ds)best[1]=min(best[1],G);
 if(G>=target)return;
 below++;
 if(!ds){under[1]++;return;}
 // Compare the cyclic word spans of h gaps against ALL shorter words too.
 int cnt[v]{};for(int d:g)cnt[d]++;
 for(int i=0;i<k;i++)cnt[g[i]+g[(i+1)%k]]++;
 cout << "row " << G;
 for(int x0:x)cout<<" "<<x0;
 cout<<" /";for(int d=1;d<v;d++)if(cnt[d]>1)cout<<" "<<d;
 cout<<"\n";
 int sum[k];copy(g,g+k,sum);
 for(int h=2;h<k;h++){
  bool repeat=false;
  for(int i=0;i<k;i++){
   sum[i]+=g[(i+h-1)%k];
   const int d=sum[i];
   if(occ[d]==epoch)repeat=true;
   occ[d]=epoch;
  }
  if(repeat){under[h]++;if(h>maxInitialRepeat){maxInitialRepeat=h;deepest.assign(x.begin(),x.end());}return;}
  best[h]=min(best[h],G);
 }
 under[k]++;
}
void walk(int start,int n,int depth){
 if(n==k){inspect(marks[depth]);return;}
 auto &a=marks[depth], &dst=marks[depth+1];
 for(int j=start;j<(int)orbits.size();j++){
  const auto& o=orbits[j];int m=o.size();
  if(n+m>k)continue;
  if(n+m<k && (int(orbits.size())-j-1)*18<k-n-m)break;
  merge(a.begin(),a.begin()+n,o.begin(),o.end(),dst.begin());
  walk(j+1,n+m,depth+1);
 }
}
int main(){
 fill(begin(best),end(best),target);
 bool visited[v]{};
 for(int i=0;i<v;i++)if(!visited[i]){
  vector<int> o;
  for(int j=i;!visited[j];j=j*2%v){visited[j]=true;o.push_back(j);}
  sort(o.begin(),o.end());
  if(o.size()==2)copy(o.begin(),o.end(),marks[0].begin());
  if(o.size()>=9)orbits.push_back(o);
 }
 sort(orbits.begin(),orbits.end(),[](const auto& a,const auto& b){
 if(a.size()!=b.size())return a.size()>b.size();return a[0]<b[0];});
 walk(0,2,0);
 cout<<nc<<" "<<below<<" "<<ndist<<"\n";
 for(int h=0;h<=max(3,maxInitialRepeat);h++)cout<<h<<" "<<best[h]<<" "<<under[h]<<"\n";
 cout<<"unrejected "<<under[k]<<"\n";
 cout<<"hardest";for(int x:deepest)cout<<" "<<x;cout<<"\n";
}
