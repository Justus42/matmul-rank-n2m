// Exact width-zero Brent test with labels for H6, u = 1, theta = 2,
// rho' = 0, kappa0 = 12, s_* = 0 (j = 14, b = 25).
//
// Mathematical basis (Satz 1 for u = 1, generalized to arbitrary K = (K0, K1, K2)):
//   In every one of the 37 396 inactive models M (up to GL3(F2) x S3),
//   B^E has dimension 25, C_in = <q_i (x) x_i> has dimension 12, B^E cap C_in = 0,
//   and Q = E / (B^E + C_in) has dimension 5 (42 - 37 = 5).
//   The six active Omega consist of Omega_ref = (Q0, Q1, Q2; xref, yref) (label 2)
//   and five other active Omega_1..Omega_5 with labels t_j = (t_{j,1}, t_{j,2}) != 0.
//   After S3 color permutation cp, the single Y-reference has null colour 0:
//     Y1 = (0, P, P; a1, b1) (label 1).
//   Each active Omega_j satisfies the homogeneous label equations (L) in every colour c,
//   and yields e_j = psi(Omega_j + t_{j,1} Y1 + t_{j,2} Omega_ref)
//                  = q_j (x) (x_j + y_j) + t_{j,1} P (x) (a1 + b1) + t_{j,2} Q1 (x) (xref + yref) in Q.
//   Since e_ref = 0 and [Y1], [Omega_ref] form a basis of D = V/B, tau(E) <= span(products)
//   implies that e_1..e_5 must span Q (TARGET = 5).
//
//   Moreover, u = (a1, b1, xref, yref) satisfies the K-constraint U0 on the references:
//     ktype = 0 (delta=022): K = ({0,1,2,3}, {0}, {0}) => Q0 (x) xref in B0 (needs W_{0,Q0} != 0)
//     ktype = 1 (delta=112): K = ({0,1}, {0,2}, {0})   => Q1 (x) yref in B1 (needs W_{1,Q1} != 0)
//     ktype = 2 (delta=112): K = ({0,1}, {0,3}, {0})   => P (x) b1 + Q1 (x) yref in B1
//                                                         (if P != Q1, needs W_{1,Q1} + W_{1,P^Q1} != 0)
//   Note: Because the test checks ALL 42*3 - 1 active keys (mask-free), any exclusion holds
//   for ALL u = 1, theta = 2, rho' = 0, kappa0 = 12, s_* = 0 configurations regardless of n,
//   masks, patterns (k, v, dim U_C), UC1/KMC/D1, or H5NB §5.
//
// Usage: brent_u1 models.txt KTYPE START STEP [TARGET] [--no-noref] [--no-brent] [--print-cases]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned char u8;
typedef unsigned long long u64;
typedef unsigned __int128 u128;

static inline int par(u64 v){ return __builtin_parityll(v); }
static inline int msb64(u64 v){ return 63 - __builtin_clzll(v); }
static inline int msb128(u128 v){
  u64 h = (u64)(v >> 64);
  return h ? 127 - __builtin_clzll(h) : 63 - __builtin_clzll((u64)v);
}

int TARGET = 5;
bool USE_NOREF = true;
bool PRINT_CASES = false;
bool NO_BRENT = false;

static inline u64 ten(int a, u64 v){
  u64 t = 0;
  for(int j = 0; j < 3; j++) if((a >> j) & 1) t |= v << (14 * j);
  return t;
}

struct Ech {
  u64 p[64]; int r = 0;
  Ech(){ memset(p, 0, sizeof p); }
  inline void clear(){ memset(p, 0, sizeof p); r = 0; }
  inline u64 red(u64 v) const {
    while(v){ int b = msb64(v); if(!p[b]) return v; v ^= p[b]; }
    return 0;
  }
  inline bool add(u64 v){
    v = red(v);
    if(!v) return false;
    p[msb64(v)] = v; r++;
    return true;
  }
};

struct Ech5 {
  u8 p[5]; int r;
  inline void clear(){ p[0] = p[1] = p[2] = p[3] = p[4] = 0; r = 0; }
  inline bool add(u8 v){
    v &= 31;
    while(v){
      int b = 31 - __builtin_clz((unsigned)v);
      if(!p[b]){ p[b] = v; r++; return true; }
      v ^= p[b];
    }
    return false;
  }
  inline void merge(const Ech5& o){
    for(int b = 4; b >= 0; b--) if(o.p[b]) add(o.p[b]);
  }
  inline u8 fred(u8 v) const {
    v &= 31;
    for(int b = 4; b >= 0; b--) if(((v >> b) & 1) && p[b]) v ^= p[b];
    return v;
  }
};

