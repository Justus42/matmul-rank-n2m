#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct V{
 array<U,4>a{};
 bool zero()const{return !(a[0]|a[1]|a[2]|a[3]);}
 int lead()const{for(int i=3;i>=0;i--)if(a[i])return 64*i+63-__builtin_clzll(a[i]);return -1;}
 V& operator^=(const V& b){for(int i=0;i<4;i++)a[i]^=b.a[i];return *this;}
};
V operator^(V a,const V&b){return a^=b;}
struct Bas{
 array<V,204>b{};int rk=0;
 void add(V x){for(int i=x.lead();i>=0;i=x.lead()){if(b[i].zero()){b[i]=x;rk++;return;}x^=b[i];}}
 V red(V x)const{for(int i=x.lead();i>=0;i--){if((x.a[i/64]>>(i%64)&1)&&!b[i].zero())x^=b[i];}return x;}
 bool has(V x)const{for(int i=x.lead();i>=0;i=x.lead()){if(b[i].zero())return false;x^=b[i];}return true;}
 vector<V> list()const{vector<V>r;for(auto x:b)if(!x.zero())r.push_back(x);return r;}
};
struct IntBas{
 U b[64]={},tag[64]={};int rk=0;vector<U> ker;
 void add(U x,U t=0){while(x){int i=63-__builtin_clzll(x);if(!b[i]){b[i]=x;tag[i]=t;rk++;return;}x^=b[i];t^=tag[i];}ker.push_back(t);}
 bool solve(U x,U &t)const{t=0;while(x){int i=63-__builtin_clzll(x);if(!b[i])return false;x^=b[i];t^=tag[i];}return true;}
};
int dot(U a,U b){return __builtin_popcountll(a&b)&1;}
int cross(int a,int b){int x=0;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;x|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i;}return x;}
V ten(int a,U x,int nx){
 V v;for(int i=0;i<6;i++)if(a>>i&1){
  int k=2*nx*i,j=k/64,s=k%64;v.a[j]^=x<<s;
  if(s+2*nx>64)v.a[j+1]^=x>>(64-s);
 }return v;
}
V prod(int a,U x,U y,int nx){return ten(a,x|(y<<nx),nx);}
int err(int a,int x,int y){int a0=a&7,a1=a>>3;return cross(a0,x)|((cross(a0,y)^cross(a1,x))<<3)|(cross(a1,y)<<6);}
struct Shape{string name;int s,n,f;vector<int>pts,ids;};
struct Model{
 int nx,nr,f,n;vector<U> rel;Shape sh;Bas W0;vector<V> target;int rt;
 int val(U x)const{int r=0;for(int i=0;i<nr;i++)r|=dot(rel[i],x)<<i;return r;}
 int val(U x,U y)const{return val(x)|(val(y)<<nr);}
 Model(Shape ss,int NX,vector<U> R):nx(NX),nr(R.size()),f(ss.f),n(ss.n),rel(R),sh(ss){
  int shift=3*f;U lim=1ull<<nx;IntBas X;
  for(int j=0;j<nx;j++)X.add(val(1ull<<j),1ull<<j);
  assert(X.ker.size()==14);
  for(int a=1;a<64;a++){
   int a0=a&7,a1=a>>3;
   vector<pair<U,U>> cols;
   if(cross(a0,a1)){
    for(int i=0;i<f;i++)cols.push_back({U(a0)<<(3*i),U(a1)<<(3*i)});
   }else{
    int p=a0?a0:a1;
    for(int i=0;i<f;i++){cols.push_back({U(p)<<(3*i),0});cols.push_back({0,U(p)<<(3*i)});}
    for(int i=0;i<n;i++){
     bool ok=true;for(int j=0;j<sh.s;j++)if(sh.ids[j]==i&&sh.pts[j]!=p)ok=false;
     if(ok){cols.push_back({1ull<<(shift+i),0});cols.push_back({0,1ull<<(shift+i)});}
    }
   }
   IntBas H;for(int i=0;i<(int)cols.size();i++)H.add(val(cols[i].first,cols[i].second),1ull<<i);
   for(U c:H.ker){U x=0,y=0;for(int i=0;i<(int)cols.size();i++)if(c>>i&1){x^=cols[i].first;y^=cols[i].second;}W0.add(prod(a,x,y,nx));}
  }
  Bas need;for(U x:X.ker)for(int j=0;j<3;j++)need.add(W0.red(prod(1<<j,0,x,nx)^prod(1<<(j+3),x,0,nx)));
  target=need.list();rt=target.size();
 }
};
struct InputRow{int a,b;vector<int>w;};
struct RDat{
 V p;int r;
 vector<array<V,16>>v;
 vector<array<int,16>>e;
 vector<int>mask;
 vector<V>fix;vector<bool>ok;
 bool calc(int ll,int k,int f,V &x)const{
  int rr=r;x=p;
  for(int i=0;i<f;i++){int j=ll&(k-1);ll/=k;if(!(mask[i]>>j&1))return false;rr^=e[i][j];x^=v[i][j];}
  if(!ok[rr])return false;
  x^=fix[rr];return true;
 }
};
bool rowdata(const Model &M,const InputRow &R,int k,RDat &D){
 int a=R.a,a0=a&7,a1=a>>3;
 int nx=M.nx,nr=M.nr,f=M.f,n=M.n,shift=3*f,p= a0?a0:a1;
 vector<pair<U,U>>cols;
 if(cross(a0,a1))for(int i=0;i<f;i++)cols.push_back({U(a0)<<(3*i),U(a1)<<(3*i)});
 else for(int i=0;i<f;i++){cols.push_back({U(p)<<(3*i),0});cols.push_back({0,U(p)<<(3*i)});}
 IntBas H;for(int i=0;i<(int)cols.size();i++)H.add(M.val(cols[i].first,cols[i].second),1ull<<i);
 int phix=(R.b&((1<<n)-1))<<shift,phiy=(R.b>>n)<<shift;
 D.p=M.W0.red(prod(a,phix,phiy,nx));D.r=M.val(phix,phiy);
 D.fix.resize(1<<(2*nr));D.ok.resize(1<<(2*nr));
 for(int v=0;v<(1<<(2*nr));v++){
  U c;if(!H.solve(v,c))continue;D.ok[v]=true;
  U x=0,y=0;for(int i=0;i<(int)cols.size();i++)if(c>>i&1){x^=cols[i].first;y^=cols[i].second;}
  D.fix[v]=M.W0.red(prod(a,x,y,nx));
 }
 D.v.resize(f);D.e.resize(f);D.mask.resize(f);
 for(int j=0;j<k;j++){
  int x=-1,y=-1;
  for(int x0=0;x0<8&&x<0;x0++)for(int x1=0;x1<8;x1++)if(err(a,x0,x1)==R.w[j]){x=x0;y=x1;break;}
  if(x<0)continue;
  for(int i=0;i<f;i++){
   U xx=U(x)<<(3*i),yy=U(y)<<(3*i);
   D.v[i][j]=M.W0.red(prod(a,xx,yy,nx));D.e[i][j]=M.val(xx,yy);D.mask[i]|=1<<j;
  }
 }
 return D.mask[0]!=0;
}
