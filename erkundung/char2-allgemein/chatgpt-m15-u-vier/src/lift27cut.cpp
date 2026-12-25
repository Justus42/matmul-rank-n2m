// m15 u=3, exact arithmetic. Adapted model/type/Theta generator from
// Opus qpf.cpp and Fable qmerk.cpp; prior Dot chatgpt-m15-qp-rest checker.
// New in this task: strict rank price with optional extra raw reference and GL3 canonical constants
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;
static inline int par(U x){ return __builtin_parityll(x); }
static inline int cross3(int a,int b){ int x=0; for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3; x|=((((a>>j)&1)&((b>>k)&1))^(((a>>k)&1)&((b>>j)&1)))<<i;} return x; }
static inline int colg(U x,int g){ int a=0; for(int i=0;i<3;i++) a|=((x>>(i*6+g))&1)<<i; return a; }
static vector<U> kernel(const vector<U>& eqs, int n){
  vector<U> piv(n,0);
  for(U e: eqs){ U x=e; while(x){ int k=63-__builtin_clzll(x); if(piv[k]) x^=piv[k]; else { piv[k]=x; break; } } }
  for(int k=0;k<n;k++) if(piv[k]) for(int j=k+1;j<n;j++) if(piv[j] && (piv[j]>>k&1)) piv[j]^=piv[k];
  vector<U> res;
  for(int f=0;f<n;f++) if(!piv[f]){ U x=1ULL<<f; for(int k=0;k<n;k++) if(piv[k] && (piv[k]>>f&1)) x|=1ULL<<k; res.push_back(x); }
  return res; }
struct SmallBasis { U b[64]; int rk=0; SmallBasis(){ memset(b,0,sizeof b); }
  bool add(U x){ while(x){ int k=63-__builtin_clzll(x); if(b[k]) x^=b[k]; else { b[k]=x; rk++; return true; } } return false; }
  U red(U x) const { for(int k=63;k>=0;k--) if(b[k] && (x>>k&1)) x^=b[k]; return x; }
  bool has(U x) const { return red(x)==0; } };
static bool solveAffine(const vector<U>& rows, const vector<int>& rhs, int n, U& sol){
  const U vars=(1ULL<<n)-1; vector<U> piv(n,0);
  for(size_t i=0;i<rows.size();i++){ U x=rows[i] | ((U)rhs[i]<<n);
    while(x&vars){ int k=63-__builtin_clzll(x&vars); if(piv[k]) x^=piv[k]; else { piv[k]=x; break; } }
    if(!(x&vars) && x) return false; }
  sol=0; for(int k=0;k<n;k++) if(piv[k]){ int v=(piv[k]>>n)&1; v^=par(piv[k] & sol & ((1ULL<<k)-1)); if(v) sol|=1ULL<<k; }
  return true; }
template<int W> struct BV { U w[W]; BV(){ memset(w,0,sizeof w);}
  void x(const BV& o){ for(int i=0;i<W;i++) w[i]^=o.w[i]; }
  bool zero() const { for(int i=0;i<W;i++) if(w[i]) return false; return true; }
  int lead() const { for(int i=W-1;i>=0;i--) if(w[i]) return i*64+63-__builtin_clzll(w[i]); return -1; }
  int get(int k) const { return (w[k>>6]>>(k&63))&1; }
  void flip(int k){ w[k>>6]^=1ULL<<(k&63); }
  bool operator==(const BV& o) const { for(int i=0;i<W;i++) if(w[i]!=o.w[i]) return false; return true; } };
typedef BV<4> Big;   // products, 216 bits
typedef BV<3> Sig;   // eps images, 162 bits
template<int W> struct BasisT { vector<BV<W>> b; vector<int> h; int rk=0; BasisT(){ h.assign(W*64,-1);}
  bool add(BV<W> x){ int k; while((k=x.lead())>=0){ if(h[k]>=0) x.x(b[h[k]]); else { h[k]=b.size(); b.push_back(x); rk++; return true; } } return false; }
  BV<W> red(BV<W> x) const { for(int k=W*64-1;k>=0;k--) if(h[k]>=0 && x.get(k)) x.x(b[h[k]]); return x; } };
