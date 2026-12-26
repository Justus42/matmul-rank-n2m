// Local label-relation models (Satz L), joint K-cut and point price B'.
// The functions models/joint are taken over from Dot's filter.cpp
// (erkundung/char2-allgemein/chatgpt-14-3-theta-zwei-binaer/src/filter.cpp)
// with additions for colours carrying a full pure relation (modes 1 and 3)
// and for colours without local constraints (mode 2); see models().
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Lin {array<int,32>b{};int d=0;bool add(int v){while(v){int i=31-__builtin_clz((unsigned)v);if(b[i])v^=b[i];else{b[i]=v;d++;return true;}}return false;}};
static inline int pc(unsigned n){return __builtin_popcount(n);}
static inline int tn(int p,int k){int v=0;for(int j=0;j<3;j++)if(p>>j&1)v^=k<<(2*j);return v;}
static inline int slot(int p,int l){return l ? 1<<(3*(p-1)+l-1):0;}
static inline int closemask(int m){for(int p=0;p<7;p++)if(pc((m>>(3*p))&7)>=2)m|=7<<(3*p);return m;}
static inline int totalLabel(int r){int v=0;for(int j=0;j<7;j++)v^=(r>>(2*j))&3;return v;}
static inline int relProj(int r,int p){return (r>>(2*(p-1)))&3;}
vector<int> span(const vector<int>& a){Lin B;vector<int>s{0};for(int v:a)if(B.add(v)){int n=s.size();for(int i=0;i<n;i++)s.push_back(s[i]^v);}return s;}
U bitsetspan(const vector<int>& a){U v=0;for(int x:span(a))v|=U(1)<<x;return v;}
int rankv(const vector<int>& vs){Lin b;for(int v:vs)b.add(v);return b.d;}
int dimU(U m){return __builtin_ctzll((unsigned long long)__builtin_popcountll(m));}
vector<int> bits(U x){vector<int>a;while(x){int i=__builtin_ctzll(x);x&=x-1;a.push_back(i);}return a;}
using Graph=array<U,4>;
struct Model {Graph g{};int k=0,ker=0,im=0;array<int,4> lk{},ld{},li{};bool full=false;};
vector<U> pure;
map<U,vector<U>> purecache;
vector<U> minpure(U need){
 auto it=purecache.find(need);if(it!=purecache.end())return it->second;
 vector<U> out;for(U s:pure){if((s&need)!=need)continue;bool small=false;for(U t:out)if((s&t)==t){small=true;break;}if(!small)out.push_back(s);}
 return purecache[need]=out;
}
void initpure(){
 set<U> pp;for(int p=0;p<8;p++)for(int q=0;q<8;q++)for(int r=0;r<8;r++){
 vector<int>a; if(p)a.push_back(tn(p,1)); if(q)a.push_back(tn(q,2));if(r)a.push_back(tn(r,3));
 U s=bitsetspan(a);bool good=true;for(int k=1;k<4;k++){int n=0;for(int P=0;P<8;P++)n+=(s>>tn(P,k))&1;if(n>2)good=false;}
 if(good)pp.insert(s);
 }
 pure.assign(pp.begin(),pp.end());sort(pure.begin(),pure.end(),[](U a,U b){return make_pair(dimU(a),a)<make_pair(dimU(b),b);});
}
Graph graph(const vector<int>& vs){Graph g{};for(int v:span(vs))g[v>>6]|=U(1)<<(v&63);return g;}
bool graphok(const Graph&g){for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(g[i]&g[j])return false;return true;}
Model mkmodel(Graph g,bool full){
 Model a;a.g=g;a.full=full;int n=0;for(int l=0;l<4;l++){n+=__builtin_popcountll(g[l]);if(g[l])a.im|=1<<l;}
 a.k=__builtin_ctz(n);a.ker=dimU(g[0]);
 for(int k=1;k<4;k++){int m=0,n0=0;for(int l=0;l<4;l++){int n=0;for(int p=0;p<8;p++)n+=(g[l]>>tn(p,k))&1;if(n)a.li[k]|=1<<l;m+=n;if(!l)n0=n;}
 a.lk[k]=__builtin_ctz(n0);a.ld[k]=__builtin_ctz(m);}
 return a;
}
int purecost(int r){
 vector<int> ps;for(int p=1;p<8;p++)if(!relProj(r,p))ps.push_back(p|8);
 return ps.size()-rankv(ps);
}
// mode: 0 ordinary, 1 colour carries a full pure relation (dim D_c <= 12: no
// label comparison besides it), 2 free colour, 3 colour carries a full pure
// relation with dim D_c = 13, 14: ordinary relations, but kappa_c <= D_c - 11
// because the pure relation forces u_c >= 11
using Lkey=tuple<int,int,int,int,int>;
map<Lkey,vector<Model>> locals;
long long localgen=0;
const vector<Model>& models(int L,int D,int gap,int budget,int mode){
 Lkey key{L,D,gap,budget,mode};auto it=locals.find(key);if(it!=locals.end())return it->second;
 ++localgen;
 if(mode==2){Graph g{};g[0]=1;vector<Model> v{mkmodel(g,false)};return locals.emplace(key,v).first->second;}
 if((mode==1||mode==3)&&gap<2){return locals.emplace(key,vector<Model>{}).first->second;}
 vector<int> gens;for(int p=1;p<8;p++){int m=(L>>(3*(p-1)))&7;if(m==7){gens.push_back(1<<(2*(p-1)));gens.push_back(2<<(2*(p-1)));}else for(int l=1;l<4;l++)if(m>>(l-1)&1)gens.push_back(l<<(2*(p-1)));}
 vector<int> rels;for(int r:span(gens))if(!totalLabel(r))rels.push_back(r);
 Lin rb;vector<int> basis;for(int r:rels)if(rb.add(r))basis.push_back(r);
 vector<int> R(1<<basis.size());for(int i=1;i<(int)R.size();i++){int j=__builtin_ctz(i);R[i]=R[i^(1<<j)]^basis[j];}
 map<Graph,bool> all;
 int hmax= mode==1 ? 1 : (int)R.size();
 for(int h=0;h<hmax;h++){
  bool full=h!=0;int cap=min(budget,D-((full||mode==1||mode==3)?11:6));if(cap<0)continue;
  bool good=true;vector<int> cheap;int J=0;
  for(int i=0;i<(int)R.size();i++){
    if(pc(i&h)%2){if(purecost(R[i])>gap){good=false;break;}}
    else{cheap.push_back(R[i]);for(int p=1;p<8;p++)J|=slot(p,relProj(R[i],p));}
  }
  if(!good)continue;J=closemask(J);
  Lin cb;vector<int>C;for(int r:cheap)if(cb.add(r))C.push_back(r);
  vector<pair<int,int>> js;for(int p=1;p<8;p++){int m=(J>>(3*(p-1)))&7;if(m==7){js.push_back({p,1});js.push_back({p,2});}else for(int l=1;l<4;l++)if(m>>(l-1)&1)js.push_back({p,l});}
  if(!js.empty()&&cap==0)continue;
  vector<int> vs;int ks[8][4]={};
  function<void(int,Lin,Lin)> dfs=[&](int at,Lin tg,Lin gg){
   if(tg.d>cap||tg.d!=gg.d)return;
   if(at==(int)js.size()){
    vector<int> needs;for(int r:C){int t=0;for(int p=1;p<8;p++){int l=relProj(r,p);if(l)t^=tn(p,ks[p][l]);}needs.push_back(t);}
    U need=bitsetspan(needs);
    for(U B:minpure(need)){
     vector<int> w=vs;for(int t:bits(B))if(t)w.push_back(t);
     Graph g=graph(w);if(!graphok(g))continue;
     int n=0;for(U y:g)n+=__builtin_popcountll(y);
     if(__builtin_ctz(n)>cap)continue;
     Model a=mkmodel(g,full);if(a.lk[1]>1||a.lk[2]>1||a.lk[3]>1)continue;
     auto it=all.find(g);if(it==all.end())all[g]=full;else it->second=it->second&&full;
    }
    return;
   }
   auto [p,l]=js[at];
   for(int k=1;k<4;k++){
    if(l==2&&ks[p][1]==k)continue;
    int t=tn(p,k),v=t|(l<<6);
    Lin nt=tg,ng=gg;nt.add(t);ng.add(v);
    if(nt.d>cap||nt.d!=ng.d)continue;
    ks[p][l]=k;if(l==2&&ks[p][1])ks[p][3]=ks[p][1]^k;
    vs.push_back(v);dfs(at+1,nt,ng);vs.pop_back();
    if(l==2&&ks[p][1])ks[p][3]=0;ks[p][l]=0;
   }
  };
  dfs(0,Lin(),Lin());
 }
 vector<Model> out;for(auto [g,f]:all)out.push_back(mkmodel(g,f));
 sort(out.begin(),out.end(),[](const Model&a,const Model&b){return make_pair(a.k,a.g)<make_pair(b.k,b.g);});
 vector<Model> small;for(auto &a:out){bool red=false;for(auto &b:small){if(b.k>=a.k)break;if(b.full&&!a.full)continue;bool incl=true;for(int l=0;l<4;l++)if((a.g[l]&b.g[l])!=b.g[l])incl=false;if(incl){red=true;break;}}if(!red)small.push_back(a);}
 return locals.emplace(key,move(small)).first->second;
}
int classes(const array<const Model*,3>&a,const vector<int>& cm,int line){
 int n=0;for(int x:cm){bool ok=true;for(int c=0;c<3;c++){int m=line?a[c]->li[line]:a[c]->im; if(!(m>>(x>>(2*c)&3)&1))ok=false;}n+=ok;}
 return n;
}
int labof(const Model&a,int x){for(int l=0;l<4;l++)if(a.g[l]>>x&1)return l;return -1;}
int zerocount(array<const Model*,3> a,const vector<int>&cm){
 int count=0;
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(x||y){
 int l=labof(*a[0],tn(p,x)),m=labof(*a[1],tn(q,y)),n=labof(*a[2],tn(p^q,x^y));
 if(l<0||m<0||n<0)continue;
 int z=l|(m<<2)|(n<<4);
 if(find(cm.begin(),cm.end(),z)!=cm.end())count++;
 }return count;
}
// ---------------------------------------------------------------------------
// Point price without direct colour hulls (B''), see report section 2.
// For a completion E_c >= F_c of the lower K-graphs with dims kappa_c and
// eps = bud - sum kappa_c (= sum u_c - 24 = dim N):
//   |Omega| <= O + d,  O <= min_c [ 2(u_c+s_c) + sum_p dim N_c^(p) ],
//   sum_p dim N_c^(p) from the exact tables (eps <= 4) or the counting bound (eps = 5),
//   d <= sum_{(p,q)} dim W_{p,q},  W_{p,q} = {(x,y) in K^2 : Omega-vector in V}.
// u_c = D_c - kappa_c, s_c <= floor((2u_c-12)/9).
int b2mode=0; // 0: B'' on; 1: off (unsaturated lower models accepted as before)
long long b2calls=0,b2ext=0;
int smax(int u){return u<6?-1:max(0,(2*u-12)/9);}
// g(T,kmax): max sum_r k_r over the seven points with k_r <= kmax and
// sum_r (2^k_r - 1) <= T (each nonzero element of N cap Im_r is one incidence).
int gfunraw(int T,int kmax){
 int best=0;
 function<void(int,int,int,int)> rec=[&](int slot,int from,int used,int tot){
  best=max(best,tot);if(slot==7)return;
  for(int k=from;k<=kmax;k++){int c=(1<<k)-1;if(used+c>T)break;rec(slot+1,k,used+c,tot+k);}
 };
 rec(0,1,0,0);return best;
}
int gfun(int T,int kmax){static int memo[128][8];static bool init=false;if(!init){for(int t=0;t<128;t++)for(int k=0;k<8;k++)memo[t][k]=gfunraw(t,k);init=true;}return memo[min(T,127)][kmax];}
// Joint bound (report 2.4).  Every nonzero n in N meets the spaces Im_r^(c) of one
// colour c only; |R_c(n)| <= 3 if n_c = 0 and <= 1 otherwise; an element with n_c = 0
// meets only colour c.  gamma_c = dim N_c^0 (pairwise trivial intersections).
// Free elements (no zero component) are distributed, at most one incidence each.
#include "ev.hpp"
int boundB2raw(const array<int,3>&D,const array<int,3>&kap,int eps){
 array<int,3> base;
 for(int c=0;c<3;c++){int u=D[c]-kap[c];int s=smax(u);if(s<0)return -1;base[c]=2*(u+s);}
 if(eps>5)return 1000;
 if(eps<=EVMAX){int best=-1;for(auto&E:EVTAB[eps]){int m=1000;for(int c=0;c<3;c++)m=min(m,base[c]+E[c]);best=max(best,m);}return best;}
 int best=-1,tot=(1<<eps)-1;
 for(int g0=0;g0<=eps;g0++)for(int g1=0;g0+g1<=eps;g1++)for(int g2=0;g0+g2<=eps&&g1+g2<=eps;g2++){
  array<int,3> g{g0,g1,g2};int z=0;for(int c=0;c<3;c++)z+=(1<<g[c])-1;
  if(z>tot)continue;int fr=tot-z;
  for(int f0=0;f0<=fr;f0++)for(int f1=0;f0+f1<=fr;f1++){int f2=fr-f0-f1;array<int,3> f{f0,f1,f2};
   int m=1000;
   for(int c=0;c<3;c++){
    int zc=(1<<g[c])-1;
    int E=min(gfun(3*zc+f[c],eps),gfun(3*zc,g[c])+min(eps-g[c],f[c]));
    m=min(m,base[c]+E);
   }
   best=max(best,m);
  }
 }
 return best;
}
// Monotone envelope in eps (report 2.6): max over eps' <= eps of the raw bound.
// Larger than a valid upper bound, hence valid, and monotone in eps and u.
int boundB2(const array<int,3>&D,const array<int,3>&kap,int eps){
 static map<array<int,4>,int> memo;
 array<int,4> key{D[0]-kap[0],D[1]-kap[1],D[2]-kap[2],eps};
 auto it=memo.find(key);if(it!=memo.end())return it->second;
 int b=-1;for(int e=0;e<=eps;e++){int x=boundB2raw(D,kap,e);if(x<0){b=-1;break;}b=max(b,x);}
 memo[key]=b;return b;
}
// sum over positions of dim W_{p,q}
int wdim(const array<const Model*,3>&a,const vector<int>&cm){
 int tot=0;
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){
  int n=0;
  for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(x||y){
   int l=labof(*a[0],tn(p,x)),m=labof(*a[1],tn(q,y)),r=labof(*a[2],tn(p^q,x^y));
   if(l<0||m<0||r<0)continue;
   int z=l|(m<<2)|(r<<4);
   if(find(cm.begin(),cm.end(),z)!=cm.end())n++;
  }
  int d=0;while((1<<d)<n+1)d++;
  if((1<<d)!=n+1){fprintf(stderr,"wdim: not a subspace\n");exit(3);}
  tot+=d;
 }
 return tot;
}
// K-cut checks of the joint test on a complete triple
bool kcutok(const array<const Model*,3>&a,const vector<int>&cm){
 Lin B;int bdim=0;
 for(int c=0;c<3;c++){for(int t:bits(a[c]->g[0]))B.add(t);bdim+=a[c]->ker;}
 if(B.d!=bdim)return false;
 int n=classes(a,cm,0);if(bdim+__builtin_ctz(n)>3)return false;
 for(int k=1;k<4;k++){
  int z=classes(a,cm,k),dd=__builtin_ctz(z);
  for(auto X:a)dd+=X->lk[k];
  if(dd>1)return false;
 }
 for(int c=0;c<3;c++)for(int k=1;k<4;k++)if(a[c]->lk[k]>1)return false;
 return true;
}
Graph extend(const Graph&g,int v,int l){
 vector<int> gens;for(int L=0;L<4;L++)for(int x:bits(g[L]))if(x)gens.push_back(x|(L<<6));
 gens.push_back(v|(l<<6));return graph(gens);
}
struct B2Ctx{array<int,3>D,cap,labs;int bud,O;const vector<int>*cm;set<tuple<Graph,Graph,Graph,array<int,3>>>*fail;};
bool b2recInner(const B2Ctx&C,array<Model,3>&m,array<int,3>&ext,int c);
bool b2eval(const B2Ctx&C,const array<const Model*,3>&a){
 array<int,3> kap;int ks=0;for(int c=0;c<3;c++){kap[c]=a[c]->k;ks+=kap[c];if(kap[c]>C.cap[c])return false;}
 int eps=C.bud-ks;if(eps<0)return false;
 if(!kcutok(a,*C.cm))return false;
 int b=boundB2(C.D,kap,eps);if(b<0)return false;
 int w=b>=C.O?-1:wdim(a,*C.cm);
 bool ok=b>=C.O||b+w>=C.O;
 if(ok&&getenv("B2DEBUG"))fprintf(stderr,"B2 pass kappa %d %d %d eps %d bound %d wdim %d O %d\n",kap[0],kap[1],kap[2],eps,b,w,C.O);
 return ok;
}
// enumerate completions: ext[c] extra dimensions in colour c
bool b2rec(const B2Ctx&C,array<Model,3>&m,array<int,3>&ext,int c){
 while(c<3&&ext[c]==0)c++;
 if(c==3){array<const Model*,3> a{&m[0],&m[1],&m[2]};return b2eval(C,a);}
 // memo of failed states: the outcome depends only on the three graphs and the
 // remaining extension counts (pure speed-up; the colour index c is determined by ext)
 auto st=make_tuple(m[0].g,m[1].g,m[2].g,ext);
 if(C.fail->count(st))return false;
 bool r=b2recInner(C,m,ext,c);
 if(!r)C.fail->insert(st);
 return r;
}
bool b2recInner(const B2Ctx&C,array<Model,3>&m,array<int,3>&ext,int c){
 set<Graph> seen;
 Model keep=m[c];
 // only rank-one generators p (x) k (report 2.6: E' = F + span of the rank-one
 // elements of E has the same K-Omega vectors and, by monotonicity, a bound >= that of E)
 for(int pk=0;pk<21;pk++){
  int v=tn(pk/3+1,pk%3+1);
  if(labof(keep,v)>=0)continue;
  for(int l=0;l<4;l++){
   if(!(C.labs[c]>>l&1))continue;
   Graph g=extend(keep.g,v,l);
   if(!graphok(g))continue;
   if(!seen.insert(g).second)continue;
   ++b2ext;
   m[c]=mkmodel(g,keep.full);
   // prune: lines and pure-directness only get worse
   bool okc=true;for(int k=1;k<4;k++)if(m[c].lk[k]>1)okc=false;
   // the K-cut conditions pass to subspaces, so a failing partial completion cannot be repaired
   if(okc){array<const Model*,3> pa{&m[0],&m[1],&m[2]};okc=kcutok(pa,*C.cm);}
   if(okc){ext[c]--;bool ok=b2rec(C,m,ext,c);ext[c]++;if(ok){m[c]=keep;return true;}}
   m[c]=keep;
  }
 }
 return false;
}

