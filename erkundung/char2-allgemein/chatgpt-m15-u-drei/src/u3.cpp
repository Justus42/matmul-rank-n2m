// m15 u=3, exact arithmetic. Adapted model/type/Theta generator from
// Opus qpf.cpp and Fable qmerk.cpp; prior Dot chatgpt-m15-qp-rest checker.
// New in this task: three-reference DFS (sigma=0)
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

// ---- theta enumeration (qmerk.cpp) ------------------------------------------------------------
struct Classes {            // structure of the pure potential space of a model
  int dimBstar, dimP1T, sigma; vector<U> annRows; vector<U> ann; SmallBasis p1t; vector<U> extra;
  Classes(const Model& M){
    for(int pt=1;pt<8;pt++) for(int eta: M.Lp[pt]){ U row=0; for(int k=0;k<6;k++) if((pt>>MONO[k][0]&1)&&(pt>>MONO[k][1]&1)) row^=(U)eta<<(6*k); annRows.push_back(row); }
    SmallBasis bs; for(U r: annRows) bs.add(r); dimBstar=bs.rk; ann=kernel(annRows,36);
    for(int k=0;k<3;k++) for(int x=0;x<3;x++){ U q=0; for(int i=0;i<3;i++){ U ti=(M.T[k]>>(6*i))&63; int a=min(i,x), b=max(i,x); int mi=-1; for(int m=0;m<6;m++) if(MONO[m][0]==a&&MONO[m][1]==b) mi=m; q^=ti<<(6*mi); } p1t.add(q); }
    dimP1T=p1t.rk; sigma=9-dimP1T; SmallBasis b=p1t; for(U q: ann) if(b.add(q)) extra.push_back(q); } };


struct Cand { int t[8]; long long orbit; };
struct ThetaEnum {
  const Model& M; SmallBasis TS; vector<int> cst, mov; vector<int> extraGen[8]; int d; bool ok;
  ThetaEnum(const Model& m):M(m){
    for(int pt=1;pt<8;pt++) for(int k=0;k<3;k++) TS.add(M.Tp[pt][k]);
    ok=true; SmallBasis bs=TS;
    for(int g=0;g<6;g++){ if(TS.has(1ULL<<g)) continue; bs.add(1ULL<<g); (g<M.c?cst:mov).push_back(g); }
    int unit=0; for(int g=0;g<6;g++) if(TS.has(1ULL<<g)){ unit++; if(g<M.c) ok=false; }
    if(unit!=TS.rk || bs.rk!=6 || mov.size()>1) ok=false;
    d=cst.size()+mov.size();
    for(int pt=1;pt<8;pt++){ SmallBasis b; for(int k=0;k<3;k++) b.add(M.Tp[pt][k]); for(int g=0;g<6;g++) if(TS.has(1ULL<<g) && b.add(1ULL<<g)) extraGen[pt].push_back(1<<g); } }
  vector<Cand> list() const { vector<Cand> out;
    for(int k=1;k<=d && k<=6;k++){
      for(int S=1;S<128;S++){ if(__builtin_popcount(S)!=k+1) continue; vector<int> pts; for(int i=0;i<7;i++) if(S>>i&1) pts.push_back(i+1);
        int npat= mov.empty()?1:(1<<k);
        for(int pat=0;pat<npat;pat++){ vector<int> hs; size_t ci=0; bool lead=false, good=true;
          for(int i=0;i<k;i++){ int f= mov.empty()?0:(pat>>i&1);
            if(f && !lead){ lead=true; hs.push_back(1<<mov[0]); }
            else { if(ci>=cst.size()){ good=false; break; } hs.push_back((1<<cst[ci]) | (f?(1<<mov[0]):0)); ci++; } }
          if(!good) continue; int s=0; for(int h: hs) s^=h; hs.push_back(s);
          int nopt=1; vector<int> sz; for(int pt: pts){ sz.push_back(1<<extraGen[pt].size()); nopt*=sz.back(); }
          for(int code=0;code<nopt;code++){ Cand c; memset(c.t,0,sizeof c.t); c.orbit=0; int r=code;
            for(size_t i=0;i<pts.size();i++){ int e=r%sz[i]; r/=sz[i]; int ex=0; for(size_t t=0;t<extraGen[pts[i]].size();t++) if(e>>t&1) ex^=extraGen[pts[i]][t]; c.t[pts[i]]=hs[i]^ex; }
            out.push_back(c); } } } }
    for(int pt=1;pt<8;pt++) for(int e=1;e<(1<<extraGen[pt].size());e++){ Cand c; memset(c.t,0,sizeof c.t); c.orbit=0; int ex=0; for(size_t t=0;t<extraGen[pt].size();t++) if(e>>t&1) ex^=extraGen[pt][t]; c.t[pt]=ex; out.push_back(c); }
    return out; }
  int pureDim(const int t[8]) const { int tot=0; vector<U> all;
    for(int pt=1;pt<8;pt++){ vector<U> rows; for(int k=0;k<3;k++) rows.push_back(M.Tp[pt][k]); rows.push_back(t[pt]); tot+=kernel(rows,6).size(); for(U r: rows) all.push_back(r); }
    return tot-(int)kernel(all,6).size(); }
  bool solveQ(const int t[8],U& q) const { vector<U> rows; vector<int> rhs;
    for(int pt=1;pt<8;pt++) for(int eta: M.Lp[pt]){ U row=0; for(int k=0;k<6;k++) if((pt>>MONO[k][0]&1)&&(pt>>MONO[k][1]&1)) row^=(U)eta<<(6*k); rows.push_back(row); rhs.push_back(par((U)(eta&t[pt]))); }
    return solveAffine(rows,rhs,36,q); }
};

