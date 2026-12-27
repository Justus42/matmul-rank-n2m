// Exact width-zero Brent test with labels for saturated H6 (profile 14.3, pi' = 2,
// rho' = 0, kappa0 = 12, s_* = 0, j = 14, b = 25) at u = 0, u = 1, and u = 2.
//
// Transfer of Satz 1 (opus-14-3-h6-saettigt.md):
//   In all three cases u in {0, 1, 2}, |Omega| = 17 + u, kappa0 = 12, leaving
//   (17 + u) - 12 - u = 5 non-reference active Omega and 2 reference products
//   R_1, R_2 forming a basis of D = V/B = F2^2 (2-u Y-references, u Omega-references).
//   For each non-reference active Omega_j with label t_j in F2^2 \ {0},
//   Omega_j + t_{j,1} R_1 + t_{j,2} R_2 in Pi^{-1}(B) = sigma(B) (+) tau(E).
//   Its tau-part e_j = psi(Omega_j) + t_{j,1} psi(R_1) + t_{j,2} psi(R_2) must
//   span Q = E / (B^E + C_in), dim Q = 42 - 25 - 12 = 5.
//
// Usage: brent_u12 models.txt MODE TARGET [START STEP]
//   MODE 0: u = 0, both Y at one point (42 cases/model)
//   MODE 1: u = 1, 1 Y (21 placements) x 1 Omega (42 placements) = 882 cases/model
//   MODE 2: u = 2, 2 Omega unordered pairs (42*43/2 = 903 cases/model)
//   MODE 3: u = 0, Y at distinct points P < Q (189 cases/model)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static inline int par(u64 v){return __builtin_parityll(v);}
static inline int msb64(u64 v){return 63-__builtin_clzll(v);}
static inline int msb128(u128 v){u64 h=(u64)(v>>64); return h?127-__builtin_clzll(h):63-__builtin_clzll((u64)v);}
int TARGET=5;

struct Ech {
  u64 p[64]; u64 pmask=0; int r=0;
  inline void clear(){ pmask=0; r=0; }
  inline u64 red(u64 v) const {
    while(v){
      int b=msb64(v);
      if(!(pmask>>b&1)) return v;
      v^=p[b];
    }
    return 0;
  }
  inline u64 fred(u64 v) const {
    u64 m = pmask;
    while(m){
      int b = 63 - __builtin_clzll(m);
      m ^= 1ULL << b;
      if(v >> b & 1) v ^= p[b];
    }
    return v;
  }
  inline bool add(u64 v){
    v = red(v);
    if(!v) return false;
    int b = msb64(v);
    p[b] = v; pmask |= 1ULL << b; r++;
    return true;
  }
  inline int basis_to(u64* out) const {
    int n=0; u64 m=pmask;
    while(m){ int b=63-__builtin_clzll(m); m^=1ULL<<b; out[n++]=p[b]; }
    return n;
  }
};

struct CanonKey {
  int r; u64 h; u64 v[56];
  bool operator==(const CanonKey& o) const {
    if(r!=o.r || h!=o.h) return false;
    return memcmp(v, o.v, r*sizeof(u64))==0;
  }
};
struct CanonHash {
  size_t operator()(const CanonKey& k) const { return (size_t)k.h; }
};
inline void make_canon(const Ech& E, CanonKey& k){
  u64 q[64]; u64 m = E.pmask;
  int idx[64], n=0;
  while(m){ int b = __builtin_ctzll(m); m &= m-1; q[b]=E.p[b]; idx[n++]=b; }
  for(int i=0;i<n;i++){
    int b=idx[i]; u64 qb=q[b]; u64 bit=1ULL<<b;
    for(int j=i+1;j<n;j++){ int c=idx[j]; if(q[c]&bit) q[c]^=qb; }
  }
  k.r=n;
  u64 h = 1469598103934665603ULL ^ (u64)n;
  for(int i=0;i<n;i++){
    u64 val = q[idx[n-1-i]];
    k.v[i]=val;
    h ^= val + 0x9e3779b97f4a7c15ULL + (h<<6) + (h>>2);
  }
  k.h=h;
}

