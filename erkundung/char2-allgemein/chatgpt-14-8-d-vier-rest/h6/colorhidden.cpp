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

 ifstream f("color-input.txt");ofstream out("colorhidden-rest.txt");set<array<U,4>> models;array<U,4>T;while(f>>T[0]>>T[1]>>T[2]>>T[3])models.insert(T);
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
   set<vector<V>> seen;auto tryspace=[&](const vector<V>& S){
    Lin L(18);vector<V> zs{V{}};for(V x:S){int n=zs.size();for(int i=0;i<n;i++)zs.push_back(xorv(zs[i],x));}
    vector<V> keycanon=zs;sort(keycanon.begin(),keycanon.end());if(!seen.insert(keycanon).second)return false;
    Lin J(rta+u);Lin labels(u);
    for(size_t i=0;i<zs.size();i++){auto it=gs.find(zs[i]);if(it!=gs.end()){labels.add(i);// actual augmented rows only
       for(U n:groups[zs[i]])J.add(n|(U(i)<<rta));}}
    if(rta+u-int(J.ker().size())-(u-int(labels.ker().size()))<rta)return false;
   int dimK=u-int(labels.ker().size());
   cout<<"KEYSPACE "<<bl.p<<" "<<S.size()<<" actualdim "<<dimK<<endl;
   struct Cand{U n;V v;};vector<Cand> cand;set<pair<U,V>> dedup;
   for(int i=0;i<(int)zs.size();i++){auto it=actual.find(zs[i]);if(it!=actual.end())for(auto [n,v]:it->second)dedup.insert({n|(U(i)<<rta),v});}
   // Choose any completion of the known key to a basis of U_r. Unknown coordinates may be 0 or 1 independently at candidate level.
   for(auto [n,v]:dedup)for(int extra=0;extra<(1<<(3-dimK));extra++)cand.push_back({n|(U(extra)<<(rta+dimK)),v});
   if(dimK!=int(S.size())){cout<<"KEY BASE mismatch relaxed"<<endl;return true;}
   // Local colored path spaces, jointly with the full 3-dimensional key. All candidates indexed once.
   using Mask=vector<U>;int nw=(cand.size()+63)/64;using Key=V;
   using Choice=tuple<Mask,int,U>;
   auto submask=[](const Mask&a,const Mask&b){for(size_t i=0;i<a.size();i++)if(a[i]&~b[i])return false;return true;};
   auto rankmask=[&](const Mask&m){Lin L(rta+u);for(int j=0;j<(int)cand.size();j++)if(m[j/64]>>(j%64)&1)L.add(cand[j].n);return rta+u-int(L.ker().size());};
   auto ins=[&](vector<Choice>& dst,Choice a){auto &[ms,cost,cap]=a;for(auto &[b,k,l]:dst)if(cost==k&&!(l&~cap)&&submask(ms,b))return;dst.erase(remove_if(dst.begin(),dst.end(),[&](const Choice&b){auto &[m,k,l]=b;return cost==k&&!(cap&~l)&&submask(m,ms);}),dst.end());dst.push_back(move(a));};
   vector<Choice> pchoices[8];U common=~0ull;vector<int> plabels[8];
   for(int p=1;p<8;p++){U M=0;for(U y:expand(wp[p])){int ll=(y>>(6*__builtin_ctz(p)))&63;plabels[p].push_back(ll);M|=1ull<<ll;}common&=M;}
   vector<int> order{bl.p};for(int p=1;p<=7;p++)if(p!=bl.p)order.push_back(p);
   for(int p:order){int d=wp[p].size();Bbig Z;for(int q=1;q<=7;q++)if(q!=p)for(U y:wp[q])for(int c=0;c<3;c++)Z.add(purepath(q,y,c));if(bl.p!=p)for(V v:bl.paths)Z.add(v);
     vector<V> pp[3];for(int c=0;c<3;c++)for(U y:expand(wp[p]))pp[c].push_back(reduce(Z,purepath(p,y,c)));
     U t0=0;int tindex=0;
     if(bl.p==p){assert(bl.paths.size()==2);int i=__builtin_ctz(p);V a=bl.paths[0],b=bl.paths[1];for(int j=0;j<18;j++){int k0=18*i+j,k1=54+18*i+j,k2=108+18*i+j;int bit=((a[k0/64]>>(k0%64))^(b[k1/64]>>(k1%64))^(a[k2/64]>>(k2%64)))&1;t0|=U(bit)<<j;}auto ts=expand(wp[p]);tindex=find(ts.begin(),ts.end(),t0)-ts.begin();assert(tindex>0&&tindex<(1<<d));}
     int n=0; Bbig Jan;array<int,216>tag{};
     auto enc=[&](V x){int k=0;for(int i=161;i>=0;i--)if(x[i/64]>>(i%64)&1)if(!zero(Jan.b[i])){x=xorv(x,Jan.b[i]);k^=tag[i];}return make_pair(x,k);};
     auto intern=[&](V a){auto [rem,k]=enc(a);if(!zero(rem)){int i=161;while(!(rem[i/64]>>(i%64)&1))i--;Jan.b[i]=rem;tag[i]=1<<n;k^=1<<n;n++;assert(n<30);}return k;};
     vector<int> pc[3];for(int c=0;c<3;c++)for(V x:pp[c])pc[c].push_back(intern(x));int a0=0,b0=0;if(bl.p==p){a0=intern(reduce(Z,bl.paths[0]));b0=intern(reduce(Z,bl.paths[1]));}
     vector<pair<V,int>> cc;for(auto a:cand)cc.push_back(enc(reduce(Z,a.v)));
     auto sumspace=[](int a,int b){int r=0;for(int i=0;i<16;i++)if(a>>i&1)for(int j=0;j<16;j++)if(b>>j&1)r|=1<<(i^j);return r;};
     auto add=[](vector<int>& b,int v){while(v){int t=31-__builtin_clz(v);if(b[t])v^=b[t];else{b[t]=v;break;}}};
     set<tuple<vector<int>,int,U>> test;int budget=d-(bl.p==p);
     for(auto [x,dx]:subs[d])for(auto [y,dy]:subs[d]){if(dx+dy>budget||(x&y)!=1)continue;int xy=sumspace(x,y);for(auto [z,dz]:subs[d]){if(dx+dy+dz>budget||(xy&z)!=1)continue;int gs=sumspace(xy,z);vector<int> BB(n);for(int j=0;j<(1<<d);j++){if(x>>j&1)add(BB,pc[0][j]);if(y>>j&1)add(BB,pc[1][j]);if(z>>j&1)add(BB,pc[2][j]);}
       auto put=[&](vector<int> b,int ts){for(int j=0;j<n;j++)if(b[j])for(int k=j+1;k<n;k++)if(b[k]>>j&1)b[k]^=b[j];U cap=0;for(int a=0;a<(1<<d);a++)if(ts>>a&1)cap|=1ull<<plabels[p][a];test.insert({b,dx+dy+dz,cap&common});};
       if(bl.p!=p)put(BB,gs);else for(int a=0;a<(1<<d);a++)for(int b=0;b<(1<<d);b++)for(int w=0;w<(1<<d);w++){int t=tindex^a^b^w;if(!t||(gs>>t&1))continue;auto D=BB;add(D,a0^pc[0][a]^pc[2][w]);add(D,b0^pc[1][b]^pc[2][w]);put(D,sumspace(gs,1|(1<<t)));}
     }}
     // rank >=21 after relaxation, actual 3 key dims. Try values for every independent triple of occupied key labels.
     long tested=0, maps=0;for(auto [BB,cost,cap]:test){auto red=[&](int v){for(int j=n-1;j>=0;j--)if((v>>j&1)&&BB[j])v^=BB[j];return v;};using K=pair<V,int>;map<K,Mask> gr[8];
       for(int i=0;i<(int)cand.size();i++){auto [v,k]=cc[i];auto& mask=gr[cand[i].n>>rta][{v,red(k)}];if(mask.empty())mask.resize(nw);mask[i/64]|=1ull<<(i%64);}
       Mask A0(nw);if(auto it=gr[0].find({V{},0});it!=gr[0].end())A0=it->second;
       // if even all possible groups except one cannot reach rta+u, that label is mandatory.
       int forced=0;for(int l=1;l<8;l++){Mask m=A0;for(int k=1;k<8;k++)if(k!=l)for(auto &[_,v]:gr[k])for(int w=0;w<nw;w++)m[w]|=v[w];if(rankmask(m)<rta+u)forced|=1<<l;}
       vector<array<int,3>> bases;for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++)if((a^b)!=c)bases.push_back({a,b,c});
       if(__builtin_popcount(forced)>=3){for(auto b:bases)if((forced>>b[0]&1)&&(forced>>b[1]&1)&&(forced>>b[2]&1)){bases={b};break;}}
       tested++;for(auto [a,b,c]:bases){if(gr[a].empty()||gr[b].empty()||gr[c].empty())continue;
         for(auto &[va,ma]:gr[a])for(auto &[vb,mb]:gr[b])for(auto &[vc,mc]:gr[c]){maps++;Mask M=A0;bool ok=true;for(int i=1;i<8;i++){int j=0;K t{};if(i&1){j^=a;t.first=xorv(t.first,va.first);t.second^=va.second;}if(i&2){j^=b;t.first=xorv(t.first,vb.first);t.second^=vb.second;}if(i&4){j^=c;t.first=xorv(t.first,vc.first);t.second^=vc.second;}auto it=gr[j].find(t);if(it==gr[j].end()){if(forced>>j&1){ok=false;break;}}else for(int w=0;w<nw;w++)M[w]|=it->second[w];}if(ok&&rankmask(M)>=rta+u)ins(pchoices[p],{move(M),cost,cap});}
       }
     }
     cout<<"COLOR "<<p<<" tests "<<tested<<" maps "<<maps<<" choices "<<pchoices[p].size()<<endl;if(pchoices[p].empty())return false;
   }
   vector<Choice> cur;cur.push_back({Mask(nw,~0ull),0,common});sort(order.begin(),order.end(),[&](int p,int q){return pchoices[p].size()<pchoices[q].size();});int maxrest=0;for(int p:order)maxrest+=wp[p].size()-(p==bl.p);
   for(int p:order){maxrest-=wp[p].size()-(p==bl.p);vector<Choice> next;for(auto &[a,cost,cap]:cur)for(auto &[b,k,l]:pchoices[p]){if(cost+k>22||cost+k+maxrest<22)continue;Mask m(nw);for(int j=0;j<nw;j++)m[j]=a[j]&b[j];if(rankmask(m)>=rta+u)ins(next,{move(m),cost+k,cap&l});}cur=move(next);cout<<"COMB "<<p<<" "<<cur.size()<<endl;if(cur.empty())return false;}
   int survivors=0;for(auto &[a,k,c]:cur)if(k==22&&c==1)survivors++;cout<<"FINAL "<<survivors<<endl;return survivors>0;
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
