// Pure sextet register for k_H = 15, m = 15 (rows "Qp", dim K0 = 1 branch).
// Independent implementation; exact GF(2) arithmetic, no solver, no randomness.
//
// Usage: sext15 c minB mode [part nparts [stride]]
//   c      number of constant labels (3 or 4); moving labels: 6-c
//   minB   lower bound for B* (pure potential dimension)
//   mode   0 normal
//          1 counter-check: chi independent per moving label (relaxed coupling)
//          2 counter-check: k_H = 15 condition det M(v) != 0 dropped
//          3 counter-check: J2 swap dropped in rho (wrong model, must change output)
//   part/nparts  split the Q orbit list (orbit index mod nparts == part)
//   stride       if > 0: also print every stride-th rejected model as "R dim ..."
//
// Output, one line per (T, family) whose universal product span contains all
// 45 targets (the histogram counts dim(target span cap product span)):  B* c famIndex p_moving... | t0 t1 t2 | planes P
// where P is the bit set of planes n (1..7) for which the u=2 test
// (chi_t N_t in the plane {N : n.N = 0}) still reaches all 45 targets.
// Summary lines on stderr.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;

static int C, MM, MODE;
static int N1,N2,S1,S2;

struct Basis { U b[64]; int rk=0; Basis(){memset(b,0,sizeof b);}
  bool add(U x){ while(x){int k=63-__builtin_clzll(x); if(b[k]) x^=b[k]; else {b[k]=x; rk++; return true;} } return false; }
  bool has(U x) const { while(x){int k=63-__builtin_clzll(x); if(!b[k]) return false; x^=b[k];} return true; } };

static vector<U> kernel(const vector<U>& eqs, int n){
  U piv[64]; memset(piv,0,sizeof piv);
  for(U e: eqs){ U x=e; while(x){int k=63-__builtin_clzll(x); if(piv[k]) x^=piv[k]; else {piv[k]=x; break;}} }
  for(int k=0;k<n;k++) if(piv[k]) for(int j=k+1;j<n;j++) if(piv[j] && (piv[j]>>k&1)) piv[j]^=piv[k];
  vector<U> res;
  for(int f=0; f<n; f++) if(!piv[f]){ U x=1ULL<<f; for(int k=0;k<n;k++) if(piv[k] && (piv[k]>>f&1)) x|=1ULL<<k; res.push_back(x); }
  return res; }

struct Big { U w[4]; };
struct BigBasis { Big b[256]; bool h[256]; BigBasis(){ memset(h,0,sizeof h);}
  static int lead(const Big& x){ for(int i=3;i>=0;i--) if(x.w[i]) return i*64+63-__builtin_clzll(x.w[i]); return -1; }
  void add(Big x){ int k; while((k=lead(x))>=0){ if(h[k]){ for(int i=0;i<4;i++) x.w[i]^=b[k].w[i]; } else { b[k]=x; h[k]=1; return; } } }
  bool contains(Big x) const { int k; while((k=lead(x))>=0){ if(!h[k]) return false; for(int i=0;i<4;i++) x.w[i]^=b[k].w[i]; } return true; } };
// A: 6 bits, bit j*3+i = A[i][j] (column j = a_j);  B: 36 bits, row 0 bits 0..17, row 1 bits 18..35
static Big tensor(int A, U B){ Big r{{0,0,0,0}}; for(int s=0;s<6;s++) if(A>>s&1) for(int q=0;q<36;q++) if(B>>q&1){ int pos=s*36+q; r.w[pos>>6]^=1ULL<<(pos&63);} return r; }
static inline int cross3(int a,int b){ int x=0; for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3; x|=((((a>>j)&1)&((b>>k)&1))^(((a>>k)&1)&((b>>j)&1)))<<i;} return x; }
// X' coordinates: bit i*6+g = x[i][g]  (A-coordinate i, label g)
static inline int colg(U x,int g){ int a=0; for(int i=0;i<3;i++) a|=((x>>(i*6+g))&1)<<i; return a; }
static U pmul(U a,U b){ U r=0; while(b){ if(b&1) r^=a; a<<=1; b>>=1;} return r; }