struct SubKey {
  u64 v[60]; int n; u64 h;
  void from(const Ech& e){
    u64 q[64];
    for(int b = 0; b < 64; b++) q[b] = e.p[b];
    for(int b = 0; b < 64; b++) if(q[b])
      for(int c = b + 1; c < 64; c++) if(q[c] && ((q[c] >> b) & 1)) q[c] ^= q[b];
    u64 hh = 0x9e3779b97f4a7c15ULL ^ (u64)e.r;
    int k = 0;
    for(int b = 63; b >= 0; b--) if(q[b]){
      v[k++] = q[b];
      u64 x = q[b] + 0x9e3779b97f4a7c15ULL;
      x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
      x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
      hh ^= x + (hh << 6) + (hh >> 2);
    }
    n = k; h = hh;
  }
  bool operator==(const SubKey& o) const {
    if(h != o.h || n != o.n) return false;
    for(int i = 0; i < n; i++) if(v[i] != o.v[i]) return false;
    return true;
  }
};
struct SubKeyHash { size_t operator()(const SubKey& k) const { return (size_t)k.h; } };

struct CEch {
  u64 piv[64]; int pbit[64]; int r = 0;
  inline void from(const Ech& e){
    r = 0;
    for(int b = 63; b >= 0; b--) if(e.p[b]){ piv[r] = e.p[b]; pbit[r] = b; r++; }
  }
  inline u64 red(u64 v) const {
    for(int i = 0; i < r; i++) if((v >> pbit[i]) & 1) v ^= piv[i];
    return v;
  }
};

vector<u64> nullspace(const vector<u64>& rows, int n){
  vector<u64> piv(n, 0);
  for(u64 r : rows){
    for(int b = n - 1; b >= 0; b--) if(((r >> b) & 1) && piv[b]) r ^= piv[b];
    if(r){
      int b = msb64(r);
      for(int c = 0; c < n; c++) if(piv[c] && ((piv[c] >> b) & 1)) piv[c] ^= r;
      piv[b] = r;
    }
  }
  vector<u64> out;
  for(int f = 0; f < n; f++){
    if(piv[f]) continue;
    u64 v = 1ULL << f;
    for(int b = 0; b < n; b++) if(piv[b] && ((piv[b] >> f) & 1)) v |= 1ULL << b;
    out.push_back(v);
  }
  return out;
}

static int PAIR_P[42], PAIR_Q[42];
void init_pairs(){
  int idx = 0;
  for(int p = 1; p < 8; p++) for(int q = 1; q < 8; q++) if(p != q){
    PAIR_P[idx] = p; PAIR_Q[idx] = q; idx++;
  }
}

struct PairElim {
  u128 rcol[32]; u8 rtag[32]; int rpiv[32]; int nr = 0;
  u8 base_m[5]; int n_base = 0;
  void build(int p, int q, const u64 annEval[3][8][14], const int off[3], const int Qe[8][14]){
    u128 pc[128]; u8 pt[128]; unsigned char has[128]; memset(has, 0, sizeof has);
    Ech5 mb; mb.clear();
    auto ins = [&](u128 col, u8 tag){
      while(col){
        int b = msb128(col);
        if(!has[b]){ has[b] = 1; pc[b] = col; pt[b] = tag; return; }
        col ^= pc[b]; tag ^= pt[b];
      }
      mb.add(tag);
    };
    int r = p ^ q;
    for(int j = 0; j < 14; j++){
      u128 cx = ((u128)annEval[0][p][j] << off[0]) | ((u128)annEval[2][r][j] << off[2]);
      ins(cx, (u8)Qe[q][j]);
      u128 cy = ((u128)annEval[1][q][j] << off[1]) | ((u128)annEval[2][r][j] << off[2]);
      ins(cy, (u8)Qe[q][j]);
    }
    nr = 0;
    for(int b = 127; b >= 0; b--) if(has[b]){ rpiv[nr] = b; rcol[nr] = pc[b]; rtag[nr] = pt[b]; nr++; }
    n_base = 0;
    for(int b = 4; b >= 0; b--) if(mb.p[b]) base_m[n_base++] = mb.p[b];
  }
  inline void reduce(u128& col, u8& ev) const {
    for(int i = 0; i < nr; i++){
      if((col >> rpiv[i]) & 1){ col ^= rcol[i]; ev ^= rtag[i]; }
    }
  }
};