// ---- per type: base solutions sorted by the form signature ------------------------------------
struct TypeSig { int a0,a1,N; vector<Big> s0; bool has[8]; Big rep[8]; };
static TypeSig typeSig(const TypeBase& tb,U Phi){
  TypeSig T; T.a0=tb.a0; T.a1=tb.a1; T.N=tb.N; U r0=bilinRow(Phi,tb.a0), r1=bilinRow(Phi,tb.a1);
  int psig[4]; Big pprod[4]; int np=0;
  for(size_t i=0;i<tb.b0.size();i++){ int sig=tb.chi[i] | (par(r0&tb.b1[i])<<1) | ((par(r0&tb.b0[i])^par(r1&tb.b1[i]))<<2) | (par(r1&tb.b0[i])<<3);
    Big pr=tb.prod[i];
    for(int k=0;k<np;k++){ int lead=31-__builtin_clz(psig[k]); if(sig>>lead&1){ sig^=psig[k]; pr.x(pprod[k]); } }
    if(sig){ int lead=31-__builtin_clz(sig); for(int k=0;k<np;k++) if(psig[k]>>lead&1){ psig[k]^=sig; pprod[k].x(pr); } psig[np]=sig; pprod[np]=pr; np++; }
    else if(!pr.zero()) T.s0.push_back(pr); }
  for(int nu=0;nu<8;nu++){ int want=1|(nu<<1); Big pr; int s=want;
    for(int k=0;k<np;k++){ int lead=31-__builtin_clz(psig[k]); if(s>>lead&1){ s^=psig[k]; pr.x(pprod[k]); } }
    T.has[nu]=(s==0); if(T.has[nu]) T.rep[nu]=pr; }
  return T; }
static int zielDim(const BasisT<4>& R,const Model& M){ BasisT<4> R2=R; int r0=R2.rk; for(const Big& t: M.targets) R2.add(t); return 45-(R2.rk-r0); }
// tau^{-1}(S cap Ziel) as 54-bit vectors
static void zielPart(const BasisT<4>& S, vector<U>& W){ vector<Sig> es; vector<Big> pr; vector<int> ld;
  for(auto& b: S.b){ Sig s=eps(b); Big x=b; for(size_t k=0;k<es.size();k++) if(s.get(ld[k])){ s.x(es[k]); x.x(pr[k]); }
    if(s.zero()){ W.push_back(wOf(x)); continue; } int l=s.lead(); for(size_t k=0;k<es.size();k++) if(es[k].get(l)){ es[k].x(s); pr[k].x(x);} es.push_back(s); pr.push_back(x); ld.push_back(l); } }