static void subspaces(int n,int kmax, vector<vector<int>>& out){
  for(int k=0;k<=kmax;k++){ vector<int> piv(k);
    function<void(int,int)> ch=[&](int i,int st){
      if(i==k){ vector<pair<int,int>> fr; for(int r=0;r<k;r++) for(int j=piv[r]+1;j<n;j++){ bool isp=false; for(int s=0;s<k;s++) if(piv[s]==j) isp=true; if(!isp) fr.push_back({r,j}); }
        int F=fr.size(); for(long m=0;m<(1L<<F);m++){ vector<int> rows(k); for(int r=0;r<k;r++) rows[r]=1<<piv[r]; for(int t=0;t<F;t++) if(m>>t&1) rows[fr[t].first]|=1<<fr[t].second; out.push_back(rows);} return; }
      for(int p=st;p<=n-(k-i);p++){ piv[i]=p; ch(i+1,p+1);} };
    ch(0,0); } }
static vector<int> canon(const vector<int>& v){ vector<int> b; for(int x: v){ for(int y: b){ int k=31-__builtin_clz(y); if(x>>k&1) x^=y; } if(x){ int k=31-__builtin_clz(x); for(int &y: b) if(y>>k&1) y^=x; b.push_back(x);} } sort(b.begin(),b.end()); return b; }
static U keyof(const vector<int>& b){ U k=0; for(size_t i=0;i<b.size();i++) k|=(U)b[i]<<(12*i); return k; }
// Q: 3x MM matrix, bit i*MM+g
static int rowAdd(int m,int i,int j){ int r=m; for(int g=0; g<MM; g++) if(m>>(j*MM+g)&1) r^=1<<(i*MM+g); return r; }
static int colAdd(int m,int i,int j){ int r=m; for(int a=0;a<3;a++) if(m>>(a*MM+j)&1) r^=1<<(a*MM+i); return r; }
static vector<vector<int>> qOrbitReps(long &total){
  set<U> all; vector<vector<int>> ss; subspaces(3*MM,3,ss);
  for(auto& v: ss) if(v.size()==3) all.insert(keyof(canon(v)));
  total=all.size(); vector<vector<int>> reps; set<U> seen;
  for(U k0: all){ if(seen.count(k0)) continue; vector<int> b0={int(k0&4095),int(k0>>12&4095),int(k0>>24&4095)};
    reps.push_back(b0); vector<vector<int>> st={b0}; seen.insert(k0);
    while(!st.empty()){ auto cur=st.back(); st.pop_back();
      // transvections generate GL_n(F2): row additions (outer GL3), column additions (moving GL_MM)
      for(int side=0; side<2; side++){ int n= side?MM:3; for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(i!=j){
        vector<int> nb; for(int x: cur) nb.push_back(side? colAdd(x,i,j) : rowAdd(x,i,j));
        auto cb=canon(nb); U k=keyof(cb); if(!seen.count(k)){ seen.insert(k); st.push_back(cb);} } } } }
  if(seen.size()!=all.size()){ fprintf(stderr,"orbit cover error\n"); exit(2);} return reps; }

struct Fam { int p[3]; };
static vector<Fam> families(){ vector<Fam> f;
  if(MM==2){ for(int a=1;a<8;a++) for(int b=1;b<8;b++) if(a!=b) f.push_back({{a,b,0}}); }
  else { for(int a=1;a<8;a++) for(int b=1;b<8;b++) for(int c=1;c<8;c++) if(a!=b && c!=a && c!=b && c!=(a^b)) f.push_back({{a,b,c}}); }
  return f; }