struct HalfGraph {
  u64 v[33]; int n = 0;
  u128 rcol[28]; u64 rtag[28]; int rpiv[28]; int nr = 0;
  Ech5 esup;
  bool has_e = false;
  inline void build_from_cols(const PairElim& PE, const u128 cols[28], const u8 evs[28],
                              const u64* ub_list, int nub, int shift_bit){
    u128 pc[128]; u64 pt[128]; unsigned char has[128]; memset(has, 0, sizeof has);
    Ech G; G.clear();
    for(int i = 0; i < PE.n_base; i++) G.add(PE.base_m[i]);
    for(int i = 0; i < nub; i++){
      u64 mask; u128 col = 0; u8 ev = 0;
      if(ub_list){
        mask = ub_list[i];
        u64 tmp = mask;
        while(tmp){ int b = __builtin_ctzll(tmp); tmp &= tmp - 1; col ^= cols[b]; ev ^= evs[b]; }
      } else {
        mask = 1ULL << i; col = cols[i]; ev = evs[i];
      }
      PE.reduce(col, ev);
      u64 tag = (mask << (shift_bit + 5)) | (u64)ev;
      while(col){
        int b = msb128(col);
        if(!has[b]){ has[b] = 1; pc[b] = col; pt[b] = tag; goto done_ins; }
        col ^= pc[b]; tag ^= pt[b];
      }
      G.add(tag);
      done_ins:;
    }
    n = 0; has_e = false; esup.clear();
    for(int b = 63; b >= 0; b--) if(G.p[b]){
      v[n++] = G.p[b];
      if(G.p[b] & 31){ has_e = true; esup.add((u8)(G.p[b] & 31)); }
    }
    nr = 0;
    for(int b = 127; b >= 0; b--) if(has[b]){ rpiv[nr] = b; rcol[nr] = pc[b]; rtag[nr] = pt[b]; nr++; }
  }
  inline void build_half14(const PairElim& PE, const u128 cols[28], const u8 evs[28], int shift_bit){
    u128 pc[128]; u64 pt[128]; unsigned char has[128]; memset(has, 0, sizeof has);
    Ech G; G.clear();
    for(int i = 0; i < PE.n_base; i++) G.add(PE.base_m[i]);
    for(int i = 0; i < 14; i++){
      u128 col = cols[i]; u8 ev = evs[i];
      PE.reduce(col, ev);
      u64 tag = ((1ULL << i) << (shift_bit + 5)) | (u64)ev;
      while(col){
        int b = msb128(col);
        if(!has[b]){ has[b] = 1; pc[b] = col; pt[b] = tag; goto d1; }
        col ^= pc[b]; tag ^= pt[b];
      }
      G.add(tag); d1:;
    }
    n = 0; has_e = false; esup.clear();
    for(int b = 63; b >= 0; b--) if(G.p[b]){
      v[n++] = G.p[b];
      if(G.p[b] & 31){ has_e = true; esup.add((u8)(G.p[b] & 31)); }
    }
    nr = 0;
    for(int b = 127; b >= 0; b--) if(has[b]){ rpiv[nr] = b; rcol[nr] = pc[b]; rtag[nr] = pt[b]; nr++; }
  }
};

inline void join_two_hg(const HalfGraph& A, const HalfGraph& B, Ech& G, bool& has_e, Ech5& sup_out){
  G.clear();
  for(int i = 0; i < A.n; i++) G.add(A.v[i]);
  for(int i = 0; i < B.n; i++) G.add(B.v[i]);
  u128 pc[128]; u64 pt[128]; int pb[128]; int nr = A.nr;
  for(int i = 0; i < nr; i++){ pc[i] = A.rcol[i]; pt[i] = A.rtag[i]; pb[i] = A.rpiv[i]; }
  for(int i = 0; i < B.nr; i++){
    u128 col = B.rcol[i]; u64 tag = B.rtag[i];
    for(int k = 0; k < nr; k++){ if((col >> pb[k]) & 1){ col ^= pc[k]; tag ^= pt[k]; } }
    if(!col) G.add(tag);
    else { pc[nr] = col; pt[nr] = tag; pb[nr] = msb128(col); nr++; }
  }
  has_e = false;
  for(int b = 63; b >= 0; b--) if(G.p[b] && (G.p[b] & 31)){ has_e = true; sup_out.add((u8)(G.p[b] & 31)); }
}

// Fast sup-only check for join_add_by (zero Ech allocation, zero 64-bit G.add!)
inline void sup_add_by(const HalfGraph& A, const HalfGraph* B,
                       const u128* by_c, const u8* by_e, int nby,
                       Ech5& sup_out){
  if(A.has_e) sup_out.merge(A.esup);
  u128 pc[128]; u8 pe[128]; int pb[128]; int nr = A.nr;
  for(int i = 0; i < nr; i++){ pc[i] = A.rcol[i]; pe[i] = (u8)(A.rtag[i] & 31); pb[i] = A.rpiv[i]; }
  if(B){
    if(B->has_e) sup_out.merge(B->esup);
    for(int i = 0; i < B->nr; i++){
      u128 col = B->rcol[i]; u8 ev = (u8)(B->rtag[i] & 31);
      for(int k = 0; k < nr; k++){ if((col >> pb[k]) & 1){ col ^= pc[k]; ev ^= pe[k]; } }
      if(!col){ if(ev) sup_out.add(ev); }
      else { pc[nr] = col; pe[nr] = ev; pb[nr] = msb128(col); nr++; }
    }
  }
  for(int i = 0; i < nby; i++){
    u128 col = by_c[i]; u8 ev = by_e[i];
    for(int k = 0; k < nr; k++){ if((col >> pb[k]) & 1){ col ^= pc[k]; ev ^= pe[k]; } }
    if(!col){ if(ev) sup_out.add(ev); }
    else { pc[nr] = col; pe[nr] = ev; pb[nr] = msb128(col); nr++; }
  }
}

