#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
int a[8];long long H[2][256]{};
array<int,8> ex[2][256];
bool valid(int k){
 int seen[40]={};for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(++seen[a[j]-a[i]]>1)return false;return true;
}
void test(){
 int C[35]{},end[35]{},seam[35]{},one[35]{},two[35]{},m=0;
 for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){
  const int d=a[j]-a[i];C[d]++;
  if(i==0||j==7)end[d]++;
  if(i/4==j/4)seam[d]++;
  if(j==i+1)one[d]++;
  if(j==i+2)two[d]++;
 }
 for(int d=1;d<=34;d++){
  if(one[d]>1)m|=1;
  if(two[d]>1)m|=2;
  if(one[d]&&two[d])m|=4;
  if(C[d]>1&&end[d])m|=8;
  if(C[d]>1&&seam[d])m|=32;
  if(C[d]>1)m|=64;
 }
 for(int i=0;i+5<8;i++)if(a[i+5]-a[i]<17)m|=16;
 if(C[15]>1)m|=128; assert(bool(m&32)==bool(m&64));
 const int b=(a[7]==34);if(b==0&&(m&31)==0){cerr<<"residual";for(int x:a)cerr<<' '<<x;cerr<<" /";for(int d=1;d<=34;d++)if(C[d]>1)cerr<<' '<<d;cerr<<'\n';}if(!H[b][m]++)copy(a,a+8,ex[b][m].begin());
}
void walk(int i,int n,int cap,bool six){
 if(i==n){
  if(six){if(valid(n))abort();}else test();
  return;
 }
 for(int d=a[i-1]+1;d<=cap-(n-1-i);d++){a[i]=d;walk(i+1,n,cap,six);}
}
int main(){
 a[0]=0;walk(1,6,16,true);
 int witness[]={0,1,8,12,14,17};copy(witness,witness+6,a);assert(valid(6));
 walk(1,8,34,false);
 for(int b=0;b<2;b++)for(int m=0;m<256;m++)if(H[b][m]){
  cout<<b<<" "<<m<<" "<<H[b][m];
  for(int x:ex[b][m])cout<<" "<<x;
  cout<<"\n";
 }
}

