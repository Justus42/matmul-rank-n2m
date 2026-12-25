// Q feature test for the pure sextet models (m = 15, k_H = 15, dim K0 = 1) of
// chatgpt-m15-theta-vier.md.  Exact GF(2) arithmetic, no solver, no randomness.
//
// A model line is  "B* c famIndex p... | t0 t1 t2 | planes P"  (format of sext15).
// Label model: A = F2^3, V = F2^6 (labels g), X' = ker T in A (x) V^*  (18 bits, bit i*6+g).
// A bilinear form Phi on A x X' is given by a lift in A^* (x) A^* (x) V  (54 bits, bit (i*3+j)*6+g):
//     Phi(a, x) = sum Phi[i][j][g] a_i x_{j,g}.
// For a left factor (a0,a1) and right factor (b0,b1) put l(z) = z0 a0 + z1 a1, rho(z) = z1 b0 + z0 b1.
//   base equations (theta-drei 4):  l(z) x G_g rho(z) = chi N p_g(z),  N = a0 x a1
//   form equations (this report):   Phi(l(z), rho(z)) = chi (n(z) . N),  n in A (x) P2(z)
// A model passes for (Phi, n) iff all 45 targets lie in the span of the admissible products.
//
// Usage:  qmerk MODE < lines
//   base     recompute dim(targets cap span) without and with each plane  (check of the input)
//   u2       lines with planes != 0:  u = 2, feature rows = K0 rows, plane N_j = 0
//   u2free   counter-check: as u2 but the value of Phi on chi = 1 types is left free
//   u3       lines with planes == 0 and B* in {26,27}:  u = 3, feature rows = K0 rows
//   u3free   counter-check: as u3 but the value of Phi on chi = 1 types is left free
//   cover    lines whose form class is enumerated: brute-force count of all hyperplane
//            functionals against the orbit sizes of the representatives
//   sample K as u2/u3 on every line, but print every K-th candidate with its best count
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;

static int MASK=0;
static inline int par(U x){ return __builtin_parityll(x); }
static inline int cross3(int a,int b){ int x=0; for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3; x|=((((a>>j)&1)&((b>>k)&1))^(((a>>k)&1)&((b>>j)&1)))<<i;} return x; }
static inline int colg(U x,int g){ int a=0; for(int i=0;i<3;i++) a|=((x>>(i*6+g))&1)<<i; return a; }

// kernel of a system of linear forms (bit masks over n < 64 variables)
static vector<U> kernel(const vector<U>& eqs, int n){
  vector<U> piv(n,0);
  for(U e: eqs){ U x=e; while(x){ int k=63-__builtin_clzll(x); if(piv[k]) x^=piv[k]; else { piv[k]=x; break; } } }
  for(int k=0;k<n;k++) if(piv[k]) for(int j=k+1;j<n;j++) if(piv[j] && (piv[j]>>k&1)) piv[j]^=piv[k];
  vector<U> res;
  for(int f=0;f<n;f++) if(!piv[f]){ U x=1ULL<<f; for(int k=0;k<n;k++) if(piv[k] && (piv[k]>>f&1)) x|=1ULL<<k; res.push_back(x); }
  return res; }
struct SmallBasis { U b[64]; int rk=0; SmallBasis(){ memset(b,0,sizeof b); }
  bool add(U x){ while(x){ int k=63-__builtin_clzll(x); if(b[k]) x^=b[k]; else { b[k]=x; rk++; return true; } } return false; }
  bool has(U x) const { while(x){ int k=63-__builtin_clzll(x); if(!b[k]) return false; x^=b[k]; } return true; } };
// particular solution of  rows[i] . x = rhs[i]  (n < 63 variables); false if inconsistent
static bool solveAffine(const vector<U>& rows, const vector<int>& rhs, int n, U& sol){
  const U vars=(1ULL<<n)-1; vector<U> piv(n,0);
  for(size_t i=0;i<rows.size();i++){
    U x=rows[i] | ((U)rhs[i]<<n);                 // bit n carries the right-hand side
    while(x&vars){ int k=63-__builtin_clzll(x&vars); if(piv[k]) x^=piv[k]; else { piv[k]=x; break; } }
    if(!(x&vars) && x) return false; }            // 0 = 1
  sol=0;                                           // free variables 0, back substitution from the bottom
  for(int k=0;k<n;k++) if(piv[k]){
    int v=(piv[k]>>n)&1; v^=par(piv[k] & sol & ((1ULL<<k)-1)); if(v) sol|=1ULL<<k; }
  return true; }

