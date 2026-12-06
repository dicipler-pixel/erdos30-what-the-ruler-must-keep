/* Independent recompute of the Eliminating Ruler "linear 8-mark" rows.
   rows: band(0: diameter<=33, 1: diameter 34), failmask (bit i = eye E(i+1)), count.
   Eyes written from the instrument's own definitions (README + JS read()). */
#include <stdio.h>
#include <string.h>
#define K 8
static long long rows[2][256];
static int a[K];
static void eval(int D){
  int mask=0,g[7],s2[6],i,j,d;
  for(i=0;i<7;i++) g[i]=a[i+1]-a[i];
  for(i=0;i<7;i++)for(j=i+1;j<7;j++) if(g[i]==g[j]) mask|=1;
  for(i=0;i<6;i++) s2[i]=g[i]+g[i+1];
  for(i=0;i<6;i++)for(j=i+1;j<6;j++) if(s2[i]==s2[j]) mask|=2;
  for(i=0;i<7;i++)for(j=0;j<6;j++) if(g[i]==s2[j]) mask|=4;
  int n[40]={0}; int endt[40]={0}, seam[40]={0};
  for(i=0;i<K;i++)for(j=i+1;j<K;j++){ d=a[j]-a[i]; n[d]++; if(i==0||j==K-1) endt[d]=1; if((i<4)==(j<4)) seam[d]=1; }
  int E4=0,E6=0;
  for(d=1;d<=D;d++) if(n[d]>1){ mask|=64; if(endt[d]) E4=1; if(seam[d]) E6=1; }
  if(E4) mask|=8; if(E6) mask|=32;
  for(i=0;i+5<K;i++) if(a[i+5]-a[i]<17) mask|=16;
  if(n[15]>1) mask|=128;
  rows[D<=33?0:1][mask]++;
}
static void rec(int pos,int start,int D){
  if(pos==6){ eval(D); return; }
  for(int x=start;x<=D-1-(5-pos);x++){ a[pos+1]=x; rec(pos+1,x+1,D); }
}
int main(void){
  for(int D=7;D<=34;D++){ a[0]=0; a[K-1]=D; rec(0,1,D); }
  for(int b=0;b<2;b++)for(int m=0;m<256;m++) if(rows[b][m]) printf("%d %d %lld\n",b,m,rows[b][m]);
  return 0;
}
