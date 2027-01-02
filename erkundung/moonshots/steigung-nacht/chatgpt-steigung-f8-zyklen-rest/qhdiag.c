#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "qhdiag.h"
uint32_t table[5][14][4],cur[5],piv0[14];
uint64_t hist[15];uint32_t minmask=0;int minrank=99;
static inline uint32_t mul(uint32_t x,int a){uint32_t lo=x&0x55555555u,hi=(x>>1)&0x55555555u;uint32_t y=hi|((lo^hi)<<1);return a==1?x:a==2?y:a==3?x^y:0;}
static inline int add(uint32_t x,uint32_t *p){while(x){int i=(31-__builtin_clz(x))/2,a=(x>>(2*i))&3;if(p[i])x^=mul(p[i],a);else{p[i]=mul(x,a==2?3:a==3?2:1);return 1;}}return 0;}
void rec(int i,uint32_t s){if(i==14){uint32_t piv[14];memcpy(piv,piv0,sizeof piv);int r=6;for(int j=0;j<5;j++)r+=add(cur[j],piv);hist[r]++;if(r<minrank){minrank=r;minmask=s;}return;}
for(int a=1;a<=3;a++){for(int j=0;j<5;j++)cur[j]^=table[j][i][a];rec(i+1,s|((uint32_t)a<<(2*i)));for(int j=0;j<5;j++)cur[j]^=table[j][i][a];}}
int main(){for(int j=0;j<6;j++)add(Q[j],piv0);for(int j=0;j<5;j++){for(int i=0;i<14;i++){int v=(H[j]>>(2*i))&3;for(int a=1;a<=3;a++)table[j][i][a]=mul(v,a)<<(2*i);}cur[j]=table[j][0][1];}rec(1,1);for(int r=6;r<=11;r++)printf("%d %llu\n",r,(unsigned long long)hist[r]);printf("min %d mask %u\n",minrank,minmask);}