struct Big { U w[4]; };
static inline void bx(Big& a,const Big& b){ for(int i=0;i<4;i++) a.w[i]^=b.w[i]; }
static inline bool bzero(const Big& a){ return !(a.w[0]|a.w[1]|a.w[2]|a.w[3]); }
static inline int blead(const Big& x){ for(int i=3;i>=0;i--) if(x.w[i]) return i*64+63-__builtin_clzll(x.w[i]); return -1; }
struct BigBasis { Big b[216]; bool h[216]; int rk=0; BigBasis(){ memset(h,0,sizeof h); }
  void add(Big x){ int k; while((k=blead(x))>=0){ if(h[k]) bx(x,b[k]); else { b[k]=x; h[k]=1; rk++; return; } } }
  // canonical residue modulo the span: one pass from the top clears every pivot position
  Big residue(Big x) const { for(int k=215;k>=0;k--) if(h[k] && (x.w[k>>6]>>(k&63)&1)) bx(x,b[k]); return x; } };
// A: (a0,a1) 3 bits each; B: (b0,b1) 18 bits each; position ((j*3+i)*36 + jj*18 + bit)
static Big tensor(int a0,int a1,U b0,U b1){ Big r{{0,0,0,0}}; int a[2]={a0,a1}; U b[2]={b0,b1};
  for(int j=0;j<2;j++) for(int i=0;i<3;i++) if(a[j]>>i&1) for(int jj=0;jj<2;jj++) for(int q=0;q<18;q++) if(b[jj]>>q&1){ int pos=(j*3+i)*36+jj*18+q; r.w[pos>>6]^=1ULL<<(pos&63);}
  return r; }

static const int MONO[6][2]={{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}};
// quadric q in Sym^2 A^* (x) V: 36 bits, bit k*6+g for monomial k
static int qeval(U q,int p){ int r=0; for(int k=0;k<6;k++) if((p>>MONO[k][0]&1) && (p>>MONO[k][1]&1)) r^=(q>>(6*k))&63; return r; }
static U upperLift(U q){ U F=0; for(int k=0;k<6;k++) F|=((q>>(6*k))&63ULL)<<((MONO[k][0]*3+MONO[k][1])*6); return F; }
static inline U bilinRow(U Phi,int a){ U m=0; for(int i=0;i<3;i++) if(a>>i&1) m^=(Phi>>(18*i))&0x3FFFFULL; return m; }

struct TypeBase { int a0,a1,N; vector<U> b0,b1; vector<int> chi; vector<Big> prod; };
struct Model {
  int Bs,c,fi,MM,planes; int p[3]; U T[3]; int pfull[6]; string head;
  vector<U> X; vector<Big> targets;
  int Tp[8][3]; vector<int> Lp[8];
  void init(){
    MM=6-c; for(int g=0;g<6;g++) pfull[g]= g<c?0:p[g-c];
    vector<U> teq(T,T+3); X=kernel(teq,18); if(X.size()!=15){ fprintf(stderr,"rank error\n"); exit(2); }
    for(int pp=0;pp<3;pp++) for(U y: X){ Big t=tensor(1<<pp,0,y,0); bx(t,tensor(0,1<<pp,0,y)); targets.push_back(t); }
    for(int pt=1;pt<8;pt++){ vector<U> rows; for(int k=0;k<3;k++){ int z=0; for(int i=0;i<3;i++) if(pt>>i&1) z^=(T[k]>>(6*i))&63; Tp[pt][k]=z; rows.push_back(z);} for(U x: kernel(rows,6)) Lp[pt].push_back((int)x); } }
  // solution space of the base equations for a left factor; plane != 0 forces chi = 0 off the plane
  TypeBase typeBase(int a0,int a1,int plane) const {
    TypeBase tb; tb.a0=a0; tb.a1=a1; int N=cross3(a0,a1); tb.N=N; const int nb=15; vector<U> rows;
    for(int g=0;g<6;g++){ int cols[15]; for(int q=0;q<nb;q++) cols[q]=colg(X[q],g);
      for(int m=0;m<3;m++) for(int l=0;l<3;l++){ U row=0;
        for(int q=0;q<nb;q++){ int y=cols[q]; int w0[3]={0,cross3(a0,y),cross3(a1,y)}; int w1[3]={cross3(a0,y),cross3(a1,y),0};
          if(w0[m]>>l&1) row|=1ULL<<q;
          if(w1[m]>>l&1) row|=1ULL<<(nb+q); }
        if((pfull[g]>>m&1) && (N>>l&1)) row|=1ULL<<(2*nb);
        rows.push_back(row); } }
    if(N && ((plane && par(N&plane)) || (MASK && !(MASK>>N&1)))) rows.push_back(1ULL<<(2*nb));
    for(U s: kernel(rows,2*nb+1)){ U b0=0,b1=0; for(int q=0;q<nb;q++){ if(s>>q&1) b0^=X[q]; if(s>>(nb+q)&1) b1^=X[q]; }
      tb.b0.push_back(b0); tb.b1.push_back(b1); tb.chi.push_back((s>>(2*nb))&1); tb.prod.push_back(tensor(a0,a1,b0,b1)); }
    return tb; }
};