inline void join_add_by(const HalfGraph& A, const HalfGraph* B,
                        const u128* by_c, const u64* by_t, int nby,
                        Ech& G, bool& has_e){
  G.clear();
  for(int i = 0; i < A.n; i++) G.add(A.v[i]);
  u128 pc[128]; u64 pt[128]; int pb[128]; int nr = A.nr;
  for(int i = 0; i < nr; i++){ pc[i] = A.rcol[i]; pt[i] = A.rtag[i]; pb[i] = A.rpiv[i]; }
  if(B){
    for(int i = 0; i < B->n; i++) G.add(B->v[i]);
    for(int i = 0; i < B->nr; i++){
      u128 col = B->rcol[i]; u64 tag = B->rtag[i];
      for(int k = 0; k < nr; k++){ if((col >> pb[k]) & 1){ col ^= pc[k]; tag ^= pt[k]; } }
      if(!col) G.add(tag);
      else { pc[nr] = col; pt[nr] = tag; pb[nr] = msb128(col); nr++; }
    }
  }
  for(int i = 0; i < nby; i++){
    u128 col = by_c[i]; u64 tag = by_t[i];
    for(int k = 0; k < nr; k++){ if((col >> pb[k]) & 1){ col ^= pc[k]; tag ^= pt[k]; } }
    if(!col) G.add(tag);
    else { pc[nr] = col; pt[nr] = tag; pb[nr] = msb128(col); nr++; }
  }
  has_e = false;
  for(int b = 63; b >= 0; b--) if(G.p[b] && (G.p[b] & 31)){ has_e = true; break; }
}

struct Model {
  int mm, sidx, k; int T[12][3];
  vector<pair<pair<int,int>,vector<int>>> groups;
  int x[12], y[12];
  vector<u64> annB[3]; vector<u64> Qs; int nc[3], off[3];
  u64 annEval[3][8][14]; int Qe[8][14];
  int gdim[3][8];
  PairElim pe[42];
  u128 colY[8][28]; u8 evY[8][28];
  u128 colO[42][28]; u8 evO[42][28];
  HalfGraph hgY[8][42]; // ktype 0,1: full Y (28 bits); ktype 2: a1 only (14 bits)
  HalfGraph hgO[42];    // ktype 0,1: U_O (~15 bits); ktype 2: xref only (14 bits)
  int hgO_qi = -1;
  u64 uo_bas[42][28]; int uo_n[42];
};

bool parse(const string& line, Model& M){
  vector<string> parts; size_t s = 0;
  while(true){
    size_t e = line.find(" | ", s);
    parts.push_back(line.substr(s, e == string::npos ? string::npos : e - s));
    if(e == string::npos) break;
    s = e + 3;
  }
  if(parts.size() != 7) return false;
  M.mm = stoi(parts[0]); M.sidx = stoi(parts[1]); M.k = stoi(parts[2]);
  { istringstream is(parts[3]); for(int i = 0; i < 12; i++){ string t; is >> t; int p = t[0] - '0', q = t[1] - '0'; M.T[i][0] = p; M.T[i][1] = q; M.T[i][2] = p ^ q; } }
  { istringstream is(parts[4]); string g; M.groups.clear(); while(is >> g){ int c = g[0] - '0', p = g[1] - '0'; vector<int> b; string rest = g.substr(3); stringstream ss(rest); string tok; while(getline(ss, tok, ',')) b.push_back(stoi(tok)); M.groups.push_back({{c, p}, b}); } }
  { istringstream is(parts[5]); for(int i = 0; i < 12; i++) is >> M.x[i]; }
  { istringstream is(parts[6]); for(int i = 0; i < 12; i++) is >> M.y[i]; }
  return true;
}

