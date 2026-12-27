#include <bits/stdc++.h>
using namespace std; using U=uint32_t;using V=__uint128_t;
int f4mul(int a,int b){return (b&1?a:0)^((b&2)?((a<<1)^((a&2)?7:0)):0);}
int pmul(int a,int b){int x=0;while(b){if(b&1)x^=a;b>>=1;a<<=1;}return x;}
int cross3(int a,int b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
int val(U a,int x){int z=0;for(int i=0;i<3;i++)z|=__builtin_parity((a>>(8*i))&x)<<i;return z;}
int lead(U x){return 31-__builtin_clz(x);}
struct B15{array<U,15>d{};int rank=0;void add(U x){while(x){int k=lead(x);if(d[k])x^=d[k];else{d[k]=x;rank++;return;}}}U red(U x)const{for(int k=14;k>=0;k--)if((x>>k&1)&&d[k])x^=d[k];return x;}};
struct B16{array<U,16>d{};void add(U x){while(x){int k=lead(x);if(d[k])x^=d[k];else{d[k]=x;return;}}}vector<U> ker()const{vector<U>o;for(int i=0;i<16;i++)if(!d[i]){U x=1<<i;for(int j=i+1;j<16;j++)if(d[j]&&__builtin_parity(d[j]&x))x|=1<<j;o.push_back(x);}return o;}};
struct Big {array<V,96>b{};int rank=0;int lead(V x)const{uint64_t t=x>>64;return t?127-__builtin_clzll(t):63-__builtin_clzll((uint64_t)x);}void add(V x){while(x){int k=lead(x);if(b[k])x^=b[k];else{b[k]=x;rank++;return;}}}bool has(V x)const{while(x){int k=lead(x);if(!b[k])return false;x^=b[k];}return true;}};
V prod(int a,U b){ // use rho ordering, target offdiagonal
 V out=0;for(int i=0;i<6;i++)if(a>>i&1)out^=V(b)<<(16*i);return out;}
array<U,5> G;
U Wmap[64][16][3]; // each output row coefficient bits polynomials (3 per label)
bool rank2(int a){return (a&7)&&(a>>3)&&((a&7)!=(a>>3));}
int kap(int a){return (a>>3)==0?1:((a&7)==0?2:3);}
void setup(){
 for(int a=1;a<64;a++)for(int k=0;k<16;k++){
  U w[3]={};int l0=a&7,l1=a>>3;
  for(int j=0;j<5;j++){
   int c=val(G[j],1<<(k%8));
   int s0=cross3(l0,c),s1=cross3(l1,c);
   for(int i=0;i<3;i++)w[i]|=((s0>>i&1)<<((k<8?0:1)+j*3))|((s1>>i&1)<<((k<8?1:2)+j*3));
  }
  for(int i=0;i<3;i++)Wmap[a][k][i]=w[i];
 }
}
U to3(U a){U r=0;for(int j=0;j<5;j++)r|=(a>>(2*j)&3)<<(3*j);return r;}
U timesz(U x){return x<<1;} // inputs degree<=1 in packed 3-bit
vector<U> kerprod(int a,const B15&S){
 array<U,45>rows{};for(int k=0;k<16;k++)for(int i=0;i<3;i++){
  U z=S.red(Wmap[a][k][i]);while(z){int j=__builtin_ctz(z);z&=z-1;rows[i*15+j]|=1u<<k;}
 }B16 D;for(U r:rows)if(r)D.add(r);return D.ker();
}
bool target(Big const&S){
 for(int i=0;i<3;i++)for(int j=0;j<8;j++){
  V t=(V(1)<<(16*i+8+j))^(V(1)<<(16*(i+3)+j));if(!S.has(t))return false;
 }return true;
}
bool reachableL(U L){
 // a Y block with rank-one projected error and kappa=1; other kappa multiplies entire cross map.
 B15 S;S.add(L);
 for(int p=1;p<8;p++)for(U b:kerprod(p,S)){
  if((b&255)||(b>>8)){
   U w[3]={};for(int k=0;k<16;k++)if(b>>k&1)for(int i=0;i<3;i++)w[i]^=Wmap[p][k][i];
   if(w[0]||w[1]||w[2])return true;
  }
 }
 return false;
}
bool test(U P,U Q,bool quadratic){
 B15 S;S.add(P);S.add(Q);S.add(timesz(Q));if(!quadratic)S.add(timesz(P));
 assert(S.rank==(quadratic?3:4));
 Big A;
 for(int a=1;a<64;a++){
  B15 Y;
  if(!rank2(a)){
   int k=kap(a);
   Y.add(k==1?Q:k==2?timesz(Q):Q^timesz(Q));if(!quadratic)Y.add(k==1?P:k==2?timesz(P):P^timesz(P));
  }
  for(U b:kerprod(a,rank2(a)?S:Y))A.add(prod(a,b));
 }
 return target(A);
}
int eval4(U a,int deg,int j){int x=(a>>(deg+1)*j)&((1<<(deg+1))-1);int v=(x&1)^((x&2)?2:0);if(deg==2&&x&4)v^=3;return v;}
U e4row(U a,int deg){U r=0;for(int j=0;j<5;j++)r|=eval4(a,deg,j)<<(2*j);return r;}
U f4scale(U a,int s){U r=0;for(int j=0;j<5;j++)r|=f4mul((a>>(2*j))&3,s)<<(2*j);return r;}
bool indep4(U a,U b){return a&&b&&b!=a&&b!=f4scale(a,2)&&b!=f4scale(a,3);}
bool rankgen(U a,U b){for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if(pmul(a>>(3*i)&7,b>>(3*j)&7)^pmul(a>>(3*j)&7,b>>(3*i)&7))return true;return false;}

int NJ;array<array<int,3>,7> images;
int fm[16][16],fi[16];map<int,pair<array<array<int,16>,16>,array<int,16>>> cached;
void fieldsetup(int n,int poly){
 if(cached.count(n)){auto &d=cached[n];memcpy(fm,d.first.data(),sizeof(fm));memcpy(fi,d.second.data(),sizeof(fi));return;}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  int x=pmul(i,j);
  while(x>=n)x^=poly<<(lead(x)-lead(n));
  fm[i][j]=x;
 }
 for(int i=1;i<n;i++)for(int j=1;j<n;j++)if(fm[i][j]==1)fi[i]=j;
 auto &d=cached[n];memcpy(d.first.data(),fm,sizeof(fm));memcpy(d.second.data(),fi,sizeof(fi));
}
int pvalue(int x,int v){return (x&1)^((x&2)?v:0)^((x&4)?fm[v][v]:0);}
int sample(U P,U Q,int n,int v,B16 &Coef){
 int X[6][7]={};
 for(int h=0;h<3;h++)for(int j=0;j<NJ;j++)for(int i=0;i<5;i++)if(images[j][h]>>i&1){
  X[h][j]^=pvalue(P>>(3*i)&7,v);
  X[h+3][j]^=pvalue(Q>>(3*i)&7,v);
 }
 int piv[7];fill(piv,piv+7,-1);int r=0;
 for(int j=0;j<NJ;j++){
  int k=r;while(k<6&&!X[k][j])k++;if(k==6)continue;
  for(int i=0;i<NJ;i++)swap(X[k][i],X[r][i]);
  int inv=fi[X[r][j]];for(int i=0;i<NJ;i++)X[r][i]=fm[X[r][i]][inv];
  for(int h=0;h<6;h++)if(h!=r&&X[h][j]){int z=X[h][j];for(int i=0;i<NJ;i++)X[h][i]^=fm[z][X[r][i]];}
  piv[j]=r++;
 }
 if(r==NJ)return 0;
 if(r==NJ-1){
  int i=0;while(piv[i]>=0)i++;int w[7]={};w[i]=1;
  for(int j=0;j<NJ;j++)if(piv[j]>=0)w[j]=X[piv[j]][i];
  for(int k=0;(1<<k)<n;k++){
   U row=0;for(int j=0;j<NJ;j++)if(w[j]>>k&1)row|=1u<<j;
   Coef.add(row);
  }
 }
 return 1;
}
bool u1linear(U P,U Q){
 // nonzero degree <=1 M(v) in the generic Hom. Six equations degree <=2.
 B16 B;
 for(U R:{P,Q})for(int h=0;h<3;h++)for(int deg=0;deg<3;deg++){
  U row=0;
  for(int j=0;j<NJ;j++){
   int c=0;for(int i=0;i<5;i++)if(images[j][h]>>i&1)c^=R>>(3*i)&7;
   if(c>>deg&1)row|=1u<<j;
   if(deg&& (c>>(deg-1)&1))row|=1u<<(NJ+j);
  }
  B.add(row);
 }
 int r=0;for(int j=0;j<2*NJ;j++)if(B.d[j])r++;
 return r<2*NJ;
}
int umask(U P,U Q,bool quadratic){
 B16 C;
 fieldsetup(4,7);if(!sample(P,Q,4,2,C))return 0;
 fieldsetup(8,11);if(!sample(P,Q,8,2,C)||!sample(P,Q,8,3,C))return 0;
 fieldsetup(16,19);if(!sample(P,Q,16,2,C)||!sample(P,Q,16,3,C))return 0;
 int r=0;for(int i=0;i<NJ;i++)if(C.d[i])r++;
 int mask=0;if(!quadratic&&r<=2&&u1linear(P,Q))mask|=1;
 if(!quadratic&&r<=4)mask|=2;
 if(r<=6)mask|=4;
 return mask;
}

