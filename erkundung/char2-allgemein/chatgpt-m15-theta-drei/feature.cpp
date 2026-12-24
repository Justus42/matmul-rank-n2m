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


int gm(int x,int y){return (y&1?x:0)^(y&2?((x<<1)^(x&2?7:0)):0);}
int pe(int p){return (p&1?1:0)^(p&2?2:0)^(p&4?3:0);}
bool valid(vector<U> T,int p,int q,int w){
 int cnt=0;array<int,18> a{};
 for(int u=1;u<(1<<(2*T.size()));u++){
  array<int,18> r{};for(unsigned i=0;i<T.size();i++)for(int j=0;j<18;j++)if(T[i]>>j&1)r[j]^=(u>>(2*i))&3;
  bool ok=true;for(int i=0;i<3;i++)if(gm(r[6*i+3],pe(p))^gm(r[6*i+4],pe(q))^gm(r[6*i+5],pe(w)))ok=false;
  if(ok){cnt++;a=r;}
 }
 if(cnt!=3)return false;
 for(int u=1;u<64;u++){
  bool ok=true;for(int j=0;j<6;j++)if(gm(u&3,a[j])^gm(u>>2&3,a[j+6])^gm(u>>4,a[j+12]))ok=false;
  if(ok)return false;
 }
 return true;
}

array<int,18> Rel(vector<U> T,int p,int q,int w){
 for(int u=1;u<(1<<(2*T.size()));u++){
  array<int,18> r{};for(unsigned i=0;i<T.size();i++)for(int j=0;j<18;j++)if(T[i]>>j&1)r[j]^=(u>>(2*i))&3;
  bool ok=true;for(int i=0;i<3;i++)if(gm(r[6*i+3],pe(p))^gm(r[6*i+4],pe(q))^gm(r[6*i+5],pe(w)))ok=false;
  if(ok)return r;
 }abort();
}
int dot4(int A[3],int b){int x=0;for(int i=0;i<3;i++)if(b>>i&1)x^=A[i];return x;}
int xi(U b,int a,array<int,18> R){
 int l[3];for(int i=0;i<3;i++)l[i]=((a>>i)&1)^(((a>>(3+i))&1)*2);
 int k=0;while(!l[k])k++;int iv=l[k]==1?1:l[k]==2?3:2;
 int g[3]={};U b0=b&((1ull<<18)-1),b1=b>>18;
 for(int j=0;j<6;j++){int eta=gm(iv,((b0>>(6*k+j))&1)^(((b1>>(6*k+j))&1)*2)); // eval G_j rho(v)
  for(int i=0;i<3;i++)g[i]^=gm(R[6*i+j],eta);
 }
 int x=dot4(g,a>>3);assert(dot4(g,a&7)==gm(2,x));return x;
}
int main(){
 ifstream f("lift-rest.txt");ofstream out("feature-rest.txt");
 int B,ps;vector<U>T(3);int n=0,pass=0;
 string label;int normal;while(f>>B>>ps>>label>>normal>>T[0]>>T[1]>>T[2]){assert(label=="rank2");
 int poly[3]={ps&7,(ps>>3)&7,ps>>6};assert(valid(T,poly[0],poly[1],poly[2]));
 auto R=Rel(T,poly[0],poly[1],poly[2]);
 Lin RR(18);for(U t:T)RR.add(t);auto X=RR.ker();assert(X.size()==15);
 Bbig base;
 struct Active{int N,xi;Bbig::V prod;};vector<Active> act;
 for(int a=1;a<64;a++){
  int N=cross(a&7,a>>3);Lin D(36);vector<U>w(27);
  for(int g=0;g<6;g++)for(int k=0;k<9;k++){
   U eq=0;for(int j=0;j<36;j++){U xx=1ull<<j,x0=xx&((1ull<<18)-1),x1=xx>>18;
    int y0=eval(x0,g),y1=eval(x1,g);int W[3]={cross(a&7,y0),cross(a&7,y1)^cross(a>>3,y0),cross(a>>3,y1)};
    if(W[k/3]>>(k%3)&1)eq|=xx;
   }
   if(g<3)D.add(eq);else w[(g-3)*9+k]=eq;
  }
  int pattern=0;for(int i=0;i<3;i++)for(int k=0;k<3;k++)if(poly[i]>>k&1)pattern|=N<<(9*i+3*k);
  U chi=0;if(pattern){int i=__builtin_ctz(pattern);chi=w[i];for(int j=0;j<27;j++)if(j!=i)D.add(w[j]^((pattern>>j&1)?chi:0));}
  else for(U x:w)D.add(x);
  for(U t:T){D.add(t);D.add(t<<18);}
  U rep=0;for(U b:D.ker())if(__builtin_parityll(chi&b)){rep=b;break;}
  if(rep)act.push_back({N,xi(rep,a,R),tensor(a,swaprows(rep))});
  for(U b:D.ker()){if(__builtin_parityll(chi&b))b^=rep;if(N)assert(xi(b,a,R)==0);base.add(tensor(a,swaprows(b)));}
 }
 auto test=[&](auto pred){Bbig S=base;for(auto a:act)if(pred(a))S.add(a.prod);int count=0;for(int p=0;p<3;p++)for(U y:X){auto t=tensor(1<<p,y),w=tensor(1<<(p+3),y<<18);for(int i=0;i<4;i++)t[i]^=w[i];count+=S.has(t);}return count;};

 vector<Active> filt;for(auto a:act)if(!__builtin_parity(normal&a.N))filt.push_back(a);
 int mr=0,nn=0,sub=0;for(int mask=0;mask<(1<<filt.size());mask++){
  Lin dim(5);for(unsigned i=0;i<filt.size();i++)if(mask>>i&1)dim.add(filt[i].N|(filt[i].xi<<3));
  if(5-dim.ker().size()>3)continue;
  sub++;Bbig S=base;for(unsigned i=0;i<filt.size();i++)if(mask>>i&1)S.add(filt[i].prod);
  int count=0;for(int p=0;p<3;p++)for(U y:X){auto t=tensor(1<<p,y),w=tensor(1<<(p+3),y<<18);for(int i=0;i<4;i++)t[i]^=w[i];count+=S.has(t);}
  mr=max(mr,count);if(count==45){nn++;out<<B<<' '<<ps<<' '<<normal<<' '<<mask;for(U t:T)out<<' '<<t;out<<'\n';}
 }
 cout<<B<<' '<<ps<<' '<<filt.size()<<" sub "<<sub<<" max "<<mr<<" pass "<<nn<<"\n";n++;pass+=(nn>0);

 }
 cout<<"models "<<n<<" pass "<<pass<<"\n";
}
