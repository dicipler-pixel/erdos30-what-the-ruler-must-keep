
#include <stdint.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
static inline int imin(int a,int b){return a<b?a:b;}
typedef uint64_t U;
int L,H,c[64]; U full,nodes=0; 
// Grow an interval of known marks from its forced unit gap.
bool walk(int lo,int hi,int left,int right,U used){
 ++nodes;
 U missing=full^used;
 if(!(left+right)) {
   if(missing) return false;
   for(int i=lo;i<=hi;i++) printf("%d ",c[i]-c[lo]);
   puts(""); return true;
 }
 int cap=left*(left-1)/2+right*(right-1)/2;
 if(left&&right) cap+=imin(left*right,__builtin_popcountll(missing >> imin(L,c[hi]-c[lo]+1)));
 for(int i=lo;i<=hi;i++){
   if(left) cap+=imin(left,__builtin_popcountll(missing>>imin(L,c[i]-c[lo])));
   if(right) cap+=imin(right,__builtin_popcountll(missing>>imin(L,c[hi]-c[i])));
 }
 #ifndef NOCAP
 if(cap<__builtin_popcountll(missing)) return false;
#endif
 if(left>=right){
   for(U choices=missing;choices;choices&=choices-1) {
     int x=c[lo]-1-__builtin_ctzll(choices); U add=0;
     for(int i=lo;i<=hi;i++){
       int d=c[i]-x;
       if(d>L)break;
       U b=((U)1)<<(d-1);
       if(used&b){add=0;break;} add|=b;
     }
     if(add){c[lo-1]=x;if(walk(lo-1,hi,left-1,right,used|add))return true;}
   }
 }else{
   for(U choices=missing;choices;choices&=choices-1) {
     int x=c[hi]+1+__builtin_ctzll(choices); U add=0;
     for(int i=hi;i>=lo;i--){
       int d=x-c[i];
       if(d>L)break;
       U b=((U)1)<<(d-1);
       if(used&b){add=0;break;} add|=b;
     }
     if(add){c[hi+1]=x;if(walk(lo,hi+1,left,right-1,used|add))return true;}
   }
 }
 return false;
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 L=atoi(argv[1]);H=atoi(argv[2]);int j=atoi(argv[3]); 
 if(L<1||L>63||H<1||H>61||j<0||j>(H-1)/2)return 2;
 full=(((U)1)<<L)-1;c[j]=0;c[j+1]=1;
 bool b=walk(j,j+1,j,H-1-j,1);
 printf("L=%d h=%d unit_gap_position=%d exists=%d nodes=%llu\n",L,H,j,b,(unsigned long long)nodes);
}