bool setup_perm(Model& M, const array<int,3>& cp, int ktype){
  vector<u64> BE;
  memset(M.gdim, 0, sizeof M.gdim);
  for(int nc = 0; nc < 3; nc++){
    int oc = cp[nc]; vector<u64> Bc;
    for(auto& g : M.groups) if(g.first.first == oc){
      M.gdim[nc][g.first.second] = g.second.size();
      for(int w : g.second) Bc.push_back(ten(g.first.second, w));
    }
    M.annB[nc] = nullspace(Bc, 42); M.nc[nc] = M.annB[nc].size();
    for(u64 v : Bc) BE.push_back(v);
  }
  M.off[0] = 0; M.off[1] = M.nc[0]; M.off[2] = M.nc[0] + M.nc[1];
  if(M.off[2] + M.nc[2] > 128) return false;
  for(int i = 0; i < 12; i++) BE.push_back(ten(M.T[i][1], M.x[i]));
  M.Qs = nullspace(BE, 42); if(M.Qs.size() != 5) return false;
  for(int c = 0; c < 3; c++) for(int a = 1; a < 8; a++) for(int j = 0; j < 14; j++){
    u64 v = 0; u64 t = ten(a, 1ULL << j);
    for(int f = 0; f < M.nc[c]; f++) if(par(M.annB[c][f] & t)) v |= 1ULL << f;
    M.annEval[c][a][j] = v;
  }
  for(int a = 1; a < 8; a++) for(int j = 0; j < 14; j++){
    int v = 0; u64 t = ten(a, 1ULL << j);
    for(int f = 0; f < 5; f++) if(par(M.Qs[f] & t)) v |= 1 << f;
    M.Qe[a][j] = v;
  }
  for(int pi = 0; pi < 42; pi++) M.pe[pi].build(PAIR_P[pi], PAIR_Q[pi], M.annEval, M.off, M.Qe);
  for(int P = 1; P < 8; P++) for(int j = 0; j < 14; j++){
    M.colY[P][j] = (u128)M.annEval[2][P][j] << M.off[2];
    M.evY[P][j] = (u8)M.Qe[P][j];
    M.colY[P][14 + j] = ((u128)M.annEval[1][P][j] << M.off[1]) | ((u128)M.annEval[2][P][j] << M.off[2]);
    M.evY[P][14 + j] = (u8)M.Qe[P][j];
  }
  for(int qi = 0; qi < 42; qi++){
    int Q0 = PAIR_P[qi], Q1 = PAIR_Q[qi], Q2 = Q0 ^ Q1;
    for(int j = 0; j < 14; j++){
      M.colO[qi][j] = ((u128)M.annEval[0][Q0][j] << M.off[0]) | ((u128)M.annEval[2][Q2][j] << M.off[2]);
      M.evO[qi][j] = (u8)M.Qe[Q1][j];
      M.colO[qi][14 + j] = ((u128)M.annEval[1][Q1][j] << M.off[1]) | ((u128)M.annEval[2][Q2][j] << M.off[2]);
      M.evO[qi][14 + j] = (u8)M.Qe[Q1][j];
    }
    if(ktype == 0){
      int n = 0; u128 pc[64]; u64 pt[64]; bool has[64]; memset(has, 0, sizeof has);
      for(int j = 0; j < 14; j++){
        u128 col = M.annEval[0][Q0][j]; u64 tag = 1ULL << j;
        while(col){ int b = msb128(col); if(!has[b]){ has[b] = true; pc[b] = col; pt[b] = tag; goto n0; } col ^= pc[b]; tag ^= pt[b]; }
        M.uo_bas[qi][n++] = tag; n0:;
      }
      for(int j = 0; j < 14; j++) M.uo_bas[qi][n++] = 1ULL << (14 + j);
      M.uo_n[qi] = n;
    } else if(ktype == 1){
      int n = 0;
      for(int j = 0; j < 14; j++) M.uo_bas[qi][n++] = 1ULL << j;
      u128 pc[64]; u64 pt[64]; bool has[64]; memset(has, 0, sizeof has);
      for(int j = 0; j < 14; j++){
        u128 col = M.annEval[1][Q1][j]; u64 tag = 1ULL << (14 + j);
        while(col){ int b = msb128(col); if(!has[b]){ has[b] = true; pc[b] = col; pt[b] = tag; goto n1; } col ^= pc[b]; tag ^= pt[b]; }
        M.uo_bas[qi][n++] = tag; n1:;
      }
      M.uo_n[qi] = n;
    }
  }
  if(ktype == 0 || ktype == 1){
    for(int P = 1; P < 8; P++) for(int pi = 0; pi < 42; pi++)
      M.hgY[P][pi].build_from_cols(M.pe[pi], M.colY[P], M.evY[P], nullptr, 28, 0);
  } else {
    for(int P = 1; P < 8; P++) for(int pi = 0; pi < 42; pi++)
      M.hgY[P][pi].build_half14(M.pe[pi], M.colY[P], M.evY[P], 0);
  }
  M.hgO_qi = -1;
  return true;
}

void ensure_hgO(Model& M, int ktype, int qi){
  if(M.hgO_qi == qi) return;
  M.hgO_qi = qi;
  if(ktype == 0 || ktype == 1){
    for(int pi = 0; pi < 42; pi++)
      M.hgO[pi].build_from_cols(M.pe[pi], M.colO[qi], M.evO[qi], M.uo_bas[qi], M.uo_n[qi], 28);
  } else {
    for(int pi = 0; pi < 42; pi++)
      M.hgO[pi].build_half14(M.pe[pi], M.colO[qi], M.evO[qi], 28);
  }
}

struct ZB { u128 piv[112]; unsigned char has[112]; int lo, hi; };
inline void zb_init(ZB& z, const Ech& A){
  memset(z.has, 0, sizeof z.has); z.lo = 112; z.hi = -1;
  for(int b = 63; b >= 0; b--) if(A.p[b]){
    u128 r = ((u128)A.p[b] << 56) | A.p[b];
    while(r){
      int t = msb128(r);
      if(!z.has[t]){ z.has[t] = 1; z.piv[t] = r; if(t < z.lo) z.lo = t; if(t > z.hi) z.hi = t; break; }
      r ^= z.piv[t];
    }
  }
}
inline void zb_intersect(const ZB& z0, const CEch& B, Ech& out){
  u128 piv[112]; unsigned char has[112]; memset(has, 0, sizeof has);
  if(z0.hi >= z0.lo){
    memcpy(has + z0.lo, z0.has + z0.lo, z0.hi - z0.lo + 1);
    memcpy(piv + z0.lo, z0.piv + z0.lo, (z0.hi - z0.lo + 1) * sizeof(u128));
  }
  int lo = z0.lo;
  for(int i = 0; i < B.r; i++){
    u128 r = (u128)B.piv[i] << 56;
    while(r){
      int t = msb128(r);
      if(!has[t]){ has[t] = 1; piv[t] = r; if(t < lo) lo = t; break; }
      r ^= piv[t];
    }
  }
  out.clear();
  for(int b = lo; b < 56; b++) if(has[b]) out.add((u64)piv[b]);
}
inline bool subset(const u64* Fb, int Fr, const CEch& U){
  for(int i = 0; i < Fr; i++) if(U.red(Fb[i])) return false;
  return true;
}