// Sigma(eps(S) cap P^3) for P^3 = span of the slots (p,v,eta), eta in Np[p]: the residues of the
// eps vectors modulo P^3 are eliminated with the eps vectors carried along; every dependency is an
// element of the intersection, and these span it.  Sigma = sum of the three colour blocks.
static U sigmaOf(const Sig& s){ U w=0; for(int v=0;v<3;v++) for(int q=0;q<54;q++) if(s.get(v*54+q)) w^=1ULL<<q; return w; }
static int sigmaDim(const BasisT<3>& Eps, const vector<int>* Np){
  BasisT<3> P3; for(int p=1;p<8;p++) for(int v=0;v<3;v++) for(int eta: Np[p]) P3.add(slotVec(p,v,eta));
  vector<Sig> res, pay; vector<int> ld; SmallBasis Sb;
  for(auto& e: Eps.b){ Sig r=P3.red(e), x=e;
    for(size_t k=0;k<res.size();k++) if(r.get(ld[k])){ r.x(res[k]); x.x(pay[k]); }
    if(r.zero()){ Sb.add(sigmaOf(x)); continue; }
    int l=r.lead(); for(size_t k=0;k<res.size();k++) if(res[k].get(l)){ res[k].x(r); pay[k].x(x); }
    res.push_back(r); pay.push_back(x); ld.push_back(l); }
  return Sb.rk; }

