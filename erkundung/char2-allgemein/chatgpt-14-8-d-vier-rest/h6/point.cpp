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

 ifstream f("point-input.txt");ofstream out("point-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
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
  Bbig Ypure,Yall; vector<pair<int,vector<U>>> Omega; map<int,vector<U>> Ky; vector<U> wp[8];
  for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}auto K=L.ker();
   if(cross(a&7,a>>3))Omega.push_back({a,K});
   else{Ky[a]=K;for(U b:K)Yall.add(tensor(a,swaprows(b)));int p=(a&7)?(a&7):(a>>3);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);L.add(z);L.add(z<<18);}
    for(U b:L.ker())Ypure.add(tensor(a,swaprows(b)));
   }
  }
  auto expand=[&](const vector<U>& K){vector<U> r{0};for(U b:K){int z=r.size();for(int i=0;i<z;i++)r.push_back(r[i]^b);}return r;};
  set<pair<int,V>> singles;map<tuple<int,V,V>,pair<V,V>> triples;Bbig pureT;
  for(int p=1;p<8;p++){
    auto all=expand(Ky[p|(p<<3)]);Lin pure(18);for(U t:T)pure.add(t);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);pure.add(z);}
    auto ts=expand(pure.ker());wp[p]=pure.ker();for(U t:wp[p])pureT.add(xorv(tensor(p,t),tensor(p<<3,t<<18)));
    for(U b:all)if(b){
      for(U t:ts)if(t){U b1=b^(t<<18),b2=b^t;if(!b1||!b2)continue;
        V v1=reduce(Ypure,tensor(p,swaprows(b1))),v2=reduce(Ypure,tensor(p<<3,swaprows(b2)));
        triples[{p,v1,v2}]={tensor(p,swaprows(b1)),tensor(p<<3,swaprows(b2))};}
    }
  }
  for(auto [a,K]:Ky)for(U b:expand(K))if(b)singles.insert({(a&7)?a&7:a>>3,reduce(Ypure,tensor(a,swaprows(b)))});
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
  struct Row{V prod;U n;int er;};vector<Row> rows;
  for(auto [a,K]:Omega)for(U b:expand(K))if(b){U n=normal(a,b);assert(rawerr(a,b)==errorprod(tensor(a,swaprows(b))));rows.push_back({tensor(a,swaprows(b)),n,rawerr(a,b)});}
  Lin NN(18);for(auto row:rows)NN.add(row.n&((1<<18)-1));if(18-int(NN.ker().size())<l)continue;
  // All choices are in quotient by full pure Y and actual additional block(s).
  struct Block{int p; vector<V>prod,paths;};vector<Block> choices[2];for(auto [p,x]:singles)choices[0].push_back({p,{x},{path(x)}});for(auto [key,ab]:triples){auto [p,x,y]=key;choices[1].push_back({p,{x,y},{path(ab.first),path(ab.second)}});}
  bool ok[3]={};int ns=0,nt=0;
  for(int side=0;side<2;side++)for(auto bl:choices[side]){auto addY=bl.prod;
   int u=3;
   Lin ER(6);for(V x:addY)ER.add(errorprod(x));auto chk=ER.ker();
   if(chk.size()!=size_t(side==0?5:4))continue; // K1 must not be supported on Omega, j(U)=0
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
   assert(rta==42-pureT.rk);
   map<V,vector<U>> groups;map<V,vector<pair<U,V>>> actual;
   for(auto [x,nx,er]:rows){
     U n=nx&((1<<18)-1),nn=0;V z=reduce(Q,x);U ni=0;
     for(int k=215;k>=0;k--)if((z[k/64]>>(k%64)&1)&&!zero(TA.b[k])){z=xorv(z,TA.b[k]);nn^=idx[k];ni^=nmap[k];}
     U nd=n^ni;
     // product coordinates 216 bits; put key extra coordinates into separate combined array by folding n discrepancy into a vector<5>
     // 40 spare bits enough: 5 xi + 6 raw + 18 difference = 29.
     z[3]|=(nx>>18)<<24;for(size_t i=0;i<chk.size();i++)if(dot(er,chk[i]))z[3]|=1ull<<(29+i);
     z[3]|=nd<<35;
     groups[z].push_back(nn);actual[z].push_back({nn,path(x)});
   }
   map<V,vector<U>> gs;
   for(auto&[z,ns]:groups){Lin L(rta);auto & g=gs[z];for(U n:ns)L.add(n);for(U n:L.b)if(n)g.push_back(n);}
   vector<V> nonzero;for(auto &[z,ns]:gs)if(!zero(z))nonzero.push_back(z);
   Bbig others[8];for(int p=1;p<8;p++){
     for(int q=1;q<8;q++)if(q!=p)for(U y:wp[q])for(int c=0;c<3;c++)others[p].add(purepath(q,y,c));
     if(bl.p!=p)for(V v:bl.paths)others[p].add(v);
   }
   auto tryspace=[&](const vector<V>& S){
    Lin L(18);vector<V> zs{V{}};for(V x:S){int n=zs.size();for(int i=0;i<n;i++)zs.push_back(xorv(zs[i],x));}
    Lin J(rta+u);Lin labels(u);
    for(size_t i=0;i<zs.size();i++){auto it=gs.find(zs[i]);if(it!=gs.end()){labels.add(i);// actual augmented rows only
       for(U n:groups[zs[i]])J.add(n|(U(i)<<rta));}}
    if(rta+u-int(J.ker().size())-(u-int(labels.ker().size()))<rta)return false;
   int dimK=u-int(labels.ker().size());
   cout<<"KEYSPACE "<<bl.p<<" "<<S.size()<<" actualdim "<<dimK<<endl;
   struct Cand{U n;V v;};vector<Cand> cand;set<pair<U,V>> dedup;
   for(int i=0;i<(int)zs.size();i++){auto it=actual.find(zs[i]);if(it!=actual.end())for(auto [n,v]:it->second)dedup.insert({n|(U(i)<<rta),v});}
   for(auto [n,v]:dedup)cand.push_back({n,v});
   int low=0,over=0;
   vector<int> order{bl.p};for(int p=1;p<=7;p++)if(p!=bl.p)order.push_back(p);for(int p:order){
     // independent point relaxation: omit all other full pure paths; omit block only if at other point.
     map<V,vector<U>> keyrows;
     for(auto c:cand){V v=reduce(others[p],c.v);v[2]|=(c.n>>rta)<<34;keyrows[v].push_back(c.n);}
     if(keyrows.size()>=64){cout<<"LARGE key count "<<p<<" "<<keyrows.size()<<endl;return true;}
     vector<V> keys;vector<vector<U>> nr;for(auto [v,ns]:keyrows){keys.push_back(v);Lin L(rta+u);for(U n:ns)L.add(n);vector<U> r;for(U n:L.b)if(n)r.push_back(n);nr.push_back(r);}
     int nk=keys.size();auto nrank=[&](U mask){Lin L(rta+u),K(u);for(int j=0;j<nk;j++)if(mask>>j&1)for(U n:nr[j]){L.add(n);K.add(n>>rta);}return rta+u-int(L.ker().size())-(u-int(K.ker().size()));};
     U full=(1ull<<nk)-1,forced=0;for(int j=0;j<nk;j++)if(nrank(full^(1ull<<j))<rta)forced|=1ull<<j;
     Bbig basis;for(int j=0;j<nk;j++)if(forced>>j&1)basis.add(keys[j]);auto closure=[&](Bbig& B){U m=0;for(int j=0;j<nk;j++)if(B.has(keys[j]))m|=1ull<<j;return m;};
     vector<U> cur{closure(basis)};int dep=basis.rk,cap=wp[p].size()+(p==bl.p)+u;
     for(;dep<=cap;dep++){if(any_of(cur.begin(),cur.end(),[&](U m){return nrank(m)>=rta;}))break;
       set<U> next;for(U m:cur){Bbig b;for(int j=0;j<nk;j++)if(m>>j&1)b.add(keys[j]);assert(b.rk==dep);for(int j=0;j<nk;j++)if(!(m>>j&1)){Bbig bb=b;bb.add(keys[j]);next.insert(closure(bb));}}if(next.size()>200000){cout<<"LARGE BFS "<<p<<endl;return true;}cur.assign(next.begin(),next.end());if(cur.empty())return false;}
     cout<<"PRICE "<<p<<" d "<<wp[p].size()<<" min "<<dep<<" cap "<<cap<<endl;
     if(dep>cap)return false;int cost=max(0,dep-u);low+=cost;over+=max(0,cost-(p==bl.p)-int(wp[p].size()));
   }
   cout<<"LOW "<<low<<" over "<<over<<endl;return low<=24 && over==0;
   };
   Lin Test(rta);for(auto &[z,ns]:gs)for(U n:ns)Test.add(n);if(int(Test.ker().size())) continue;
   bool pass=tryspace({});
   // Enumerate all dim<=u possible subspaces generated by group keys.
   for(size_t i=0;i<nonzero.size()&&!pass;i++){
    V a=nonzero[i];if(tryspace({a})){pass=true;break;}
    if(u>=2)for(size_t j=i+1;j<nonzero.size()&&!pass;j++){
      V b=nonzero[j];if(tryspace({a,b})){pass=true;break;}
      if(u==3)for(size_t k=j+1;k<nonzero.size()&&!pass;k++){V c=nonzero[k];if(c==xorv(a,b))continue;if(tryspace({a,b,c})){pass=true;break;}}
    }
   }
   hist[{side,l,int(nonzero.size()),pass}]++;
   if(pass){ok[side]=true; cout<<"PASS_BLOCK "<<side<<" rta "<<rta<<" groups "<<nonzero.size()<<" Q ";for(auto x:addY)for(U a:x)cout<<a<<" ";cout<<endl;} // one necessary-compatible block enough to keep model
  }
  cout<<"T";for(auto t:T)cout<<" "<<t;cout<<" B "<<pureT.rk<<" Y "<<Yall.rk-Ypath.rk<<" l "<<l<<" ok "<<ok[0]<<ok[1]<<ok[2]<<endl;
  for(int i=0;i<3;i++)counts[i]+=ok[i];if(ok[0]||ok[1]||ok[2]){for(auto t:T)out<<t<<" ";out<<ok[0]<<" "<<ok[1]<<" "<<ok[2]<<"\n";}total++;
 }
 cout<<"summary "<<total<<" "<<counts[0]<<" "<<counts[1]<<" "<<counts[2]<<"\n";
 for(auto [a,b]:hist){for(int x:a)cout<<x<<" ";cout<<": "<<b<<"\n";}
}
