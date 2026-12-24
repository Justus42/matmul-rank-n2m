#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct Lin {int n; vector<U> b; Lin(int n):n(n),b(n){} void add(U x){while(x){int k=63-__builtin_clzll(x);if(b[k])x^=b[k];else{b[k]=x;return;}}} vector<U> ker(){vector<U> r; for(int j=0;j<n;j++)if(!b[j]){U x=1ull<<j;for(int k=0;k<n;k++)if(b[k]&&(__builtin_popcountll(b[k]&x)&1))x|=1ull<<k;r.push_back(x);}return r;}};
struct Bbig{using V=array<U,4>;array<V,256>b{};int rk=0;void add(V x){for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(b[k][i])for(int j=0;j<=i;j++)x[j]^=b[k][j];else{b[k]=x;rk++;return;}}}bool has(V x)const{for(int i=3;i>=0;i--)while(x[i]){int k=i*64+63-__builtin_clzll(x[i]);if(!b[k][i])return false;for(int j=0;j<=i;j++)x[j]^=b[k][j];}return true;}};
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

 ifstream f("product-orbits.txt");ofstream out("simcost-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
 using V=Bbig::V;
 auto xorv=[](V a,V b){for(int i=0;i<4;i++)a[i]^=b[i];return a;};
 auto zero=[](V a){return !(a[0]|a[1]|a[2]|a[3]);};
 auto reduce=[](const Bbig& S,V x){for(int i=215;i>=0;i--)if((x[i/64]>>(i%64)&1)&&S.b[i][i/64])for(int j=0;j<4;j++)x[j]^=S.b[i][j];return x;};

 auto path=[&](V x){V ret{}; for(int a=0;a<6;a++)for(int b=0;b<36;b++)if(x[(36*a+b)/64]>>((36*a+b)%64)&1){
   int i=a%3, j=b%18, u=a/3,v=1-b/18;
   for(int c=0;c<3;c++)if((c==2||(c==u))&&(c==2||(c==v))){int k=54*c+18*i+j;ret[k/64]^=1ull<<(k%64);}
 }return ret;};
 auto purepath=[&](int p,U y,int c){V ret{};for(int i=0;i<3;i++)if(p>>i&1)for(int j=0;j<18;j++)if(y>>j&1){int k=54*c+18*i+j;ret[k/64]^=1ull<<(k%64);}return ret;};
 // all subspaces of binary dim <=4 in canonical mask form
 vector<vector<pair<int,int>>> subs(5);
 for(int n=0;n<=4;n++){set<int> done{1};vector<int> q{1};for(size_t i=0;i<q.size();i++)for(int a=1;a<(1<<n);a++)if(!(q[i]>>a&1)){
   int z=q[i];for(int j=0;j<(1<<n);j++)if(q[i]>>j&1)z|=1<<(j^a);if(done.insert(z).second)q.push_back(z);}
 for(int z:q)subs[n].push_back({z,__builtin_ctz(__builtin_popcount(z))});}

 // Polynomial over F2 in z represented by bits.
 auto mul=[](U a,U b){U s=0;while(b){if(b&1)s^=a;a<<=1;b>>=1;}return s;};
 auto dot=[](U a,U b){return __builtin_popcountll(a&b)&1;};
 map<array<int,4>,int> hist;
 int counts[3]={};int total=0;
 for(auto T:models){
  Lin R(18);for(U t:T)R.add(t);auto X=R.ker();assert(X.size()==14);
  // R(z) nonzero cofactor vector of Q1+zQ0
  U coeff[4]={};U pol[18]={};
  for(int k=0;k<4;k++){
   vector<int> col;for(int j=0;j<4;j++)if(j!=k)col.push_back(j);
   do{U m=1;for(int i=0;i<3;i++){U a=T[col[i]]>>(6*i+4)&3;m=mul(m,(a>>1)|((a&1)<<1));}coeff[k]^=m;}while(next_permutation(col.begin(),col.end()));
  }
  assert(coeff[0]||coeff[1]||coeff[2]||coeff[3]);
  for(int i=0;i<18;i++)for(int k=0;k<4;k++)if(T[k]>>i&1)pol[i]^=coeff[k];
  for(int i=0;i<3;i++)assert(pol[6*i+5]==mul(pol[6*i+4],2));
  auto normal=[&](int a,U b){
      int a0=a&7,a1=a>>3,no=cross(a0,a1);
      U b0=b&((1ull<<18)-1),b1=b>>18;int eta=0;
      for(int g=0;g<4;g++)if(eval(b0,g))eta|=1<<g;
      if(eval(b0,4))eta|=16;
      if(eval(b1,5))eta|=32;
      U n=0;for(int i=0;i<3;i++)if(no>>i&1)n|=U(eta)<<(6*i);
      U gp[3]={};
      for(int i=0;i<3;i++){for(int g=0;g<4;g++)if(eta>>g&1)gp[i]^=pol[6*i+g];
        gp[i]^=mul(pol[6*i+4],(eta>>4&1)|((eta>>5&1)<<1));}
      U xi=0,x0=0;for(int i=0;i<3;i++){if(a1>>i&1)xi^=gp[i];if(a0>>i&1)x0^=gp[i];}
      assert(x0==mul(xi,2));assert(xi<32);
      return n|(xi<<18);
  };
  Bbig Ypure,Yall; Bbig Zp[8]; vector<pair<int,vector<U>>> Omega; map<int,vector<U>> Ky; vector<U> wp[8];
  for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}auto K=L.ker();
   if(cross(a&7,a>>3))Omega.push_back({a,K});
   else{Ky[a]=K;int pp=(a&7)?a&7:a>>3;for(U b:K){auto pr=tensor(a,swaprows(b));Yall.add(pr);Zp[pp].add(path(pr));}int p=(a&7)?(a&7):(a>>3);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);L.add(z);L.add(z<<18);}
    for(U b:L.ker())Ypure.add(tensor(a,swaprows(b)));
   }
  }
  auto expand=[&](const vector<U>& K){vector<U> r{0};for(U b:K){int z=r.size();for(int i=0;i<z;i++)r.push_back(r[i]^b);}return r;};
  set<V> singles;set<pair<V,V>> triples;Bbig pureT;
  for(int p=1;p<8;p++){
    auto all=expand(Ky[p|(p<<3)]);Lin pure(18);for(U t:T)pure.add(t);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);pure.add(z);}
    auto ts=expand(pure.ker());wp[p]=pure.ker();for(U t:wp[p])pureT.add(xorv(tensor(p,t),tensor(p<<3,t<<18)));
    for(U b:all)if(b){for(int a:{p,p<<3,p|(p<<3)})singles.insert(reduce(Ypure,tensor(a,swaprows(b))));
      for(U t:ts)if(t){U b1=b^(t<<18),b2=b^t;if(!b1||!b2)continue;
        V v1=reduce(Ypure,tensor(p,swaprows(b1))),v2=reduce(Ypure,tensor(p<<3,swaprows(b2)));
        if(v1>v2)swap(v1,v2);triples.insert({v1,v2});}
    }
  }
  assert(pureT.rk>=23);
  Bbig Ypath;for(V x:Yall.b)if(!zero(x))Ypath.add(path(x));
  if(Yall.rk-Ypath.rk<23)continue;
  assert(Yall.rk-Ypath.rk>=23);
  // Alt target map and its n coordinates
  Lin A(18);array<V,18> F0{}; vector<V> extra0;
  for(int p=0;p<3;p++)for(U y:X){
    U a=0;for(int g=0;g<6;g++){int no=cross(1<<p,eval(y,g));for(int i=0;i<3;i++)if(no>>i&1)a|=1ull<<(6*i+g);}
    V w=xorv(tensor(1<<p,y),tensor(1<<(p+3),y<<18));
    while(a){int k=63-__builtin_clzll(a);if(A.b[k]){a^=A.b[k];w=xorv(w,F0[k]);}else{A.b[k]=a;F0[k]=w;break;}}
    if(!a)extra0.push_back(w);
  }
  int l=18-A.ker().size();assert(l<=18);

  // T(z) = W_{G0}(z)/z1, W_{G1}(z)/z0; six coefficient bits.
  auto rawerr=[&](int a,U b){
    int a0=a&7,a1=a>>3;U b0=b&((1ull<<18)-1),b1=b>>18;
    int x=cross(a0,eval(b1,4))^cross(a1,eval(b0,4)),y=cross(a1,eval(b1,4));
    assert(!cross(a0,eval(b0,4))&&!cross(a1,eval(b1,5)));
    assert(x==cross(a0,eval(b0,5))&&y==(cross(a0,eval(b1,5))^cross(a1,eval(b0,5))));
    return x|(y<<3);
  };
  auto errorprod=[&](V x){int ret=0;for(int a=0;a<6;a++)for(int b=0;b<36;b++)if(x[(36*a+b)/64]>>((36*a+b)%64)&1){
    // b in original B order; rho row swapped
    U rho=1ull<<((b+18)%36); 
    int a0=(1<<a)&7,a1=(1<<a)>>3;
    U b0=rho&((1ull<<18)-1),b1=rho>>18;
    int x=cross(a0,eval(b1,4))^cross(a1,eval(b0,4)),y=cross(a1,eval(b1,4));
    ret^=x|(y<<3);
  }return ret;};
  for(V x:Ypure.b)assert(!errorprod(x));
  struct Row{V prod;U n;int er;int left;};vector<Row> rows;
  for(auto [a,K]:Omega)for(U b:expand(K))if(b){U n=normal(a,b);assert(rawerr(a,b)==errorprod(tensor(a,swaprows(b))));rows.push_back({tensor(a,swaprows(b)),n,rawerr(a,b),a});}
  Lin NN(18);for(auto row:rows)NN.add(row.n&((1<<18)-1));if(18-int(NN.ker().size())<l)continue;
  // All choices are in quotient by full pure Y and actual additional block(s).
  vector<vector<V>> choices[3];vector<V> allY;for(V x:Yall.b)if(!zero(x))allY.push_back(x);for(int i=0;i<3;i++)choices[i].push_back(allY);
  bool ok[3]={};int ns=0,nt=0;
  for(int side=0;side<1;side++)for(auto addY:choices[side]){
   int u=side+1;
   Lin ER(6);for(V x:addY)ER.add(errorprod(x));auto chk=ER.ker();
   if(chk.size()==6)continue; // K1 must not be supported on Omega, j(U)=0
    // true singleton/triple nonpure has rank 1/2

   Bbig Q=Ypure;for(V x:addY)Q.add(x);
   // quotient by Y' only; rank of tau_Q exactly 18 because Y' has tau intersection B*
   Bbig TA;array<U,216> idx{};int rta=0;array<U,18> LinN{};
   // each pivot in tau quotient has a known normal image, since n target map vanishes on pure tau.
   array<U,216> nmap{};
   for(int p=0;p<3;p++)for(U y:X){
     V v=reduce(Q,xorv(tensor(1<<p,y),tensor(1<<(p+3),y<<18)));
     U n=0;for(int g=0;g<6;g++){int no=cross(1<<p,eval(y,g));for(int i=0;i<3;i++)if(no>>i&1)n|=1ull<<(6*i+g);}
     for(int k=215;k>=0;k--)if((v[k/64]>>(k%64))&1){
       if(!zero(TA.b[k])){v=xorv(v,TA.b[k]);n^=nmap[k];}
       else{assert(rta<20);TA.b[k]=v;idx[k]=1ull<<rta++;nmap[k]=n;break;}
     }
     if(zero(v))assert(!n);
   }
   assert(rta==42-(Yall.rk-Ypath.rk));
   map<V,vector<U>> groups;map<V,vector<pair<U,V>>> actual; map<V,vector<tuple<U,V,int,V>>> actualprod;
   for(auto [x,nx,er,left]:rows){
     U n=nx&((1<<18)-1),nn=0;V z=reduce(Q,x);U ni=0;
     for(int k=215;k>=0;k--)if((z[k/64]>>(k%64)&1)&&!zero(TA.b[k])){z=xorv(z,TA.b[k]);nn^=idx[k];ni^=nmap[k];}
     U nd=n^ni;
     // product coordinates 216 bits; put key extra coordinates into separate combined array by folding n discrepancy into a vector<5>
     // 40 spare bits enough: 5 xi + 6 raw + 18 difference = 29.
     z[3]|=(nx>>18)<<24;for(size_t i=0;i<chk.size();i++)if(dot(er,chk[i]))z[3]|=1ull<<(29+i);
     z[3]|=nd<<35;
     groups[z].push_back(nn);actual[z].push_back({nn,path(x)});actualprod[z].push_back({nn,path(x),left,x});
   }
   map<V,vector<U>> gs;
   for(auto&[z,ns]:groups){Lin L(rta);auto & g=gs[z];for(U n:ns)L.add(n);for(U n:L.b)if(n)g.push_back(n);}
   vector<V> nonzero;for(auto &[z,ns]:gs)if(!zero(z))nonzero.push_back(z);
   Bbig others[8];for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(q!=p)for(auto x:Zp[q].b)others[p].add(x);
   // A flag depends only on N and on the nonzero class of N1 mod N.
   auto lead=[&](int a,int N,int M){
      int a0=a&7,a1=a>>3;
      for(int p:{N,M}){int c=dot(p,a0)|(dot(p,a1)<<1);if(c)return c;}
      assert(!cross(a0,a1));return int(bool(a0))|(int(bool(a1))<<1);
   };
   vector<pair<int,int>> flags;
   for(int N=1;N<8;N++)for(int M=1;M<8;M++)if(M!=N&&M<(M^N))flags.push_back({N,M});
   assert(flags.size()==21);
   vector<array<Bbig,3>> Yflags(flags.size());
   for(int i=0;i<21;i++){
      auto [N,M]=flags[i];
      for(auto &[a,bs]:Ky)for(U b:bs)Yflags[i][lead(a,N,M)-1].add(tensor(a,swaprows(b)));
   }
   auto red_all=[&](const Bbig& S,V x){
       for(int k=255;k>=0;k--) if((x[k/64]>>(k%64)&1)&&!zero(S.b[k]))x=xorv(x,S.b[k]);
       return x;
   };
   auto inter_coeff=[&](const Bbig& B,const vector<V>& TGT){
       // Eliminate residual target vectors; retain their coefficient bits.
       array<V,256> piv{};array<U,256> coeff{};vector<U> rel;
       for(int j=0;j<int(TGT.size());j++){
          V x=red_all(B,TGT[j]);U y=1ull<<j;
          for(int k=255;k>=0;k--)if(x[k/64]>>(k%64)&1){
              if(zero(piv[k])){piv[k]=x;coeff[k]=y;break;}
              x=xorv(x,piv[k]);y^=coeff[k];
          }
          if(zero(x))rel.push_back(y);
       }
       return rel;
   };

   int flagchecks=0,flagfailed=0,flagrelaxed=0,pointpasses=0,flagpasses=0;
   auto tryspace=[&](const vector<V>& S){
    Lin L(18);vector<V> zs{V{}};for(V x:S){int n=zs.size();for(int i=0;i<n;i++)zs.push_back(xorv(zs[i],x));}
    Lin J(rta+u);Lin labels(u);
    for(size_t i=0;i<zs.size();i++){auto it=gs.find(zs[i]);if(it!=gs.end()){labels.add(i);// actual augmented rows only
       for(U n:groups[zs[i]])J.add(n|(U(i)<<rta));}}
    if(rta+u-int(J.ker().size())-(u-int(labels.ker().size()))<rta)return false;
    
    struct Cand {U n;V v;vector<pair<int,V>> products;};
    vector<Cand> cand;set<pair<U,V>> dedup;
    for(int i=0;i<(int)zs.size();i++){auto it=actual.find(zs[i]);if(it!=actual.end())for(auto [n,v]:it->second)dedup.insert({n|(U(i)<<rta),v});}
    map<pair<U,V>,vector<pair<int,V>>> prodmap;
    for(int i=0;i<(int)zs.size();i++){auto it=actualprod.find(zs[i]);if(it!=actualprod.end())for(auto [n,v,left,x]:it->second)prodmap[{n|(U(i)<<rta),v}].push_back({left,x});}
    for(auto [n,v]:dedup)cand.push_back({n,v,prodmap[{n,v}]});
    using Mask=vector<U>;int nw=(cand.size()+63)/64;
    auto rankmask=[&](const Mask& m){Lin L(rta+u),K(u);for(int j=0;j<(int)cand.size();j++)if(m[j/64]>>(j%64)&1){L.add(cand[j].n);K.add(cand[j].n>>rta);}return rta+u-int(L.ker().size())-(u-int(K.ker().size()));};

    auto flag_mask=[&](const Mask& m){
      flagchecks++;
      Lin bv(rta+u),kv(u);
      for(int j=0;j<(int)cand.size();j++)if(m[j/64]>>(j%64)&1){bv.add(cand[j].n);kv.add(cand[j].n>>rta);}
      int dk=u-kv.ker().size(),rcombined=rta+u-bv.ker().size();
      if(rcombined-dk<rta)return false;
      int need=max(0,2-(19+u-rcombined));
      for(int i=0;i<21;i++){
        auto [N,M]=flags[i];array<Bbig,3> B=Yflags[i];
        for(int j=0;j<(int)cand.size();j++)if(m[j/64]>>(j%64)&1)
          for(auto [a,x]:cand[j].products){int c=lead(a,N,M)-1;x[3]|=(cand[j].n>>rta)<<24;B[c].add(x);}
        vector<V> tgt;vector<U> labs;int p0=0,p1=0;
        for(int p=1;p<8;p++)if(!dot(N,p)){if(!p0)p0=p;else if(!p1)p1=p;}
        for(int p:{p0,p1})for(U x:X){
          V w=xorv(tensor(p,x),tensor(p<<3,x<<18));tgt.push_back(w);
          V z=reduce(Q,w);U label=0;
          for(int k=215;k>=0;k--)if(z[k/64]>>(k%64)&1){assert(!zero(TA.b[k]));z=xorv(z,TA.b[k]);label^=idx[k];}
          assert(zero(z));labs.push_back(label);
        }
        Lin L(28),proj(rta);
        for(int c=0;c<3;c++)for(U x:inter_coeff(B[c],tgt)){
           L.add(x);U y=0;for(int j=0;j<28;j++)if(x>>j&1)y^=labs[j];proj.add(y);
        }
        if(28-int(L.ker().size())<2 || rta-int(proj.ker().size())<need){flagfailed++;return false;}
      }
      return true;
    };
    struct Point {vector<V> keys;vector<vector<U>> nr;vector<Mask> mk;vector<U> cur;int dep=0;int cost=0;vector<pair<Mask,int>> opts;};
    Point P[8];vector<int> costs;int lower=0;
    for(int p=1;p<8;p++){
      map<V,vector<int>> keyrows;
      for(int j=0;j<(int)cand.size();j++){V v=reduce(others[p],cand[j].v);v[2]|=((cand[j].n>>rta)<<34);keyrows[v].push_back(j);}
      auto& pp=P[p];for(auto &[v,ids]:keyrows){pp.keys.push_back(v);Lin bb(rta+u);Mask m(nw);for(int j:ids){bb.add(cand[j].n);m[j/64]|=1ull<<(j%64);}vector<U> rr;for(U n:bb.b)if(n)rr.push_back(n);pp.nr.push_back(rr);pp.mk.push_back(m);}
      if(pp.keys.size()>=64){cout<<"LARGE POINT: relaxed"<<endl;flagrelaxed++;return true;}int nk=pp.keys.size();
      auto nrank=[&](U mask){Lin L(rta+u),K(u);for(int j=0;j<nk;j++)if(mask>>j&1)for(U n:pp.nr[j]){L.add(n);K.add(n>>rta);}return rta+u-int(L.ker().size())-(u-int(K.ker().size()));};
      U full=(1ull<<nk)-1,forced=0;for(int j=0;j<nk;j++)if(nrank(full^(1ull<<j))<rta)forced|=1ull<<j;
      Bbig basis;for(int j=0;j<nk;j++)if(forced>>j&1)basis.add(pp.keys[j]);
      auto closure=[&](Bbig& B){U m=0;for(int j=0;j<nk;j++)if(B.has(pp.keys[j]))m|=1ull<<j;return m;};
      pp.cur={closure(basis)};
      for(pp.dep=basis.rk;pp.dep<=8;pp.dep++){
        if(any_of(pp.cur.begin(),pp.cur.end(),[&](U m){return nrank(m)>=rta;}))break;
        set<U> next;
        for(U m:pp.cur){Bbig b;for(int j=0;j<nk;j++)if(m>>j&1)b.add(pp.keys[j]);assert(b.rk==pp.dep);for(int j=0;j<nk;j++)if(!(m>>j&1)){Bbig bb=b;bb.add(pp.keys[j]);next.insert(closure(bb));}}
        if(next.size()>200000){cout<<"LARGE BFS: relaxed"<<endl;flagrelaxed++;return true;}pp.cur.assign(next.begin(),next.end());
        if(pp.cur.empty())return false;
      }
      if(pp.dep>8)return false;
      pp.cost=max(0,pp.dep-u);costs.push_back(pp.cost);lower+=pp.cost;
    }
    int over=0;for(int p=1;p<8;p++)over+=max(0,P[p].cost-int(wp[p].size()));
    cout<<"MIN "<<u<<" "<<l<<" "<<lower;for(int c:costs)cout<<" "<<c;cout<<endl;

    if(max(lower,23+over)>27-u)return false;
    pointpasses++;
    // A real local subspace has cost at most both total budget less other minima
    // and the full local pure capacity plus all extra blocks.
    for(int p=1;p<8;p++){
      auto& pp=P[p];int nk=pp.keys.size();
      int cap=min(27-(lower-pp.cost),int(wp[p].size())+4);
      // dim local rows-key <= h_p+u; h_p<=wp[p]+(4-u).
      // Also total excess above pure capacity ≤4-u.
      int otherover=over-max(0,pp.cost-int(wp[p].size())); 
      cap=min(cap,int(wp[p].size())+4-otherover);
      vector<U> cur=pp.cur;int dep=pp.dep;
      auto closure=[&](Bbig& B){U m=0;for(int j=0;j<nk;j++)if(B.has(pp.keys[j]))m|=1ull<<j;return m;};
      while(dep<cap){
        set<U> next;
        for(U m:cur){Bbig b;for(int j=0;j<nk;j++)if(m>>j&1)b.add(pp.keys[j]);assert(b.rk==dep);
          for(int j=0;j<nk;j++)if(!(m>>j&1)){Bbig bb=b;bb.add(pp.keys[j]);next.insert(closure(bb));}
        }
        if(next.empty())break; // full local spans already reached
        if(next.size()>200000){flagrelaxed++;cur.clear();break;}
        cur.assign(next.begin(),next.end());dep++;
      }
      if(cur.empty())continue; // conservative cap
      bool found=false;
      for(U k:cur){
        Mask m(nw);for(int j=0;j<nk;j++)if(k>>j&1)for(int w=0;w<nw;w++)m[w]|=pp.mk[j][w];
        if(rankmask(m)>=rta&&flag_mask(m)){found=true;break;}
      }
      if(!found)return false;
    }
    flagpasses++;
    return true;

   };
   bool pass=tryspace({});
   // Enumerate all dim<=u possible subspaces generated by group keys.
   for(size_t i=0;i<nonzero.size()&&!pass;i++){
    V a=nonzero[i];if(tryspace({a})){pass=true;break;}
    if(u>=2)for(size_t j=i+1;j<nonzero.size()&&!pass;j++){
      V b=nonzero[j];if(tryspace({a,b})){pass=true;break;}
      if(u==3)for(size_t k=j+1;k<nonzero.size()&&!pass;k++){V c=nonzero[k];if(c==xorv(a,b))continue;if(tryspace({a,b,c})){pass=true;break;}}
    }
   }
   cout<<"FLAGP ";for(U t:T)cout<<t<<" ";cout<<"u "<<u<<" checks "<<flagchecks<<" failed "<<flagfailed<<" relaxed "<<flagrelaxed<<" pointpasses "<<pointpasses<<" flagpasses "<<flagpasses<<"\n";
   hist[{side,l,int(nonzero.size()),pass}]++;
   if(pass){ok[side]=true;break;} // one necessary-compatible block enough to keep model
  }
  cout<<"T";for(auto t:T)cout<<" "<<t;cout<<" B "<<pureT.rk<<" l "<<l<<" ok "<<ok[0]<<ok[1]<<ok[2]<<endl;
  for(int i=0;i<3;i++)counts[i]+=ok[i];if(ok[0]||ok[1]||ok[2]){for(auto t:T)out<<t<<" ";out<<ok[0]<<" "<<ok[1]<<" "<<ok[2]<<"\n";}total++;
 }
 cout<<"u1-only summary "<<total<<" "<<counts[0]<<"\n";
 for(auto [a,b]:hist){for(int x:a)cout<<x<<" ";cout<<": "<<b<<"\n";}
}