// ---- everything that depends on one theta -------------------------------------------------------
struct ThetaData {
  const Model& M; int plane; vector<TypeSig> TS; vector<int> Np[8]; BasisT<4> S0Y, S0O, S0all, Ymax; vector<U> Y0; SmallBasis Pb; int slack; vector<Big> tgRes; vector<array<Big,8>> repRes;
  int zViol=0, psiViol=0;
  ThetaData(const Model& m,int pl,const vector<TypeBase>& base,const int t[8], U forced=0):M(m),plane(pl){
    U q=forced; if(!forced && !ThetaEnum(m).solveQ(t,q)){ fprintf(stderr,"no quadric\n"); exit(2); }
    U Phi=upperLift(q);
    for(auto& tb: base) TS.push_back(typeSig(tb,Phi));
    for(auto& T: TS) for(auto& b: T.s0) (T.N? S0O:S0Y).add(b);
    S0all=S0O; for(auto& b: S0Y.b) S0all.add(b);
    slack=-26; for(int p=1;p<8;p++){ vector<U> rows; for(int k=0;k<3;k++) rows.push_back(M.Tp[p][k]); rows.push_back(t[p]); for(U x: kernel(rows,6)) Np[p].push_back((int)x); slack+=Np[p].size(); }
    for(int p=1;p<8;p++) for(int v=0;v<3;v++) for(int eta: Np[p]){ Big pr[2]; pairProducts(p,v,eta,pr); Ymax.add(pr[0]); Ymax.add(pr[1]); }
    zielPart(Ymax,Y0);
    for(auto &t: M.targets){Big z=S0all.red(t);if(!z.zero())tgRes.push_back(z);}
    for(auto &t:TS){array<Big,8> z;for(int nu=0;nu<8;nu++)if(t.has[nu])z[nu]=S0all.red(t.rep[nu]);repRes.push_back(z);}
    for(int p=1;p<8;p++) for(int eta: Np[p]) Pb.add(ax(p,pe(p,eta)));
    // structure checks: (Z) every chi = 0 solution with zero form value of an Omega type is
    // a product (a0,a1; a1 (x) eta, a0 (x) eta);  (PSI) its target part modulo P depends only on the line
    map<pair<int,int>,U> psi; // (line mask, eta) -> class
    for(auto& T: TS){ if(!T.N) continue; BasisT<4> S; for(auto& b: T.s0) S.add(b);
      SmallBasis L0,L1; for(int x: M.Lp[T.a0]) L0.add(x); for(int x: M.Lp[T.a1]) L1.add(x);
      BasisT<4> Qs; for(int eta=1;eta<64;eta++) if(L0.has(eta)&&L1.has(eta)){ Big Qp=tensor(T.a0,T.a1,pe(T.a1,eta),pe(T.a0,eta)); if(S.red(Qp).zero()){ Qs.add(Qp);
          if(inAll(eta,T.a0)&&inAll(eta,T.a1)&&inAll(eta,T.a0^T.a1)){ U w=psiOf(T.a0,T.a1,eta); int Lm=(1<<T.a0)|(1<<T.a1)|(1<<(T.a0^T.a1)); auto key=make_pair(Lm,eta); if(psi.count(key) && psi[key]!=w) psiViol++; psi[key]=w; } } }
      if(Qs.rk!=S.rk) zViol++; } }
  bool inAll(int eta,int p) const { SmallBasis b; for(int x: Np[p]) b.add(x); return b.has(eta); }
  Big Yof(int p,int v,int eta) const { Big pr[2]; pairProducts(p,v,eta,pr); Sig target=slotVec(p,v,eta);
    for(int m=1;m<4;m++){ Big s; if(m&1) s.x(pr[0]); if(m&2) s.x(pr[1]); if(eps(s)==target) return s; } fprintf(stderr,"no Y\n"); exit(3); }
  U psiOf(int a0,int a1,int eta) const { Big z=tensor(a0,a1,pe(a1,eta),pe(a0,eta)); z.x(Yof(a0,0,eta)); z.x(Yof(a1,1,eta)); z.x(Yof(a0^a1,2,eta));
    if(!eps(z).zero()){ fprintf(stderr,"psi not a target\n"); exit(3);} return Pb.red(wOf(z)); }
  // n code -> exponents, as in qmerk.cpp (u = 2: two axes outside the plane normal)
  void nOf(int code,int n[3]) const { int axes[3],naxes=0; for(int i=0;i<3;i++) if(!(plane>>i&1)) axes[naxes++]=1<<i; int nN=1<<naxes;
    for(int k=0;k<3;k++){ n[k]=0; int v=(code/(k==0?1:(k==1?nN:nN*nN)))%nN; for(int t=0;t<naxes;t++) if(v>>t&1) n[k]|=axes[t]; } }
  bool fast(int code)const{
    int n[3];nOf(code,n);BasisT<4> R;
    for(size_t i=0;i<TS.size();i++){auto&T=TS[i];if(!T.N)continue;int nu=0;for(int k=0;k<3;k++)nu|=par(n[k]&T.N)<<k;if(T.has[nu])R.add(repRes[i][nu]);}
    for(auto &t:tgRes)if(!R.red(t).zero())return false;
    return true;
  }
  struct Res { bool fable=false, gamma=false; int chi1=0, D=0, dimS=0, dYW=0, baseR=0, rmax=0; };
  Res evalN(int code, BasisT<4>* P0out=nullptr) const {
    Res r; int n[3]; nOf(code,n);
    BasisT<4> R=S0all; vector<pair<int,Big>> reps; SmallBasis Ns;
    for(auto& T: TS) if(T.N){ int nu=0; for(int k=0;k<3;k++) nu|=par(n[k]&T.N)<<k; if(T.has[nu]){ R.add(T.rep[nu]); reps.push_back({T.N,T.rep[nu]}); Ns.add(T.N);} }
    r.chi1=(int)reps.size()-Ns.rk;
    if(zielDim(R,M)<45) return r; r.fable=true;
    // Gamma condition: chi = 1 representatives only in combinations with sum N = 0
    BasisT<4> P0=S0O; { vector<int> ps; vector<Big> pp; for(auto& rp: reps){ int s=rp.first; Big pr=rp.second; for(size_t k=0;k<ps.size();k++){ int l=31-__builtin_clz(ps[k]); if(s>>l&1){ s^=ps[k]; pr.x(pp[k]); } } if(!s){ P0.add(pr); continue; } ps.push_back(s); pp.push_back(pr); } }
    { BasisT<4> RA=P0; for(auto& b: S0Y.b) RA.add(b); r.gamma = zielDim(RA,M)==45; }
    vector<U> W0; zielPart(P0,W0); SmallBasis YW; for(U w: Y0) YW.add(w); for(U w: W0) YW.add(w); r.dYW=YW.rk; r.rmax=r.dYW-19;
    BasisT<3> Eps; for(auto& b: P0.b) Eps.add(eps(b));
    BasisT<3> Q=Eps; for(int p=1;p<8;p++) for(int v=0;v<3;v++) for(int eta: Np[p]) Q.add(slotVec(p,v,eta)); r.D=Q.rk-Eps.rk;
    r.dimS=sigmaDim(Eps,Np); r.baseR=26-r.dimS;
    if(P0out) *P0out=P0;
    return r; }
};