vector<u64> nullspace(const vector<u64>&rows,int n){
  vector<u64> piv(n,0);
  for(u64 r:rows){ for(int b=n-1;b>=0;b--) if((r>>b&1)&&piv[b]) r^=piv[b];
    if(r){int b=msb64(r); for(int c=0;c<n;c++) if(piv[c]&&(piv[c]>>b&1)) piv[c]^=r; piv[b]=r;} }
  vector<u64> out;
  for(int f=0;f<n;f++){ if(piv[f]) continue; u64 v=1ULL<<f; for(int b=0;b<n;b++) if(piv[b]&&(piv[b]>>f&1)) v|=1ULL<<b; out.push_back(v);}
  return out;
}

struct Model {
  int mm, sidx, k; int T[12][3];
  vector<pair<pair<int,int>,vector<int>>> groups;
  int x[12], y[12];
  vector<u64> annB[3]; vector<u64> Qs; int nc[3], off[3], ntot;
  u64 annEval[3][8][14]; int Qe[8][14];
  int beta[3];
};
static inline u64 ten(int a,u64 v){u64 t=0; for(int j=0;j<3;j++) if(a>>j&1) t|=v<<(14*j); return t;}
bool parse(const string&line, Model&M){
  vector<string> parts; {size_t s=0; while(true){size_t e=line.find(" | ",s); parts.push_back(line.substr(s,e==string::npos?string::npos:e-s)); if(e==string::npos) break; s=e+3;}}
  if(parts.size()!=7) return false;
  M.mm=stoi(parts[0]); M.sidx=stoi(parts[1]); M.k=stoi(parts[2]);
  {istringstream is(parts[3]); for(int i=0;i<12;i++){string t; is>>t; int p=t[0]-'0', q=t[1]-'0'; M.T[i][0]=p; M.T[i][1]=q; M.T[i][2]=p^q;}}
  {istringstream is(parts[4]); string g; M.groups.clear(); while(is>>g){int c=g[0]-'0', p=g[1]-'0'; vector<int> b; string rest=g.substr(3); stringstream ss(rest); string tok; while(getline(ss,tok,',')) b.push_back(stoi(tok)); M.groups.push_back({{c,p},b});}}
  {istringstream is(parts[5]); for(int i=0;i<12;i++) is>>M.x[i];}
  {istringstream is(parts[6]); for(int i=0;i<12;i++) is>>M.y[i];}
  return true;
}
bool setup(Model&M){
  vector<u64> BE;
  for(int c=0;c<3;c++){ vector<u64> Bc; int bc=0;
    for(auto&g:M.groups) if(g.first.first==c) for(int w:g.second){Bc.push_back(ten(g.first.second,w)); bc++;}
    M.beta[c]=bc; M.annB[c]=nullspace(Bc,42); M.nc[c]=M.annB[c].size(); for(u64 v:Bc) BE.push_back(v);}
  M.off[0]=0; M.off[1]=M.nc[0]; M.off[2]=M.nc[0]+M.nc[1]; M.ntot=M.off[2]+M.nc[2];
  if(M.ntot>128) return false;
  for(int i=0;i<12;i++) BE.push_back(ten(M.T[i][1],M.x[i]));
  M.Qs=nullspace(BE,42); if(M.Qs.size()!=5) return false;
  for(int c=0;c<3;c++) for(int a=1;a<8;a++) for(int j=0;j<14;j++){u64 v=0; u64 t=ten(a,1ULL<<j); for(int f=0;f<M.nc[c];f++) if(par(M.annB[c][f]&t)) v|=1ULL<<f; M.annEval[c][a][j]=v;}
  for(int a=1;a<8;a++) for(int j=0;j<14;j++){int v=0; u64 t=ten(a,1ULL<<j); for(int f=0;f<5;f++) if(par(M.Qs[f]&t)) v|=1<<f; M.Qe[a][j]=v;}
  return true;
}

int yr(int nc,int c){ if(c==nc) return 0; if(nc==2) return c==0?1:2; if(nc==0) return c==1?2:3; return c==0?1:3; }
struct RefSpec { bool is_omega; int p, q, nc; };
static vector<RefSpec> ALL_REFS;
static int OTYPE[42][2];
void init_refs(){
  ALL_REFS.clear();
  for(int P=1;P<8;P++) for(int nc=0;nc<3;nc++) ALL_REFS.push_back({false, P, 0, nc});
  int k=0;
  for(int p=1;p<8;p++) for(int q=1;q<8;q++) if(p!=q){
    OTYPE[k][0]=p; OTYPE[k][1]=q; k++;
    ALL_REFS.push_back({true, p, q, 0});
  }
}

