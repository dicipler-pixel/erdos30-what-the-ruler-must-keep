// SCRIPT: RUN_SOLID_STEERING_05 (adds faces reversed 4, ladder reversed 5)

#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
typedef unsigned long long u64;
int L,H,MODE; int g[20]; long long nodes; u64 FULL; std::mt19937 rng;
// stretch info for the faces reader: for each label, the block (i,j) that supplies it
int bi[64],bj[64];
double faceScore(u64 mask,int t){ // sum over consecutive covered labels of calibrated distance |P-Q|/||proj w|| (P-Q = gap between labels)
  double s=0; int prev=-1;
  for(int d=1;d<=L;d++) if(mask>>d&1ULL){ if(prev>0){ int a1=bi[prev],a2=bj[prev],b1=bi[d],b2=bj[d];
        int lo=std::max(a1,b1),hi=std::min(a2,b2); int ov=hi>=lo?hi-lo+1:0; int nA=a2-a1+1-ov,nB=b2-b1+1-ov;
        double nr=nA+nB-(double)(nA-nB)*(nA-nB)/t; if(nr<1e-9) nr=1e-9; s+=(d-prev)/std::sqrt(nr);} prev=d; }
  return s; }
int prefix(u64 m){ int p=0; while(p<L && (m>>(p+1)&1ULL)) p++; return p; }
bool dfs(int pos,u64 mask){
  nodes++;
  if(pos==H) return mask==FULL;
  long long rem=(long long)(H-pos)*(H-pos+1)/2+(long long)(H-pos)*pos; if(__builtin_popcountll(mask)+rem<L) return false;
  struct C{int x; u64 add; double key;}; std::vector<C> ch;
  for(int x=1;x<=L;x++){ u64 add=0; int s=x; bool ok=true; if(mask>>s&1ULL) continue; add|=1ULL<<s;
    for(int j=pos-1;j>=0;j--){ s+=g[j]; if(s>L)break; if((mask>>s&1ULL)||(add>>s&1ULL)){ok=false;break;} add|=1ULL<<s; }
    if(ok) ch.push_back({x,add,0}); }
  if(MODE==1) std::shuffle(ch.begin(),ch.end(),rng);
  if(MODE==2||MODE==5) for(auto&c:ch){ u64 m=mask|c.add; c.key=-(prefix(m)*100.0+__builtin_popcountll(m&(m>>1))); }
  if(MODE==3||MODE==4) for(auto&c:ch){ // record suppliers for new labels, then score
      int s=c.x; bi[s]=pos;bj[s]=pos; for(int j=pos-1;j>=0;j--){ s+=g[j]; if(s>L)break; bi[s]=j; bj[s]=pos; }
      u64 m=mask|c.add; int cnt=__builtin_popcountll(m); c.key=(cnt>1? faceScore(m,pos+1)/(cnt-1):1e9) - 0.001*cnt; }
  if(MODE==4||MODE==5) for(auto&c:ch) c.key=-c.key;
  if(MODE>=2) std::stable_sort(ch.begin(),ch.end(),[](const C&a,const C&b){return a.key<b.key;});
  for(auto&c:ch){ g[pos]=c.x; if(MODE==3||MODE==4){ int s=c.x; bi[s]=pos;bj[s]=pos; for(int j=pos-1;j>=0;j--){ s+=g[j]; if(s>L)break; bi[s]=j; bj[s]=pos; } }
    if(dfs(pos+1,mask|c.add)) return true; }
  return false; }
int main(int argc,char**argv){ L=atoi(argv[1]); H=atoi(argv[2]); MODE=atoi(argv[3]); rng.seed(atoi(argv[4]));
  FULL=0; for(int d=1;d<=L;d++)FULL|=1ULL<<d; nodes=0; bool r=dfs(0,0);
  printf("%d %lld",r?1:0,nodes); if(r){printf(" ");for(int i=0;i<H;i++)printf("%d%s",g[i],i+1<H?",":"");} printf("\n"); }
