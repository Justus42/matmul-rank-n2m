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
 BasisT<3> er;
 vector<U> forms;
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
 long long nodes=0,faildirect=0,failbudget=0,failrank=0,failforms=0,leaves=0;bool limit=false;long long cap=20000000;bool symmetry=false;int maxdepth=0;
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
   for(auto&q:Qraw)Qpsi.add(psi(q,eps(q)));
   // GL3 on constants only if T has no constant entries, so pfull and T are fixed.
   symmetry=M.c==3;
   for(U t:M.T)for(int j=0;j<3;j++)if((t>>(6*j))&7)symmetry=false;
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
     if(!s.all.add(w)||s.all.rk>25){faildirect++;return false;}s.cp[p].add(w);s.cv[v].add(w);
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
 bool dfs(int i,vector<Sig>& ss,vector<Opt>& oo,vector<Opt>&ex,CS&s,int ce){
   if(++nodes>cap){limit=true;return true;}maxdepth=max(maxdepth,i);
   int left=types.size()-i;if((int)ss.size()+left<I.r){failrank++;return false;}
   SmallBasis b=Qpsi;for(U w:s.psi.b)if(w)b.add(w);
   int missing=max(0,left-(I.r-(int)ss.size()));
   if(b.rk+missing<need){failrank++;return false;}
   if(i==(int)types.size()){if((int)ss.size()!=I.r)return false;leaves++;return true;}
   auto&t=types[i];int mask=-1;for(int j=0;j<(1<<(int)ss.size());j++){Sig a;for(size_t k=0;k<ss.size();k++)if(j>>k&1)a.x(ss[k]);if(a==t.s){mask=j;break;}}
   for(auto&o:t.opts){
     int ce1=ce;
     if(symmetry){int e=o.eta&7;if(e>=(1<<ce)){if(ce==3||e!=(1<<ce))continue;ce1++;}}
     if(mask<0){if((int)ss.size()==I.r)abort();ss.push_back(t.s);oo.push_back(o);bool z=dfs(i+1,ss,oo,ex,s,ce1);ss.pop_back();oo.pop_back();if(z)return true;continue;}
     Big x=o.x;Sig e=o.e;for(size_t k=0;k<ss.size();k++)if(mask>>k&1){x.x(oo[k].x);e.x(oo[k].e);}
     U ps=psi(x,e);
     // residual E/EY class in span of extra refs, or new independent reference.
     for(int j=0;j<(1<<(int)ex.size());j++){
      Big y=x;Sig z=e;for(size_t k=0;k<ex.size();k++)if(j>>k&1){y.x(ex[k].x);z.x(ex[k].e);}
      Force f=make(y,z);auto cb=[&](CS&ss0){ss0.psi.add(ps);return dfs(i+1,ss,oo,ex,ss0,ce1);};
      if(forceEach(s,f,cb))return true;
     }
     if((int)ex.size()<bud){CS s0=s;s0.psi.add(ps);ex.push_back({x,e,0});bool z=dfs(i+1,ss,oo,ex,s0,ce1);ex.pop_back();if(z)return true;}
   }
   return dfs(i+1,ss,oo,ex,s,ce);
 }
 bool run(){CS s;if(I.known){s.forms.resize((I.forms.size()+63)/64,~0ULL);if(I.forms.size()%64)s.forms.back()=(1ULL<<(I.forms.size()%64))-1;}
 vector<Sig> ss;vector<Opt> oo,ex;return dfs(0,ss,oo,ex,s,0);}
};
struct UV {U lo=0,hi=0;void flip(int p){if(p<64)lo^=1ULL<<p;else hi^=1ULL<<(p-64);}void x(const UV&o){lo^=o.lo;hi^=o.hi;}int lead()const{return hi?127-__builtin_clzll(hi):lo?63-__builtin_clzll(lo):-1;}};
static int rankUV(vector<UV>v){UV b[128];int r=0;for(auto x:v)while(x.lead()>=0){int k=x.lead();if(b[k].lead()<0){b[k]=x;r++;break;}x.x(b[k]);}return r;}
struct P27{
 const Input&I;const Model&M;Search S; int rp[8]={},offset[8]={};vector<int> g;vector<int> extra[8];vector<int>Iax;vector<U> Wcap,Scoords;
 vector<UV> erows[3],krows[3];vector<Sig> Evec,Kvec;
 vector<UV> rels[4],resrels[4];int fixedrank=0,lasttarget=0;
 int n,dmax,s0,lastD=0;
 set<array<U,7>> tight,rest;map<tuple<int,int,int,int>,array<U,7>> samples;int lastS=0,lastScap=0;
 long long total=0,pass=0;map<tuple<int,int,int,int>,long long>hist;
 P27(const Input&i):I(i),M(i.M),S(i){
  n=M.Bs;assert(n==27&&M.c==3);
  SmallBasis I0;for(int e=0;e<64;e++){bool yes=true;for(int p=1;p<8;p++)yes&=S.OK[p][e];if(yes)I0.add(e);}
  assert(I0.rk==3 && I0.has(1)&&I0.has(2)&&I0.has(4));Iax={0,1,2};
  for(int p=1;p<8;p++){SmallBasis b=I0;for(int e=1;e<64;e++)if(S.OK[p][e]&&b.add(e))extra[p].push_back(e);assert(extra[p].size()<=2);}
  // reconstruct universal P0 and Wcap
  BasisT<4>P0;for(Big q:S.Qraw)P0.add(q);vector<Sig>piv;vector<Big>raw;vector<int>ld;
  for(auto&t:S.types){Sig z=t.s;Big q=t.opts[0].x;for(size_t k=0;k<piv.size();k++)if(z.get(ld[k])){z.x(piv[k]);q.x(raw[k]);}
   if(z.zero()){P0.add(q);continue;}int l=z.lead();for(size_t k=0;k<piv.size();k++)if(piv[k].get(l)){piv[k].x(z);raw[k].x(q);}piv.push_back(z);raw.push_back(q);ld.push_back(l);}
  // Canonical linear colour section restricts from P* to every pure P.
  // P0 signature is zero with respect to P*, so subtract section and read tau(w).
  Coord allco;for(U w:S.co.vec)assert(allco.add(w));for(auto&t:M.targets)allco.add(wOf(t));assert(allco.vec.size()==45);
  assert(P0.rk<=128);
  vector<UV> qrows(45);for(int v=0;v<3;v++)rels[v].resize(n);
  for(int j=0;j<P0.rk;j++){
    Big raw=P0.b[j];Sig e=eps(raw);
    for(int v=0;v<3;v++){U w=0,u;for(int k=0;k<54;k++)w|=(U)e.get(54*v+k)<<k;assert(S.co.get(w,u));for(int k=0;k<n;k++)if(u>>k&1){rels[v][k].flip(j);raw.x(S.ys[v][k]);}}
    assert(eps(raw).zero());U u;assert(allco.get(wOf(raw),u));for(int k=0;k<45;k++)if(u>>k&1)qrows[k].flip(j);
  }
  for(int k=0;k<n;k++)rels[3].push_back(qrows[k]);
  UV fixed[128];for(int k=n;k<45;k++){UV x=qrows[k];while(x.lead()>=0){int j=x.lead();if(fixed[j].lead()<0){fixed[j]=x;fixedrank++;break;}x.x(fixed[j]);}}
  assert(fixedrank==45-n);
  for(int v=0;v<4;v++)for(UV x:rels[v]){for(int j=127;j>=0;j--)if(fixed[j].lead()>=0&&((j<64?x.lo>>j:x.hi>>(j-64))&1))x.x(fixed[j]);resrels[v].push_back(x);}
  vector<U> W;zielPart(P0,W);SmallBasis pw;U pm[64]={};
  for(U w:W){U x=S.co.span.red(w),a=w;while(x){int k=63-__builtin_clzll(x);if(pw.b[k]){x^=pw.b[k];a^=pm[k];}else{pw.add(x);pm[k]=a;break;}}if(!x&&a){U u;assert(S.co.get(a,u));Wcap.push_back(u);}}
  dmax=n+pw.rk;assert(dmax==33);
  Evec=S.Eps.b;SmallBasis sb;Sig qv[64];
  for(Sig e:Evec){U x=sigmaOf(e);Sig a=e;while(x){int k=63-__builtin_clzll(x);if(sb.b[k]){x^=sb.b[k];a.x(qv[k]);}else{sb.add(x);qv[k]=a;break;}}if(!x&&!a.zero())Kvec.push_back(a);}
  s0=sb.rk;for(U w:sb.b)if(w){U a;assert(S.co.get(w,a));Scoords.push_back(a);}
  for(int v=0;v<3;v++)for(int k=0;k<n;k++){UV e,kb;for(size_t j=0;j<Evec.size();j++){U w=0,u;for(int q=0;q<54;q++)w|=(U)Evec[j].get(54*v+q)<<q;assert(S.co.get(w,u));if(u>>k&1)e.flip(j);}for(size_t j=0;j<Kvec.size();j++){U w=0,u;for(int q=0;q<54;q++)w|=(U)Kvec[j].get(54*v+q)<<q;assert(S.co.get(w,u));if(u>>k&1)kb.flip(j);}erows[v].push_back(e);krows[v].push_back(kb);}
 }
 int eval(U a,U b){
  vector<UV>e,k;for(int v=0;v<3;v++)for(U z:{a,b}){UV x,y;while(z){int i=__builtin_ctzll(z);z&=z-1;x.x(erows[v][i]);y.x(krows[v][i]);}e.push_back(x);k.push_back(y);}
  int S0=s0-rankUV(e)+rankUV(k);
  SmallBasis w;for(U z:Wcap)w.add(par(a&z)|(par(b&z)<<1));int D=dmax-2+w.rk;
  SmallBasis sr;for(U z:Scoords)sr.add(par(a&z)|(par(b&z)<<1));int Scap=s0-sr.rk;
  
  vector<UV> ee,all;for(int v=0;v<4;v++)for(U f:{a,b}){UV x,y;U z=f;while(z){int k=__builtin_ctzll(z);z&=z-1;x.x(rels[v][k]);y.x(resrels[v][k]);}if(v<3)ee.push_back(x);all.push_back(y);}
  lasttarget=fixedrank+rankUV(all)-rankUV(ee);
  hist[{D,S0,Scap,lasttarget}]++;lastD=D;lastS=S0;lastScap=Scap;total++;return D+S0>=45&&lasttarget==20;
 
 }
 int cov(const vector<int>&rows,int p,int e,int const eb[8][2])const{
   int u=0,rem=e,which=0;
   // Lp is constant 3-space plus at most two extras. extract extra coordinates.
   bool found=false;for(int j=0;j<(1<<(int)extra[p].size());j++){int x=e;for(int k=0;k<(int)extra[p].size();k++)if(j>>k&1)x^=extra[p][k];if((x&~7)==0){rem=x;which=j;found=true;break;}}assert(found);
   for(int j=0;j<rp[p];j++){bool v=par(rows[offset[p]+j]&rem);for(int k=0;k<(int)extra[p].size();k++)if(which>>k&1)v^=(eb[p][k]>>j)&1;if(v)u^=g[offset[p]+j];}
   return u;
 }
 void finish(const vector<int>&rows,const int eb[8][2]){
  for(int p=1;p<8;p++){SmallBasis r;for(int e=0;e<64;e++)if(S.OK[p][e])r.add(cov(rows,p,e,eb));if(r.rk!=rp[p])return;}
  U a=0,b=0;for(int j=0;j<n;j++){auto[p,e]=S.co.slot[j];int v=cov(rows,p,e,eb);if(v&1)a|=1ULL<<j;if(v&2)b|=1ULL<<j;}
  bool good=eval(a,b);if(good)pass++;
  auto key=make_tuple(lastD,lastS,lastScap,lasttarget);
  if(good||!samples.count(key)){array<U,7> out{};for(int p=1;p<8;p++)for(int e=0;e<64;e++)if(S.OK[p][e]&&!cov(rows,p,e,eb))out[p-1]|=1ULL<<e;
    if(!samples.count(key))samples[key]=out;
    if(good){if(lastD==32)tight.insert(out);else rest.insert(out);}
  }
 }
 void extraRec(int p,int k,const vector<int>&rows,int eb[8][2]){
   if(p==8){finish(rows,eb);return;}if(k==(int)extra[p].size()){extraRec(p+1,0,rows,eb);return;}
   for(int v=0;v<(1<<rp[p]);v++){eb[p][k]=v;extraRec(p,k+1,rows,eb);}
 }
 void caseG(){
   int m=g.size();if(m<2||m>5)return;U a=0,b=0;for(int i=0;i<m;i++){if(g[i]&1)a|=1ULL<<i;if(g[i]&2)b|=1ULL<<i;}
   SmallBasis rel;rel.add(a);rel.add(b);if(rel.rk!=2)return;
   SmallBasis cb;int piv[64]={};vector<int> rows;
   for(int i=0;i<m;i++){U z=rel.red(1ULL<<i);int x=0;while(z){int k=63-__builtin_clzll(z);if(cb.b[k]){z^=cb.b[k];x^=piv[k];}else{int j=cb.rk;cb.add(z);piv[k]=x^(1<<j);x=1<<j;break;}}rows.push_back(x);}
   assert(cb.rk==m-2);
   int eb[8][2]={};extraRec(1,0,rows,eb);
 }
 void rec(int p,int m){
   if(p==8){caseG();return;}offset[p]=m;rp[p]=0;rec(p+1,m);
   if(m<5){rp[p]=1;for(int v=1;v<4;v++){g.push_back(v);rec(p+1,m+1);g.pop_back();}}
   if(m<4){rp[p]=2;g.push_back(1);g.push_back(2);rec(p+1,m+2);g.pop_back();g.pop_back();}
 }
 void run(){rec(1,0);cout<<"P27 total "<<total<<" pass "<<pass<<" |";for(auto[k,v]:hist)cout<<" "<<get<0>(k)<<"/"<<get<1>(k)<<"/"<<get<2>(k)<<"/"<<get<3>(k)<<":"<<v;cout<<"\n";for(auto a:tight){cout<<"tight";for(U x:a)cout<<" "<<x;cout<<"\n";}cout<<"tight unique "<<tight.size()<<"\n";for(auto [k,a]:samples){cout<<"sample "<<get<0>(k)<<" "<<get<1>(k)<<" "<<get<2>(k)<<" "<<get<3>(k);for(U x:a)cout<<" "<<x;cout<<"\n";}cout<<"remaining unique in normalisation "<<rest.size()<<"\n";ofstream out("work/p27-remaining.txt");for(auto a:rest){for(int i=0;i<7;i++)out<<a[i]<<(i==6?'\n':' ');}}
};
int main(){while(true){Input I;if(!I.read(cin))break;if(I.M.Bs!=27)continue;P27 p(I);p.run();}}