static bool readModel(const string& line, Model& M){
  if(line.empty() || line[0]=='R') return false;
  size_t b1=line.find('|'), b2=line.find('|',b1+1); if(b1==string::npos||b2==string::npos) return false;
  istringstream h(line.substr(0,b1)), t(line.substr(b1+1,b2-b1-1)), pl(line.substr(b2+1));
  h>>M.Bs>>M.c>>M.fi; M.p[0]=M.p[1]=M.p[2]=0; for(int j=0;j<6-M.c;j++) h>>M.p[j];
  unsigned long long x; for(int k=0;k<3;k++){ t>>x; M.T[k]=x; } string w; pl>>w>>M.planes;
  M.head=line.substr(0,b2); while(!M.head.empty() && M.head.back()==' ') M.head.pop_back();
  M.init(); return true; }

// ---- the test for one form ------------------------------------------------------------------
struct FormTest {
  const Model& M; const vector<TypeBase>& base; int nN;            // number of n per coefficient: 4 (u=2) or 8 (u=3)
  int axes[3]; int naxes;
  FormTest(const Model& m,const vector<TypeBase>& b,int plane):M(m),base(b){
    naxes=0; for(int i=0;i<3;i++) if(!(plane>>i&1)) axes[naxes++]=1<<i; nN=1<<naxes; }
  // returns the best dim(targets cap span) over all n and the number of n with 45; freeNu: counter-check mode
  int run(U Phi,bool freeNu,int& npass,int& firstn,map<int,int>* hist=nullptr) const {
    BigBasis S0; struct Ext{ int N; bool has[8]; Big v[8]; }; vector<Ext> ex;
    for(const TypeBase& tb: base){
      U r0=bilinRow(Phi,tb.a0), r1=bilinRow(Phi,tb.a1);
      // signature of a base solution: bit0 chi, bit1..3 the three coefficients of Phi(l(z),rho(z))
      int psig[4]; Big pprod[4]; int np=0; int nb=tb.b0.size();
      for(int i=0;i<nb;i++){ int sig=tb.chi[i] | (par(r0&tb.b1[i])<<1) | ((par(r0&tb.b0[i])^par(r1&tb.b1[i]))<<2) | (par(r1&tb.b0[i])<<3);
        Big pr=tb.prod[i];
        for(int k=0;k<np;k++){ int lead=31-__builtin_clz(psig[k]); if(sig>>lead&1){ sig^=psig[k]; bx(pr,pprod[k]); } }
        if(sig){ // keep pivots reduced against each other
          int lead=31-__builtin_clz(sig);
          for(int k=0;k<np;k++) if(psig[k]>>lead&1){ psig[k]^=sig; bx(pprod[k],pr); }
          psig[np]=sig; pprod[np]=pr; np++; }
        else if(!bzero(pr)) S0.add(pr); }
      if(tb.N==0) continue;
      Ext e; e.N=tb.N; bool any=false;
      for(int nu=0;nu<8;nu++){ int want=1|(nu<<1); Big pr{{0,0,0,0}}; int s=want;
        for(int k=0;k<np;k++){ int lead=31-__builtin_clz(psig[k]); if(s>>lead&1){ s^=psig[k]; bx(pr,pprod[k]); } }
        e.has[nu]=(s==0); if(e.has[nu]){ e.v[nu]=pr; any=true; } }
      if(any) ex.push_back(e); }
    vector<Big> res; for(const Big& t: M.targets){ Big r=S0.residue(t); if(!bzero(r)) res.push_back(r); }
    for(Ext& e: ex) for(int nu=0;nu<8;nu++) if(e.has[nu]) e.v[nu]=S0.residue(e.v[nu]);
    int best=-1; npass=0; firstn=-1;
    int total= freeNu ? 1 : nN*nN*nN;
    for(int code=0; code<total; code++){
      int n[3]={0,0,0};
      if(!freeNu) for(int k=0;k<3;k++){ int v=(code/(k==0?1:(k==1?nN:nN*nN)))%nN; for(int t=0;t<naxes;t++) if(v>>t&1) n[k]|=axes[t]; }
      vector<Big> sp; vector<int> ld;
      auto reduceIn=[&](Big x){ for(size_t i=0;i<sp.size();i++) if(x.w[ld[i]>>6]>>(ld[i]&63)&1) bx(x,sp[i]); return x; };
      auto insert=[&](Big x){ x=reduceIn(x); if(bzero(x)) return false; int l=blead(x);
        // keep the list sorted by decreasing leading bit so that one pass reduces completely
        size_t pos=0; while(pos<ld.size() && ld[pos]>l) pos++; sp.insert(sp.begin()+pos,x); ld.insert(ld.begin()+pos,l); return true; };
      for(const Ext& e: ex){
        if(freeNu){ for(int nu=0;nu<8;nu++) if(e.has[nu]) insert(e.v[nu]); }
        else { int nu=0; for(int k=0;k<3;k++) nu|=par(n[k]&e.N)<<k; if(e.has[nu]) insert(e.v[nu]); } }
      int miss=0; for(const Big& t: res) if(insert(t)) miss++;
      int cnt=45-miss; if(hist) (*hist)[cnt]++;
      if(cnt>best) best=cnt;
      if(cnt==45){ if(!npass) firstn=code; npass++; } }
    return best; }
};

