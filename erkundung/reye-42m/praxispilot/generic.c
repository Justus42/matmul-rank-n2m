#define _POSIX_C_SOURCE 200809L
#include <time.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#define MAX 512
static void mul(int d,const int*a,const int*b,int*c){
  memset(c,0,(2*d-1)*sizeof(*c));
  for(int i=0;i<d;i++)for(int j=0;j<d;j++)c[i+j]+=a[i]*b[j];
  for(int i=0;i<2*d-1;i++)c[i]%=5;
}

typedef struct {int nin,nt,no; uint16_t off[750],idx[5000]; int8_t c[5000];} Layer;
#include "tab.h"
static int tmp[500][2*MAX];
static void layer(const Layer*t,int d,const int*src,int stride,int*dst,int outstride){
 const int*ptr[750];
 for(int i=0;i<t->nin;i++)ptr[i]=src+i*stride;
 for(int n=0;n<t->nt+t->no;n++){
   int *z=n<t->nt?tmp[n]:dst+(n-t->nt)*outstride;
   int lo=t->off[n],hi=t->off[n+1];
   if(lo==hi)memset(z,0,d*sizeof(*z));
   else {
    const int *x=ptr[t->idx[lo]];int c=t->c[lo];for(int j=0;j<d;j++)z[j]=c*x[j];
    for(int k=lo+1;k<hi;k++){x=ptr[t->idx[k]];c=t->c[k];for(int j=0;j<d;j++)z[j]+=c*x[j];}
    for(int j=0;j<d;j++)z[j]=(z[j]+5000)%5;
   }
   if(n<t->nt)ptr[t->nin+n]=z;
 }
}
static void apply(const Layer *t,int d,int A[8][MAX],int B[28][MAX],int O[56][2*MAX]){
 int LA[90][MAX],LB[90][MAX],M[90][2*MAX];
 layer(t,d,&A[0][0],MAX,&LA[0][0],MAX);layer(t+1,d,&B[0][0],MAX,&LB[0][0],MAX);
 for(int i=0;i<t->no;i++)mul(d,LA[i],LB[i],M[i]);
 layer(t+2,2*d-1,&M[0][0],2*MAX,&O[0][0],2*MAX);
}
#define WRAP(x,s) static void x(int d,int A[8][MAX],int B[28][MAX],int O[56][2*MAX]){apply(s,d,A,B,O);}
WRAP(reye0,r0) WRAP(reye1,r1) WRAP(lille0,l0) WRAP(lille1,l1)

static int A[8][MAX],B[28][MAX],O[56][2*MAX],Ref[56][2*MAX];
typedef void (*fun)(int,int(*)[MAX],int(*)[MAX],int(*)[2*MAX]);
static uint32_t rng=12345;
static unsigned r(void){rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;return rng%5;}
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static volatile int sink;
static int cmp(const void*a,const void*b){double x=*(const double*)a,y=*(const double*)b;return (x>y)-(x<y);}
int main(){
  fun fn[]={reye0,lille0,reye1,lille1};int sizes[]={1,4,8,16,32,64,128,256,512};
  for(int h=0;h<9;h++){int d=sizes[h],l=2*d-1,n=120000/(d*d)+5;if(n>1500)n=1500;
    for(int i=0;i<8;i++)for(int j=0;j<d;j++)A[i][j]=r();
    for(int i=0;i<28;i++)for(int j=0;j<d;j++)B[i][j]=r();
    for(int i=0;i<4;i++)for(int j=0;j<14;j++){int t[2*MAX];mul(d,A[2*i],B[j],Ref[14*i+j]);mul(d,A[2*i+1],B[14+j],t);
      for(int k=0;k<l;k++)Ref[14*i+j][k]=(Ref[14*i+j][k]+t[k])%5;}
    for(int f=0;f<4;f++){fn[f](d,A,B,O);for(int i=0;i<56;i++)if(memcmp(O[i],Ref[i],l*sizeof(int)))return 9;}
    double tt[4][9];
    for(int k=0;k<9;k++)for(int i=0;i<4;i++){int f=(i+k)%4;double a=now();
      for(int j=0;j<n;j++){fn[f](d,A,B,O);sink^=O[j%56][(j+f)%l];}
      tt[f][k]=(now()-a)*1e6/n;}
    printf("%d",d);
    for(int f=0;f<4;f++){qsort(tt[f],9,sizeof(double),cmp);printf(" %.5f",tt[f][4]);}
    puts("");fflush(stdout);
  }
}