array<int,7> masks;
long long linear=0,linpos=0,quadr=0,qpos=0,qskip=0,lc=0,qc=0;array<long long,3> cntu{};
ofstream out("core-polynomial-rest.txt");
void process(array<array<int,5>,3>H,bool doq){
 vector<U>N;for(U a=1;a<1024;a++){
  bool ok=true;for(int i=0;i<3;i++){int v=0;for(int j=0;j<5;j++)v^=f4mul(H[i][j],a>>(2*j)&3);if(v){ok=false;break;}}
  if(ok)N.push_back(a);
 }assert(N.size()==15);
 for(U a:N)for(U b:N)if(a<b&&b<(a^b)&&indep4(a,b)){
  U P=to3(a),Q=to3(b);assert(rankgen(P,Q));
  linear++;int um=umask(P,Q,false);if(um){lc++;if(test(P,Q,false)){linpos++;for(int i=0;i<3;i++)if(um>>i&1)cntu[i]++;out<<"L ";for(int x:masks)out<<x<<' ';out<<P<<' '<<Q<<' '<<um<<'\n';}}
 }
 if(!doq)return;
 // quadratic row P, linear Q; mod P1*Q. F4 evaluation of P must be independent of Q.
 for(U b:N){U Q=to3(b);if(!reachableL(Q)){qskip++;continue;}B15 M;M.add(Q);M.add(timesz(Q));
  set<U>ps;
  for(U a:N)if(indep4(a,b))for(int high=0;high<32;high++){
   U P=to3(a);for(int j=0;j<5;j++)if(high>>j&1)P^=7u<<(3*j); // 1+v+v² vanishes at F4
   P=M.red(P);assert(rankgen(P,Q));ps.insert(P);
  }
  assert(ps.size()==96);
  for(U P:ps){quadr++;int um=umask(P,Q,true);if(um){qc++;if(test(P,Q,true)){qpos++;out<<"Q ";for(int x:masks)out<<x<<' ';out<<P<<' '<<Q<<' '<<um<<'\n';}}}
 }
}
int main(int argc,char**argv){
 bool doq=argc>1&&string(argv[1])=="quad";
 ifstream fs("data/core-models.txt");ifstream in("orbitF4.txt");vector<pair<array<int,7>,array<U,5>>>Models;
 array<int,7>mm;while(fs>>mm[0]){for(int i=1;i<7;i++)fs>>mm[i];for(U&g:G)fs>>g;Models.push_back({mm,G});}
 vector<pair<array<int,7>,array<array<int,5>,3>>> A;
 array<int,7>m;while(in>>m[0]){for(int i=1;i<7;i++)in>>m[i];array<array<int,5>,3>H;for(auto&r:H)for(auto&v:r)in>>v;A.push_back({m,H});}
 ifstream ei("data/core-end-images.txt");for(auto [m,g]:Models){for(int i=0;i<7;i++){int v;ei>>v;assert(v==m[i]);}ei>>NJ;for(int j=0;j<NJ;j++)for(int i=0;i<3;i++)ei>>images[j][i];masks=m;G=g;setup();linear=linpos=quadr=qpos=qskip=lc=qc=0;cntu.fill(0);int cnt=0;for(auto [k,H]:A)if(k==m){process(H,doq);cnt++;}
 for(int x:m)cout<<x<<' ';cout<<"F4 "<<cnt<<" linear "<<linear<<" coeff "<<lc<<" pos "<<linpos<<" posu "<<cntu[0]<<","<<cntu[1]<<","<<cntu[2]<<" quadratic "<<quadr<<" coeff "<<qc<<" pos "<<qpos<<" unreachableL "<<qskip<<endl;
 }
}
