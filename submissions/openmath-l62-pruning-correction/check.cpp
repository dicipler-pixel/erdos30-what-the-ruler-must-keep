// SCRIPT: check.cpp
#include <cstdint>
#include <cstdio>
int main() {
 unsigned total=0,clean=0,exact=0;
 for(int a=1;a<=63;a++)for(int b=1;b<=63;b++)
 for(int c=1;c<=63;c++)for(int d=1;d<=63;d++){
  int g[]={a,b,11,2,4,21,7,5,10,8,1,c,d},p[14]={};
  for(int j=0;j<13;++j)p[j+1]=p[j]+g[j];
  ++total;
  uint64_t seen=0; bool repeat=false;
  for(int hi=1;hi<14&&!repeat;++hi)for(int lo=hi-1;lo>=0;--lo){
    int t=p[hi]-p[lo]; if(t>62)break;
    uint64_t bit=uint64_t{1}<<(t-1);
    if(seen&bit){repeat=true;break;}
    seen|=bit;
  }
  if(!repeat){std::fprintf(stderr,"%d %d %d %d\n",a,b,c,d);++clean;exact+=(seen==((uint64_t{1}<<62)-1));}
 }
 std::printf("all=%u clean=%u exact=%u\n",total,clean,exact);
 return !(total==15752961 && clean==7146 && exact==0);
}
