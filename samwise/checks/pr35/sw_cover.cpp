// SCRIPT: sw_cover.cpp  (samwise independent replayer for PR #35; separate code from Dot's search.cpp/prefix.cpp)
// Decide: is there a family of runs (gap split h1>=h2>=...) whose within-run differences
// supply every label 1..L exactly once (differences > L may repeat)?  All gaps must be <= L
// (a gap > L cuts the run into a smaller split, handled by enumerating splits).
// Method: build runs one after another, each left to right from origin 0, NO reflection
// symmetry breaking, 64-bit used-label mask, counting bound on remaining suppliers.
// Usage: sw_cover L h1 [h2 ...] [-f first_gap]   prints exists / nodes / witness
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
using namespace std;
typedef unsigned long long u64;
int L; vector<int> H; int R; u64 FULL; long long nodes=0; int firstFix=0;
int marks[16][16]; int nm[16]; bool found=false;
static inline int pc(u64 x){return __builtin_popcountll(x);}
long long laterCap(int run){long long c=0; for(int j=run+1;j<R;j++) c+= (long long)H[j]*(H[j]+1)/2; return c;}
long long LC[17];
bool bound(int run,u64 used){
  int M=L-pc(used); if(M==0) return true;
  int r=H[run]+1-nm[run]; // future marks in current run
  // smallest missing labels prefix sums
  long long s[17]; s[0]=0; int k=0; u64 miss=FULL&~used;
  while(k<r && miss){int b=__builtin_ctzll(miss); miss&=miss-1; s[k+1]=s[k]+b+1; k++;}
  if(k<r) return false; // not enough distinct unused labels for the remaining gaps
  long long cap=LC[run]; int E=marks[run][nm[run]-1];
  for(int q=1;q<=r;q++){ long long lo=E+s[q]; if(lo-E>L) break; // even nearest existing too far
    for(int i=nm[run]-1;i>=0;i--){ if(lo-marks[run][i]<=L) cap++; else break; } }
  for(int a=1;a<=r;a++) for(int b=a+1;b<=r;b++) if(s[b-a]<=L) cap++;
  return cap>=M;
}
void dfs(int run,u64 used){
  nodes++;
  if(found) return;
  if(nm[run]==H[run]+1){ // run complete
    if(run+1==R){ if(used==FULL){found=true;} return; }
    nm[run+1]=1; marks[run+1][0]=0; if(bound(run+1,used)) dfs(run+1,used); if(!found) nm[run+1]=0; return; }
  int E=marks[run][nm[run]-1];
  for(int g=1; g<=L; g++){
    if(run==0 && nm[0]==1 && firstFix && g!=firstFix) continue;
    int p=E+g; u64 add=0; bool ok=true;
    for(int i=nm[run]-1;i>=0;i--){int d=p-marks[run][i]; if(d>L) break; u64 bit=1ULL<<(d-1); if((used&bit)){ok=false;break;} add|=bit;}
    if(!ok) continue;
    marks[run][nm[run]++]=p; u64 nu=used|add;
    if(bound(run,nu)) dfs(run,nu);
    if(found) return;
    nm[run]--;
  }
}
int main(int argc,char**argv){
  L=atoi(argv[1]); for(int i=2;i<argc;i++){ if(argv[i][0]=='-'){firstFix=atoi(argv[++i]);continue;} H.push_back(atoi(argv[i])); }
  R=H.size(); FULL=(L==64)?~0ULL:((1ULL<<L)-1);
  for(int r=0;r<R;r++) LC[r]=laterCap(r);
  nm[0]=1; marks[0][0]=0; dfs(0,0);
  printf("L=%d split=",L); for(int r=0;r<R;r++) printf("%s%d",r?"+":"",H[r]); printf(" first=%d exists=%d nodes=%lld",firstFix,found?1:0,nodes);
  if(found){ printf(" witness="); for(int r=0;r<R;r++){ printf("["); for(int i=0;i<nm[r];i++) printf("%s%d",i?" ":"",marks[r][i]); printf("]"); } }
  printf("\n"); return 0;
}
