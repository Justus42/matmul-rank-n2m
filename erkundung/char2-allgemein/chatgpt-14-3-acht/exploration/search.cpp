#include <array>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>
#include <cmath>
#include <cassert>
using namespace std;
using U=unsigned;
struct Slot{int n=0; array<int,4> b{};}; // vectors low 4 bits alpha, high 2 bits lambda; first basis marked at P,Q color0
struct State{array<Slot,21>s;};
struct Rank{U b[32]{};int r=0;void add(U x){while(x){int i=31-__builtin_clz(x); if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}};
int N[8][8],sym[8];
struct Eval{int o=0,n=0,d=0,ur=0,valid=1; double score=0;};
Eval eval(const State&s,bool relaxed=false){U mask[21]{}, h[21]{}, l0[21]{},l1[21]{}; Rank us;
 for(int j=0;j<21;j++) {auto &v=s.s[j];int span[16]{0};for(int i=1;i<(1<<v.n);i++){int k=__builtin_ctz((U)i);span[i]=span[i^(1<<k)]^v.b[k];int a=span[i]&15; if(!a || (mask[j]>>a&1))return {0,0,0,0,0,-1e9}; mask[j]|=1u<<a;if((j<2 && !(i&1))||j>=2)h[j]|=1u<<a;if(span[i]>>4&1)l0[j]|=1u<<a;if(span[i]>>5&1)l1[j]|=1u<<a;}
  for(int i=0;i<v.n;i++){U x=0;for(int a=0;a<6;a++)if(sym[j%7+1]>>a&1)x|=(v.b[i]&15)<<(4*a);us.add(x);}
 }
 Eval e;e.ur=us.r;
 for(int r=0;r<7;r++){for(int c=0;c<3;c++)for(int d=c+1;d<3;d++){int i=c*7+r,j=d*7+r;U m=h[i]&h[j],x=l0[i]^l0[j],y=l1[i]^l1[j];if(r==2){if(c==1&&d==2)e.d+=__builtin_popcount(m);else if(d==1)e.d+=__builtin_popcount(m&~y);else if(d==2)e.d+=__builtin_popcount(m&~x);}else e.d+=__builtin_popcount(m&~(x|y));}}
 Rank n;
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){int r=p^q,i=p-1,j=6+q,k=13+r;U m=mask[i]&mask[j]&mask[k];if(!m)continue;U x=l0[i]^l0[j]^l0[k],y=l1[i]^l1[j]^l1[k];if(!relaxed){if(q>3)m&=~x;if(r>3)m&=~y;U par=0;if(q<3)par^=x;if(r<3)par^=y;if(p<3)par^=~h[i];m&=~par;}else if(p<3&&q>3)m&=h[i];int piv=0;while(m){int a=__builtin_ctz(m);m&=m-1;piv|=1<<(31-__builtin_clz((U)a));U v=0;for(int z=0;z<3;z++)if(N[p][q]>>z&1)v|=a<<(4*z);n.add(v);}e.o+=__builtin_popcount((U)piv);}
 e.n=n.r; e.score=e.o+2.25*e.n+0.65*e.ur-2.0*e.d;return e;
}
void print(const State&s,const Eval&e){cerr<<"O="<<e.o<<" N="<<e.n<<" U="<<e.ur<<" D="<<e.d<<"\n";for(int j=0;j<21;j++){cerr<<j<<":";for(int i=0;i<s.s[j].n;i++)cerr<<" "<<s.s[j].b[i];cerr<<"\n";}}
State initial(){State s;int a[21][5]={{2+48,6,0},{3+48,0},{6+48,11+48,0},{0},{0},{0},{1+48,2+48,12+48,0},{0},{2+48,13+48,0},{3+48,0},{2+32,4+48,0},{0},{3+48,5+16,8+32,0},{0},{3+48,13+48,0},{0},{2+48,0},{3+48,0},{2,4+16,9+32,0},{0},{6+32,0}};for(int j=0;j<21;j++)for(int i=0;a[j][i];i++)s.s[j].b[s.s[j].n++]=a[j][i];return s;}
int main(int argc,char**argv){for(int r=1;r<8;r++){int k=0;for(int i=0;i<3;i++)for(int j=i;j<3;j++,k++)if((r>>i&1)&&(r>>j&1))sym[r]|=1<<k;}for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int n=1;n<8;n++)if(!__builtin_parity(n&p)&&!__builtin_parity(n&q))N[p][q]=n;
 int iterations=argc>1?atoi(argv[1]):1000000, seed=argc>2?atoi(argv[2]):42; bool relax=argc>3;mt19937 gen(seed);auto rnd=[&](int n){return (int)(gen()%n);};State best=initial(),cur=best;Eval be=eval(best,relax),ce=be;print(best,be);int maxo=be.o;double bestscore=be.score;
 for(int it=0;it<iterations;it++){if(it%30000==0&&it){cur=best;ce=be;}
  State t=cur;int c=rnd(3),j=c*7+rnd(7),k=c*7+rnd(7);auto&v=t.s[j];auto&w=t.s[k];int op=rnd(100);if(op<47){if(!v.n)continue;int i=rnd(v.n);v.b[i]^=1+rnd(63);}else if(op<77){if(j==k||!v.n||w.n==4||(j<2&&v.n==1))continue;int i=rnd(v.n);int x=v.b[i];v.b[i]=v.b[--v.n];w.b[w.n++]=x;if(rnd(2))w.b[w.n-1]^=1+rnd(63);}else if(op<90){if(!v.n||!w.n||j==k)continue;swap(v.b[rnd(v.n)],w.b[rnd(w.n)]);}else{if(j<2||k<2||j==k)continue;swap(v,w);}
  Eval te=eval(t,relax);if(!te.valid)continue;double temp=0.12+1.6*(1.0-(it%30000)/30000.0); if(te.score>=ce.score||generate_canonical<double,53>(gen)<exp((te.score-ce.score)/temp)){cur=t;ce=te;}
  if(te.score>bestscore){bestscore=te.score;best=t;be=te;print(best,be);}if(te.d==0&&te.n==12&&te.ur==24&&te.o>maxo){maxo=te.o;cout<<"FOUND "<<maxo<<"\n";for(int j=0;j<21;j++){cout<<t.s[j].n;for(int i=0;i<t.s[j].n;i++)cout<<" "<<t.s[j].b[i];cout<<"\n";}cout.flush();if(maxo>=16)break;}
 }
}
