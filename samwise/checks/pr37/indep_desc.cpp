// samwise independent forward DP over odd roots in DESCENDING order, state =
// (count, capped "how many chosen <= T_j" per row), no feasibility prunes.
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
  int k=atoi(argv[1]),M=atoi(argv[2]); string mode=argv[3];
  int A[12]={0,1,2,4,7,10,14,19,22,29,38,46};
  vector<pair<int,int>> R;
  for(int j=1;j<=M+1;j++){int T=1+j*(j-1)/2; if(mode=="labelled11"&&j<=11)T=A[j]; if(T<=M)R.push_back({j,T});}
  int r=R.size();
  map<vector<int>,long long> dp; vector<int> st(r+1,0); dp[st]=0; // st[0]=count
  for(int u=(M%2?M:M-1);u>=1;u-=2){
    vector<int> ch; for(long long x=u;x<=M;x*=2) ch.push_back(x);
    map<vector<int>,long long> nx;
    for(auto&[s,v]:dp){
      long long add=0; vector<int> t=s;
      for(int p=0;p<=(int)ch.size();p++){
        if(p>0){int g=ch[p-1]; add+=g; t[0]++; for(int i=0;i<r;i++) if(g<=R[i].second) t[i+1]=min(R[i].first,t[i+1]+1);}
        if(t[0]>k)break;
        auto it=nx.find(t); if(it==nx.end()||it->second<v+add) nx[t]=v+add;
      }
    }
    dp.swap(nx);
  }
  long long best=-1;
  for(auto&[s,v]:dp){ if(s[0]!=k)continue; bool ok=true; for(int i=0;i<r;i++) if(s[i+1]<R[i].first)ok=false; if(ok)best=max(best,v);}
  printf("k=%d M=%d mode=%s rows=%d J=%lld target=%d states_end=%zu\n",k,M,mode.c_str(),r,best,k*(k-1)+1,dp.size());
}
