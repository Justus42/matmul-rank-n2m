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
int main(int argc,char**argv){
 int d=argc>1?atoi(argv[1]):3; int minB=argc>2?atoi(argv[2]):25;
 vector<vector<U>> eqs[512];for(int c=1;c<512;c++)eqs[c].resize(64);
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int w=1;w<8;w++)if(w!=p&&w!=q&&w!=(p^q))for(int a=1;a<64;a++){int c=p|(q<<3)|(w<<6);
  int a0=a&7,a1=a>>3,N=cross(a0,a1);
  // coefficients for W_G0, W_G1 as binary 18-vector (3 outer * 3 monomials each)
  Lin D(36);array<U,27> ww{};for(int j=0;j<36;j++){
   U xx=1ull<<j,x0=xx&((1ull<<18)-1),x1=xx>>18;
   for(int g=0;g<6;g++){
    int y0=eval(x0,g),y1=eval(x1,g);
    int W[3]={cross(a0,y0),cross(a0,y1)^cross(a1,y0),cross(a1,y1)};
    if(g<3){for(int k=0;k<9;k++)if((W[k/3]>>(k%3))&1){}}
    else for(int k=0;k<9;k++)if((W[k/3]>>(k%3))&1)ww[(g-3)*9+k]|=xx;
   }
  }
  // same constant generator conditions
  for(int g=0;g<3;g++)for(int k=0;k<9;k++){U eq=0;for(int j=0;j<36;j++){
   U xx=1ull<<j,x0=xx&((1ull<<18)-1),x1=xx>>18;
   int y0=eval(x0,g),y1=eval(x1,g);
   int W[3]={cross(a0,y0),cross(a0,y1)^cross(a1,y0),cross(a1,y1)};
   if(W[k/3]>>(k%3)&1)eq|=xx;
  }D.add(eq);}
  int pattern=0;
  if(N){for(int k=0;k<3;k++){if(p>>k&1)pattern|=N<<(3*k);if(q>>k&1)pattern|=N<<(9+3*k);if(w>>k&1)pattern|=N<<(18+3*k);}}
  if(pattern){int i=__builtin_ctz(pattern);for(int j=0;j<27;j++)if(j!=i)D.add(ww[j]^((pattern>>j&1)?ww[i]:0));}
  else for(U x:ww)D.add(x);
  for(U x:D.b)if(x)eqs[c][a].push_back(x);
 }
 ifstream f("c3-models.txt");ofstream out("c3-rest.txt");vector<U>T(d);
 map<pair<int,int>,int> hist;int pass=0,cnt=0;
 int BB;while(f>>BB){for(int j=0;j<d;j++)f>>T[j];
  Lin R(18);for(U t:T)R.add(t);auto X=R.ker();assert(X.size()==18-d);
  int sum=0;Lin all(6);for(int p=1;p<8;p++){Lin L(6);for(U t:T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);all.add(z);}sum+=6-L.ker().size();}
  int B=36-sum+6-all.ker().size();if(B<minB)continue;
  assert(B==BB);for(int p0=1;p0<8;p0++)for(int p1=1;p1<8;p1++)if(p0!=p1)for(int p2=1;p2<8;p2++)if(p2!=p0&&p2!=p1&&p2!=(p0^p1)&&valid(T,p0,p1,p2)){int c=p0|(p1<<3)|(p2<<6);
   Bbig S;
   for(int a=1;a<64;a++){Lin L(36);for(U x:eqs[c][a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}for(U b:L.ker())S.add(tensor(a,swaprows(b)));}
   int count=0;for(int p=0;p<3;p++)for(U y:X){auto t=tensor(1<<p,y),w=tensor(1<<(p+3),y<<18);for(int i=0;i<4;i++)t[i]^=w[i];count+=S.has(t);}
   hist[{B,count}]++;if(count==3*(18-d)){pass++;out<<B<<' '<<c;for(U t:T)out<<' '<<t;out<<'\n';}cnt++;
  }
 }
 cout<<"Modelle/Root "<<cnt<<" Brent-voll "<<pass<<"\n";for(auto [k,v]:hist)cout<<k.first<<" "<<k.second<<" "<<v<<"\n";
}