// quadric p: bit0 z0^2, bit1 z0 z1, bit2 z1^2; dehomogenised at v=(1,z): bit m -> z^m
static U detPoly(const U T[3], const Fam& f){
  U M[3][3];
  for(int i=0;i<3;i++) for(int k=0;k<3;k++){ U s=0; for(int j=0;j<MM;j++){ int g=C+j; if(T[k]>>(i*6+g)&1) s^=(U)f.p[j]; } M[i][k]=s; }
  return pmul(M[0][0], pmul(M[1][1],M[2][2]) ^ pmul(M[1][2],M[2][1]))
       ^ pmul(M[0][1], pmul(M[1][0],M[2][2]) ^ pmul(M[1][2],M[2][0]))
       ^ pmul(M[0][2], pmul(M[1][0],M[2][1]) ^ pmul(M[1][1],M[2][0])); }

// dimension of (target span cap universal product span); plane = normal vector (0 = no u-restriction)
static int productTest(const U T[3], const Fam& f, int plane){
  BigBasis S; vector<U> teq(T,T+3); vector<U> X = kernel(teq,18);
  if(X.size()!=15){ fprintf(stderr,"rank error\n"); exit(2);}
  for(int A=1; A<64; A++){
    int a0=A&7, a1=A>>3; int N=cross3(a0,a1);
    int nchi = (MODE==1)? MM : 1; int nv=36+nchi;
    vector<U> eqs; for(int k=0;k<3;k++){ eqs.push_back(T[k]); eqs.push_back(T[k]<<18); }
    for(int g=0; g<6; g++){
      U co[3][3]; memset(co,0,sizeof co);
      for(int q=0;q<36;q++){ U b0 = q<18 ? (1ULL<<q) : 0, b1 = q>=18 ? (1ULL<<(q-18)) : 0;
        int y0=colg(b0,g), y1=colg(b1,g);
        // rho(z) = z1*b0 + z0*b1 (J2 swap);  l(z) = z0*a0 + z1*a1
        int W[3];
        if(MODE!=3){ W[0]=cross3(a0,y1); W[1]=cross3(a0,y0)^cross3(a1,y1); W[2]=cross3(a1,y0); }
        else       { W[0]=cross3(a0,y0); W[1]=cross3(a0,y1)^cross3(a1,y0); W[2]=cross3(a1,y1); }
        for(int m=0;m<3;m++) for(int l=0;l<3;l++) if(W[m]>>l&1) co[m][l]|=1ULL<<q; }
      int pg = 0; if(g>=C && N) {int s = N==N1?S1:(N==N2?S2:0); pg=(int)pmul(f.p[g-C],s); } int chibit = (MODE==1 && g>=C) ? 36+(g-C) : 36;
      for(int m=0;m<3;m++) for(int l=0;l<3;l++){ U e=co[m][l]; if((pg>>m&1) && (N>>l&1)) e|=1ULL<<chibit; eqs.push_back(e); } }
    if(N && N!=N1 && N!=N2) for(int j=36;j<nv;j++) eqs.push_back(1ULL<<j);
    for(U x: kernel(eqs, nv)){ U B = x & ((1ULL<<36)-1); if(B) S.add(tensor(A,B)); } }
  // dim(span of the 45 targets  cap  product span) = 45 - (number of targets that enlarge the span);
  // basis independent, and 45 iff every target lies in the product span
  int grow=0;
  for(int p=0;p<3;p++) for(U y: X){ Big t=tensor(1<<p, y); Big t2=tensor(1<<(3+p), y<<18); for(int i=0;i<4;i++) t.w[i]^=t2.w[i]; if(!S.contains(t)){ S.add(t); grow++; } }
  return 45-grow; }