// Symmetry: GL_3(F_2) on the points and GL(K) on the kernel plane act on all three
// lower graphs at once; the B'' test (caps, labels, classes, bound) is invariant.
static int SYM[1008][64];static int nsym=0;
void initsym(){
 if(nsym)return;
 vector<array<int,3>> G;for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){if(b==a||c==a||c==b||c==(a^b))continue;G.push_back({a,b,c});}
 vector<array<int,4>> H;for(int x=1;x<4;x++)for(int y=1;y<4;y++)if(x!=y){H.push_back({0,x,y,x^y});}
 for(auto&g:G)for(auto&h:H){for(int v=0;v<64;v++){int w=0;for(int j=0;j<3;j++){int k=(v>>(2*j))&3;if(k)w^=tn(g[j],h[k]);}SYM[nsym][v]=w;}nsym++;}
}
array<Graph,3> canonTriple(const array<const Model*,3>&a){
 initsym();array<Graph,3> best{};bool first=true;
 for(int s=0;s<nsym;s++){
  array<Graph,3> t{};
  for(int c=0;c<3;c++)for(int l=0;l<4;l++){U x=a[c]->g[l];while(x){int i=__builtin_ctzll(x);x&=x-1;t[c][l]|=U(1)<<SYM[s][i];}}
  if(first||t<best){best=t;first=false;}
 }
 return best;
}
map<tuple<array<Graph,3>,array<int,3>,array<int,3>,int,int,vector<int>,array<bool,3>>,bool> b2cache;
bool b2feasible(const array<const Model*,3>&a,const array<int,3>&D,const array<int,3>&md,int bud,int O,const vector<int>&cm){
 ++b2calls;
 auto key=make_tuple(canonTriple(a),D,md,bud,O,cm,array<bool,3>{a[0]->full,a[1]->full,a[2]->full});
 auto it=b2cache.find(key);if(it!=b2cache.end())return it->second;
 set<tuple<Graph,Graph,Graph,array<int,3>>> fail;B2Ctx C;C.D=D;C.bud=bud;C.O=O;C.cm=&cm;C.fail=&fail;
 for(int c=0;c<3;c++){
  bool full=a[c]->full||md[c]==1||md[c]==3;
  C.cap[c]=D[c]-(full?11:6);
  C.labs[c]=0;for(int x:cm)C.labs[c]|=1<<((x>>(2*c))&3);
 }
 int ks=a[0]->k+a[1]->k+a[2]->k;
 int bdim=a[0]->ker+a[1]->ker+a[2]->ker;
 int v0=bdim+__builtin_ctz(classes(a,cm,0)); // dim of V cap (A x K)^3 on the lower model
 array<Model,3> m{*a[0],*a[1],*a[2]};
 bool res=false;
 for(int e=0;e<=bud-ks&&!res;e++){
  int vk=min(3,v0+e);int dmax=(1<<vk)-1; // d <= number of nonzero K-Omega vectors in V_K
  for(int x=0;x<=e&&!res;x++)for(int y=0;x+y<=e&&!res;y++){
   array<int,3> ext{x,y,e-x-y};array<int,3> kap;bool ok=true;
   for(int c=0;c<3;c++){kap[c]=a[c]->k+ext[c];if(kap[c]>C.cap[c])ok=false;}
   if(!ok)continue;
   int b=boundB2(D,kap,bud-ks-e);if(b<0||b+dmax<O)continue;
   if(b2rec(C,m,ext,0))res=true;
  }
 }
 b2cache[key]=res;return res;
}
// Result of the joint test: 0 infeasible, 1 feasible unsaturated, 2 feasible saturated (B' blocked by a K-Omega)
struct JRes{int r; array<Graph,3> g; int ksum;};
// pointmode 0: B' applied at saturation; 1: B' omitted (negative control)
JRes joint(array<int,3>L,array<int,3>D,array<int,3>gap,array<int,3>md,int theta,int O,const vector<int>&cm,int pointmode){
 int bud=theta+3;array<const vector<Model>*,3> opts;
 for(int c=0;c<3;c++){opts[c]=&models(L[c],D[c],gap[c],bud,md[c]);if(opts[c]->empty())return {0,{},0};}
 array<int,3> order{0,1,2};sort(order.begin(),order.end(),[&](int a,int b){return opts[a]->size()<opts[b]->size();});
 array<const Model*,3>a{};JRes res{0,{},0};
 function<bool(int,int,Lin,int)> dfs=[&](int at,int ksum,Lin B,int bdim){
  if(at==3){
   int n=classes(a,cm,0);if(bdim+__builtin_ctz(n)>3)return false;
   for(int k=1;k<4;k++){
    int z=classes(a,cm,k),dd=__builtin_ctz(z);
    for(auto X:a)dd+=X->lk[k];
    if(dd>1)return false;
   }
   if(pointmode==1){res={ksum<bud?1:2,{a[0]->g,a[1]->g,a[2]->g},ksum};return true;}
   if(ksum<bud&&b2mode==1){res={1,{a[0]->g,a[1]->g,a[2]->g},ksum};return true;}
   if(!b2feasible(a,D,md,bud,O,cm))return false;
   res={ksum<bud?1:2,{a[0]->g,a[1]->g,a[2]->g},ksum};return true;
  }
  int c=order[at];
  for(auto &X:*opts[c]){
   if(ksum+X.k>bud)break;
   if(bdim+X.ker>3)continue;
   Lin nb=B;for(int t:bits(X.g[0]))nb.add(t);
   if(nb.d!=bdim+X.ker)continue;
   a[c]=&X;
   if(dfs(at+1,ksum+X.k,nb,bdim+X.ker))return true;
  }
  return false;
 };
 dfs(0,0,Lin(),0);return res;
}
void printExtra(){for(int e=0;e<=EVMAX;e++){fprintf(stderr,"EV eps %d:",e);for(auto&E:EVTAB[e])fprintf(stderr," (%d,%d,%d)",E[0],E[1],E[2]);fprintf(stderr,"\n");}}
