// D par.3.2: check of the multiplication theorem over F2 (a sanity check; the
// theorem itself is stated over the generic field F and is derived in the report).
// Formal setting: H = F2^5, R = (X0,X1,X2,0,0), Q_R = (X0^2,X1^2,X2^2,0,0).
// HP2 = H(x)P2 / R P1 (27-dim), HP3 = H(x)P3 / R P2 (44-dim).
// j(B) = dim ker(B (x) P1 -> HP3) for B <= HP2 containing F_R = class of Q_R.
// Part 1: all b=2 spaces B = <F_R, F> (exhaustive, 2^26 representatives F): j must be 0.
// Part 2: random b=3 and b=4 spaces containing F_R: j <= 1 and j <= 3.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t U;
int mono2[6][3], mono3[10][3];
int idx2(int a,int b,int c){for(int i=0;i<6;i++)if(mono2[i][0]==a&&mono2[i][1]==b&&mono2[i][2]==c)return i;return -1;}
int idx3(int a,int b,int c){for(int i=0;i<10;i++)if(mono3[i][0]==a&&mono3[i][1]==b&&mono3[i][2]==c)return i;return -1;}
// vectors: component h (0..4) times monomial index; bit = h*6+m (P2) or h*10+m (P3)
U mulvar(U f,int v){U r=0;for(int h=0;h<5;h++)for(int m=0;m<6;m++)if(f>>(h*6+m)&1){int e[3]={mono2[m][0],mono2[m][1],mono2[m][2]};e[v]++;r^=1ull<<(h*10+idx3(e[0],e[1],e[2]));}return r;}
struct Basis{U b[64]={0};int r=0;bool add(U x){for(int k=63;k>=0;k--)if(x>>k&1){if(b[k])x^=b[k];else{b[k]=x;r++;return true;}}return false;}U red(U x)const{for(int k=63;k>=0;k--)if((x>>k&1)&&b[k])x^=b[k];return x;}};
int main(){
 int n=0;for(int a=2;a>=0;a--)for(int b=2-a;b>=0;b--){mono2[n][0]=a;mono2[n][1]=b;mono2[n][2]=2-a-b;n++;}
 n=0;for(int a=3;a>=0;a--)for(int b=3-a;b>=0;b--){mono3[n][0]=a;mono3[n][1]=b;mono3[n][2]=3-a-b;n++;}
 // R P1 inside H(x)P2 and R P2 inside H(x)P3
 auto Rtimes2=[&](int a,int b,int c){U r=0;for(int i=0;i<3;i++){int e[3]={a,b,c};e[i]++;r^=1ull<<(i*6+idx2(e[0],e[1],e[2]));}return r;};
 auto Rtimes3=[&](int m){U r=0;for(int i=0;i<3;i++){int e[3]={mono2[m][0],mono2[m][1],mono2[m][2]};e[i]++;r^=1ull<<(i*10+idx3(e[0],e[1],e[2]));}return r;};
 U QR=0;for(int i=0;i<3;i++){int e[3]={0,0,0};e[i]=2;QR|=1ull<<(i*6+idx2(e[0],e[1],e[2]));}
 Basis RP1;RP1.add(Rtimes2(1,0,0));RP1.add(Rtimes2(0,1,0));RP1.add(Rtimes2(0,0,1));assert(RP1.r==3);
 Basis RP2;for(int m=0;m<6;m++)RP2.add(Rtimes3(m));assert(RP2.r==6);
 // Q_R's own multiples are independent modulo R P2 (j(<F_R>)=0)
 Basis base=RP2;for(int v=0;v<3;v++)assert(base.add(mulvar(QR,v)));
 printf("dim R P1=%d, dim R P2=%d, j(<F_R>)=0\n",RP1.r,RP2.r);
 // complement of <R P1, Q_R> in H(x)P2 (30 bits)
 Basis piv=RP1;assert(piv.add(QR));vector<U> comp;for(int k=0;k<30;k++){Basis t=piv;if(t.add(1ull<<k)){comp.push_back(1ull<<k);piv.add(1ull<<k);}}
 assert(comp.size()==26);
 // Gray code over all nonzero F in span(comp)
 U img[26][3];for(int i=0;i<26;i++)for(int v=0;v<3;v++)img[i][v]=mulvar(comp[i],v);
 U cur[3]={0,0,0};long long bad=0,cnt=0;
 for(U g=1;g<(1ull<<26);g++){int i=__builtin_ctzll(g);for(int v=0;v<3;v++)cur[v]^=img[i][v];
   Basis t=base;int ok=1;for(int v=0;v<3;v++)if(!t.add(cur[v])){ok=0;break;}
   cnt++;if(!ok)bad++;}
 printf("b=2: spaces <F_R,F> tested %lld, with j>0: %lld\n",cnt,bad);
 // random b=3, b=4
 mt19937_64 rng(20261223);
 for(int b=3;b<=4;b++){int mx=0;long long tests=0;map<int,long long> hist;
  for(int it=0;it<2000000;it++){
   vector<U> F{QR};Basis mod=RP1;mod.add(QR);
   while((int)F.size()<b){U f=0;for(int i=0;i<26;i++)if(rng()&1)f^=comp[i];if(rng()%4==0){f=0;int k=rng()%26;f=comp[k]^(rng()&1?comp[(k+1+rng()%25)%26]:0);}
     if(mod.add(f))F.push_back(f);}
   Basis t=RP2;int rkk=0;for(U f:F)for(int v=0;v<3;v++)rkk+=t.add(mulvar(f,v));
   int j=3*b-rkk;hist[j]++;mx=max(mx,j);tests++;}
  printf("b=%d: random spaces %lld, max j=%d, histogram:",b,tests,mx);for(auto [k,v]:hist)printf(" j=%d:%lld",k,v);printf("\n");}
}