struct RemData {
  int nrem;
  uint8_t pbit[28];
  u128 rcol[28];
  u64 rtag[28];
  int g1_n;
  u64 g1_b[33];
  uint8_t g1_has_e;
  uint8_t g1_er;
  uint8_t g1_eb[5];
};

struct ModelCache {
  int m_r[42];
  u64 m_eb[42][5];
  RemData rd[42][63];
};

void build_cache(const Model&M, ModelCache&C, int rlo, int rhi){
  u128 rc[63][28]; u64 rq[63][28];
  for(int ri=rlo;ri<rhi;ri++){
    const RefSpec&R = ALL_REFS[ri];
    for(int ab=0;ab<2;ab++) for(int j=0;j<14;j++){
      int idx=14*ab+j; u128 col=0; u64 qv=0;
      if(!R.is_omega){
        for(int c=0;c<3;c++){int m=yr(R.nc,c); if(m>>ab&1) col|=(u128)M.annEval[c][R.p][j]<<M.off[c];}
        if(R.nc!=1) qv=(u64)M.Qe[R.p][j];
      } else {
        int l[3]={R.p, R.q, R.p^R.q};
        if(ab==0) col=((u128)M.annEval[0][l[0]][j]<<M.off[0])|((u128)M.annEval[2][l[2]][j]<<M.off[2]);
        else      col=((u128)M.annEval[1][l[1]][j]<<M.off[1])|((u128)M.annEval[2][l[2]][j]<<M.off[2]);
        qv=(u64)M.Qe[l[1]][j];
      }
      rc[ri][idx]=col; rq[ri][idx]=qv;
    }
  }
  for(int ki=0;ki<42;ki++){
    int p=OTYPE[ki][0], q=OTYPE[ki][1], r=p^q;
    u128 pc[128]; u64 pe[128]; u64 hm0=0, hm1=0;
    Ech Me;
    auto ins_xy=[&](u128 col, u64 tag){
      while(col){
        int b=msb128(col);
        bool hb=(b<64)?(hm0>>b&1):(hm1>>(b-64)&1);
        if(!hb){ pc[b]=col; pe[b]=tag; if(b<64) hm0|=1ULL<<b; else hm1|=1ULL<<(b-64); return; }
        col^=pc[b]; tag^=pe[b];
      }
      Me.add(tag);
    };
    for(int j=0;j<14;j++){
      ins_xy(((u128)M.annEval[0][p][j]<<M.off[0])|((u128)M.annEval[2][r][j]<<M.off[2]), (u64)M.Qe[q][j]);
      ins_xy(((u128)M.annEval[1][q][j]<<M.off[1])|((u128)M.annEval[2][r][j]<<M.off[2]), (u64)M.Qe[q][j]);
    }
    // Fully reduce (pc, pe) so pivot bits of P_{p,q} vanish identically in remainders
    int pbits[28], npb=0;
    for(int b=0;b<128;b++){
      bool hb=(b<64)?(hm0>>b&1):(hm1>>(b-64)&1);
      if(hb) pbits[npb++]=b;
    }
    for(int i=0;i<npb;i++){
      int b=pbits[i]; u128 cb=pc[b]; u64 eb=pe[b];
      for(int j=i+1;j<npb;j++){ int c=pbits[j]; if((pc[c]>>b)&1){ pc[c]^=cb; pe[c]^=eb; } }
    }
    C.m_r[ki]=Me.basis_to(C.m_eb[ki]);
    for(int ri=rlo;ri<rhi;ri++){
      RemData&D = C.rd[ki][ri];
      u128 rpc[128]; u64 rpt[128]; u64 rm0=0, rm1=0;
      Ech G1;
      for(int i=0;i<C.m_r[ki];i++) G1.add(C.m_eb[ki][i]);
      int nrem=0;
      for(int idx=0;idx<28;idx++){
        u128 col=rc[ri][idx]; u64 tag=(1ULL<<(idx+5)) | rq[ri][idx];
        for(int i=npb-1;i>=0;i--){ int b=pbits[i]; if((col>>b)&1){ col^=pc[b]; tag^=pe[b]; } }
        while(col){
          int b=msb128(col);
          bool hb=(b<64)?(rm0>>b&1):(rm1>>(b-64)&1);
          if(hb){ col^=rpc[b]; tag^=rpt[b]; }
          else { if(b<64) rm0|=1ULL<<b; else rm1|=1ULL<<(b-64); rpc[b]=col; rpt[b]=tag; D.pbit[nrem]=b; D.rcol[nrem]=col; D.rtag[nrem]=tag; nrem++; goto done_r; }
        }
        G1.add(tag);
        done_r:;
      }
      D.nrem=nrem;
      D.g1_n=G1.basis_to(D.g1_b);
      Ech e1;
      for(int i=0;i<D.g1_n;i++) e1.add(D.g1_b[i]&31);
      D.g1_has_e=(e1.r>0);
      u64 tmp[5]; D.g1_er=e1.basis_to(tmp);
      for(int i=0;i<D.g1_er;i++) D.g1_eb[i]=tmp[i];
    }
  }
}

