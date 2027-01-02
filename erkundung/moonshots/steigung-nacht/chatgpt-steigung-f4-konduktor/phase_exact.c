#include <stdint.h>
#include <stdio.h>
#include <string.h>
uint32_t P[8]={107790336,21934080,5263360,281520,124080,24480,1269835,6526}; 
uint32_t B[8],table[8][14][4],cur[8],piv0[14];
uint64_t hist[15];
static inline uint32_t mul(uint32_t x,int a){uint32_t lo=x&0x55555555u,hi=(x>>1)&0x55555555u;uint32_t y=hi|((lo^hi)<<1);return a==1?x:a==2?y:a==3?x^y:0;}
static inline int add(uint32_t x,uint32_t *p){while(x){int i=(31-__builtin_clz(x))/2,a=(x>>(2*i))&3;if(p[i])x^=mul(p[i],a);else{p[i]=mul(x,a==2?3:a==3?2:1);return 1;}}return 0;}
void rec(int i,uint32_t s){if(i==14){uint32_t piv[14];memcpy(piv,piv0,sizeof piv);int r=8;for(int j=0;j<8;j++)r+=add(cur[j],piv);hist[r]++;if(r<=12)printf("%u %d\n",s,r);return;}
for(int a=1;a<=3;a++){for(int j=0;j<8;j++)cur[j]^=table[j][i][a];rec(i+1,s|((uint32_t)a<<(2*i)));for(int j=0;j<8;j++)cur[j]^=table[j][i][a];}}
int main(){for(int j=0;j<8;j++){add(P[j],piv0);for(int i=0;i<14;i++){int v=(P[j]>>(2*i))&3;v=v==2?3:v==3?2:v;for(int a=1;a<=3;a++)table[j][i][a]=mul(v,a)<<(2*i);}cur[j]=table[j][0][1];}rec(1,1);for(int r=8;r<=14;r++)fprintf(stderr,"%d %llu\n",r,(unsigned long long)hist[r]);}