// New exact necessary test. All colour constraints refer to the actual EY.
struct Coord {
 SmallBasis span; U piv[64]={}; vector<U> vec; vector<pair<int,int>> slot; int jdim=0; U pmask[8]={};
 bool add(U x,int p,int eta){U y=x,a=1ULL<<vec.size(); while(y){int k=63-__builtin_clzll(y);if(span.b[k]){y^=span.b[k];a^=piv[k];}else{span.add(y);piv[k]=a;vec.push_back(x);slot.push_back({p,eta});return true;}}return false;}
 bool get(U x,U& a)const{a=0;while(x){int k=63-__builtin_clzll(x);if(!span.b[k])return false;x^=span.b[k];a^=piv[k];}return true;}
};
struct Force{
 struct Part{int p,v;U w;}; vector<vector<Part>> variants[3];
 U psi=0; bool good=true;
};
struct CS {
 SmallBasis all, cv[3], cp[8], ss, psi;
 BasisT<3> er;
};
struct Search {
 const ThetaData& TD; const Model&M; int rem,chi1; Coord co; SmallBasis Sb; BasisT<3> Eps; Sig er[3][28]; U sr[28]; Big ys[3][28]; vector<int> ishifts; U lc[8][64]={};
 vector<Force> rain; vector<int> rn;
 struct Opt{Big x; Sig e;}; struct T{int a,b,n;vector<Opt> opts;};
 vector<T> types; long long nodes=0,rnodes=0,passed=0,faildirect=0,failbudget=0,failrank=0,leaves=0; bool limit=false; long long cap=1000000; int best=0;
 Search(const ThetaData&td,int code,const ThetaData::Res&r):TD(td),M(td.M),rem(r.rmax-r.baseR),chi1(r.chi1){
   BasisT<4>P0;TD.evalN(code,&P0);for(auto&b:P0.b)Eps.add(eps(b));
   BasisT<3>P3;for(int p=1;p<8;p++)for(int v=0;v<3;v++)for(int e:TD.Np[p])P3.add(slotVec(p,v,e));vector<Sig> res,pay;vector<int> ld;
   for(auto&e:Eps.b){Sig z=P3.red(e),x=e;for(size_t k=0;k<res.size();k++)if(z.get(ld[k])){z.x(res[k]);x.x(pay[k]);}if(z.zero()){Sb.add(sigmaOf(x));continue;}int l=z.lead();for(size_t k=0;k<res.size();k++)if(res[k].get(l)){res[k].x(z);pay[k].x(x);}res.push_back(z);pay.push_back(x);ld.push_back(l);}
   if(Sb.rk!=r.dimS)abort();
   SmallBasis I;for(int e=1;e<64;e++){bool yes=true;for(int p=1;p<8;p++)yes&=TD.inAll(e,p);if(yes)I.add(e);}
   for(int e=0;e<64;e++)if(I.has(e))ishifts.push_back(e);
   for(int p=1;p<8;p++)for(U e:I.b)if(e)co.add(ax(p,pe(p,e)),p,e);co.jdim=co.vec.size();
   for(int p=1;p<8;p++)for(int e:TD.Np[p]){int k=co.vec.size();if(co.add(ax(p,pe(p,e)),p,e))co.pmask[p]|=1ULL<<k;}
   if(co.vec.size()!=26 || co.jdim!=6*TD.slack)abort();
   for(int p=1;p<8;p++)for(int e=0;e<64;e++)if(TD.inAll(e,p)){if(!co.get(ax(p,pe(p,e)),lc[p][e]))abort();}
   for(int k=0;k<26;k++){auto[p,e]=co.slot[k];sr[k]=Sb.red(co.vec[k]);for(int v=0;v<3;v++){er[v][k]=Eps.red(slotVec(p,v,e));ys[v][k]=TD.Yof(p,v,e);}}
   int n[3];TD.nOf(code,n);
   for(auto&t:TD.TS)if(t.N){
     int nu=0;for(int k=0;k<3;k++)nu|=par(n[k]&t.N)<<k;
     if(t.has[nu]){T ty;ty.a=t.a0;ty.b=t.a1;ty.n=t.N;BasisT<4>B;for(auto&b:t.s0)B.add(b);int num=1<<B.rk;for(int i=0;i<num;i++){Big x=t.rep[nu];for(int j=0;j<B.rk;j++)if(i>>j&1)x.x(B.b[j]);ty.opts.push_back({x,eps(x)});}types.push_back(ty);}
     for(int e=1;e<64;e++)if(TD.inAll(e,t.a0)&&TD.inAll(e,t.a1)&&TD.inAll(e,t.a0^t.a1)){
       Big x=tensor(t.a0,t.a1,pe(t.a1,e),pe(t.a0,e));Force f=make(x,eps(x));if(!f.good)abort();rain.push_back(f);rn.push_back(t.N);
     }
   }
   if((int)types.size()!=chi1+3)abort();sort(types.begin(),types.end(),[](auto&a,auto&b){return make_tuple(a.opts.size(),a.n,a.b,a.a)<make_tuple(b.opts.size(),b.n,b.b,b.a);});
 }
 Force make(Big x,Sig e)const{
   Force f;
   for(int v=0;v<3;v++){U w=0;for(int k=0;k<54;k++)w|=(U)e.get(v*54+k)<<k;U a;if(!co.get(w,a)){f.good=false;return f;}
     for(int k=0;k<26;k++)if(a>>k&1)x.x(ys[v][k]);
     int eta[8]={};for(int k=0;k<26;k++)if(a>>k&1){auto[p,l]=co.slot[k];eta[p]^=l;}
     for(int d:ishifts){if(!a&&d)continue;vector<Force::Part> z;for(int p=1;p<8;p++){int l=eta[p]^d;if(l)z.push_back({p,v,lc[p][l]});}f.variants[v].push_back(z);}
   }
   if(!eps(x).zero())abort();f.psi=TD.Pb.red(wOf(x));return f;
 }
 bool part(CS&s,const vector<Force::Part>&parts,bool budget=true){
   for(auto[p,v,w]:parts){
     if(!w)abort();
     if(s.cp[p].has(w)){if(!s.cv[v].has(w)){faildirect++;return false;}continue;}
     if(!s.all.add(w)){faildirect++;return false;}s.cp[p].add(w);s.cv[v].add(w);
     Sig e;U z=0;while(w){int k=__builtin_ctzll(w);w&=w-1;e.x(er[v][k]);z^=sr[k];}s.er.add(e);s.ss.add(z);
     if(budget&&s.er.rk-s.ss.rk>rem){failbudget++;return false;}
   }return true;
 }
 template<class F> bool forceEach(const CS&s,const Force&f,F callback,int v=0){
   if(!f.good)return false;
   if(v==3){CS t=s;t.psi.add(f.psi);return callback(t);}
   for(auto&parts:f.variants[v]){CS t=s;if(part(t,parts)&&forceEach(t,f,callback,v+1))return true;}
   return false;
 }
 bool possible(const CS&s,const Force&f){return forceEach(s,f,[](CS&){return true;});}
 // Only a rank upper bound for the rainbow completion; exact rejection if even all individually compatible fail.
 bool rainbowBound(CS&s,int count){
   SmallBasis b=s.psi;for(auto&f:rain)if(!b.has(f.psi)){if(possible(s,f))b.add(f.psi);}
   best=max(best,b.rk); if(b.rk<18){failrank++;return false;}return true;
 }
 // choose first selected type with each independent normal as reference;
 // every other choice is a Gamma-kernel generator. Unselected types allowed.
 bool dfs(int i,vector<int>& nn,vector<Opt>& oo,CS&s){
   ++nodes;int left=types.size()-i;SmallBasis b=s.psi;for(auto&f:rain)b.add(f.psi);
   int missing=max(0,left-(3-(int)nn.size()));
   if(b.rk+missing<19){failrank++;return false;}
   if(i==(int)types.size()){if(nn.size()!=3)return false;leaves++;return true;}
   auto&t=types[i];int mask=-1;for(int j=0;j<(1<<(int)nn.size());j++){int n=0;for(size_t k=0;k<nn.size();k++)if(j>>k&1)n^=nn[k];if(n==t.n){mask=j;break;}}
   for(auto&o:t.opts){
     if(mask<0){nn.push_back(t.n);oo.push_back(o);bool z=dfs(i+1,nn,oo,s);nn.pop_back();oo.pop_back();if(z)return true;}
     else {Big x=o.x;Sig e=o.e;for(size_t k=0;k<nn.size();k++)if(mask>>k&1){x.x(oo[k].x);e.x(oo[k].e);}Force f=make(x,e);if(forceEach(s,f,[&](CS&ss){return dfs(i+1,nn,oo,ss);}))return true;}
   }
   return dfs(i+1,nn,oo,s);
 }
 bool run(){CS s;vector<int> nn;vector<Opt> oo;return dfs(0,nn,oo,s);}

};
static string thetaStr(const int t[8]){ string s; for(int p=1;p<8;p++){ s+=" "; s+=to_string(t[p]); } return s; }