static Big tensor(int a0,int a1,U b0,U b1){ Big r; int a[2]={a0,a1}; U b[2]={b0,b1};
  for(int j=0;j<2;j++) for(int i=0;i<3;i++) if(a[j]>>i&1) for(int jj=0;jj<2;jj++) for(int q=0;q<18;q++) if(b[jj]>>q&1) r.flip((j*3+i)*36+jj*18+q);
  return r; }
static inline U ax(int a,U x){ U r=0; for(int i=0;i<3;i++) if(a>>i&1) r^=x<<(18*i); return r; }      // a (x) x: 54 bits
static inline U pe(int p,int eta){ U r=0; for(int i=0;i<3;i++) if(p>>i&1) r|=(U)eta<<(6*i); return r; } // p (x) eta in X'
static const int VZ[3][2]={{1,0},{0,1},{1,1}};      // binary colours
static const int KF[3][2]={{0,1},{1,0},{1,1}};      // linear form vanishing at colour u
static Sig eps(const Big& x){ Sig s; for(int pos=0;pos<216;pos++) if(x.get(pos)){ int jjq=pos%36, ji=pos/36; int j=ji/3,i=ji%3, jj=jjq/18, q=jjq%18;
    for(int v=0;v<3;v++){ int lv=VZ[v][j]; int rv= jj==0?VZ[v][1]:VZ[v][0]; if(lv&&rv) s.flip(v*54+i*18+q); } } return s; }
static Sig slotVec(int p,int v,int eta){ Sig s; U e=ax(p,pe(p,eta)); for(int q=0;q<54;q++) if(e>>q&1) s.flip(v*54+q); return s; }
// the two products of a Y graph pair at point p, colour v, label eta
static void pairProducts(int p,int v,int eta,Big out[2]){
  int u[2],k=0; for(int w=0;w<3;w++) if(w!=v) u[k++]=w; U b=pe(p,eta);
  for(int s=0;s<2;s++){ int a=u[s], bb=u[1-s];
    int A0= KF[a][0]?p:0, A1= KF[a][1]?p:0; U B0= KF[bb][1]?b:0, B1= KF[bb][0]?b:0;
    out[s]=tensor(A0,A1,B0,B1); } }
static U wOf(const Big& x){ U w=0; for(int i=0;i<3;i++) for(int q=0;q<18;q++) if(x.get(i*36+q)) w|=1ULL<<(i*18+q); return w; } // tau^{-1} on targets

static const int MONO[6][2]={{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}};
static U upperLift(U q){ U F=0; for(int k=0;k<6;k++) F|=((q>>(6*k))&63ULL)<<((MONO[k][0]*3+MONO[k][1])*6); return F; }
static inline U bilinRow(U Phi,int a){ U m=0; for(int i=0;i<3;i++) if(a>>i&1) m^=(Phi>>(18*i))&0x3FFFFULL; return m; }

