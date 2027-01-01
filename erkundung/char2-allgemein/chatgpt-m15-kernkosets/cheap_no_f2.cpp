#include <array>
#include <vector>
#include <set>
#include <map>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
struct B {array<int,9>b{};int r=0;int red(int v)const{for(int j=8;j>=0;j--)if(v>>j&1 && b[j])v^=b[j];return v;}bool add(int v){v=red(v);if(!v)return false;int j=31-__builtin_clz(v);b[j]=v;r++;for(int i=j+1;i<9;i++)if(b[i]>>j&1)b[i]^=v;return true;}};
int ten(int p,int w){return ((p&1)?w:0)^((p&2)?w<<3:0)^((p&4)?w<<6:0);}
int rk(int mask){return __builtin_popcount((unsigned)mask);}
int norm(int a,int b){int n=0;for(int f=1;f<8;f++)if(!__builtin_parity((unsigned)(f&a))&&!__builtin_parity((unsigned)(f&b)))n=f;return n;}
int ptest[8][512];
set<array<int,9>> seen;
long long seenrank[6]{};
int mincost[2][8]{},maxone[6]{},maxtwo[6]{};int relcost[2][8]{};bool rho=false;
array<int,9> witness[2][8]{};
int pairw[2][8][2]{};
void update(int typ,int t,int cost,const B& b,int c1,int c2){if(rho)relcost[typ][t]=min(relcost[typ][t],cost);if(cost<mincost[typ][t]){mincost[typ][t]=cost;witness[typ][t]=b.b;pairw[typ][t][0]=c1;pairw[typ][t][1]=c2;}}
bool good(const B& B0) {
 if(B0.r>5)return false;
 for(int w=1;w<8;w++){int n=0;for(int p=1;p<8;p++)n+=B0.red(ten(p,w))==0;if(n>1)return false;}
 for(int f=1;f<8;f++){int c[8]{},n=0;for(int v:B0.b)if(v){int x=ptest[f][v];while(x){int i=31-__builtin_clz(x);if(c[i])x^=c[i];else{c[i]=x;n++;break;}}}if(false&&B0.r-n>3)return false;}
 return true;
}
bool compat(const B& P,int c,int d){B Bplus=P;Bplus.add(c^d);if(!good(Bplus))return false;
 for(int w=1;w<8;w++)for(int p=1;p<8;p++)if(Bplus.red(ten(p,w))==0&&P.red(ten(p,w))!=0)return false;
 return true;
}
void check(const B& B0){
 if(seen.count(B0.b))return;
 seen.insert(B0.b);
 // f1 <=1: intersection in each right line
 for(int w=1;w<8;w++){int n=0;for(int p=1;p<8;p++)n+=B0.red(ten(p,w))==0;if(n>1)return;}
 // f2 <=3: right plane normal projection
 for(int f=1;f<8;f++){int c[8]{},n=0;for(int v:B0.b)if(v){int x=ptest[f][v];while(x){int i=31-__builtin_clz(x);if(c[i])x^=c[i];else{c[i]=x;n++;break;}}}if(false&&B0.r-n>3)return;}
 seenrank[B0.r]++;
 int sumdim=0;for(int p=1;p<8;p++){int c=1;for(int w=1;w<8;w++)c+=B0.red(ten(p,w))==0;assert((c&(c-1))==0);sumdim+=__builtin_ctz((unsigned)c);}rho=sumdim>B0.r;
 int mp[512]{};
 for(int p=1;p<8;p++)for(int w=1;w<8;w++){int c=B0.red(ten(p,w));if(c)mp[c]|=1<<(p-1);}
 for(int c=1;c<512;c++)if(mp[c]){
  int s=rk(mp[c]);maxone[B0.r]=max(maxone[B0.r],s);
  for(int t=2;t<=s;t++)update(0,t,B0.r+1,B0,c,0);
  // rank-one alpha image: one group of s >=2, one singleton outside K allowed
  for(int t=3;t<=min(7,s+1);t++)if(s>=2)update(1,t,B0.r+1,B0,c,0);
  // two nontrivial cheap groups; use disjoint point sets in distinct cosets.
  if(s<2)continue;
  for(int d=c+1;d<512;d++)if(rk(mp[d])>=2){
   int u=rk(mp[c]|mp[d]);if(u<4||!compat(B0,c,d))continue;
   maxtwo[B0.r]=max(maxtwo[B0.r],u);
   for(int t=4;t<=u;t++)update(1,t,B0.r+2,B0,c,d);
  }
  // same coset with both groups: no stronger than one cheap coset
  for(int t=3;t<=s;t++)update(1,t,B0.r+1,B0,c,c);
 }
}
// enumerate up to 5 rank-one generators with distinct right coordinates.
// prune dependent insertions (every space has an independent generating set).
void rec(int w,B b){if(w==8||b.r==5){check(b);return;}rec(w+1,b);for(int p=1;p<8;p++){B z=b;if(z.add(ten(p,w)))rec(w+1,z);}}
int main(){
 for(int f=1;f<8;f++)for(int v=0;v<512;v++)for(int i=0;i<3;i++)if(__builtin_parity((unsigned)(f&(v>>(3*i)&7))))ptest[f][v]|=1<<i;
 for(int k=0;k<2;k++)for(int t=0;t<8;t++)mincost[k][t]=relcost[k][t]=99;
 rec(1,B{});
 cout<<"spaces visited "<<seen.size()<<" admissible by rank";for(int i=0;i<=5;i++)cout<<" "<<seenrank[i];cout<<"\n";
 cout<<"max single coset by pure rank";for(int x:maxone)cout<<" "<<x;cout<<"\nmax union two cosets";for(int x:maxtwo)cout<<" "<<x;cout<<"\n";
 for(int k=0;k<2;k++)for(int t=2;t<8;t++){if(k==1&&t==2)continue;cout<<"rho_required_min="<<relcost[k][t]<<" rank_alpha_max="<<k<<" t="<<t<<" k_min="<<mincost[k][t]<<" P";for(int x:witness[k][t])if(x)cout<<" "<<x;cout<<" cosets "<<pairw[k][t][0]<<" "<<pairw[k][t][1]<<"\n";}
}