int main(int argc,char**argv){
 string mode=argc>1?argv[1]:"run"; long cap=argc>2?atol(argv[2]):0;
 string line;while(getline(cin,line)){
 Model M;if(!readModel(line,M))continue;if(M.planes)continue;Classes CL(M);if(CL.sigma!=0 || (M.Bs!=26 && M.Bs!=27))abort();
 vector<TypeBase> base;for(int a=0;a<8;a++)for(int b=0;b<8;b++)if(a||b)base.push_back(M.typeBase(a,b,0));
 ThetaEnum E(M);vector<Cand>C;U forced=0;
 if(M.Bs==26){Cand t;memset(&t,0,sizeof t);C.push_back(t);if(CL.extra.size()!=1)abort();forced=CL.extra[0];}
 else {if(!E.ok)abort();C=E.list();}
 long fable=0,fc=0,gammaX=0,rankX=0,rest=0,excluded=0,open=0,nodes=0,leaf=0;int maxnodes=0;map<string,int> hist;bool exported[4][3]={};
 for(auto&c:C){if(E.pureDim(c.t)!=26)abort();ThetaData TD(M,0,base,c.t,forced);if(TD.zViol||TD.psiViol)abort();bool any=false;
  for(int code=0;code<512;code++){if(!TD.fast(code))continue;fable++;any=true;auto r=TD.evalN(code);if(!r.fable)abort();if(!r.gamma){gammaX++;continue;}if(r.baseR>r.rmax){rankX++;continue;}
   rest++;int rem=r.rmax-r.baseR;
   char k[100];snprintf(k,sizeof k,"rem%d/s%d/chi%d",rem,TD.slack,r.chi1);hist[k]++;
   if(mode=="sample"){if(rem<4&&TD.slack<3&&!exported[rem][TD.slack]){exported[rem][TD.slack]=true;U q=forced;if(!forced&&!E.solveQ(c.t,q))abort();int n[3];TD.nOf(code,n);printf("CASE %s | t%s | n %d | q %llu | nxyz %d %d %d | slack %d rem %d chi %d\n",M.head.c_str(),thetaStr(c.t).c_str(),code,(unsigned long long)q,n[0],n[1],n[2],TD.slack,rem,r.chi1);}continue;}
   if(mode=="rank"){printf("R %s | t%s | n %d | rem %d slack %d chi %d\n",M.head.c_str(),thetaStr(c.t).c_str(),code,rem,TD.slack,r.chi1);continue;}
   if(cap && rest>cap)continue;
   Search S(TD,code,r);if(mode=="relax")S.rem=26;bool pass=S.run();nodes+=S.nodes;leaf+=S.leaves;maxnodes=max(maxnodes,(int)S.nodes);
   if(pass)open++;else excluded++;
   printf("N %s | t%s | n %d | rem %d slack %d chi %d | %s %lld %lld %lld %lld %lld\n",M.head.c_str(),thetaStr(c.t).c_str(),code,rem,TD.slack,r.chi1,pass?"REST":"OUT",S.nodes,S.leaves,S.faildirect,S.failbudget,S.failrank);fflush(stdout);
  }if(any)fc++;
 }
 printf("M %s | classes %zu fable %ld/%ld gammaX %ld rankX %ld rest %ld out %ld open %ld nodes %ld leaf %ld max %d |",M.head.c_str(),C.size(),fc,fable,gammaX,rankX,rest,excluded,open,nodes,leaf,maxnodes);for(auto&kv:hist)printf(" %s:%d",kv.first.c_str(),kv.second);printf("\n");fflush(stdout);
 }return 0;
}