struct TypeBase { int a0,a1,N; vector<U> b0,b1; vector<int> chi; vector<Big> prod; };
struct Model {
  int Bs,c,fi,planes; int p[3]; U T[3]; int pfull[6]; string head;
  vector<U> X; vector<Big> targets; int Tp[8][3]; vector<int> Lp[8];
  void init(){
    for(int g=0;g<6;g++) pfull[g]= g<c?0:p[g-c];
    vector<U> teq(T,T+3); X=kernel(teq,18); if(X.size()!=15){ fprintf(stderr,"rank error\n"); exit(2); }
    for(int pp=0;pp<3;pp++) for(U y: X){ Big t=tensor(1<<pp,0,y,0); t.x(tensor(0,1<<pp,0,y)); targets.push_back(t); }
    for(int pt=1;pt<8;pt++){ vector<U> rows; for(int k=0;k<3;k++){ int z=0; for(int i=0;i<3;i++) if(pt>>i&1) z^=(T[k]>>(6*i))&63; Tp[pt][k]=z; rows.push_back(z);} for(U x: kernel(rows,6)) Lp[pt].push_back((int)x); } }
  TypeBase typeBase(int a0,int a1,int plane) const {
    TypeBase tb; tb.a0=a0; tb.a1=a1; int N=cross3(a0,a1); tb.N=N; const int nb=15; vector<U> rows;
    for(int g=0;g<6;g++){ int cols[15]; for(int q=0;q<nb;q++) cols[q]=colg(X[q],g);
      for(int m=0;m<3;m++) for(int l=0;l<3;l++){ U row=0;
        for(int q=0;q<nb;q++){ int y=cols[q]; int w0[3]={0,cross3(a0,y),cross3(a1,y)}; int w1[3]={cross3(a0,y),cross3(a1,y),0};
          if(w0[m]>>l&1) row|=1ULL<<q;
          if(w1[m]>>l&1) row|=1ULL<<(nb+q); }
        if((pfull[g]>>m&1) && (N>>l&1)) row|=1ULL<<(2*nb);
        rows.push_back(row); } }
    if(plane && N && par(N&plane)) rows.push_back(1ULL<<(2*nb));
    for(U s: kernel(rows,2*nb+1)){ U b0=0,b1=0; for(int q=0;q<nb;q++){ if(s>>q&1) b0^=X[q]; if(s>>(nb+q)&1) b1^=X[q]; }
      tb.b0.push_back(b0); tb.b1.push_back(b1); tb.chi.push_back((s>>(2*nb))&1); tb.prod.push_back(tensor(a0,a1,b0,b1)); }
    return tb; }
};
static bool readModel(const string& line, Model& M){
  if(line.empty() || line[0]=='#') return false;
  size_t b1=line.find('|'), b2=line.find('|',b1+1); if(b1==string::npos||b2==string::npos) return false;
  istringstream h(line.substr(0,b1)), t(line.substr(b1+1,b2-b1-1)), pl(line.substr(b2+1));
  h>>M.Bs>>M.c>>M.fi; M.p[0]=M.p[1]=M.p[2]=0; for(int j=0;j<6-M.c;j++) h>>M.p[j];
  unsigned long long x; for(int k=0;k<3;k++){ t>>x; M.T[k]=x; } string w; pl>>w>>M.planes;
  M.head=line.substr(0,b2); while(!M.head.empty() && M.head.back()==' ') M.head.pop_back();
  M.init(); return true; }

static void zielPart(const BasisT<4>& S, vector<U>& W){ vector<Sig> es; vector<Big> pr; vector<int> ld;
  for(auto& b: S.b){ Sig s=eps(b); Big x=b; for(size_t k=0;k<es.size();k++) if(s.get(ld[k])){ s.x(es[k]); x.x(pr[k]); }
    if(s.zero()){ W.push_back(wOf(x)); continue; } int l=s.lead(); for(size_t k=0;k<es.size();k++) if(es[k].get(l)){ es[k].x(s); pr[k].x(x);} es.push_back(s); pr.push_back(x); ld.push_back(l); } }