const int TW = 10;
struct Tup { u64 w[TW]; };
static inline int tmsb(const Tup& t){
  for(int i = TW - 1; i >= 0; i--) if(t.w[i]) return 64 * i + msb64(t.w[i]);
  return -1;
}

long long g_flats = 0, g_pruned = 0;
string run_flats(vector<Ech>& G, const Ech5& sup, long long& flatcount){
  if(sup.r < TARGET) return "sup";
  if(NO_BRENT) return "FOUND_NOBRENT";
  int n = G.size();
  vector<Ech> U(n); vector<CEch> UC(n); vector<vector<u8>> Mk(n);
  Ech5 Z; Z.clear();
  for(int i = 0; i < n; i++){
    for(int b = 63; b >= 0; b--) if(G[i].p[b]){
      u64 v = G[i].p[b];
      if(v >> 5) U[i].add(v >> 5);
      else { Mk[i].push_back((u8)v); Z.add((u8)v); }
    }
    UC[i].from(U[i]);
  }
  if(Z.r >= TARGET) return "FOUND_U0";

  unordered_map<SubKey, int, SubKeyHash> uid; uid.reserve(n * 2 + 8);
  vector<int> rep; vector<vector<int>> members; vector<SubKey> rep_keys;
  SubKey sk;
  for(int i = 0; i < n; i++){
    sk.from(U[i]);
    auto it = uid.find(sk);
    if(it == uid.end()){
      int id = rep.size(); uid.emplace(sk, id);
      rep.push_back(i); rep_keys.push_back(sk); members.push_back({i});
    } else members[it->second].push_back(i);
  }
  int ng = rep.size();
  unordered_set<SubKey, SubKeyHash> seen; seen.reserve(ng * 4 + 16);
  vector<Ech> todo; todo.reserve(ng * 2 + 16);
  for(int gi = 0; gi < ng; gi++) if(seen.insert(rep_keys[gi]).second) todo.push_back(U[rep[gi]]);
  long long nfl = 0;
  vector<int> I; I.reserve(n); vector<Ech> H; H.reserve(ng);
  u64 Fb[64]; u64 hb[64];
  while(!todo.empty()){
    Ech F = todo.back(); todo.pop_back(); nfl++;
    if(nfl > 2000000){ flatcount += nfl; return "toomany"; }
    int Fr = 0; for(int b = 63; b >= 0; b--) if(F.p[b]) Fb[Fr++] = F.p[b];
    I.clear(); H.clear();
    Ech5 Pot; Pot.clear();
    ZB zf; zb_init(zf, F);
    for(int gi = 0; gi < ng; gi++){
      int i0 = rep[gi];
      if(subset(Fb, Fr, UC[i0])){
        for(int i : members[gi]){
          I.push_back(i);
          if(Pot.r < TARGET){
            for(u8 v : Mk[i]) Pot.add(v);
            for(int bi = 0; bi < Fr; bi++) Pot.add((u8)(G[i].red(Fb[bi] << 5) & 31));
          }
        }
      } else {
        Ech h; zb_intersect(zf, UC[i0], h);
        if(h.r == 0) continue;
        if(Pot.r < TARGET){
          int hr = 0; for(int b = 63; b >= 0; b--) if(h.p[b]) hb[hr++] = h.p[b];
          for(int i : members[gi]){
            for(u8 v : Mk[i]) Pot.add(v);
            for(int bi = 0; bi < hr; bi++) Pot.add((u8)(G[i].red(hb[bi] << 5) & 31));
          }
        }
        H.push_back(h);
      }
    }
    if(Pot.r < TARGET){ g_pruned++; continue; }
    sort(I.begin(), I.end());
    Ech5 MI; MI.clear();
    for(int i : I) for(u8 v : Mk[i]) MI.add(v);
    Ech5 Ws = MI;
    for(int i : I) for(int bi = 0; bi < Fr; bi++) Ws.add((u8)(G[i].red(Fb[bi] << 5) & 31));
    if(Ws.r >= TARGET && Fr > 0){
      if(MI.r >= TARGET){ flatcount += nfl; return "FOUND_M"; }
      if((int)I.size() * 5 > TW * 64){ flatcount += nfl; return "toolong"; }
      vector<Tup> tb; tb.reserve(Fr);
      for(int bi = 0; bi < Fr; bi++){
        Tup t; memset(t.w, 0, sizeof t.w);
        for(size_t s = 0; s < I.size(); s++){
          u64 e = G[I[s]].red(Fb[bi] << 5); if(e >> 5) return "ERR";
          e = MI.fred((u8)e) & 31;
          int bit = 5 * s; t.w[bit / 64] |= e << (bit % 64);
          if(bit % 64 > 59) t.w[bit / 64 + 1] |= e >> (64 - bit % 64);
        }
        tb.push_back(t);
      }
      vector<Tup> ib; vector<int> ibm;
      for(Tup t : tb){
        while(true){
          int b = tmsb(t); if(b < 0) break;
          int found = -1; for(size_t s = 0; s < ib.size(); s++) if(ibm[s] == b){ found = s; break; }
          if(found < 0){ ib.push_back(t); ibm.push_back(b); break; }
          for(int k = 0; k < TW; k++) t.w[k] ^= ib[found].w[k];
        }
      }
      int d = ib.size();
      if(d > 24){ flatcount += nfl; return "bigimg"; }
      Tup cur; memset(cur.w, 0, sizeof cur.w);
      bool ok = false;
      for(u64 g = 1; g < (1ULL << d) && !ok; g++){
        int bit = __builtin_ctzll(g); for(int k = 0; k < TW; k++) cur.w[k] ^= ib[bit].w[k];
        Ech5 R = MI;
        for(size_t s = 0; s < I.size() && R.r < TARGET; s++){
          int b = 5 * s; u64 e = (cur.w[b / 64] >> (b % 64));
          if(b % 64 > 59) e |= cur.w[b / 64 + 1] << (64 - b % 64);
          R.add((u8)(e & 31));
        }
        if(R.r >= TARGET) ok = true;
      }
      if(ok){ flatcount += nfl; return "FOUND"; }
    }
    for(const Ech& h : H){
      sk.from(h);
      if(seen.insert(sk).second) todo.push_back(h);
    }
  }
  flatcount += nfl; g_flats += nfl;
  return "excl";
}