// ---- quadric classes ------------------------------------------------------------------------
struct Classes {            // structure of the pure potential space of a model
  int dimBstar, dimP1T, sigma; vector<U> annRows; vector<U> ann; SmallBasis p1t; vector<U> extra;
  Classes(const Model& M){
    for(int pt=1;pt<8;pt++) for(int eta: M.Lp[pt]){ U row=0; for(int k=0;k<6;k++) if((pt>>MONO[k][0]&1)&&(pt>>MONO[k][1]&1)) row^=(U)eta<<(6*k); annRows.push_back(row); }
    SmallBasis bs; for(U r: annRows) bs.add(r); dimBstar=bs.rk; ann=kernel(annRows,36);
    for(int k=0;k<3;k++) for(int x=0;x<3;x++){ U q=0; for(int i=0;i<3;i++){ U ti=(M.T[k]>>(6*i))&63; int a=min(i,x), b=max(i,x); int mi=-1; for(int m=0;m<6;m++) if(MONO[m][0]==a&&MONO[m][1]==b) mi=m; q^=ti<<(6*mi); } p1t.add(q); }
    dimP1T=p1t.rk; sigma=9-dimP1T; SmallBasis b=p1t; for(U q: ann) if(b.add(q)) extra.push_back(q); } };

struct Cand { int t[8]; long long orbit; };
// representatives of the functionals theta on the pure potential space with a pure hyperplane
// kernel, modulo GL(constant free labels) and the shifts of the free moving label
struct ThetaEnum {
  const Model& M; SmallBasis TS; vector<int> cst, mov; vector<int> extraGen[8]; int d; bool ok;
  ThetaEnum(const Model& m):M(m){
    for(int pt=1;pt<8;pt++) for(int k=0;k<3;k++) TS.add(M.Tp[pt][k]);
    ok=true; SmallBasis bs=TS;
    for(int g=0;g<6;g++){ if(TS.has(1ULL<<g)) continue; bs.add(1ULL<<g); (g<M.c?cst:mov).push_back(g); }
    // symmetry argument needs: T_Sigma spanned by moving unit labels, complement = free labels, at most one free moving label
    int unit=0; for(int g=0;g<6;g++) if(TS.has(1ULL<<g)){ unit++; if(g<M.c) ok=false; }
    if(unit!=TS.rk || bs.rk!=6 || mov.size()>1) ok=false;
    d=cst.size()+mov.size();
    for(int pt=1;pt<8;pt++){ SmallBasis b; for(int k=0;k<3;k++) b.add(M.Tp[pt][k]); for(int g=0;g<6;g++) if(TS.has(1ULL<<g) && b.add(1ULL<<g)) extraGen[pt].push_back(1<<g); } }
  long long orbitSize(int k,int pat) const { long long cnt=1; bool f1=false; long long half=1LL<<(d-1);
    for(int i=0;i<k;i++){ int f= mov.empty()?0:(pat>>i&1); long long ch;
      if(mov.empty()) ch=(1LL<<d)-(1LL<<i);
      else if(!f) ch= half - (f1 ? (1LL<<(i-1)) : (1LL<<i));
      else ch= half - (f1 ? (1LL<<(i-1)) : 0);
      if(ch<=0) return 0;
      cnt*=ch; f1 = f1 || f; }
    return cnt; }
  vector<Cand> list() const { vector<Cand> out;
    for(int k=1;k<=d && k<=6;k++){
      for(int S=1;S<128;S++){ if(__builtin_popcount(S)!=k+1) continue; vector<int> pts; for(int i=0;i<7;i++) if(S>>i&1) pts.push_back(i+1);
        int npat= mov.empty()?1:(1<<k);
        for(int pat=0;pat<npat;pat++){ vector<int> hs; size_t ci=0; bool lead=false, good=true;
          for(int i=0;i<k;i++){ int f= mov.empty()?0:(pat>>i&1);
            if(f && !lead){ lead=true; hs.push_back(1<<mov[0]); }
            else { if(ci>=cst.size()){ good=false; break; } hs.push_back((1<<cst[ci]) | (f?(1<<mov[0]):0)); ci++; } }
          if(!good) continue; int s=0; for(int h: hs) s^=h; hs.push_back(s);
          long long orb=orbitSize(k,pat);
          int nopt=1; vector<int> sz; for(int pt: pts){ sz.push_back(1<<extraGen[pt].size()); nopt*=sz.back(); }
          for(int code=0;code<nopt;code++){ Cand c; memset(c.t,0,sizeof c.t); c.orbit=orb; int r=code;
            for(size_t i=0;i<pts.size();i++){ int e=r%sz[i]; r/=sz[i]; int ex=0; for(size_t t=0;t<extraGen[pts[i]].size();t++) if(e>>t&1) ex^=extraGen[pts[i]][t]; c.t[pts[i]]=hs[i]^ex; }
            out.push_back(c); } } } }
    for(int pt=1;pt<8;pt++) for(int e=1;e<(1<<extraGen[pt].size());e++){ Cand c; memset(c.t,0,sizeof c.t); c.orbit=1; int ex=0; for(size_t t=0;t<extraGen[pt].size();t++) if(e>>t&1) ex^=extraGen[pt][t]; c.t[pt]=ex; out.push_back(c); }
    return out; }
  // dimension of sum_p p^2 (x) (L_p cap theta_p^perp)
  int pureDim(const int t[8]) const { int tot=0; vector<U> all;
    for(int pt=1;pt<8;pt++){ vector<U> rows; for(int k=0;k<3;k++) rows.push_back(M.Tp[pt][k]); rows.push_back(t[pt]); tot+=kernel(rows,6).size(); for(U r: rows) all.push_back(r); }
    return tot-(int)kernel(all,6).size(); }
  bool solveQ(const int t[8],U& q) const { vector<U> rows; vector<int> rhs;
    for(int pt=1;pt<8;pt++) for(int eta: M.Lp[pt]){ U row=0; for(int k=0;k<6;k++) if((pt>>MONO[k][0]&1)&&(pt>>MONO[k][1]&1)) row^=(U)eta<<(6*k); rows.push_back(row); rhs.push_back(par((U)(eta&t[pt]))); }
    return solveAffine(rows,rhs,36,q); }
  // brute force: number of nonzero theta = (theta_p in V/T(p)), sum in T_Sigma, with a pure hyperplane kernel
  long long bruteCount() const {
    // theta_p = (h_p in V/T_Sigma (d bits), e_p in T_Sigma/T(p)); condition nu = r' + 1
    int ne[8]; for(int pt=1;pt<8;pt++) ne[pt]=extraGen[pt].size();
    long long total=0; int h[8];
    // number of extra choices with e != 0 / e == 0 is handled by multiplicity: for h_p != 0 all 2^ne count,
    // for h_p == 0 the point is in the support iff e_p != 0
    function<void(int,int)> rec=[&](int pt,int sum){
      if(pt==7){ h[7]=sum;
        int basis[8]; int r=0; int nz=0; memset(basis,0,sizeof basis);
        for(int q=1;q<8;q++){ int x=h[q]; if(x) nz++; for(int b=d-1;b>=0;b--) if(x>>b&1){ if(basis[b]) x^=basis[b]; else { basis[b]=x; r++; break; } } }
        // points with h = 0 may carry a nonzero extra: choose a subset Z of them of size z with nu = nz + z = r + 1
        if(nz>r+1) return; int z=r+1-nz;
        long long ways=1; for(int q=1;q<8;q++) if(h[q]) ways*=(1LL<<ne[q]);
        if(z==0){ if(nz>0) total+=ways; return; }
        if(z==1){ long long s=0; for(int q=1;q<8;q++) if(!h[q]) s+=(1LL<<ne[q])-1; total+=ways*s; return; }
        // z >= 2 cannot occur: nz <= r+1 and nz >= r+1 whenever nz > 0 (sum zero), so z >= 2 needs nz = 0, r = 0, z = 1
        return; }
      for(int x=0;x<(1<<d);x++){ h[pt]=x; rec(pt+1,sum^x); } };
    rec(1,0); return total; }
};