// Sigma(eps(S) cap P^3) for P^3 = span of the slots (p,v,eta), eta in Np[p]: the residues of the
// eps vectors modulo P^3 are eliminated with the eps vectors carried along; every dependency is an
// element of the intersection, and these span it.  Sigma = sum of the three colour blocks.
static U sigmaOf(const Sig& s){ U w=0; for(int v=0;v<3;v++) for(int q=0;q<54;q++) if(s.get(v*54+q)) w^=1ULL<<q; return w; }
struct Coord {
 SmallBasis span; U piv[64]={}; vector<U> vec; vector<pair<int,int>> slot; 
 bool add(U x,int p=0,int eta=0){U y=x,a=1ULL<<vec.size(); while(y){int k=63-__builtin_clzll(y);if(span.b[k]){y^=span.b[k];a^=piv[k];}else{span.add(y);piv[k]=a;vec.push_back(x);slot.push_back({p,eta});return true;}}return false;}
 bool get(U x,U& a)const{a=0;while(x){int k=63-__builtin_clzll(x);if(!span.b[k])return false;x^=span.b[k];a^=piv[k];}return true;}
};
struct Force{
 struct Part{int p,v,eta;U w;}; vector<vector<Part>> variants[3]; U psi=0; bool good=true;
};
struct CS {
 SmallBasis all, cv[3], cp[8], ss, psi;
 BasisT<3> er,rawEY;
 SmallBasis forcedpsi;int forcedcount=0,depc=0;
 vector<U> forms;
 U lab[8][3]={};array<int,100> cd{};
};
struct Input {
 int id,r,D,Scap; Model M; vector<pair<int,int>> sel;vector<U> pybas,forms;bool known;
 bool read(istream&in){
  string line;do{if(!getline(in,line))return false;}while(line.empty());
  stringstream s(line);s>>id;getline(s,line);if(!readModel(line,M))abort();
  int n,f;in>>r>>D>>Scap>>n>>f;known=f>=0;
  sel.resize(n);for(auto&[a,b]:sel)in>>a>>b;pybas.resize(M.Bs);for(auto&w:pybas)in>>w;
  if(known){forms.resize(f);for(auto&v:forms)in>>v;}
  getline(in,line);return true;
 }
};
struct Search {
 const Input&I;const Model&M; int rem,rmax,bud,need;Coord co,pyco; SmallBasis Sb; BasisT<3>Eps,P3;
 Sig er[3][32]; U sr[32];Big ys[3][32];vector<int> ishifts; U lc[8][64]={}; 
 bool OK[8][64]={};vector<U> fm[8][64]; 
 struct Opt{Big x;Sig e;int eta=0;};struct Type{int a,b,n;Sig s;vector<Opt> opts;};
 vector<Type> types;vector<Big> Qraw;SmallBasis Qpsi;
 struct Cut{U u;int j,f,r;bool mov;};vector<Cut>cuts;int seleta[42]={};long long failcut=0;
 vector<unsigned char> viable;vector<Force> qforce;vector<pair<Big,Sig>> qopts;
 long long nodes=0,faildirect=0,failbudget=0,failrank=0,failforms=0,leaves=0,failind=0,failq=0,failraw=0;bool limit=false;long long cap=20000000;bool symmetry=false;int maxdepth=0;
 Search(const Input&i):I(i),M(i.M),rem(i.D-45+i.Scap),rmax(i.D-20),bud(4-i.r),need(45-i.M.Bs){
   int plane=M.planes?M.planes==2?1:M.planes==4?2:4:0;
   for(int p=1;p<8;p++)for(int e=0;e<64;e++){U x=pe(p,e);bool yes=true;for(U t:M.T)yes&=!par(t&x);OK[p][e]=yes;}
   SmallBasis Is;
   for(int e=0;e<64;e++){bool yes=true;for(int p=1;p<8;p++)yes&=OK[p][e];if(yes){ishifts.push_back(e);Is.add(e);}}
   for(int p=1;p<8;p++)for(U e:Is.b)if(e)co.add(ax(p,pe(p,e)),p,e);
   for(int p=1;p<8;p++)for(int e=1;e<64;e++)if(OK[p][e])co.add(ax(p,pe(p,e)),p,e);
   assert((int)co.vec.size()==M.Bs);
   for(U w:I.pybas)assert(pyco.add(w));
   for(int p=1;p<8;p++)for(int e=0;e<64;e++)if(OK[p][e]){
     assert(co.get(ax(p,pe(p,e)),lc[p][e]));
     if(I.known){U z;assert(pyco.get(ax(p,pe(p,e)),z));fm[p][e].resize((I.forms.size()+63)/64);for(int j=0;j<(int)I.forms.size();j++)if(!par(z&I.forms[j]))fm[p][e][j>>6]|=1ULL<<(j&63);}
     for(int v=0;v<3;v++)P3.add(slotVec(p,v,e));
   }
   for(int k=0;k<M.Bs;k++){auto[p,e]=co.slot[k];for(int v=0;v<3;v++){Big pp[2];pairProducts(p,v,e,pp);ys[v][k]=pp[0];}}
   U p0=0,p1=0,p2=0;for(int g=0;g<6;g++){p0|=(U)(M.pfull[g]&1)<<g;p1|=(U)((M.pfull[g]>>1)&1)<<g;p2|=(U)((M.pfull[g]>>2)&1)<<g;}
   auto valid=[&](U x){for(U t:M.T)if(par(t&x))return false;return true;};
   for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
     int N=cross3(a,b);bool chosen=find(I.sel.begin(),I.sel.end(),make_pair(a,b))!=I.sel.end();
     Type ty;ty.a=a;ty.b=b;ty.n=N;
     for(int e=0;e<64;e++){
      if(e&&OK[a][e]&&OK[b][e])Qraw.push_back(tensor(a,b,pe(b,e),pe(a,e)));
      if(!chosen)continue;
      if(plane&&par(N&plane))abort();
      U x=pe(a,p2)^pe(b,e),y=pe(a,e^p1)^pe(b,p0);
      if(!valid(x)||!valid(y))continue;
      Big z=tensor(a,b,x,y);Sig ev=eps(z),sg=P3.red(ev);
      for(int k=0;k<3;k++)if(N>>k&1)sg.flip(162+k);
      if(ty.opts.empty())ty.s=sg;else assert(ty.s==sg);
      ty.opts.push_back({z,ev,e});
     }
     if(chosen){assert(!ty.opts.empty());types.push_back(ty);}
   }
   assert(types.size()==I.sel.size()); 
   sort(types.begin(),types.end(),[](auto&a,auto&b){return make_tuple(a.opts.size(),a.n,a.b,a.a)<make_tuple(b.opts.size(),b.n,b.b,b.a);});
   BasisT<4>P0;for(Big q:Qraw)P0.add(q);
   // exact signature kernel in the span of selected types and all Q.
   vector<Sig> piv;vector<Big> raw;vector<int> ld;
   for(auto&t:types){Sig s=t.s;Big q=t.opts[0].x;for(size_t k=0;k<piv.size();k++)if(s.get(ld[k])){s.x(piv[k]);q.x(raw[k]);}
    if(s.zero()){P0.add(q);continue;}int l=s.lead();for(size_t k=0;k<piv.size();k++)if(piv[k].get(l)){piv[k].x(s);raw[k].x(q);}piv.push_back(s);raw.push_back(q);ld.push_back(l);}
   assert((int)piv.size()==I.r);
   for(Big q:P0.b){Sig e=eps(q);assert(P3.red(e).zero());Eps.add(e);}
   for(Sig e:Eps.b)Sb.add(sigmaOf(e));
   vector<U> W;zielPart(P0,W);SmallBasis D=co.span;for(U w:W)D.add(w);
   assert(D.rk==I.D && Sb.rk>=I.Scap);
   for(int k=0;k<M.Bs;k++){auto[p,e]=co.slot[k];sr[k]=Sb.red(co.vec[k]);for(int v=0;v<3;v++)er[v][k]=Eps.red(slotVec(p,v,e));}
   for(auto&q:Qraw){Qpsi.add(psi(q,eps(q)));qopts.push_back({q,eps(q)});}
   // exact necessary coverage of the target in the universal raw quotient.
   BasisT<4> QY;
   for(int p=1;p<8;p++)for(int e=1;e<64;e++)if(OK[p][e])for(int v=0;v<3;v++){Big pp[2];pairProducts(p,v,e,pp);QY.add(pp[0]);QY.add(pp[1]);}
   for(auto &q:Qraw)QY.add(q);
   BasisT<4> T0;for(auto& t:M.targets)T0.add(QY.red(t));
   vector<Big> tr;for(auto&t:types)tr.push_back(QY.red(t.opts[0].x));
   int n=types.size();viable.resize(1<<n);
   for(int mask=0;mask<(1<<n);mask++){
    if(__builtin_popcount((unsigned)mask)<T0.rk+I.r)continue;
    BasisT<4> R;for(int j=0;j<n;j++)if(mask>>j&1)R.add(tr[j]);bool yes=true;for(auto&z:T0.b)if(!R.red(z).zero()){yes=false;break;}viable[mask]=yes;
   }

