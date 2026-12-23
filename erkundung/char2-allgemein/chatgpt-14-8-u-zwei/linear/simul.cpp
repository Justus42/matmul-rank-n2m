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

 ifstream f("one.txt");ofstream out("one-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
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
  Bbig Ypure; vector<pair<int,vector<U>>> Omega; map<int,vector<U>> Ky; vector<U> wp[8];
  for(int a=1;a<64;a++){Lin L(36);for(U x:pre[a])L.add(x);for(U t:T){L.add(t);L.add(t<<18);}auto K=L.ker();
   if(cross(a&7,a>>3))Omega.push_back({a,K});
   else{Ky[a]=K;int p=(a&7)?(a&7):(a>>3);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);L.add(z);L.add(z<<18);}
    for(U b:L.ker())Ypure.add(tensor(a,swaprows(b)));
   }
  }
  auto expand=[&](const vector<U>& K){vector<U> r{0};for(U b:K){int z=r.size();for(int i=0;i<z;i++)r.push_back(r[i]^b);}return r;};
  set<V> singles;map<tuple<int,V,V>,pair<V,V>> triples;Bbig pureT;
  for(int p=1;p<8;p++){
    auto all=expand(Ky[p|(p<<3)]);Lin pure(18);for(U t:T)pure.add(t);
    for(int g=0;g<6;g++)for(int l=0;l<3;l++){U z=0;for(int i=0;i<3;i++)if(cross(p,1<<i)>>l&1)z|=1ull<<(6*i+g);pure.add(z);}
    auto ts=expand(pure.ker());wp[p]=pure.ker();for(U t:wp[p])pureT.add(xorv(tensor(p,t),tensor(p<<3,t<<18)));
    for(U b:all)if(b){for(int a:{p,p<<3,p|(p<<3)})singles.insert(reduce(Ypure,tensor(a,swaprows(b))));
      for(U t:ts)if(t){U b1=b^(t<<18),b2=b^t;if(!b1||!b2)continue;
        V v1=reduce(Ypure,tensor(p,swaprows(b1))),v2=reduce(Ypure,tensor(p<<3,swaprows(b2)));
        triples[{p,v1,v2}]={tensor(p,swaprows(b1)),tensor(p<<3,swaprows(b2))};}
    }
  }
  assert(pureT.rk>=24);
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
  Lin NN(18);for(auto row:rows)NN.add(row.n&((1<<18)-1));assert(18-int(NN.ker().size())==l);
  // All choices are in quotient by full pure Y and actual additional block(s).
  struct Block{int p;vector<V> paths,products;};
  vector<Block> choices[3];for(V x:singles)choices[0].push_back({0,{},{x}});for(auto [key,ab]:triples){auto [p,x,y]=key;choices[1].push_back({p,{path(ab.first),path(ab.second)},{x,y}});}choices[2].push_back({0,{},{}});
  bool ok[3]={};int ns=0,nt=0;
  for(int side=0;side<3;side++)for(auto bl:choices[side]){auto addY=bl.products;
   int u=side==2?3:2;
   Lin ER(6);for(V x:addY)ER.add(errorprod(x));auto chk=ER.ker();
   if(u==2 && chk.size()==6)continue; // K1 must not be supported on Omega, j(U)=0
   if(u==2 && chk.size()!=size_t(side==0?5:4))continue; // true singleton/triple nonpure has rank 1/2

   Bbig Eval;
   auto addEval=[&](V v){U x[3]={};for(int c=0;c<3;c++)for(int j=0;j<54;j++){int k=54*c+j;if(v[k/64]>>(k%64)&1)x[c]|=1ull<<j;} U a=x[0]^x[1],b=x[0]^x[2];auto pack=[](U a,U b){return V{a|(b<<54),b>>10,0,0};};Eval.add(pack(a,b));Eval.add(pack(b,a^b));};
   for(int p=1;p<8;p++)for(U y:wp[p])addEval(purepath(p,y,0));
   for(V x:addY)addEval(path(x));
   if(Eval.rk<2*(27-u))continue;
   Bbig Q=Ypure;for(V x:addY)Q.add(x);
   Bbig extra;for(V x:extra0)extra.add(reduce(Q,x));
   int wr=extra.rk;if(wr>18-l)continue;
   for(V x:extra.b)if(!zero(x))Q.add(x);
   array<V,18> F=F0;for(auto &x:F)x=reduce(Q,x);
   // store z and polynomial xi together in 256-bit vector; bits 216..220 unused in products.
   map<V,vector<U>> groups;map<V,vector<pair<V,U>>> grouppath;
   for(auto [x,nx,er]:rows){
    U n=nx&((1<<18)-1);V z=reduce(Q,x);U r=n;
    while(r){int k=63-__builtin_clzll(r);if(!A.b[k])break;r^=A.b[k];z=xorv(z,F[k]);}
    if(r)continue; // actual normal row must belong to im L^T if rank N=l; see proof
    z[3]|=(nx>>18)<<24;for(size_t i=0;i<chk.size();i++)if(dot(er,chk[i]))z[3]|=1ull<<(29+i);
    groups[z].push_back(n);grouppath[z].push_back({path(x),n});
   }
   map<V,vector<U>> gs;
   for(auto&[z,ns]:groups){Lin L(18);auto & g=gs[z];for(U n:ns)L.add(n);for(U n:L.b)if(n)g.push_back(n);}
   vector<V> nonzero;for(auto &[z,ns]:gs)if(!zero(z))nonzero.push_back(z);
   auto tryspace=[&](const vector<V>& S){
    Lin L(18);vector<V> zs{V{}};for(V x:S){int n=zs.size();for(int i=0;i<n;i++)zs.push_back(xorv(zs[i],x));}
    Lin J(21);Lin labels(3);
    for(size_t i=0;i<zs.size();i++){auto it=gs.find(zs[i]);if(it!=gs.end()){labels.add(i);// actual augmented rows only
       for(U n:groups[zs[i]])J.add(n|(U(i)<<18));}}

    if(21-int(J.ker().size())-(3-int(labels.ker().size()))<l)return false;
    if(side!=1)return true;
    // necessary local rank test; all other points relaxed to full spaces.
    struct Cand{V p;U n;int id;};vector<Cand> cand;
    for(int id=0;id<(int)zs.size();id++){for(auto [p,n]:grouppath[zs[id]])cand.push_back({p,n,id});}
    cout<<"Coarse triple point "<<bl.p<<" keys "<<zs.size()<<" cand "<<cand.size()<<endl;
    if(S.size()!=2 || 3-int(labels.ker().size())!=2)return true; // no complete reference normalization asserted
    
    using Mask=array<U,8>;assert(cand.size()<=512);
    auto rankmask=[&](Mask m){Lin J(20);for(size_t i=0;i<cand.size();i++)if(m[i/64]>>(i%64)&1)J.add(cand[i].n|(U(cand[i].id)<<18));return 20-int(J.ker().size());};
    auto subset=[](Mask a,Mask b){for(int i=0;i<8;i++)if(a[i]&~b[i])return false;return true;};
    struct Choice {Mask ms;int cost;U cap;};
    auto ins=[&](vector<Choice>& dst,Choice a){for(auto b:dst)if(a.cost==b.cost&&!(b.cap&~a.cap)&&subset(a.ms,b.ms))return;
     dst.erase(remove_if(dst.begin(),dst.end(),[&](Choice b){return a.cost==b.cost&&!(a.cap&~b.cap)&&subset(b.ms,a.ms);}),dst.end());dst.push_back(a);};
    vector<Choice> choices[8];
    U common=~0ull;vector<int> plabels[8];
    for(int p=1;p<8;p++){U M=0;for(U y:expand(wp[p])){int l=(y>>(6*__builtin_ctz(p)))&63;plabels[p].push_back(l);M|=1ull<<l;}common&=M;}
    // At every point build quotient by all OTHER pure paths and all other fixed block paths.
    for(int p: {6,1,2,3,4,5,7}){
      int d=wp[p].size();Bbig Z;
      for(int q=1;q<=7;q++)if(q!=p)for(U y:wp[q])for(int c=0;c<3;c++)Z.add(purepath(q,y,c));
      if(bl.p!=p)for(V v:bl.paths)Z.add(v);
      vector<V> pp[3];for(int c=0;c<3;c++)for(U y:expand(wp[p]))pp[c].push_back(reduce(Z,purepath(p,y,c)));
      vector<vector<V>> own;
      U t0=0;int tindex=0;
      if(bl.p==p){assert(bl.paths.size()==2);int i=__builtin_ctz(p);V a=bl.paths[0],b=bl.paths[1];for(int j=0;j<18;j++){int k0=18*i+j,k1=54+18*i+j,k2=108+18*i+j;int bit=((a[k0/64]>>(k0%64))^(b[k1/64]>>(k1%64))^(a[k2/64]>>(k2%64)))&1;t0|=U(bit)<<j;}
       auto ts=expand(wp[p]);tindex=find(ts.begin(),ts.end(),t0)-ts.begin();assert(tindex>0&&tindex<(1<<d));}
      // Encode local quotient; entire projected candidate paths reduced into small coordinates plus external residual.
      int n=0;Bbig Jan;array<int,216>tag{};
      auto enc=[&](V x){int k=0;for(int i=161;i>=0;i--)if(x[i/64]>>(i%64)&1)if(!zero(Jan.b[i])){x=xorv(x,Jan.b[i]);k^=tag[i];}return make_pair(x,k);};
      auto intern=[&](V a){auto [rem,k]=enc(a);if(!zero(rem)){int i=161;while(!(rem[i/64]>>(i%64)&1))i--;Jan.b[i]=rem;tag[i]=1<<n;k^=1<<n;n++;}return k;};
      vector<int> pc[3];for(int c=0;c<3;c++)for(V x:pp[c])pc[c].push_back(intern(x));
      int a0=0,b0=0;if(bl.p==p){a0=intern(reduce(Z,bl.paths[0]));b0=intern(reduce(Z,bl.paths[1]));}
      vector<pair<V,int>> cc;for(auto a:cand)cc.push_back(enc(reduce(Z,a.p)));
      // enumerate local subspaces including all triple shifts, modulo the other-point hull.
      auto sumspace=[](int a,int b){int r=0;for(int i=0;i<16;i++)if(a>>i&1)for(int j=0;j<16;j++)if(b>>j&1)r|=1<<(i^j);return r;};
      auto add=[](vector<int>& b,int v){while(v){int t=31-__builtin_clz(v);if(b[t])v^=b[t];else{b[t]=v;break;}}};
      set<tuple<vector<int>,int,U>> test;
      int budget=d-(bl.p==p);for(auto [x,dx]:subs[d])for(auto [y,dy]:subs[d]){if(dx+dy>budget||(x&y)!=1)continue;int xy=sumspace(x,y);
       for(auto [z,dz]:subs[d]){if(dx+dy+dz>budget||(xy&z)!=1)continue;int gs=sumspace(xy,z);
        vector<int> B(n);for(int j=0;j<(1<<d);j++){if(x>>j&1)add(B,pc[0][j]);if(y>>j&1)add(B,pc[1][j]);if(z>>j&1)add(B,pc[2][j]);}
        auto put=[&](vector<int> b,int ts){for(int j=0;j<n;j++)if(b[j])for(int k=j+1;k<n;k++)if(b[k]>>j&1)b[k]^=b[j];U cap=0;for(int a=0;a<(1<<d);a++)if(ts>>a&1)cap|=1ull<<plabels[p][a];test.insert({b,dx+dy+dz,cap&common});};
        if(bl.p!=p)put(B,gs);else for(int a=0;a<(1<<d);a++)for(int b=0;b<(1<<d);b++)for(int w=0;w<(1<<d);w++){int t=tindex^a^b^w;if(!t||(gs>>t&1))continue;auto D=B;add(D,a0^pc[0][a]^pc[2][w]);add(D,b0^pc[1][b]^pc[2][w]);put(D,sumspace(gs,1|(1<<t)));}
       }
      }
      bool pointok=false;long tested=0;
      for(auto [B,cost,cap]:test){
        auto red=[&](int v){for(int i=n-1;i>=0;i--)if((v>>i&1)&&B[i])v^=B[i];return v;};
        using Key=pair<V,int>;map<Key,vector<U>> gr[4];
        for(int i=0;i<(int)cand.size();i++){auto [v,k]=cc[i];gr[cand[i].id][{v,red(k)}].push_back(i);}
        // rank of normal+2 label rows must be 20. group zero is restricted to zero.
        Mask A0{};auto it=gr[0].find({V{},0});if(it!=gr[0].end())for(U x:it->second)A0[x/64]|=1ull<<(x%64);
        auto testpair=[&](int i,int j,int k){for(auto &[a,va]:gr[i])for(auto &[b,vb]:gr[j]){
          Key c={xorv(a.first,b.first),a.second^b.second};Mask L=A0;for(U x:va)L[x/64]|=1ull<<(x%64);for(U x:vb)L[x/64]|=1ull<<(x%64);
          auto it=gr[k].find(c);if(it!=gr[k].end())for(U x:it->second)L[x/64]|=1ull<<(x%64);
          if(rankmask(L)>=l+2){pointok=true;ins(choices[p],{L,cost,cap});}
        };};
        tested++;testpair(1,2,3);testpair(1,3,2);testpair(2,3,1);
      }
      cout<<"Local "<<p<<" spaces "<<test.size()<<" tried "<<tested<<" pass "<<pointok<<" choices "<<choices[p].size()<<endl;
      if(!pointok)return false;
    }

    vector<Choice> cur(1);cur[0].ms.fill(~0ull);cur[0].cap=common;cur[0].cost=0;
    vector<int> order{1,2,3,4,5,6,7};sort(order.begin(),order.end(),[&](int a,int b){return choices[a].size()<choices[b].size();});
    int maxrest=0;for(int p:order)maxrest+=wp[p].size()-(p==bl.p);
    for(int p:order){maxrest-=wp[p].size()-(p==bl.p);vector<Choice> next;for(auto a:cur)for(auto b:choices[p]){int cost=a.cost+b.cost;if(cost>23||cost+maxrest<23)continue;Mask m;for(int k=0;k<8;k++)m[k]=a.ms[k]&b.ms[k];if(rankmask(m)>=l+2)ins(next,{m,cost,a.cap&b.cap});}
    cur=move(next);cout<<"combine "<<p<<" "<<cur.size()<<endl;if(cur.empty())return false;}
    int survivors=0;for(auto a:cur)if(a.cost==23&&a.cap==1)survivors++;cout<<"simultaneous survivors "<<survivors<<endl;
    return survivors>0;
   };
   bool pass=tryspace({});
   // Enumerate all dim<=u possible subspaces generated by group keys.
   for(size_t i=0;i<nonzero.size()&&!pass;i++){
    V a=nonzero[i];if(tryspace({a})){pass=true;break;}
    for(size_t j=i+1;j<nonzero.size()&&!pass;j++){
      V b=nonzero[j];if(tryspace({a,b})){pass=true;break;}
      if(u==3)for(size_t k=j+1;k<nonzero.size()&&!pass;k++){V c=nonzero[k];if(c==xorv(a,b))continue;if(tryspace({a,b,c})){pass=true;break;}}
    }
   }
   hist[{side,l,int(nonzero.size()),pass}]++;
   if(pass){ok[side]=true;cout<<"PASS side "<<side<<" block ";for(V w:addY){for(U a:w)cout<<a<<",";cout<<" ";}cout<<"\n";} // all
  }
  cout<<"T";for(auto t:T)cout<<" "<<t;cout<<" B "<<pureT.rk<<" l "<<l<<" ok "<<ok[0]<<ok[1]<<ok[2]<<endl;
  for(int i=0;i<3;i++)counts[i]+=ok[i];if(ok[0]||ok[1]||ok[2]){for(auto t:T)out<<t<<" ";out<<ok[0]<<" "<<ok[1]<<" "<<ok[2]<<"\n";}total++;
 }
 cout<<"summary "<<total<<" "<<counts[0]<<" "<<counts[1]<<" "<<counts[2]<<"\n";
 for(auto [a,b]:hist){for(int x:a)cout<<x<<" ";cout<<": "<<b<<"\n";}
}
