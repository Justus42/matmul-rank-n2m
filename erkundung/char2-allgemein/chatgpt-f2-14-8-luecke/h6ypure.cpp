// DV h6lin/check.cpp, correction G1 (Opus): remove only the Omega normal constraint.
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
int main(){
 for(int a=1;a<64;a++){int a0=a&7,a1=a>>3;vector<array<U,3>> eq(16); //4 constants*3 coeff + 4 moving
 for(int j=0;j<36;j++){U xx=1ull<<j,x0=xx&((1ull<<18)-1),x1=xx>>18;int k=0;
 for(int g=0;g<4;g++){int y0=eval(x0,g),y1=eval(x1,g);for(int z:{cross(a0,y0),cross(a0,y1)^cross(a1,y0),cross(a1,y1)}){for(int l=0;l<3;l++)if(z>>l&1)eq[k][l]|=xx;k++;}}
 int y00=eval(x0,4),y01=eval(x1,4),y10=eval(x0,5),y11=eval(x1,5);
 for(int z:{cross(a0,y00),cross(a0,y01^y10)^cross(a1,y00),cross(a0,y11)^cross(a1,y01^y10),cross(a1,y11)}){for(int l=0;l<3;l++)if(z>>l&1)eq[k][l]|=xx;k++;}
 }
 Lin L(36);for(auto row:eq)for(U x:row)L.add(x);
 int N=cross(a0,a1);
 for(int g=0;g<6;g++)for(int k=0;k<2;k++){
  if(N){ /* Omega condition deliberately omitted */ }
  else {int p=a0|a1;for(int j=0;j<3;j++){U m=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>j&1)m|=1ull<<(18*k+6*i+g);L.add(m);}}
 }
 for(U x:L.b)if(x)pre[a].push_back(x);
 }
 ifstream f("models.txt");ofstream out("pure-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);map<int,int> hist;int pass=0,cnt=0;
 for(auto T:models){
  Lin R(18);for(U t:T)R.add(t);auto X=R.ker();assert(X.size()==14);
  Bbig S;
  for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}for(U b:L.ker())S.add(tensor(a,swaprows(b)));}
  int count=0;for(int p=0;p<3;p++)for(U y:X){auto t=tensor(1<<p,y),w=tensor(1<<(p+3),y<<18);for(int i=0;i<4;i++)t[i]^=w[i];count+=S.has(t);}
  hist[count]++;if(count==42){pass++;for(U t:T)out<<t<<' ';out<<'\n';}cnt++;
 }
 cout<<"Modelle "<<cnt<<" Brent-voll "<<pass<<"\n";for(auto [k,v]:hist)cout<<k<<" "<<v<<"\n";
}
