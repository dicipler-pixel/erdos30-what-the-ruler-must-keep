// SCRIPT: independent_census64.cpp -- unpruned independent q=64 multiplier-orbit census.
// Unpruned independent q=64 multiplier-orbit census.
// Every orbit union of size 65 is generated; planarity is checked only by
// direct directed differences at the leaf.  No Kimi source is used.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
static constexpr int V=4161,K=65,P=2;
vector<vector<int>> orbits;
vector<int> chosen;
long long candidates=0,planar_count=0,best=V;
int seen[V],stamp=0;
bool planar(){
  ++stamp;
  int n=chosen.size();
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){
    int d=(chosen[i]-chosen[j])%V;if(d<0)d+=V;
    if(seen[d]==stamp)return false;
    seen[d]=stamp;
  }
  return true;
}
int maxgap(){
  vector<int>a=chosen;sort(a.begin(),a.end());int g=0;
  for(int i=1;i<K;i++)g=max(g,a[i]-a[i-1]);
  return max(g,a[0]+V-a.back());
}
void dfs(int from,int n){
  if(n==K){
    ++candidates;
    if(planar()){++planar_count;best=min<long long>(best,maxgap());}
    return;
  }
  for(int i=from;i<(int)orbits.size();i++){
    int z=orbits[i].size();if(n+z>K)continue;
    chosen.insert(chosen.end(),orbits[i].begin(),orbits[i].end());
    dfs(i+1,n+z);
    chosen.resize(chosen.size()-z);
  }
}
int main(){
  vector<char>hit(V);
  for(int x=0;x<V;x++)if(!hit[x]){
    vector<int>o;int y=x;
    while(!hit[y]){hit[y]=1;o.push_back(y);y=P*y%V;}
    orbits.push_back(o);
  }
  // Descending sizes is only an iteration order, not a mathematical prune.
  sort(orbits.begin(),orbits.end(),[](auto&a,auto&b){return a.size()>b.size();});
  dfs(0,0);
  printf("q=64 candidates=%lld planar=%lld exact_floor=%lld\n",candidates,planar_count,best);
  return !(candidates==16839776 && planar_count==144 && best==185);
}