struct ZB { u128 piv[112]; u64 hm0, hm1; };
inline void zb_init(ZB&z, const Ech&A){
  z.hm0=0; z.hm1=0;
  u64 m=A.pmask;
  while(m){
    int b=63-__builtin_clzll(m); m^=1ULL<<b;
    u128 r=((u128)A.p[b]<<56)|A.p[b];
    while(r){
      int t=msb128(r);
      bool ht=(t<64)?(z.hm0>>t&1):(z.hm1>>(t-64)&1);
      if(!ht){ if(t<64) z.hm0|=1ULL<<t; else z.hm1|=1ULL<<(t-64); z.piv[t]=r; break; }
      r^=z.piv[t];
    }
  }
}
inline void zb_intersect(const ZB&z0, const Ech&B, Ech&out){
  ZB z=z0;
  u64 m=B.pmask;
  while(m){
    int b=63-__builtin_clzll(m); m^=1ULL<<b;
    u128 r=(u128)B.p[b]<<56;
    while(r){
      int t=msb128(r);
      bool ht=(t<64)?(z.hm0>>t&1):(z.hm1>>(t-64)&1);
      if(!ht){ if(t<64) z.hm0|=1ULL<<t; else z.hm1|=1ULL<<(t-64); z.piv[t]=r; break; }
      r^=z.piv[t];
    }
  }
  out.clear();
  u64 lo = z.hm0 & ((1ULL<<56)-1);
  while(lo){ int b=__builtin_ctzll(lo); lo&=lo-1; out.add((u64)z.piv[b]); }
}
inline bool subset(const u64* Fb, int Fbr, const Ech&U){
  if(Fbr > U.r) return false;
  for(int i=0;i<Fbr;i++) if(U.red(Fb[i])) return false;
  return true;
}

const int TW=10;
struct Tup { u64 w[TW]; };
static inline int tmsb(const Tup&t){for(int i=TW-1;i>=0;i--) if(t.w[i]) return 64*i+msb64(t.w[i]); return -1;}

inline bool fast_sup(const ModelCache&C, int r1, int r2, int& sup_r){
  Ech sup;
  for(int ki=0;ki<42;ki++){
    const RemData&D1=C.rd[ki][r1];
    const RemData&D2=C.rd[ki][r2];
    for(int i=0;i<D1.g1_er;i++) sup.add(D1.g1_eb[i]);
    for(int i=0;i<D2.g1_er;i++) sup.add(D2.g1_eb[i]);
    if(sup.r>=TARGET){sup_r=sup.r; return true;}
    if(D1.nrem && D2.nrem){
      u128 pc[128]; uint8_t pe[128]; u64 hm0=0, hm1=0;
      for(int i=0;i<D1.nrem;i++){
        int b=D1.pbit[i]; pc[b]=D1.rcol[i]; pe[b]=D1.rtag[i]&31;
        if(b<64) hm0|=1ULL<<b; else hm1|=1ULL<<(b-64);
      }
      for(int i=0;i<D2.nrem;i++){
        u128 col=D2.rcol[i]; uint8_t e=D2.rtag[i]&31;
        while(col){
          int b=msb128(col);
          bool hb=(b<64)?(hm0>>b&1):(hm1>>(b-64)&1);
          if(!hb){ pc[b]=col; pe[b]=e; if(b<64) hm0|=1ULL<<b; else hm1|=1ULL<<(b-64); goto nx; }
          col^=pc[b]; e^=pe[b];
        }
        if(e){ sup.add(e); if(sup.r>=TARGET){sup_r=sup.r; return true;} }
        nx:;
      }
    }
  }
  sup_r=sup.r;
  return sup.r>=TARGET;
}

