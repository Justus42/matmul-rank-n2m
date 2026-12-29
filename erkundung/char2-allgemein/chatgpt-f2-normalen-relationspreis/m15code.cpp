#include <cstdio>
#include <vector>
#include <array>
#include <cstdint>
using namespace std;
struct Sub {unsigned mask; int codim;};
vector<Sub> sub;
int K[7],D[7]; uint64_t all=0,nonpure=0, hist[2][9]={}, raw[9]={},sig[2][6561]={};
int dot(int a,int b){return __builtin_parity(a&b);}
int dim(unsigned m){return __builtin_ctz(__builtin_popcount(m));}
void rec(int i,int w){
 if(i<7){for(auto s:sub)if(w+s.codim<=8){K[i]=s.mask;rec(i+1,w+s.codim);}return;}
 // kernel-code has no nonzero vector supported at <=1 point
 for(int p=0;p<7;p++){int inter=255;for(int q=0;q<7;q++)if(q!=p)inter&=K[q];if(inter!=1)return;}
 all++;
 int S=0,index=0,base=1;
 for(int n=1;n<8;n++){int inter=255;for(int p=1;p<8;p++)if(!dot(n,p))inter&=K[p-1];D[n-1]=dim(inter);S+=D[n-1];}
 if(S<9)raw[S]++;
 for(int s=0;s<2;s++){
  bool ok=true;int q=s==0?1:2;index=0;base=1;
  for(int n=1;n<8;n++){if(D[n-1]>dot(n,1)+dot(n,q)){ok=false;break;}index+=D[n-1]*base;base*=3;}
  if(ok){hist[s][S]++;sig[s][index]++;}
 }
}
int main(){
 for(unsigned m=1;m<256;m+=2){bool ok=true;for(int a=0;a<8;a++)if(m>>a&1)for(int b=0;b<8;b++)if(m>>b&1)if(!(m>>(a^b)&1))ok=false;if(ok)sub.push_back({m,3-dim(m)});}
 rec(0,0);
 printf("subspaces=%zu kernel-signature-register=%llu\n",sub.size(),(unsigned long long)all);
 for(int s=0;s<2;s++){
  printf("anchors=%s local-cap",s==0?"equal":"distinct");uint64_t good=0,bad=0;
  for(int k=0;k<=8;k++){printf(" %d:%llu",k,(unsigned long long)hist[s][k]);if(k<5)good+=hist[s][k];else bad+=hist[s][k];}
  printf(" survive-bound=%llu excluded-by-sum4=%llu\n",(unsigned long long)good,(unsigned long long)bad);
  for(int i=0;i<2187;i++)if(sig[s][i]){int t=i;printf("SIG %d ",s);for(int j=0;j<7;j++){printf("%d",t%3);t/=3;}printf(" %llu\n",(unsigned long long)sig[s][i]);}
 }
}
