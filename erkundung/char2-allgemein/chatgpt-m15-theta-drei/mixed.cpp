#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Lin {int n; vector<U> b; Lin(int n):n(n),b(n){} void add(U x){while(x){int k=63-__builtin_clzll(x);if(b[k])x^=b[k];else{b[k]=x;return;}}} vector<U> ker(){vector<U> r; for(int j=0;j<n;j++)if(!b[j]){U x=1ull<<j;for(int k=0;k<n;k++)if(b[k]&&(__builtin_popcountll(b[k]&x)&1))x|=1ull<<k;r.push_back(x);}return r;}};
struct Bbig{using V=array<U,4>;array<V,216>b{};int rk=0;void add(V x){for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])for(int j=0;j<=i;j++)x[j]^=b[k][j];else{b[k]=x;rk++;return;}}}bool has(V x)const{for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!b[k][i])return false;for(int j=0;j<=i;j++)x[j]^=b[k][j];}return true;}};
Bbig::V tensor(int a,U x){Bbig::V y{};for(int i=0;i<6;i++)if(a>>i&1){int q=36*i/64,r=36*i%64;y[q]^=x<<r;if(r>28)y[q+1]^=x>>(64-r);}return y;}
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
int eval(U x,int g){int a=0;for(int i=0;i<3;i++)a|=((x>>(6*i+g))&1)<<i;return a;}
vector<U> pre[64];
// x0,x1 are rho coefficients (swapped B order!!)
U swaprows(U x){return ((x&((1ull<<18)-1))<<18)|(x>>18);}

int mul(int a,int b,int deg){int p=deg==2?7:11,c=0;while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&(1<<deg))a^=p;}return c;}
int inv(int a,int deg){for(int b=1;b<(1<<deg);b++)if(mul(a,b,deg)==1)return b;abort();}
vector<int> rel(vector<U>T,int v,int deg){
 int size=1<<deg, count=0;vector<int> out;
 for(int u=1;u<(1<<(deg*T.size()));u++){
  vector<int> r(18);for(unsigned i=0;i<T.size();i++)for(int j=0;j<18;j++)if(T[i]>>j&1)r[j]^=(u>>(deg*i))&(size-1);
  bool ok=true;for(int i=0;i<3;i++)if(mul(r[6*i+4],v,deg)^r[6*i+5])ok=false;
  if(ok){count++;if(out.empty())out=r;}
 }
 if(count!=size-1)return {};
 return out;
}
int xi(U b,int a,vector<int>R,int v,int deg){
 int l[3];for(int i=0;i<3;i++)l[i]=((a>>i)&1)^(((a>>(3+i))&1)*v);
 int k=0;while(!l[k])k++;int iv=inv(l[k],deg),g[3]={};U b0=b&((1ull<<18)-1),b1=b>>18;
 for(int j=0;j<6;j++){int eta=mul(iv,((b0>>(6*k+j))&1)^(((b1>>(6*k+j))&1)*v),deg);for(int i=0;i<3;i++)g[i]^=mul(R[6*i+j],eta,deg);}
 int x=0,x0=0;for(int i=0;i<3;i++){if(a>>(3+i)&1)x^=g[i];if(a>>i&1)x0^=g[i];}assert(x0==mul(v,x,deg));return x;
}
int main(int argc,char**argv){
 int d=argc>1?atoi(argv[1]):3, u=argc>2?atoi(argv[2]):1;
 // universal linear family fixed local equations, from original check
 for(int a=1;a<64;a++){int a0=a&7,a1=a>>3;vector<array<U,3>> eq(16);
 for(int j=0;j<36;j++){U xx=1ull<<j,x0=xx&((1ull<<18)-1),x1=xx>>18;int k=0;
 for(int g=0;g<4;g++){int y0=eval(x0,g),y1=eval(x1,g);for(int z:{cross(a0,y0),cross(a0,y1)^cross(a1,y0),cross(a1,y1)}){for(int l=0;l<3;l++)if(z>>l&1)eq[k][l]|=xx;k++;}}
 int y00=eval(x0,4),y01=eval(x1,4),y10=eval(x0,5),y11=eval(x1,5);
 for(int z:{cross(a0,y00),cross(a0,y01^y10)^cross(a1,y00),cross(a0,y11)^cross(a1,y01^y10),cross(a1,y11)}){for(int l=0;l<3;l++)if(z>>l&1)eq[k][l]|=xx;k++;}
 }
 Lin L(36);for(auto row:eq)for(U x:row)L.add(x);for(U x:L.b)if(x)pre[a].push_back(x);
 }
 // all binary feature spaces of dimension u; projections may not vanish.
 set<unsigned> spaces;
 for(int x=1;x<32;x++)if((x&3)&&(x>>2)){
  if(u==1)spaces.insert(1u|(1u<<x));
  else for(int y=1;y<32;y++)if(y!=x)spaces.insert(1u|(1u<<x)|(1u<<y)|(1u<<(x^y)));
 }
 ifstream f("product-rest.txt");ofstream out(u==1?"mixed1-rest.txt":"mixed2-rest.txt");vector<U>T(d);
 int n=0,passed=0,pairs=0,maxall=0;
 while(f>>T[0]){for(int i=1;i<d;i++)f>>T[i];auto r4=rel(T,2,2),r8=rel(T,2,3);if(r4.empty()||r8.empty())continue;
 Lin R(18);for(U t:T)R.add(t);auto X=R.ker();int sum=0;Lin all(6);for(int p=1;p<8;p++){Lin L(6);for(U t:T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);all.add(z);}sum+=6-L.ker().size();}int B=36-sum+6-all.ker().size();
 Bbig base;vector<vector<pair<int,Bbig::V>>> lifts;
 for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}auto bs=L.ker();
  bool om=cross(a&7,a>>3);if(!om){for(U b:bs)base.add(tensor(a,swaprows(b)));continue;}
  array<U,5> fb{};vector<pair<int,Bbig::V>> rr;
  for(U b:bs){int z=xi(b,a,r4,2,2)|(xi(b,a,r8,2,3)<<2);while(z){int k=31-__builtin_clz(z);if(fb[k]){U v=fb[k];b^=v;z^=xi(v,a,r4,2,2)|(xi(v,a,r8,2,3)<<2);}else{fb[k]=b;break;}}if(!z)base.add(tensor(a,swaprows(b)));}
  vector<U> ff={0};for(U b:fb)if(b){int n=ff.size();for(int i=0;i<n;i++)ff.push_back(ff[i]^b);}
  for(U b:ff)if(b)rr.push_back({xi(b,a,r4,2,2)|(xi(b,a,r8,2,3)<<2),tensor(a,swaprows(b))});
  lifts.push_back(rr);
 }
 int pass=0,maxc=0;for(unsigned mask:spaces){Bbig S=base;for(auto rr:lifts)for(auto [z,P]:rr)if(mask>>z&1)S.add(P);
 int count=0;for(int p=0;p<3;p++)for(U y:X){auto t=tensor(1<<p,y),w=tensor(1<<(p+3),y<<18);for(int i=0;i<4;i++)t[i]^=w[i];count+=S.has(t);}
 maxc=max(maxc,count);if(count==3*(18-d)){pass++;out<<B<<' '<<mask;for(U t:T)out<<' '<<t;out<<'\n';}}
 n++;passed+=(pass>0);pairs+=pass;maxall=max(maxall,maxc);
 }
 cout<<"u "<<u<<" models "<<n<<" spaces "<<spaces.size()<<" pass "<<passed<<" pairs "<<pairs<<" max "<<maxall<<"\n";
}