int main(int argc,char** argv){
  if(argc<2){ fprintf(stderr,"usage: qmerk MODE [K] < model lines\n"); return 1; }
  string mode=argv[1]; long long stride= argc>2 ? atoll(argv[2]) : 0;
  string line; long long sampleCtr=0;
  while(getline(cin,line)){
    Model M; if(!readModel(line,M)) continue; size_t at=line.find(" | normals "); if(at!=string::npos){int a,b; if(sscanf(line.c_str()+at," | normals %d,%d",&a,&b)!=2)return 2; MASK=(1<<a)|(1<<b); M.head += " | normals "+to_string(a)+","+to_string(b); } else MASK=0;
    vector<pair<int,int>> As; for(int a0=0;a0<8;a0++) for(int a1=0;a1<8;a1++) if(a0||a1) As.push_back({a0,a1});
    if(mode=="base"){
      int pl=0, c0=-1;
      for(int n=0;n<8;n++){ vector<TypeBase> base; for(auto& a: As) base.push_back(M.typeBase(a.first,a.second,n));
        FormTest ft(M,base,0); int np,fn; int best=ft.run(0,true,np,fn); if(n==0) c0=best; else if(best==45) pl|=1<<n; }
      printf("%s | base %d planes %d\n",M.head.c_str(),c0,pl); continue; }
    bool isU2 = (mode=="u2"||mode=="u2free"), isU3=(mode=="u3"||mode=="u3free"), isCover=(mode=="cover"), isSample=(mode=="sample");
    int u, plane;
    if(M.planes){ u=2; plane= M.planes==2?1:(M.planes==4?2:4); if(M.planes!=2&&M.planes!=4&&M.planes!=16){ fprintf(stderr,"plane set\n"); return 2; } }
    else { u=3; plane=0; }
    if((isU2&&u!=2)||(isU3&&u!=3)) continue;
    Classes C(M); int dimP=29-u;                // purity: dim P = 29 - u
    if(u==3 && C.dimBstar>27) continue;        // codimension two: not enumerated
    if(C.dimBstar<dimP){ printf("%s | u %d | B* %d < %d\n",M.head.c_str(),u,C.dimBstar,dimP); continue; }
    bool freeNu=(mode=="u2free"||mode=="u3free");
    vector<TypeBase> base; if(!isCover) for(auto& a: As) base.push_back(M.typeBase(a.first,a.second,plane));
    FormTest ft(M,base,plane);
    int nForms=u+C.sigma-2;                     // dim of Z modulo the alternating forms
    if(nForms!=1){ printf("%s | u %d | sigma %d | forms %d (not handled)\n",M.head.c_str(),u,C.sigma,nForms); continue; }
    if(C.dimBstar==dimP){                       // the form class is forced by the model
      if(isCover) continue;
      if(C.extra.size()!=1){ fprintf(stderr,"forced class not unique\n"); return 2; }
      map<int,int> hist; int np,fn; int best=ft.run(upperLift(C.extra[0]),freeNu,np,fn,&hist);
      printf("%s | u %d | sigma %d | forced q %09llx | best %d pass %d | hist",M.head.c_str(),u,C.sigma,(unsigned long long)C.extra[0],best,np);
      for(auto& kv: hist) printf(" %d:%d",kv.first,kv.second); printf("\n");
      if(isSample){ printf("F %s | q %09llx | best %d\n",M.head.c_str(),(unsigned long long)C.extra[0],best); }
      continue; }
    // codimension one: enumerate the functionals theta up to symmetry
    if(C.dimBstar!=dimP+1 || C.dimBstar+C.dimP1T!=36){ printf("%s | u %d | class space not a hyperplane register\n",M.head.c_str(),u); continue; }
    ThetaEnum E(M); if(!E.ok){ printf("%s | u %d | symmetry normal form not available\n",M.head.c_str(),u); continue; }
    vector<Cand> cands=E.list();
    if(isCover){ long long orb=0; for(const Cand& c: cands){ if(E.pureDim(c.t)!=dimP){ fprintf(stderr,"representative without pure hyperplane\n"); return 2; } orb+=c.orbit; }
      long long br=E.bruteCount();
      printf("%s | u %d | representatives %zu | orbit sum %lld | brute force %lld | %s\n",M.head.c_str(),u,cands.size(),orb,br,orb==br?"equal":"DIFFERENT"); continue; }
    map<int,int> hist; int surv=0; vector<string> rest;
    for(const Cand& c: cands){
      if(E.pureDim(c.t)!=dimP){ fprintf(stderr,"representative without pure hyperplane\n"); return 2; }
      U q; if(!E.solveQ(c.t,q)){ fprintf(stderr,"no quadric for theta\n"); return 2; }
      // q must reproduce theta: q(p) = t_p modulo T(p)
      for(int pt=1;pt<8;pt++){ SmallBasis b; for(int k=0;k<3;k++) b.add(M.Tp[pt][k]); if(!b.has(qeval(q,pt)^c.t[pt])){ fprintf(stderr,"quadric check\n"); return 2; } }
      int np,fn; int best=ft.run(upperLift(q),freeNu,np,fn); hist[best]++;
      if(isSample && stride && (sampleCtr++ % stride)==0){ printf("C %s | t",M.head.c_str()); for(int pt=1;pt<8;pt++) printf(" %d",c.t[pt]); printf(" | q %09llx | best %d\n",(unsigned long long)q,best); }
      if(best==45){ surv++; char buf[256]; int o=snprintf(buf,sizeof buf,"S %s | t",M.head.c_str()); for(int pt=1;pt<8;pt++) o+=snprintf(buf+o,sizeof buf-o," %d",c.t[pt]); snprintf(buf+o,sizeof buf-o," | q %09llx | n %d | pass %d",(unsigned long long)q,fn,np); rest.push_back(buf); } }
    printf("%s | u %d | sigma %d | candidates %zu | survivors %d | hist",M.head.c_str(),u,C.sigma,cands.size(),surv);
    for(auto& kv: hist) printf(" %d:%d",kv.first,kv.second); printf("\n");
    if(!isSample) for(auto& s: rest) printf("%s\n",s.c_str());
    fflush(stdout); }
  return 0; }