static const u64 FREE_HI_MASK = (((1ULL<<28)-1) << 33);
static const u64 FREE_LO_MASK = (((1ULL<<28)-1) << 5);

string full_test(const ModelCache&C, int r1, int r2, long long& flatcount, int& sup_r){
  if(!fast_sup(C, r1, r2, sup_r)) return "sup";
  Ech G[126]; Ech U[126]; u64 Mk[126][5]; int Mkn[126];
  int n=0;
  for(int ki=0;ki<42;ki++){
    const RemData&D1=C.rd[ki][r1];
    const RemData&D2=C.rd[ki][r2];
    if(D1.g1_has_e){
      Ech& g=G[n]; g.clear();
      for(int i=0;i<D1.g1_n;i++) g.add(D1.g1_b[i]);
      for(int idx=0;idx<28;idx++){ int b=33+idx; g.p[b]=1ULL<<b; }
      g.pmask |= FREE_HI_MASK; g.r += 28;
      n++;
    }
    if(D2.g1_has_e){
      Ech& g=G[n]; g.clear();
      for(int i=0;i<D2.g1_n;i++){ u64 v=D2.g1_b[i]; g.add(((v>>5)<<33)|(v&31)); }
      for(int idx=0;idx<28;idx++){ int b=5+idx; g.p[b]=1ULL<<b; }
      g.pmask |= FREE_LO_MASK; g.r += 28;
      n++;
    }
    Ech& g3=G[n]; g3.clear();
    for(int i=0;i<D1.g1_n;i++) g3.add(D1.g1_b[i]);
    for(int i=0;i<D2.g1_n;i++){ u64 v=D2.g1_b[i]; g3.add(((v>>5)<<33)|(v&31)); }
    if(D1.nrem && D2.nrem){
      u128 pc[128]; u64 pt[128]; u64 hm0=0, hm1=0;
      for(int i=0;i<D1.nrem;i++){
        int b=D1.pbit[i]; pc[b]=D1.rcol[i]; pt[b]=D1.rtag[i];
        if(b<64) hm0|=1ULL<<b; else hm1|=1ULL<<(b-64);
      }
      for(int i=0;i<D2.nrem;i++){
        u128 col=D2.rcol[i]; u64 tag=((D2.rtag[i]>>5)<<33)|(D2.rtag[i]&31);
        while(col){
          int b=msb128(col);
          bool hb=(b<64)?(hm0>>b&1):(hm1>>(b-64)&1);
          if(!hb){ pc[b]=col; pt[b]=tag; if(b<64) hm0|=1ULL<<b; else hm1|=1ULL<<(b-64); goto nx3; }
          col^=pc[b]; tag^=pt[b];
        }
        g3.add(tag);
        nx3:;
      }
    }
    bool w3=false; u64 mm3=g3.pmask;
    while(mm3){ int b=63-__builtin_clzll(mm3); mm3^=1ULL<<b; if(g3.p[b]&31){ w3=true; break; } }
    if(w3) n++;
  }
  Ech Z; Z.clear();
  for(int i=0;i<n;i++){
    U[i].clear(); Mkn[i]=0;
    u64 m=G[i].pmask;
    while(m){
      int b=63-__builtin_clzll(m); m^=1ULL<<b;
      u64 v=G[i].p[b];
      if(v>>5) U[i].add(v>>5);
      else { Mk[i][Mkn[i]++]=v; Z.add(v); }
    }
  }
  if(Z.r>=TARGET) return "FOUND_U0";

  unordered_map<CanonKey,int,CanonHash> uid; uid.reserve(n*2);
  int rep[126], ng=0;
  vector<int> members[126];
  CanonKey ck;
  for(int i=0;i<n;i++){
    make_canon(U[i], ck);
    auto it=uid.find(ck);
    if(it==uid.end()){ uid.emplace(ck, ng); rep[ng]=i; members[ng].push_back(i); ng++; }
    else members[it->second].push_back(i);
  }
  unordered_set<CanonKey,CanonHash> seen; seen.reserve(256);
  vector<Ech> todo; todo.reserve(128);
  for(int gi=0;gi<ng;gi++){
    int i=rep[gi]; make_canon(U[i], ck);
    if(seen.insert(ck).second) todo.push_back(U[i]);
  }
  long long nfl=0;
  int I[126], J[126]; Ech H[126]; u64 Fb[56], hb[56];
  while(!todo.empty()){
    Ech F=todo.back(); todo.pop_back(); nfl++;
    if(nfl>2000000){flatcount+=nfl; return "toomany";}
    int Fbr=F.basis_to(Fb);
    int nI=0, nJ=0;
    Ech Pot; Pot.clear();
    ZB zf; zb_init(zf, F);
    for(int gi=0;gi<ng;gi++){
      int i0=rep[gi];
      if(subset(Fb, Fbr, U[i0])){
        for(int i:members[gi]){
          I[nI++]=i;
          if(Pot.r<TARGET){
            for(int k=0;k<Mkn[i];k++) Pot.add(Mk[i][k]);
            for(int k=0;k<Fbr;k++) Pot.add(G[i].red(Fb[k]<<5)&31);
          }
        }
      } else {
        Ech& h=H[nJ]; zb_intersect(zf, U[i0], h);
        if(h.r==0) continue;
        if(Pot.r<TARGET){
          int hbr=h.basis_to(hb);
          for(int i:members[gi]){
            for(int k=0;k<Mkn[i];k++) Pot.add(Mk[i][k]);
            for(int k=0;k<hbr;k++) Pot.add(G[i].red(hb[k]<<5)&31);
          }
        }
        J[nJ++]=i0;
      }
    }
    if(Pot.r<TARGET) continue;
    sort(I, I+nI);
    Ech MI; MI.clear();
    for(int s=0;s<nI;s++){ int i=I[s]; for(int k=0;k<Mkn[i];k++) MI.add(Mk[i][k]); }
    Ech Ws=MI;
    for(int s=0;s<nI;s++){ int i=I[s]; for(int k=0;k<Fbr;k++) Ws.add(G[i].red(Fb[k]<<5)&31); }
    if(Ws.r>=TARGET && F.r>0){
      if(MI.r>=TARGET){flatcount+=nfl; return "FOUND_M";}
      if(nI*5>TW*64){flatcount+=nfl; return "toolong";}
      vector<Tup> ib; vector<int> ibm;
      for(int k=0;k<Fbr;k++){
        Tup t; memset(t.w,0,sizeof t.w);
        u64 b5=Fb[k]<<5;
        for(int s=0;s<nI;s++){
          u64 e=G[I[s]].red(b5); if(e>>5) return "ERR";
          e=MI.fred(e)&31;
          int bit=5*s; t.w[bit/64]|=e<<(bit%64); if(bit%64>59) t.w[bit/64+1]|=e>>(64-bit%64);
        }
        while(true){
          int b=tmsb(t); if(b<0) break;
          int found=-1; for(size_t s=0;s<ib.size();s++) if(ibm[s]==b){found=s;break;}
          if(found<0){ib.push_back(t); ibm.push_back(b); break;}
          for(int j=0;j<TW;j++) t.w[j]^=ib[found].w[j];
        }
      }
      int d=ib.size();
      if(d>24){flatcount+=nfl; return "bigimg";}
      u64 mib[5]; int mibr=MI.basis_to(mib);
      Tup cur; memset(cur.w,0,sizeof cur.w);
      bool ok=false;
      for(u64 g=1; g<(1ULL<<d) && !ok; g++){
        int bit=__builtin_ctzll(g); for(int j=0;j<TW;j++) cur.w[j]^=ib[bit].w[j];
        Ech R; R.clear(); for(int j=0;j<mibr;j++) R.add(mib[j]);
        for(int s=0;s<nI && R.r<TARGET;s++){
          int b=5*s; u64 e=(cur.w[b/64]>>(b%64));
          if(b%64>59) e|=cur.w[b/64+1]<<(64-b%64);
          R.add(e&31);
        }
        if(R.r>=TARGET) ok=true;
      }
      if(ok){flatcount+=nfl; return "FOUND";}
    }
    for(int j=0;j<nJ;j++){
      make_canon(H[j], ck);
      if(seen.insert(ck).second) todo.push_back(H[j]);
    }
  }
  flatcount+=nfl;
  return "excl";
}

