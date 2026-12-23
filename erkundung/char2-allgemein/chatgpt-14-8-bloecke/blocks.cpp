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
 Lin L(36);for(auto row:eq)for(U x:row)L.add(x);for(U x:L.b)if(x)pre[a].push_back(x);
 }

 ifstream f("product-rest.txt");ofstream out("block-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
 using V=Bbig::V;
 auto xorv=[](V a,V b){for(int i=0;i<4;i++)a[i]^=b[i];return a;};
 auto zero=[](V a){return !(a[0]|a[1]|a[2]|a[3]);};
 auto reduce=[](const Bbig& S,V x){for(int i=215;i>=0;i--)if((x[i/64]>>(i%64)&1)&&S.b[i][i/64])for(int j=0;j<4;j++)x[j]^=S.b[i][j];return x;};
 map<array<int,5>,int> hist;int pass=0,cnt=0;int ps[2]={0,0};
 for(auto T:models){
  Lin R(18);for(U t:T)R.add(t);auto X=R.ker();assert(X.size()==14);
  Bbig Y;
  vector<pair<int,vector<U>>> Omega,Yall;
  Lin N(18);
  auto normal=[&](int a,U b){
      int a0=a&7,a1=a>>3,no=cross(a0,a1);
      U b0=b&((1ull<<18)-1),b1=b>>18;int eta=0;
      for(int g=0;g<4;g++)if(eval(b0,g))eta|=1<<g;
      if(eval(b0,4))eta|=16;
      if(eval(b1,5))eta|=32;
      U x=0;for(int i=0;i<3;i++)if(no>>i&1)x|=U(eta)<<(6*i);
      int g0=0,g1=0;for(int i=0;i<3;i++){g0|=(__builtin_popcountll((T[0]>>(6*i)&63)&eta)&1)<<i;g1|=(__builtin_popcountll((T[1]>>(6*i)&63)&eta)&1)<<i;}
      int xi=__builtin_popcount(a1&g0)&1;
      assert((__builtin_popcount(a0&g1)&1)==xi && (__builtin_popcount(a0&g0)&1)==0 && (__builtin_popcount(a1&g1)&1)==0);
      return x|(U(xi)<<18);
  };
  for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}auto K=L.ker();
   if(cross(a&7,a>>3)){for(U b:K)N.add(normal(a,b)&((1<<18)-1));Omega.push_back({a,K});}
   else {
      Yall.push_back({a,K});
      int p=(a&7)?(a&7):(a>>3);
      // Pure Y: each inner row separately sent to p by all 6 generators.
      for(int g=0;g<6;g++)for(int l=0;l<3;l++){
        U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);
        L.add(z);L.add(z<<18);
      }
      for(U b:L.ker())Y.add(tensor(a,swaprows(b)));
   }
  }
  Bbig Ypure=Y;

  // For each point, enumerate the actual triple cosets: all 3 allowed rho
  // have same residue modulo pure rows; a pure shift makes the sum tau.
  auto expand=[&](const vector<U>& K){vector<U> r{0};for(U b:K){int z=r.size();for(int i=0;i<z;i++)r.push_back(r[i]^b);}return r;};
  map<int,vector<U>> Ky; for(auto [a,K]:Yall)Ky[a]=K;
  set<V> singles{V{}};
  set<pair<V,V>> triples;
  for(int p=1;p<8;p++){
    auto all=expand(Ky[p|(p<<3)]);
    // exact triple for every rho3 and nonzero pure t; rho1=(a,b+t), rho2=(a+t,b)
    Lin pure(18);for(U t:T)pure.add(t);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);pure.add(z);}
    auto ts=expand(pure.ker());
    for(U b:all){if(!b)continue; for(int a:{p,p<<3,p|(p<<3)})singles.insert(reduce(Y,tensor(a,swaprows(b))));
      for(U t:ts){if(!t)continue;U b1=b^(t<<18), b2=b^t;if(!b1||!b2)continue;
        V v1=reduce(Y,tensor(p,swaprows(b1))),v2=reduce(Y,tensor(p<<3,swaprows(b2))),v3=reduce(Y,tensor(p|(p<<3),swaprows(b)));
        assert(xorv(v1,v2)==v3);
        assert(xorv(xorv(tensor(p,swaprows(b1)),tensor(p<<3,swaprows(b2))),tensor(p|(p<<3),swaprows(b)))==xorv(tensor(p,t),tensor(p<<3,t<<18)));
        if(v2<v1)swap(v1,v2); triples.insert({v1,v2});
      }
    }
  }
  set<vector<V>> spaces[2];
  auto put=[&](int side,vector<V> vv){Bbig Q;for(V x:vv)Q.add(x);vector<V> r;for(int i=0;i<216;i++)if(!zero(Q.b[i])){V v=Q.b[i];for(int j=0;j<i;j++)if(v[j/64]>>(j%64)&1)if(!zero(Q.b[j]))v=xorv(v,Q.b[j]);r.push_back(v);}spaces[side].insert(r);};
  for(auto [a,b]:triples)for(V c:singles)put(0,{a,b,c});
  for(auto [a,b]:triples)for(auto [c,d]:triples)put(1,{a,b,c,d});
  bool modelpass=false;int pairpass=0;
  bool sides[2]={false,false};
  int rkN=18-N.ker().size();assert(rkN==17||rkN==18);
  for(int side=0;side<2;side++)for(auto vv:spaces[side]){
  Y=Ypure;for(V v:vv)Y.add(v);
  Lin A(18);array<V,18> F{};Bbig extra;
  for(int p=0;p<3;p++)for(U y:X){
    U a=0;for(int g=0;g<6;g++){int no=cross(1<<p,eval(y,g));for(int i=0;i<3;i++)if(no>>i&1)a|=1ull<<(6*i+g);}
    V w=reduce(Y,xorv(tensor(1<<p,y),tensor(1<<(p+3),y<<18)));
    while(a){int k=63-__builtin_clzll(a);if(A.b[k]){a^=A.b[k];w=xorv(w,F[k]);}else{A.b[k]=a;F[k]=w;break;}}
    if(!a)extra.add(w);
  }
  int rkA=18-A.ker().size();assert(rkA==rkN);
  if(extra.rk>18-rkA){hist[{side,rkA,extra.rk,0,(int)vv.size()}]++;continue;}
  // extend Y by the forced image from ker Alt^T
  Bbig Q=Y;for(auto v:extra.b)if(!zero(v))Q.add(v);
  for(auto &w:F)w=reduce(Q,w);
  Lin base(19);map<V,vector<U>> groups;
  for(auto&[a,K]:Omega){
   vector<pair<V,U>> basis;
   for(U b:K){
    U m=normal(a,b),x=m&((1<<18)-1);V w=reduce(Q,tensor(a,swaprows(b)));
    while(x){int k=63-__builtin_clzll(x);assert(A.b[k]);x^=A.b[k];w=xorv(w,F[k]);}
    basis.push_back({w,m});
   }
   vector<pair<V,U>> all{{V{},0}};
   for(auto [w,m]:basis){int n=all.size();for(int i=0;i<n;i++)all.push_back({xorv(all[i].first,w), all[i].second^m});}
   for(auto [w,m]:all){if(m>>18&1)groups[w].push_back(m);else if(zero(w))base.add(m);}
  }
  int best=0;
  for(auto& [key,rows]:groups){Lin L=base;for(U x:rows)L.add(x);best=max(best,19-(int)L.ker().size());}
  hist[{side,rkA,extra.rk,best,(int)vv.size()}]++;
  if(best>=rkA+1){modelpass=true;pairpass++;sides[side]=true;} 
  }
  for(int i=0;i<2;i++)ps[i]+=sides[i];if(modelpass){pass++;for(U t:T)out<<t<<' ';out<<' '<<sides[0]<<' '<<sides[1]<<'\n';}

 }
 cout<<"Modelle "<<models.size()<<" gemeinsam hebbar (notwendig) "<<pass<<"\n";cout<<ps[0]<<" "<<ps[1]<<"\n";for(auto [k,v]:hist)cout<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<k[3]<<" "<<k[4]<<" "<<v<<"\n";
}