// Basis of U_by = {(b1, yref) in F2^28 : P (x) b1 + Q1 (x) yref in B1}
void build_uby(const Model& M, int P, int Q1, u64 out[28], int& n){
  n = 0; u128 pc[64]; u64 pt[64]; bool has[64]; memset(has, 0, sizeof has);
  for(int ab = 0; ab < 2; ab++) for(int j = 0; j < 14; j++){
    u128 col = (ab == 0 ? M.annEval[1][P][j] : M.annEval[1][Q1][j]);
    u64 tag = (ab == 0 ? (1ULL << (14 + j)) : (1ULL << (42 + j)));
    while(col){ int b = msb128(col); if(!has[b]){ has[b] = true; pc[b] = col; pt[b] = tag; goto nb; } col ^= pc[b]; tag ^= pt[b]; }
    out[n++] = tag; nb:;
  }
}

int main(int argc, char** argv){
  if(argc < 5){
    fprintf(stderr, "usage: %s models.txt KTYPE START STEP [TARGET] [--no-noref] [--no-brent] [--print-cases]\n", argv[0]);
    return 1;
  }
  init_pairs();
  int ktype = atoi(argv[2]);
  int start = atoi(argv[3]);
  int step = atoi(argv[4]);
  for(int i = 5; i < argc; i++){
    string a = argv[i];
    if(a == "--no-noref") USE_NOREF = false;
    else if(a == "--no-brent") NO_BRENT = true;
    else if(a == "--print-cases") PRINT_CASES = true;
    else TARGET = atoi(argv[i]);
  }
  vector<array<int,3>> perms;
  if(ktype == 0) perms = {{0,1,2},{1,0,2},{2,0,1}};
  else perms = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};

  ifstream in(argv[1]); string line; int ln = 0;
  map<string, long long> cnt;
  long long nmod = 0;
  vector<Ech> Glist; Glist.reserve(126);
  vector<Ech> G3; G3.reserve(42);

  while(getline(in, line)){
    if(line.empty()) continue;
    int my = ln++; if(my % step != start) continue;
    nmod++;
    Model M; if(!parse(line, M)){ fprintf(stderr, "parse err %d\n", my); return 2; }
    for(auto& cp : perms){
      if(!setup_perm(M, cp, ktype)){ fprintf(stderr, "setup fail %d\n", my); return 3; }
      for(int qi = 0; qi < 42; qi++){
        int Q0 = PAIR_P[qi], Q1 = PAIR_Q[qi];
        if(ktype == 0 && Q1 > (Q0 ^ Q1)) continue;
        if(USE_NOREF && ktype == 0 && M.gdim[0][Q0] == 0){ cnt["noref"] += 7; continue; }
        if(USE_NOREF && ktype == 1 && M.gdim[1][Q1] == 0){ cnt["noref"] += 7; continue; }
        ensure_hgO(M, ktype, qi);
        for(int P = 1; P < 8; P++){
          if(USE_NOREF && ktype == 2 && P != Q1 && M.gdim[1][Q1] == 0 && M.gdim[1][P ^ Q1] == 0){ cnt["noref"]++; continue; }
          Ech5 sup; sup.clear();
          if(ktype == 0 || ktype == 1){
            G3.clear();
            for(int pi = 0; pi < 42; pi++){
              const HalfGraph& HY = M.hgY[P][pi];
              const HalfGraph& HO = M.hgO[pi];
              if(HY.has_e) sup.merge(HY.esup);
              if(pi != qi && HO.has_e) sup.merge(HO.esup);
              Ech g3; bool he3 = false;
              join_two_hg(HY, HO, g3, he3, sup);
              if(he3) G3.push_back(g3);
            }
            if(sup.r < TARGET){ cnt["sup"]++; continue; }
            Glist.clear();
            for(int pi = 0; pi < 42; pi++){
              const HalfGraph& HY = M.hgY[P][pi];
              if(HY.has_e){
                Ech g; g.clear();
                for(int i = 0; i < HY.n; i++) g.add(HY.v[i]);
                for(int i = 0; i < M.uo_n[qi]; i++) g.add(M.uo_bas[qi][i] << 33);
                Glist.push_back(g);
              }
              if(pi != qi){
                const HalfGraph& HO = M.hgO[pi];
                if(HO.has_e){
                  Ech g; g.clear();
                  for(int i = 0; i < HO.n; i++) g.add(HO.v[i]);
                  for(int i = 0; i < 28; i++) g.add(1ULL << (i + 5));
                  Glist.push_back(g);
                }
              }
            }
            for(const Ech& g3 : G3) Glist.push_back(g3);
          } else {
            // ktype == 2: exact sup-only pre-check first (skips ~89% with zero Ech allocation!)
            u64 uby[28]; int nby = 0;
            build_uby(M, P, Q1, uby, nby);
            u128 by_yc[28], by_oc[28]; u8 by_ye[28], by_oe[28];
            for(int i = 0; i < nby; i++){
              u64 u = uby[i];
              u128 cy = 0, co = 0; u8 ey = 0, eo = 0;
              u64 b1 = (u >> 14) & 0x3fffULL, yr = (u >> 42) & 0x3fffULL;
              while(b1){ int b = __builtin_ctzll(b1); b1 &= b1 - 1; cy ^= M.colY[P][14 + b]; ey ^= M.evY[P][14 + b]; }
              while(yr){ int b = __builtin_ctzll(yr); yr &= yr - 1; co ^= M.colO[qi][14 + b]; eo ^= M.evO[qi][14 + b]; }
              by_yc[i] = cy; by_oc[i] = co; by_ye[i] = ey; by_oe[i] = eo;
            }
            u128 rc1[42][28], rc2[42][28], rc3[42][28];
            u8 re1[42][28], re2[42][28], re3[42][28];
            for(int pi = 0; pi < 42; pi++){
              const PairElim& PE = M.pe[pi];
              const HalfGraph& HY = M.hgY[P][pi];
              const HalfGraph& HO = M.hgO[pi];
              for(int i = 0; i < nby; i++){
                u128 cy = by_yc[i]; u8 ey = by_ye[i]; PE.reduce(cy, ey);
                u128 co = by_oc[i]; u8 eo = by_oe[i]; PE.reduce(co, eo);
                rc1[pi][i] = cy; re1[pi][i] = ey;
                rc2[pi][i] = co; re2[pi][i] = eo;
                rc3[pi][i] = cy ^ co; re3[pi][i] = ey ^ eo;
              }
              sup_add_by(HY, nullptr, rc1[pi], re1[pi], nby, sup);
              if(pi != qi) sup_add_by(HO, nullptr, rc2[pi], re2[pi], nby, sup);
              sup_add_by(HY, &HO, rc3[pi], re3[pi], nby, sup);
            }
            if(sup.r < TARGET){ cnt["sup"]++; continue; }
            Glist.clear();
            u64 t1[28], t2[28], t3[28];
            for(int pi = 0; pi < 42; pi++){
              const HalfGraph& HY = M.hgY[P][pi];
              const HalfGraph& HO = M.hgO[pi];
              for(int i = 0; i < nby; i++){
                u64 u5 = uby[i] << 5;
                t1[i] = u5 | (u64)re1[pi][i];
                t2[i] = u5 | (u64)re2[pi][i];
                t3[i] = u5 | (u64)re3[pi][i];
              }
              Ech g; bool he;
              join_add_by(HY, nullptr, rc1[pi], t1, nby, g, he);
              if(he){ for(int i = 0; i < 14; i++) g.add(1ULL << (33 + i)); Glist.push_back(g); }
              if(pi != qi){
                join_add_by(HO, nullptr, rc2[pi], t2, nby, g, he);
                if(he){ for(int i = 0; i < 14; i++) g.add(1ULL << (5 + i)); Glist.push_back(g); }
              }
              join_add_by(HY, &HO, rc3[pi], t3, nby, g, he);
              if(he) Glist.push_back(g);
            }
          }
          long long fc = 0;
          string r = run_flats(Glist, sup, fc);
          cnt[r]++;
          if(PRINT_CASES || r.rfind("FOUND", 0) == 0 || r == "toomany" || r == "bigimg" || r == "toolong" || r == "ERR"){
            printf("%d perm=%d%d%d P=%d Q=%d%d %s fc=%lld\n", my, cp[0], cp[1], cp[2], P, Q0, Q1, r.c_str(), fc);
            fflush(stdout);
          }
        }
      }
    }
  }
  printf("SUMMARY ktype=%d target=%d models=%lld flats=%lld pruned=%lld", ktype, TARGET, nmod, g_flats, g_pruned);
  for(auto& [k, v] : cnt) printf(" %s=%lld", k.c_str(), v);
  printf("\n");
  return 0;
}