   // GL3 on constants only if T has no constant entries, so pfull and T are fixed.
   symmetry=M.c==3;
   for(U t:M.T)for(int j=0;j<3;j++)if((t>>(6*j))&7)symmetry=false;
   // All useful label-space cuts and all proper label spaces containing the moving span.
   set<U> us{1};
   for(int a=1;a<64;a++){auto old=us;for(U u:old)if(!(u>>a&1)){U z=u,v=u;while(v){int j=__builtin_ctzll(v);v&=v-1;z|=1ULL<<(j^a);}us.insert(z);}}
   assert(us.size()==2825);
   for(U u:us){
      int d=__builtin_ctzll(__builtin_popcountll(u)),r=0;SmallBasis R;
      U z=u;while(z){int eta=__builtin_ctzll(z);z&=z-1;for(int p:{1,2,4}){U x=pe(p,eta);int v=0;for(int j=0;j<3;j++)v|=par(x&M.T[j])<<j;R.add(v);}}
      int j=3*d-R.rk;if(j==0||j>=15)continue;
      int low=j==14?6:j==13?11:5*(15-j),fc=74-low-3*j,rawcap=74-low;
      bool mov=true;for(int eta=0;eta<64;eta+=8)if(!(u>>eta&1))mov=false;
      SmallBasis B;for(int p=1;p<8;p++)for(int e=1;e<64;e++)if(OK[p][e]&&(u>>e&1))B.add(lc[p][e]);
      if(B.rk>fc||mov)cuts.push_back({u,j,fc,rawcap,mov});
   }
   assert(cuts.size()<=100);
 }
 U psi(Big x,Sig e) const{
   for(int v=0;v<3;v++){U w=0;for(int k=0;k<54;k++)w|=(U)e.get(54*v+k)<<k;U a;assert(co.get(w,a));for(int k=0;k<M.Bs;k++)if(a>>k&1)x.x(ys[v][k]);}
   assert(eps(x).zero());return co.span.red(wOf(x));
 }
 Force make(const Big&x,const Sig&e)const{
   Force f; f.psi=psi(x,e);
   for(int v=0;v<3;v++){U w=0;for(int k=0;k<54;k++)w|=(U)e.get(54*v+k)<<k;U a;if(!co.get(w,a)){f.good=false;return f;}
     int eta[8]={};for(int k=0;k<M.Bs;k++)if(a>>k&1){auto[p,l]=co.slot[k];eta[p]^=l;}
     for(int d:ishifts){if(!a&&d)continue;vector<Force::Part> z;for(int p=1;p<8;p++){int l=eta[p]^d;if(l)z.push_back({p,v,l,lc[p][l]});}f.variants[v].push_back(move(z));}
   }
   return f;
 }
 bool formscheck(CS&s,int p,int e){
  if(!I.known)return true;
  U yes=0;for(size_t j=0;j<s.forms.size();j++){s.forms[j]&=fm[p][e][j];yes|=s.forms[j];}
  if(!yes){failforms++;return false;}return true;
 }
 bool part(CS&s,const vector<Force::Part>&parts){
   for(auto[p,v,e,w]:parts){
     if(!w)abort();if(!formscheck(s,p,e))return false;
     if(s.cp[p].has(w)){if(!s.cv[v].has(w)){faildirect++;return false;}continue;}
     if(!s.all.add(w)||s.all.rk>25){faildirect++;return false;}s.cp[p].add(w);s.cv[v].add(w);s.rawEY.add(slotVec(p,v,e));
     U old=s.lab[p][v],nw=old,z0=old;while(z0){int j=__builtin_ctzll(z0);z0&=z0-1;nw|=1ULL<<(j^e);}
     for(size_t j=0;j<cuts.size();j++){
       int aa=__builtin_popcountll(old&cuts[j].u),bb=__builtin_popcountll(nw&cuts[j].u);assert(aa&&bb);
       s.cd[j]+=__builtin_ctz((unsigned)bb)-__builtin_ctz((unsigned)aa);
       if(s.cd[j]>cuts[j].f){failcut++;return false;}
     }
     s.lab[p][v]=nw;
     Sig e0;U z=0;while(w){int k=__builtin_ctzll(w);w&=w-1;e0.x(er[v][k]);z^=sr[k];}s.er.add(e0);s.ss.add(z);
     if(s.all.rk-s.ss.rk>I.Scap||s.er.rk>rmax||s.er.rk-s.ss.rk>rem){failbudget++;return false;}
   }return true;
 }
 bool pre(const CS&s,const Force&f){
   BasisT<3> er0=s.er;SmallBasis ss0=s.ss;SmallBasis aa=s.all,cc[3]={s.cv[0],s.cv[1],s.cv[2]};
   for(int k=0;k<3;k++){U w=0;for(auto&p:f.variants[k][0])w^=p.w;if(cc[k].has(w))continue;if(!aa.add(w)){faildirect++;return false;}cc[k].add(w);Sig e;U z=0;while(w){int i=__builtin_ctzll(w);w&=w-1;e.x(er[k][i]);z^=sr[i];}er0.add(e);ss0.add(z);}
   if(er0.rk-ss0.rk>rem||er0.rk>rmax||aa.rk-ss0.rk>I.Scap||aa.rk>25){failbudget++;return false;}
   return true;
 }
 template<class F> bool forceEach(const CS&s,const Force&f,F& callback,int v=0){
   if(!f.good)return false;
   if(v==0&&!pre(s,f))return false;
   if(v==3){CS t=s;t.psi.add(f.psi);return callback(t);}
   for(auto&parts:f.variants[v]){CS t=s;if(part(t,parts)&&forceEach(t,f,callback,v+1))return true;}
   return false;
 }
 bool dfs(int i,vector<Sig>& ss,vector<Opt>& oo,vector<Opt>&ex,CS&s,int ce,int chosen){
   if(++nodes>cap){limit=true;return true;}maxdepth=max(maxdepth,i);
   for(size_t j=0;j<cuts.size();j++)if(cuts[j].mov){
      int n=0;BasisT<3> B;for(int k=0;k<i;k++)if((chosen>>k&1)&&(cuts[j].u>>seleta[k]&1)){n++;B.add(types[k].s);}
      if(s.cd[j]+B.rk>cuts[j].f||2*s.cd[j]+n>cuts[j].r){failcut++;return false;}
   }
   int possible=chosen|(((1<<(int)types.size())-1)^((1<<i)-1));if(!viable[possible]){failrank++;return false;}
   if(!ex.empty()){BasisT<3> B=s.rawEY;int r=B.rk;for(auto&o:ex)B.add(o.e);if(B.rk!=r+(int)ex.size()){failraw++;return false;}}
   int left=types.size()-i;if((int)ss.size()+left<I.r){failrank++;return false;}
   SmallBasis b=Qpsi;for(U w:s.psi.b)if(w)b.add(w);
   int missing=max(0,left-(I.r-(int)ss.size()));
   if(b.rk+missing<need){failrank++;return false;}
   if(i==(int)types.size()){if((int)ss.size()!=I.r)return false;leaves++;return true;}
   auto&t=types[i];int mask=-1;for(int j=0;j<(1<<(int)ss.size());j++){Sig a;for(size_t k=0;k<ss.size();k++)if(j>>k&1)a.x(ss[k]);if(a==t.s){mask=j;break;}}
   for(auto&o:t.opts){
     seleta[i]=o.eta;int ce1=ce;
     if(symmetry){int e=o.eta&7;if(e>=(1<<ce)){if(ce==3||e!=(1<<ce))continue;ce1++;}}
     if(mask<0){if((int)ss.size()==I.r)abort();ss.push_back(t.s);oo.push_back(o);bool z=dfs(i+1,ss,oo,ex,s,ce1,chosen|(1<<i));ss.pop_back();oo.pop_back();if(z)return true;continue;}
     Big x=o.x;Sig e=o.e;for(size_t k=0;k<ss.size();k++)if(mask>>k&1){x.x(oo[k].x);e.x(oo[k].e);}
     U ps=psi(x,e);
     // residual E/EY class in span of extra refs, or new independent reference.
     for(int j=0;j<(1<<(int)ex.size());j++){
      Big y=x;Sig z=e;for(size_t k=0;k<ex.size();k++)if(j>>k&1){y.x(ex[k].x);z.x(ex[k].e);}
      Force f=make(y,z);
      SmallBasis fp=s.forcedpsi;fp.add(f.psi);
      if(s.forcedcount+1-fp.rk>M.Bs-25){failind++;continue;}
      auto cb=[&](CS&ss0){ss0.psi.add(ps);ss0.forcedpsi=fp;ss0.forcedcount++;ss0.depc++;if(ss0.depc-ss0.psi.rk>M.Bs-25+bud){failind++;return false;}return dfs(i+1,ss,oo,ex,ss0,ce1,chosen|(1<<i));};
      if(forceEach(s,f,cb))return true;
     }
     if((int)ex.size()<bud){CS s0=s;s0.psi.add(ps);s0.depc++;if(s0.depc-s0.psi.rk<=M.Bs-25+bud){ex.push_back({x,e,0});bool z=dfs(i+1,ss,oo,ex,s0,ce1,chosen|(1<<i));ex.pop_back();if(z)return true;}else failind++;}
   }
   return dfs(i+1,ss,oo,ex,s,ce,chosen);
 }
 bool run(){CS s;for(int p=1;p<8;p++)for(int v=0;v<3;v++)s.lab[p][v]=1;if(I.known){s.forms.resize((I.forms.size()+63)/64,~0ULL);if(I.forms.size()%64)s.forms.back()=(1ULL<<(I.forms.size()%64))-1;}
 vector<Sig> ss;vector<Opt> oo,ex;return dfs(0,ss,oo,ex,s,0,0);}
};
int main(int argc,char**argv){
 long long cap=argc>1?atoll(argv[1]):20000000;int begin=argc>2?atoi(argv[2]):0,end=argc>3?atoi(argv[3]):1000;
 while(true){Input I;if(!I.read(cin))break;if(I.id<begin||I.id>=end)continue;if(I.M.Bs==27)I.Scap=16;Search S(I);S.cap=cap;
 bool pass=S.run();
 printf("case %d %s | r %d D %d S_cap %d types %zu forms %zd extra %d rem %d | %s %lld %lld %lld %lld %lld %lld depth %d\n",I.id,I.M.head.c_str(),I.r,I.D,I.Scap,S.types.size(),I.known?(ssize_t)I.forms.size():-1,S.bud,S.rem,S.limit?"LIMIT":pass?"REST":"OUT",S.nodes,S.leaves,S.faildirect,S.failbudget,S.failrank,S.failforms,S.maxdepth);printf(" extraind %lld rawind %lld cuts %zu cutfail %lld\n",S.failind,S.failraw,S.cuts.size(),S.failcut);fflush(stdout);
 }
}