int main(int argc, char**argv){
  init_refs();
  string fn=argv[1]; int mode=atoi(argv[2]); TARGET=atoi(argv[3]);
  int start=argc>4?atoi(argv[4]):0, step=argc>5?atoi(argv[5]):1;
  int rlo=(mode==2)?21:0, rhi=(mode==0||mode==3)?21:63;
  ifstream in(fn); string line; int ln=0;
  long long nmod=0, ncases=0, nsup=0, nexcl=0, nflats=0, nother=0;
  long long m_sup[13]={0}, m_excl[13]={0}, m_other[13]={0};
  while(getline(in,line)){
    int my=ln++; if(my%step!=start) continue;
    Model M; if(!parse(line,M)||!setup(M)){printf("FAIL %d\n",my); return 1;}
    ModelCache C; build_cache(M, C, rlo, rhi);
    nmod++;
    if(mode==1){
      for(int r1=0;r1<21;r1++) for(int r2=21;r2<63;r2++){
        long long fc=0; int sr=0;
        string r=full_test(C, r1, r2, fc, sr);
        ncases++; nflats+=fc;
        if(r=="sup"){ nsup++; m_sup[M.mm]++; }
        else if(r=="excl"){ nexcl++; m_excl[M.mm]++; }
        else { nother++; m_other[M.mm]++; printf("HIT line=%d m=%d r1=%d(P=%d,nc=%d) r2=%d(%d%d) res=%s fc=%lld sr=%d\n",
          my, M.mm, r1, ALL_REFS[r1].p, ALL_REFS[r1].nc, r2, ALL_REFS[r2].p, ALL_REFS[r2].q, r.c_str(), fc, sr); fflush(stdout); }
      }
    } else if(mode==2){
      for(int r1=21;r1<63;r1++) for(int r2=r1;r2<63;r2++){
        long long fc=0; int sr=0;
        string r=full_test(C, r1, r2, fc, sr);
        ncases++; nflats+=fc;
        if(r=="sup"){ nsup++; m_sup[M.mm]++; }
        else if(r=="excl"){ nexcl++; m_excl[M.mm]++; }
        else { nother++; m_other[M.mm]++; printf("HIT line=%d m=%d r1=%d(%d%d) r2=%d(%d%d) res=%s fc=%lld sr=%d\n",
          my, M.mm, r1, ALL_REFS[r1].p, ALL_REFS[r1].q, r2, ALL_REFS[r2].p, ALL_REFS[r2].q, r.c_str(), fc, sr); fflush(stdout); }
      }
    } else if(mode==0){
      int yt[6][2]={{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}};
      for(int P=1;P<8;P++) for(int a=0;a<6;a++){
        int r1=(P-1)*3+yt[a][0], r2=(P-1)*3+yt[a][1];
        long long fc=0; int sr=0;
        string r=full_test(C, r1, r2, fc, sr);
        ncases++; nflats+=fc;
        if(r=="sup"){ nsup++; m_sup[M.mm]++; }
        else if(r=="excl"){ nexcl++; m_excl[M.mm]++; }
        else { nother++; m_other[M.mm]++; printf("HIT line=%d P=%d nc=%d%d res=%s fc=%lld\n", my, P, yt[a][0], yt[a][1], r.c_str(), fc); }
      }
    } else if(mode==3){
      for(int P=1;P<8;P++) for(int Q=P+1;Q<8;Q++) for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        int r1=(P-1)*3+a, r2=(Q-1)*3+b;
        long long fc=0; int sr=0;
        string r=full_test(C, r1, r2, fc, sr);
        ncases++; nflats+=fc;
        if(r=="sup"){ nsup++; m_sup[M.mm]++; }
        else if(r=="excl"){ nexcl++; m_excl[M.mm]++; }
        else { nother++; m_other[M.mm]++; printf("HIT line=%d PQ=%d%d nc=%d%d res=%s fc=%lld\n", my, P, Q, a, b, r.c_str(), fc); }
      }
    }
  }
  printf("SUMMARY mode=%d target=%d start=%d step=%d models=%lld cases=%lld sup=%lld excl=%lld other=%lld flats=%lld\n",
    mode, TARGET, start, step, nmod, ncases, nsup, nexcl, nother, nflats);
  for(int m=9;m<=12;m++) if(m_sup[m]+m_excl[m]+m_other[m])
    printf("M %d sup=%lld excl=%lld other=%lld\n", m, m_sup[m], m_excl[m], m_other[m]);
  return 0;
}