#ifndef NOMAIN
int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: sext15 c minB mode [part nparts]\n"); return 1; }
  C=atoi(argv[1]); int MINB=atoi(argv[2]); MODE=atoi(argv[3]); int part=argc>4?atoi(argv[4]):0, np=argc>5?atoi(argv[5]):1; long long stride=argc>6?atoll(argv[6]):0; MM=6-C;
  long totalQ; auto reps=qOrbitReps(totalQ); auto fams=families();
  fprintf(stderr,"c=%d moving=%d Qspaces=%ld orbits=%zu families=%zu mode=%d part=%d/%d\n",C,MM,totalQ,reps.size(),fams.size(),MODE,part,np);
  long long nT=0,nInj=0,nB=0,nDet=0,nPass=0; map<int,long long> hist;
  for(size_t qi=0; qi<reps.size(); qi++){ if((int)(qi%np)!=part) continue;
    auto& Q=reps[qi];
    vector<int> mcol(MM,0); for(int k=0;k<3;k++) for(int i=0;i<3;i++) for(int j=0;j<MM;j++) if(Q[k]>>(i*MM+j)&1) mcol[j]|=1<<(k*3+i);
    auto rb=canon(mcol); set<int> pivs; for(int y: rb) pivs.insert(31-__builtin_clz(y));
    vector<int> comp; for(int i=0;i<9;i++) if(!pivs.count(i)) comp.push_back(1<<i);
    vector<vector<int>> subs; subspaces(comp.size(), C, subs);
    for(auto& L: subs){
      vector<int> ccol(C,0); for(size_t r=0;r<L.size();r++){ int v=0; for(size_t t=0;t<comp.size();t++) if(L[r]>>t&1) v^=comp[t]; ccol[r]=v; }
      U T[3]={0,0,0};
      for(int k=0;k<3;k++) for(int i=0;i<3;i++){ for(int g=0; g<C; g++) if(ccol[g]>>(k*3+i)&1) T[k]|=1ULL<<(i*6+g); for(int j=0;j<MM;j++) if(Q[k]>>(i*MM+j)&1) T[k]|=1ULL<<(i*6+C+j); }
      nT++;
      // V -> Hom(X,A) injective: no label vector lambda with A* (x) lambda inside T (dim T = 3, so T would equal it)
      { Basis tb; for(int k=0;k<3;k++) tb.add(T[k]); bool bad=false;
        for(int lam=1; lam<64; lam++){ bool all3=true; for(int i=0;i<3;i++) if(!tb.has((U)lam<<(6*i))) all3=false; if(all3) bad=true; }
        if(bad) continue; }
      nInj++;
      int sum=0; Basis all; for(int p=1;p<8;p++){ Basis lp; for(int k=0;k<3;k++){ U z=0; for(int i=0;i<3;i++) if(p>>i&1) z^=(T[k]>>(6*i))&63; lp.add(z); all.add(z);} sum+=lp.rk; }
      int Bs=36-sum+all.rk; if(Bs<MINB) continue; nB++;
      for(size_t fi=0; fi<fams.size(); fi++){
        if(MODE!=2 && detPoly(T,fams[fi])==0) continue; nDet++;
        int cnt=productTest(T,fams[fi],0); hist[cnt]++;
        if(cnt<45 && stride && (nDet%stride)==0){ printf("R %d %d %d %zu",cnt,Bs,C,fi); for(int j=0;j<MM;j++) printf(" %d",fams[fi].p[j]); printf(" | %llu %llu %llu | -\n",(unsigned long long)T[0],(unsigned long long)T[1],(unsigned long long)T[2]); }
        if(cnt==45){ nPass++; int pl=0; for(int n=1;n<8;n++) if(productTest(T,fams[fi],n)==45) pl|=1<<n;
          printf("%d %d %zu",Bs,C,fi); for(int j=0;j<MM;j++) printf(" %d",fams[fi].p[j]); printf(" | %llu %llu %llu | planes %d\n",(unsigned long long)T[0],(unsigned long long)T[1],(unsigned long long)T[2],pl); fflush(stdout);} } } }
  fprintf(stderr,"T %lld injective %lld B*>=%d %lld detOK-models %lld full-span %lld\n",nT,nInj,MINB,nB,nDet,nPass);
  long long s=0; for(auto& [k,v]: hist) s+=v; fprintf(stderr,"histogram dim:count");
  for(auto& [k,v]: hist) fprintf(stderr," %d:%lld",k,v); fprintf(stderr," (sum %lld)\n",s);
}
#endif
