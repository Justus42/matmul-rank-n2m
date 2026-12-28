// Exact dual-UC1 + coupled image-space lift verifier for H6 u = 0, n = 2, dim J = 0
// (d = 4, C = F2^4, A x C = F2^12, h = 6, v = 2, dim U_C = 8 - k in {6, 7, 8}).
//
// Key exact theorem (Dual UC1):
//   Let V = U_C^perp <= A* x C* (dim V = 4 + k in {4, 5, 6}).
//   Then UC1(U_C) + D1(U_C) is equivalent to:
//     1. V cap Dq^perp = 0 and V cap Df[mand_f]^perp = 0 (for all mandatory f),
//     2. For every f in 1..7 and every psi = (psi_0, psi_1, psi_2) in V cap Df[f]^perp:
//          f x psi_0, f x psi_1, f x psi_2 in V.
//   This yields a monotone closure operator close_dual(V) on A* x C* and forces
//     V cap Df[f]^perp <= A* x V_f, where V_f := { alpha in C* : f x alpha in V },
//   with dim(V_f) >= max(0, dim(V) - dim(Df[f])).
//   Choosing the two planes (f1, f2) with smallest dim(Df[f]), enumerating (V_{f1}, V_{f2})
//   and closing recursively is orders of magnitude faster than primal K0/Q enumeration
//   on Dq = 8, Df = [3, 3, 6, 6, 6, 6, 6], while remaining 100% exact (zero skips).
//
// Flags:
//   --no-d1        disable D1 (mandatory plane)
//   --no-satzp     disable Satz P filtering
//   --no-pure      skip pure-width/pure-price checks
//   --no-pure-red  disable pure-width reduction on S_L/shear
//   --no-y         skip Y-reference solvability check
//   --no-cover     skip normal-cover check
//   --no-brent     skip Brent image inclusion check
//   --only-uc1     stop after dual UC1+D1 enumeration (for primal-vs-dual cross-check)
//   --max-rho R    restrict profiles to rho' <= R (default 2)
//   --max-exam N   per-orbit lift limit (default 0 = unlimited)
//   --only-id ID   only run on mask with given global id
//   --verbose      print per-mask/selection progress to stderr
#include "../../antigravity-14-3-h6-n-eins/src/satzp_h6.hpp"

struct GL3 {
  int m[3][3], mi[3][3];
  int map_pt(int p) const {
    int r = 0;
    for(int j=0;j<3;j++) if(p>>j&1) r ^= (m[0][j] | (m[1][j]<<1) | (m[2][j]<<2));
    return r;
  }
  int map_f(int f) const {
    int r = 0;
    for(int i=0;i<3;i++){
      int bit = 0;
      for(int j=0;j<3;j++) bit ^= (mi[j][i] & ((f>>j)&1));
      if(bit) r |= (1<<i);
    }
    return r;
  }
};
vector<GL3> ALL_GL;
void init_gl(){
  for(int c0=1;c0<8;c0++) for(int c1=1;c1<8;c1++) if(c1!=c0){
    for(int c2=1;c2<8;c2++) if(c2!=c0 && c2!=c1 && c2!=(c0^c1)){
      GL3 g; memset(&g, 0, sizeof g);
      int cs[3] = {c0, c1, c2};
      for(int j=0;j<3;j++) for(int i=0;i<3;i++) g.m[i][j] = (cs[j]>>i)&1;
      int aug[3][6];
      for(int i=0;i<3;i++) for(int j=0;j<3;j++){ aug[i][j]=g.m[i][j]; aug[i][3+j]=(i==j); }
      for(int col=0;col<3;col++){
        int piv = col; while(!aug[piv][col]) piv++;
        if(piv!=col) for(int j=0;j<6;j++) swap(aug[col][j], aug[piv][j]);
        for(int r=0;r<3;r++) if(r!=col && aug[r][col]) for(int j=0;j<6;j++) aug[r][j]^=aug[col][j];
      }
      for(int i=0;i<3;i++) for(int j=0;j<3;j++) g.mi[i][j]=aug[i][3+j];
      ALL_GL.push_back(g);
    }
  }
}
static inline uint32_t map_vec12(const GL3& g, uint32_t x){
  uint32_t r = 0;
  for(int a=0;a<3;a++){
    uint32_t c = (x >> (4*a)) & 15u;
    if(c){ int ma = g.map_pt(1<<a); for(int b=0;b<3;b++) if(ma>>b&1) r ^= (c << (4*b)); }
  }
  return r;
}

struct Basis8 {
  int r = 0; uint8_t piv[8]; int pbit[8];
  void clear(){ r = 0; }
  void add(uint8_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  bool contains(uint8_t v) const {
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    return v == 0;
  }
};
static inline Basis8 intersect_sub8(const Basis8& A, const Basis8& B){
  uint16_t piv[16]; int pbit[16]; int r = 0;
  auto addZ = [&](uint16_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  };
  for(int i=0;i<A.r;i++){ uint16_t x = A.piv[i]; addZ((x << 8) | x); }
  for(int i=0;i<B.r;i++){ uint16_t x = B.piv[i]; addZ(x << 8); }
  Basis8 out; out.clear();
  for(int i=0;i<r;i++) if(pbit[i] < 8) out.add((uint8_t)(piv[i] & 255u));
  return out;
}

struct Basis12 {
  int r = 0; uint32_t piv[12]; int pbit[12];
  void clear(){ r = 0; }
  void add(uint32_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  uint32_t red(uint32_t v) const {
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    return v;
  }
  bool contains(uint32_t v) const { return red(v) == 0; }
  array<uint16_t,8> key8() const {
    array<uint16_t,8> k = {0,0,0,0,0,0,0,0};
    for(int i=0;i<r && i<8;i++) k[i] = (uint16_t)piv[i];
    sort(k.begin(), k.begin()+min(r,8));
    return k;
  }
};
struct Basis18 {
  int r = 0; uint32_t piv[18]; int pbit[18];
  void clear(){ r = 0; }
  void add(uint32_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  uint32_t red(uint32_t v) const {
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    return v;
  }
  bool contains(uint32_t v) const { return red(v) == 0; }
};
struct Basis24 {
  int r = 0; uint32_t piv[24]; int pbit[24];
  void clear(){ r = 0; }
  void add(uint32_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
};
struct Basis36 {
  int r = 0; uint64_t piv[36]; int pbit[36];
  void clear(){ r = 0; }
  void add(uint64_t v){
    for(int i=0;i<r;i++) if(v & (1ULL << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 63 - __builtin_clzll(v);
    for(int i=0;i<r;i++) if(piv[i] & (1ULL << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  bool contains(uint64_t v) const {
    for(int i=0;i<r;i++) if(v & (1ULL << pbit[i])) v ^= piv[i];
    return v == 0;
  }
};
struct Vec256 {
  uint64_t w[4] = {0,0,0,0};
  inline bool nonzero() const { return (w[0]|w[1]|w[2]|w[3]) != 0; }
  inline void xor_with(const Vec256& o){ w[0]^=o.w[0]; w[1]^=o.w[1]; w[2]^=o.w[2]; w[3]^=o.w[3]; }
  inline int lead() const {
    for(int i=3;i>=0;i--) if(w[i]) return (i<<6) + (63 - __builtin_clzll(w[i]));
    return -1;
  }
  inline bool bit(int b) const { return (w[b>>6] >> (b&63)) & 1; }
  inline void set_bits(uint64_t val, int shift){
    int wi = shift >> 6, sh = shift & 63;
    w[wi] ^= (val << sh);
    if(sh && wi + 1 < 4) w[wi+1] ^= (val >> (64 - sh));
  }
};
struct Basis256 {
  int r = 0; Vec256 piv[216]; int pbit[216];
  void clear(){ r = 0; }
  void add(Vec256 v){
    for(int i=0;i<r;i++) if(v.bit(pbit[i])) v.xor_with(piv[i]);
    int b = v.lead(); if(b < 0) return;
    piv[r] = v; pbit[r] = b; r++;
  }
  bool contains(Vec256 v) const {
    for(int i=0;i<r;i++) if(v.bit(pbit[i])) v.xor_with(piv[i]);
    return !v.nonzero();
  }
};

static inline Basis12 map_basis12(const GL3& g, const Basis12& B){
  Basis12 out; out.clear(); for(int i=0;i<B.r;i++) out.add(map_vec12(g, B.piv[i])); return out;
}
static inline Basis12 ortho12(const Basis12& B){
  Basis12 out; out.clear(); bool is_p[12]={false};
  for(int i=0;i<B.r;i++) is_p[B.pbit[i]]=true;
  for(int f=0;f<12;f++) if(!is_p[f]){
    uint32_t v=1u<<f; for(int i=0;i<B.r;i++) if(B.piv[i]&(1u<<f)) v|=(1u<<B.pbit[i]);
    out.add(v);
  }
  return out;
}
static inline Basis12 intersect_sub12(const Basis12& A, const Basis12& B){
  Basis24 Z; Z.clear();
  for(int i=0;i<A.r;i++){ uint32_t x=A.piv[i]; Z.add((x<<12)|x); }
  for(int i=0;i<B.r;i++){ uint32_t x=B.piv[i]; Z.add(x<<12); }
  Basis12 out; out.clear();
  for(int i=0;i<Z.r;i++) if(Z.pbit[i]<12) out.add(Z.piv[i]&4095u);
  return out;
}
static inline bool disjoint12(const Basis12& A, const Basis12& B){
  Basis12 T=A; for(int i=0;i<B.r;i++) T.add(B.piv[i]);
  return T.r == A.r + B.r;
}
static inline int cross3(int a, int b){
  int a0=a&1, a1=(a>>1)&1, a2=(a>>2)&1, b0=b&1, b1=(b>>1)&1, b2=(b>>2)&1;
  return ((a1&b2)^(a2&b1)) | (((a2&b0)^(a0&b2))<<1) | (((a0&b1)^(a1&b0))<<2);
}
static inline int dot3(int a, int b){ return __builtin_popcount(a&b)&1; }
static inline uint32_t tens4(int a, uint32_t v){ uint32_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=v<<(4*j); return r; }
static inline uint32_t fc4(int f, uint32_t x){ uint32_t r=0; for(int j=0;j<3;j++) if(f>>j&1) r^=(x>>(4*j))&15u; return r; }
static inline uint32_t tensAh(int a, uint32_t nu, int h){ uint32_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=(nu<<(h*j)); return r; }
static inline uint64_t tensAh64(int a, uint64_t nu, int w){ uint64_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=(nu<<(w*j)); return r; }
static inline uint32_t wedge_Ah(int a, uint32_t x, int h){
  uint32_t mask=(1u<<h)-1, r=0;
  for(int j=0;j<3;j++) r^=tensAh(cross3(a,1<<j),(x>>(h*j))&mask,h);
  return r;
}
static inline uint32_t lift12_to_h6(uint32_t x){ return (x & 15u) | (((x>>4)&15u)<<6) | (((x>>8)&15u)<<12); }
static inline uint32_t packed_Lp12(uint64_t pl, int p){ uint32_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r^=(uint32_t)((pl>>(12*j))&4095u); return r; }
static inline Vec256 prod_vec(int p, int q, uint32_t x, uint32_t y, int h){
  int w=9*h; Vec256 v;
  v.set_bits(tensAh64(p,x,3*h),0); v.set_bits(tensAh64(p,y,3*h),w);
  v.set_bits(tensAh64(q,x,3*h),2*w); v.set_bits(tensAh64(q,y,3*h),3*w);
  return v;
}
static inline Vec256 tau_vec(int p, uint32_t x, int h){
  int w=9*h; uint64_t t=tensAh64(p,x,3*h);
  Vec256 v; v.set_bits(t,w); v.set_bits(t,2*w); return v;
}

struct KeyQ { uint8_t p, q, b, is_ref; uint32_t eq[3]; };
static inline int count_act_q(const vector<KeyQ>& ks, Mask128 mask){
  uint8_t seen[49]={0}; int tot=0;
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    int pq=(ks[i].p-1)*7+(ks[i].q-1); if(seen[pq]<2){ seen[pq]++; tot++; }
  }
  return tot;
}
static inline void build_Dq(const vector<KeyQ>& ks, Mask128 mask, Basis12& Dq, Basis12 Dfq[8]){
  Dq.clear(); for(int f=1;f<=7;f++) Dfq[f].clear();
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& k=ks[i]; for(int c=0;c<3;c++) Dq.add(k.eq[c]);
    int l[3]={k.p, k.q, k.p^k.q};
    for(int f=1;f<=7;f++){
      int inn=-1, cnt=0; for(int c=0;c<3;c++) if(!dot3(f,l[c])){ inn=c; cnt++; }
      if(cnt==1) Dfq[f].add(k.eq[inn]);
    }
  }
}

static int CUR_P0 = 0, CUR_P1 = 0; static bool CUR_D1 = true;
static inline bool check_uc1_d4(const Basis12& U, const Basis12& Dq, const Basis12 Dfq[8]){
  Basis12 tmp=U; for(int i=0;i<Dq.r;i++) tmp.add(Dq.piv[i]); if(tmp.r<12) return false;
  for(int f=1;f<=7;f++){
    Basis12 T=U; for(int i=0;i<Dfq[f].r;i++) T.add(Dfq[f].piv[i]);
    if(CUR_D1 && !dot3(f,CUR_P0) && !dot3(f,CUR_P1) && T.r<12) return false;
    for(int i=0;i<U.r;i++){
      uint32_t c=fc4(f,U.piv[i]);
      if(c) for(int j=0;j<3;j++) if(!T.contains(tens4(1<<j,c))) return false;
    }
  }
  return true;
}

static bool CUR_PURE = true;
// Exact monotone pure-price bound: from pp.r >= 25 - 3*k (k = dV - 4) and dim(N/C) = 2,
//   sum_{p=1..7} dim(PpC[p]) >= (25 - 3*k) - 14 = 23 - 3*dV.
// Since PpC[p] = (p(V))^perp in C = F2^4, dim(PpC[p]) = 4 - dim(p(V)), yielding
//   sum_{p=1..7} dim(p(V)) <= 5 + 3*dV.
// Strictly monotone under subspace inclusion of V.
static inline bool pure_sum_ok(const Basis12& V, int max_sum){
  if(!CUR_PURE) return true;
  int s = 0;
  for(int p=1;p<=7;p++){
    uint8_t piv[4]; int pbit[4]; int r = 0;
    for(int i=0;i<V.r;i++){
      uint8_t v = (uint8_t)fc4(p, V.piv[i]);
      for(int j=0;j<r;j++) if(v & (1u<<pbit[j])) v ^= piv[j];
      if(v){
        int b = 31 - __builtin_clz(v);
        piv[r] = v; pbit[r] = b; r++;
        if(r == 4) break;
      }
    }
    s += r;
    if(s > max_sum) return false;
  }
  return true;
}

static inline bool close_dual(Basis12& V, const Basis12& DqO, const Basis12 DfO[8], int mand_f, int max_dV){
  while(true){
    if(V.r > max_dV) return false;
    if(!disjoint12(V, DqO)) return false;
    if(mand_f && !disjoint12(V, DfO[mand_f])) return false;
    int old = V.r;
    for(int f=1;f<=7;f++){
      Basis12 I = intersect_sub12(V, DfO[f]);
      for(int i=0;i<I.r;i++){
        uint32_t psi = I.piv[i];
        for(int j=0;j<3;j++){
          uint32_t pj = (psi>>(4*j))&15u;
          if(pj){ V.add(tens4(f, pj)); if(V.r > max_dV) return false; }
        }
      }
    }
    if(V.r == old) return pure_sum_ok(V, 5 + 3 * max_dV);
  }
}

bool enum_gr_12(const vector<uint32_t>& basis, int k, const function<bool(const uint32_t*, int)>& cb){
  int m=(int)basis.size(); if(k<0||k>m) return false; if(k==0) return cb(nullptr,0);
  int p[12];
  function<bool(int,int)> pick=[&](int idx, int start)->bool {
    if(idx==k){
      bool is_p[12]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[12][12], nf[12]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[12], out[12];
      function<bool(int)> fill=[&](int i)->bool {
        if(i==k){
          for(int r=0;r<k;r++){ uint32_t v=0; for(int b=0;b<m;b++) if(rows[r]>>b&1) v^=basis[b]; out[r]=v; }
          return cb(out, k);
        }
        int lim=1<<nf[i];
        for(int mask=0;mask<lim;mask++){
          uint32_t row=1u<<p[i]; for(int j=0;j<nf[i];j++) if(mask>>j&1) row|=1u<<fb[i][j];
          rows[i]=row; if(fill(i+1)) return true;
        }
        return false;
      };
      return fill(0);
    }
    for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; if(pick(idx+1,pos-1)) return true; }
    return false;
  };
  return pick(0, m-1);
}
bool enum_gr_36(const vector<uint64_t>& basis, int k, const function<bool(const uint64_t*, int)>& cb){
  int m=(int)basis.size(); if(k<0||k>m) return false; if(k==0) return cb(nullptr,0);
  int p[36];
  function<bool(int,int)> pick=[&](int idx, int start)->bool {
    if(idx==k){
      bool is_p[36]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[36][36], nf[36]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint64_t rows[36], out[36];
      function<bool(int)> fill=[&](int i)->bool {
        if(i==k){
          for(int r=0;r<k;r++){ uint64_t v=0; for(int b=0;b<m;b++) if(rows[r]>>b&1) v^=basis[b]; out[r]=v; }
          return cb(out, k);
        }
        uint64_t lim=1ULL<<nf[i];
        for(uint64_t mask=0;mask<lim;mask++){
          uint64_t row=1ULL<<p[i]; for(int j=0;j<nf[i];j++) if(mask>>j&1) row|=1ULL<<fb[i][j];
          rows[i]=row; if(fill(i+1)) return true;
        }
        return false;
      };
      return fill(0);
    }
    for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; if(pick(idx+1,pos-1)) return true; }
    return false;
  };
  return pick(0, m-1);
}

struct Row12 { uint64_t w[12]; };
bool uc23_fixpoint_d4(const Basis12& U, const vector<KeyQ>& ks, Mask128 init_mask, int need,
                      Mask128& out_mask, vector<uint64_t>& out_qbasis){
  auto Lp=[](const array<uint32_t,3>& L, int p)->uint32_t { uint32_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r^=L[j]; return r; };
  Mask128 mask = init_mask;
  while(true){
    if(count_act_q(ks, mask) < need) return false;
    Basis12 Dq, Dfq[8]; build_Dq(ks, mask, Dq, Dfq);
    if(!(mask == init_mask) && !check_uc1_d4(U, Dq, Dfq)) return false;
    Basis12 pivf[8]; for(int f=1;f<=7;f++){ pivf[f]=U; for(int i=0;i<Dfq[f].r;i++) pivf[f].add(Dfq[f].piv[i]); }
    vector<uint32_t> compU; Basis12 tmpU = U;
    for(int b=0;b<12;b++){ uint32_t e=1u<<b; if(!tmpU.contains(e)){ tmpU.add(e); compU.push_back(e); } }
    int cd = (int)compU.size(), nb = 3 * cd;
    vector<array<uint32_t,3>> redL(nb);
    for(int ii=0;ii<3;ii++) for(int j=0;j<cd;j++){ redL[ii*cd+j]={0,0,0}; redL[ii*cd+j][ii]=compU[j]; }
    Row12 piv[36]; int pbit[36]; uint64_t pcomb[36]; int npiv=0;
    vector<array<uint32_t,3>> SL;
    for(int i=0;i<nb;i++){
      Row12 row; memset(&row, 0, sizeof row); int bit = 0;
      for(int f=1;f<=7;f++) for(int a : {1,2,4}) for(int p : {1,2,4}){
        uint32_t x = tens4(a, fc4(f, Lp(redL[i], p)));
        if(dot3(f, p)) x ^= Lp(redL[i], a);
        uint32_t e = pivf[f].red(x);
        int wi = bit >> 6, sh = bit & 63;
        row.w[wi] |= ((uint64_t)e << sh);
        if(sh + 12 > 64) row.w[wi+1] |= ((uint64_t)e >> (64 - sh));
        bit += 12;
      }
      uint64_t comb = 1ULL << i;
      for(int pi=0;pi<npiv;pi++){
        int b = pbit[pi];
        if((row.w[b>>6] >> (b&63)) & 1ULL){
          for(int w=0;w<12;w++) row.w[w] ^= piv[pi].w[w];
          comb ^= pcomb[pi];
        }
      }
      int lead = -1;
      for(int w=11;w>=0;w--) if(row.w[w]){ lead = (w<<6) + (63 - __builtin_clzll(row.w[w])); break; }
      if(lead < 0){
        array<uint32_t,3> L = {0,0,0};
        for(int j=0;j<nb;j++) if(comb>>j&1) for(int c=0;c<3;c++) L[c] ^= redL[j][c];
        SL.push_back(L);
      } else { piv[npiv]=row; pbit[npiv]=lead; pcomb[npiv]=comb; npiv++; }
    }
    Mask128 nmask = mask;
    for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
      const auto& k = ks[i]; Basis24 G; G.clear();
      for(const auto& L : SL) G.add((U.red(Lp(L, k.p)) << 12) | U.red(Lp(L, k.q)));
      for(int b=0;b<4;b++){ uint32_t nu=1u<<b; G.add((U.red(tens4(k.p,nu)) << 12) | U.red(tens4(k.q,nu))); }
      uint32_t tgt = (U.red(k.eq[0]) << 12) | U.red(k.eq[1]);
      int old = G.r; G.add(tgt); if(G.r > old) nmask.clr((int)i);
    }
    if(nmask == mask){
      auto packL=[&](const array<uint32_t,3>& L)->uint64_t {
        return (uint64_t)U.red(L[0]) | ((uint64_t)U.red(L[1])<<12) | ((uint64_t)U.red(L[2])<<24);
      };
      Basis36 sh; sh.clear();
      for(int b=0;b<4;b++){ uint32_t nu=1u<<b; sh.add(packL({tens4(1,nu), tens4(2,nu), tens4(4,nu)})); }
      Basis36 modb = sh; out_qbasis.clear();
      for(const auto& L : SL){
        uint64_t pl = packL(L);
        if(!modb.contains(pl)){ modb.add(pl); out_qbasis.push_back(pl); }
      }
      out_mask = mask; return true;
    }
    mask = nmask;
  }
}

vector<uint64_t> compute_Spure_d4(const Basis12& UC, const vector<uint64_t>& qb){
  int m = (int)qb.size(); if(m == 0) return {};
  if(m > 20) return qb;
  vector<uint32_t> Rp[8];
  for(int p=1;p<=7;p++){
    Basis12 T = UC; for(int b=0;b<4;b++) T.add(tens4(p, 1u<<b));
    uint32_t piv[12]; int pbit[12]; uint32_t pcomb[12]; int np=0;
    for(int i=0;i<m;i++){
      uint32_t v = T.red(packed_Lp12(qb[i], p)), comb = 1u<<i;
      for(int j=0;j<np;j++) if(v&(1u<<pbit[j])){ v^=piv[j]; comb^=pcomb[j]; }
      if(!v) Rp[p].push_back(comb);
      else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
    }
  }
  uint64_t kpiv[60]; int kpbit[60]; int kn=0;
  auto addK=[&](uint64_t v){
    for(int i=0;i<kn;i++) if((v>>kpbit[i])&1ULL) v^=kpiv[i];
    if(!v) return; int b=63-__builtin_clzll(v);
    for(int i=0;i<kn;i++) if((kpiv[i]>>b)&1ULL) kpiv[i]^=v;
    kpiv[kn]=v; kpbit[kn]=b; kn++;
  };
  auto redK=[&](uint64_t v)->uint64_t { for(int i=0;i<kn;i++) if((v>>kpbit[i])&1ULL) v^=kpiv[i]; return v; };
  auto tensAm=[&](int a, uint32_t c)->uint64_t { uint64_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=((uint64_t)c<<(m*j)); return r; };
  for(int p=1;p<=7;p++) for(uint32_t c : Rp[p]) addK(tensAm(p, c));
  if(kn == 3*m) return qb;
  struct Row3 { uint64_t w[3]; };
  Row3 rpiv[60]; int rpbit[60]; uint32_t rpcomb[60]; int rnp=0; vector<uint64_t> out;
  for(int i=0;i<m;i++){
    Row3 row = {{redK(tensAm(1,1u<<i)), redK(tensAm(2,1u<<i)), redK(tensAm(4,1u<<i))}};
    uint32_t comb = 1u<<i;
    for(int j=0;j<rnp;j++){
      int b = rpbit[j];
      if((row.w[b>>6]>>(b&63))&1ULL){ for(int k=0;k<3;k++) row.w[k]^=rpiv[j].w[k]; comb^=rpcomb[j]; }
    }
    int lead=-1; for(int k=2;k>=0;k--) if(row.w[k]){ lead=(k<<6)+(63-__builtin_clzll(row.w[k])); break; }
    if(lead<0){ uint64_t pl=0; for(int j=0;j<m;j++) if(comb>>j&1) pl^=qb[j]; out.push_back(pl); }
    else { rpiv[rnp]=row; rpbit[rnp]=lead; rpcomb[rnp]=comb; rnp++; }
  }
  return out;
}
static inline bool pure_width_T_ok_d4(const uint64_t* Tb, int t, const Basis12 Tp[8],
                                      int ppC_sum = -1, int need_pp = 0){
  if(t == 0) return (ppC_sum < 0) || (ppC_sum + 14 >= need_pp);
  uint32_t kpiv[12]; int kpbit[12]; int kn=0;
  auto addK=[&](uint32_t v){
    for(int i=0;i<kn;i++) if(v&(1u<<kpbit[i])) v^=kpiv[i];
    if(!v) return; int b=31-__builtin_clz(v);
    for(int i=0;i<kn;i++) if(kpiv[i]&(1u<<b)) kpiv[i]^=v;
    kpiv[kn]=v; kpbit[kn]=b; kn++;
  };
  int sum_trp = 0;
  for(int p=1;p<=7;p++){
    uint32_t piv[12]; int pbit[12]; uint8_t pcomb[12]; int np=0;
    for(int i=0;i<t;i++){
      uint32_t v = Tp[p].red(packed_Lp12(Tb[i], p)); uint8_t comb=1u<<i;
      for(int j=0;j<np;j++) if(v&(1u<<pbit[j])){ v^=piv[j]; comb^=pcomb[j]; }
      if(!v){
        sum_trp++;
        if(kn < 3*t){
          uint32_t ten=0; for(int a=0;a<3;a++) if(p>>a&1) ten|=((uint32_t)comb<<(t*a));
          addK(ten);
          if(ppC_sum < 0 && kn==3*t) return true;
        }
      } else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
    }
  }
  if(kn != 3*t) return false;
  if(ppC_sum >= 0 && ppC_sum + 7*(2-t) + sum_trp < need_pp) return false;
  return true;
}

struct YRef { int p, null_c; uint32_t keil_h[3]; };
bool solve_wedge(int p, uint32_t target, const Basis18& Ubig, int h, uint32_t& x0, vector<uint32_t>& kh){
  int m=Ubig.r; uint32_t piv[18]; int pbit[18]; uint32_t pcomb[18]; int np=0; vector<uint32_t> ker;
  for(int j=0;j<m;j++){
    uint32_t v=wedge_Ah(p,Ubig.piv[j],h), comb=1u<<j;
    for(int i=0;i<np;i++) if(v&(1u<<pbit[i])){ v^=piv[i]; comb^=pcomb[i]; }
    if(!v) ker.push_back(comb);
    else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
  }
  uint32_t v=target, z=0;
  for(int i=0;i<np;i++) if(v&(1u<<pbit[i])){ v^=piv[i]; z^=pcomb[i]; }
  if(v) return false;
  x0=0; for(int j=0;j<m;j++) if(z>>j&1) x0^=Ubig.piv[j];
  kh.clear(); for(uint32_t c : ker){ uint32_t w=0; for(int j=0;j<m;j++) if(c>>j&1) w^=Ubig.piv[j]; kh.push_back(w); }
  return true;
}
static inline bool solve_act_affine(int p, int q, uint32_t vx, uint32_t vy, const Basis18& Ubig,
                                    uint8_t& v0, Basis8& diff){
  const int h = 6;
  uint64_t piv[6]; int pbit[6]; uint8_t pcomb[6]; int np = 0; diff.clear();
  for(int j=0;j<6;j++){
    uint64_t v = (uint64_t)Ubig.red(tensAh(p, 1u<<j, h)) | ((uint64_t)Ubig.red(tensAh(q, 1u<<j, h)) << 18);
    uint8_t comb = 1u << j;
    for(int i=0;i<np;i++) if((v >> pbit[i]) & 1ULL){ v ^= piv[i]; comb ^= pcomb[i]; }
    if(!v) diff.add(comb);
    else { int b = 63 - __builtin_clzll(v); piv[np] = v; pbit[np] = b; pcomb[np] = comb; np++; }
  }
  uint64_t tgt = (uint64_t)Ubig.red(vx) | ((uint64_t)Ubig.red(vy) << 18);
  uint8_t z = 0;
  for(int i=0;i<np;i++) if((tgt >> pbit[i]) & 1ULL){ tgt ^= piv[i]; z ^= pcomb[i]; }
  if(tgt) return false;
  v0 = z; return true;
}
struct ActAff { int idx; uint8_t v0; Basis8 diff; };

bool normal_check_dj0(const Basis18& Ubig, const Basis12& UC, const vector<KeyQ>& ks, Mask128 mask, int need,
                      const uint32_t k_vx[], const uint32_t k_vy[], const YRef yrs[2],
                      int k, int omega, bool use_pure, bool use_y, bool use_cover, bool use_brent){
  const int h = 6;
  Basis8 Pp[8];
  for(int p=1;p<=7;p++){
    Pp[p].clear(); uint32_t piv[6]; int pbit[6]; uint32_t pcomb[6]; int np=0;
    for(int j=0;j<h;j++){
      uint32_t v=Ubig.red(tensAh(p,1u<<j,h)), comb=1u<<j;
      for(int i=0;i<np;i++) if(v&(1u<<pbit[i])){ v^=piv[i]; comb^=pcomb[i]; }
      if(!v) Pp[p].add((uint8_t)comb);
      else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
    }
  }
  if(use_pure){
    Basis18 pw; pw.clear();
    for(int p=1;p<=7;p++) for(int i=0;i<Pp[p].r;i++) pw.add(tensAh(p,Pp[p].piv[i],h));
    if(pw.r != Ubig.r) return false;
    Basis36 pp; pp.clear();
    for(int p=1;p<=7;p++) for(int i=0;i<Pp[p].r;i++){
      uint32_t v=Pp[p].piv[i]; uint64_t t=0;
      for(int a=0;a<3;a++) if(p>>a&1) for(int b=0;b<3;b++) if(p>>b&1) t|=(uint64_t)v<<(h*(3*a+b));
      pp.add(t);
    }
    if(pp.r < 25 - 3*k) return false;
  }
  Basis18 N; N.clear();
  for(int p : {1,2,4}) for(int i=0;i<Ubig.r;i++) N.add(wedge_Ah(p,Ubig.piv[i],h));
  int nr=N.r; if(nr > omega) return false;
  uint32_t yx0[2]={0,0}, yy0[2]={0,0}; vector<uint32_t> ykx[2], yky[2];
  if(use_y){
    for(int yi=0;yi<2;yi++){
      int cs[2], nc=0; for(int c=0;c<3;c++) if(c!=yrs[yi].null_c) cs[nc++]=c;
      if(!solve_wedge(yrs[yi].p, yrs[yi].keil_h[cs[0]], Ubig, h, yx0[yi], ykx[yi])) return false;
      if(!solve_wedge(yrs[yi].p, yrs[yi].keil_h[cs[1]], Ubig, h, yy0[yi], yky[yi])) return false;
    }
  }
  Mask128 alive=mask; ActAff acts[64]; int nav=0;
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& kk=ks[i]; uint8_t v0; Basis8 diff;
    if(!solve_act_affine(kk.p, kk.q, k_vx[i], k_vy[i], Ubig, v0, diff)) alive.clr((int)i);
    else { acts[nav].idx=(int)i; acts[nav].v0=v0; acts[nav].diff=diff; nav++; }
  }
  int cap_alive = count_act_q(ks, alive);
  if(cap_alive < need) return false;
  Basis8 Ppq[8][8];
  if(use_cover || use_brent){
    for(int p=1;p<=7;p++) for(int q=p+1;q<=7;q++) Ppq[p][q] = intersect_sub8(Pp[p], Pp[q]);
  }
  if(use_cover){
    Basis18 I; I.clear();
    for(int p=1;p<=7;p++) for(int q=p+1;q<=7;q++){
      int pq=cross3(p,q); for(int i=0;i<Ppq[p][q].r;i++) I.add(tensAh(pq,Ppq[p][q].piv[i],h));
    }
    if(I.r + cap_alive < nr) return false;
    Basis18 IA=I;
    for(int ai=0;ai<nav;ai++){
      const auto& kk=ks[acts[ai].idx]; int pq=cross3(kk.p,kk.q);
      IA.add(tensAh(pq, acts[ai].v0, h));
      for(int i=0;i<acts[ai].diff.r;i++) IA.add(tensAh(pq, acts[ai].diff.piv[i], h));
    }
    if(IA.r < nr) return false;
  }
  if(!(alive == mask)){
    Basis12 D2, Df2[8]; build_Dq(ks, alive, D2, Df2);
    if(!check_uc1_d4(UC, D2, Df2)) return false;
  }
  if(use_brent){
    Basis256 R; R.clear();
    for(int p=1;p<=7;p++) for(int i=0;i<Pp[p].r;i++){
      uint32_t x=tensAh(p,Pp[p].piv[i],h);
      for(auto lr : {pair<int,int>{p,p},{p,0},{0,p}}){
        R.add(prod_vec(lr.first,lr.second,x,0,h));
        R.add(prod_vec(lr.first,lr.second,0,x,h));
      }
    }
    if(use_y){
      for(int yi=0;yi<2;yi++){
        const auto& yr=yrs[yi];
        auto placeY=[&](uint32_t a, uint32_t b)->Vec256 {
          if(yr.null_c==2) return prod_vec(yr.p,yr.p,a,b,h);
          if(yr.null_c==1) return prod_vec(yr.p,0,a,a^b,h);
          return prod_vec(0,yr.p,a^b,a,h);
        };
        R.add(placeY(yx0[yi], yy0[yi]));
        for(uint32_t x : ykx[yi]) R.add(placeY(x, 0));
        for(uint32_t y : yky[yi]) R.add(placeY(0, y));
      }
    }
    for(int p=1;p<=7;p++) for(int q=p+1;q<=7;q++){
      for(int i=0;i<Ppq[p][q].r;i++){
        uint32_t m=Ppq[p][q].piv[i];
        R.add(prod_vec(p,q,tensAh(p,m,h),tensAh(q,m,h),h));
      }
    }
    for(int ai=0;ai<nav;ai++){
      const auto& kk=ks[acts[ai].idx];
      uint32_t vx=k_vx[acts[ai].idx], vy=k_vy[acts[ai].idx];
      uint8_t v0=acts[ai].v0;
      R.add(prod_vec(kk.p,kk.q,tensAh(kk.p,v0,h)^vx,tensAh(kk.q,v0,h)^vy,h));
      for(int i=0;i<acts[ai].diff.r;i++){
        uint32_t w=acts[ai].diff.piv[i];
        R.add(prod_vec(kk.p,kk.q,tensAh(kk.p,w,h),tensAh(kk.q,w,h),h));
      }
    }
    for(int p : {1,2,4}) for(int i=0;i<Ubig.r;i++){
      if(!R.contains(tau_vec(p,Ubig.piv[i],h))) return false;
    }
  }
  return true;
}

vector<vector<uint32_t>> SUB4[5];
void build_sub4(){
  vector<uint32_t> C4 = {1,2,4,8};
  for(int d=0;d<=4;d++) enum_gr_12(C4, d, [&](const uint32_t* b, int k){ SUB4[d].emplace_back(b, b+k); return false; });
}

// Recursively fill remaining vectors from a monotone-valid coset pool `good` (strict canonical ordering).
// Soundness: because close_dual and V_f containment are monotone under inclusion, any V >= Bcur of dim dV
// has all its nonzero cosets inside `good` (with canonical basis satisfying v_0 < v_1 < ... and v_a^v_b > v_b).
void fill_monotone(const Basis12& Bcur, const vector<uint32_t>& good, size_t start_idx, int dV,
                   const Basis12& DqO, const Basis12 DfO[8], int mand_f,
                   const function<bool(const Basis12&)>& emit, bool& stop){
  if(stop) return;
  if(Bcur.r == dV){ if(emit(Bcur)) stop = true; return; }
  // Filter to elements in good[start_idx..] that are not in Bcur
  // Even faster: build a new filtered vector when Bcur.r < dV - 1
  if(Bcur.r == dV - 1){
    for(size_t i=start_idx; i<good.size() && !stop; i++){
      uint32_t v = good[i];
      if(Bcur.contains(v)) continue;
      Basis12 V = Bcur; V.add(v);
      if(close_dual(V, DqO, DfO, mand_f, dV) && V.r == dV){
        if(emit(V)) stop = true;
      }
    }
    return;
  }
  for(size_t i=start_idx; i<good.size() && !stop; i++){
    uint32_t v = good[i];
    if(Bcur.contains(v)) continue;
    Basis12 V = Bcur; V.add(v);
    if(!close_dual(V, DqO, DfO, mand_f, dV)) continue;
    if(V.r == dV){ if(emit(V)) stop = true; continue; }
    // Restrict good for next level (strict monotonicity)
    fill_monotone(V, good, i + 1, dV, DqO, DfO, mand_f, emit, stop);
  }
}

// Enumerate ALL V = U_C^perp (dim dV in {4, 5, 6}) satisfying dual-UC1 + D1 for a selection.
// Uses the two planes f1, f2 with smallest dim(Df[f]) (defaulting to full comp only if r1 > 3 or r2 > 3).
// Deduplicates via `seen` inside each dV. Calls `on_UC(ortho12(V))` for every unique V.
bool enum_all_dual_uc1(const Basis12& Dq, const Basis12 Df[8], int mand_f, bool use_d1,
                       const function<bool(const Basis12&)>& on_UC){
  Basis12 DqO = ortho12(Dq), DfO[8];
  for(int f=1;f<=7;f++) DfO[f] = ortho12(Df[f]);
  int mf = use_d1 ? mand_f : 0;

  // Pick two independent planes f1, f2 with smallest dim(Df[f])!
  int order[7] = {1,2,3,4,5,6,7};
  sort(order, order+7, [&](int a, int b){ return Df[a].r < Df[b].r; });
  int f1 = order[0], f2 = order[1];
  int r1 = Df[f1].r, r2 = Df[f2].r;

  for(int dV=4; dV<=6; dV++){
    set<array<uint16_t,8>> seen;
    bool stop = false;
    auto emit = [&](const Basis12& V)->bool {
      if(V.r != dV) return false;
      if(!seen.insert(V.key8()).second) return false;
      if(on_UC(ortho12(V))) return true;
      return false;
    };
    int r1_t = max(0, dV - r1), r2_t = max(0, dV - r2);
    if(r1_t == 0 || r2_t == 0){
      // Fallback: pick f0 = f1 (if r1_t >= 1) and use primal K0/Q? Better: use single-plane dual closure!
      // For r1_t >= 1, V_f1 has dim >= 1 and V cap DfO[f1] <= A* x V_f1!
      int d1_lo = (r1_t >= 1) ? 1 : 0;
      for(int d1=d1_lo; d1<=min(4, dV) && !stop; d1++) for(const auto& V1 : SUB4[d1]){
        if(stop) break;
        Basis12 B1; B1.clear(); for(uint32_t a : V1) B1.add(tens4(f1, a));
        if(!close_dual(B1, DqO, DfO, mf, dV)) continue;
        Basis12 AV1; AV1.clear(); for(uint32_t a : V1) for(int j=0;j<3;j++) AV1.add(tens4(1<<j, a));
        Basis12 W1 = intersect_sub12(AV1, DfO[f1]);
        if(W1.r < r1_t) continue;
        // Exact check: V_{f1} == V1
        Basis12 v1b; v1b.clear(); for(uint32_t a : V1) v1b.add(a);
        auto check_no_grow = [&](const Basis12& X)->bool {
          for(uint32_t a=1;a<16;a++) if(!v1b.contains(a) && X.contains(tens4(f1,a))) return false;
          return true;
        };
        if(!check_no_grow(B1)) continue;
        if(B1.r == dV){ if(emit(B1)) stop=true; continue; }
        int b1 = intersect_sub12(B1, W1).r, need1 = max(0, r1_t - b1);
        vector<uint32_t> compW1; Basis12 tmp1 = B1;
        for(int i=0;i<W1.r;i++){ uint32_t v=tmp1.red(W1.piv[i]); if(v){ tmp1.add(v); compW1.push_back(W1.piv[i]); } }
        if((int)compW1.size() < need1) continue;
        enum_gr_12(compW1, need1, [&](const uint32_t* E1b, int)->bool {
          if(stop) return true;
          Basis12 Bcur = B1; for(int i=0;i<need1;i++) Bcur.add(E1b[i]);
          if(!close_dual(Bcur, DqO, DfO, mf, dV) || !check_no_grow(Bcur)) return false;
          if(Bcur.r == dV){ if(emit(Bcur)) stop=true; return stop; }
          Basis12 tmp=Bcur; vector<uint32_t> comp;
          for(int b=0;b<12;b++){ uint32_t e=1u<<b; if(!tmp.contains(e)){ tmp.add(e); comp.push_back(e); } }
          int cm = (int)comp.size();
          vector<uint32_t> good;
          for(int mask=1; mask<(1<<cm); mask++){
            uint32_t v=0; for(int j=0;j<cm;j++) if(mask>>j&1) v^=comp[j];
            Basis12 Vt = Bcur; Vt.add(v);
            if(!close_dual(Vt, DqO, DfO, mf, dV) || !check_no_grow(Vt)) continue;
            if(Vt.r == dV){ if(emit(Vt)) stop=true; continue; }
            good.push_back(v);
          }
          if(!stop) fill_monotone(Bcur, good, 0, dV, DqO, DfO, mf, emit, stop);
          return stop;
        });
      }
      if(stop) return true;
      continue;
    }
    // Both r1_t >= 1 and r2_t >= 1! (f1, f2 are distinct and automatically linearly independent in F2^3!)
    for(int d1=1; d1<=min(4, dV-1) && !stop; d1++) for(const auto& V1 : SUB4[d1]){
      if(stop) break;
      Basis12 B1; B1.clear(); for(uint32_t a : V1) B1.add(tens4(f1, a));
      if(!close_dual(B1, DqO, DfO, mf, dV)) continue;
      Basis12 AV1; AV1.clear(); for(uint32_t a : V1) for(int j=0;j<3;j++) AV1.add(tens4(1<<j, a));
      Basis12 W1 = intersect_sub12(AV1, DfO[f1]);
      if(W1.r < r1_t) continue;
      Basis12 v1b; v1b.clear(); for(uint32_t a : V1) v1b.add(a);
      for(int d2=1; d2<=min(4, dV-d1) && !stop; d2++) for(const auto& V2 : SUB4[d2]){
        if(stop) break;
        Basis12 base = B1; for(uint32_t a : V2) base.add(tens4(f2, a));
        if(!close_dual(base, DqO, DfO, mf, dV)) continue;
        Basis12 v2b; v2b.clear(); for(uint32_t a : V2) v2b.add(a);
        auto check_no_grow = [&](const Basis12& X)->bool {
          for(uint32_t a=1;a<16;a++){
            if(!v1b.contains(a) && X.contains(tens4(f1,a))) return false;
            if(!v2b.contains(a) && X.contains(tens4(f2,a))) return false;
          }
          return true;
        };
        if(!check_no_grow(base)) continue;
        if(base.r == dV){ if(emit(base)) stop=true; continue; }
        Basis12 AV2; AV2.clear(); for(uint32_t a : V2) for(int j=0;j<3;j++) AV2.add(tens4(1<<j, a));
        Basis12 W2 = intersect_sub12(AV2, DfO[f2]);
        if(W2.r < r2_t) continue;
        int rem = dV - base.r;
        int b1 = intersect_sub12(base, W1).r, b2 = intersect_sub12(base, W2).r;
        if(b1 + rem < r1_t || b2 + rem < r2_t) continue;
        int need1 = max(0, r1_t - b1);
        vector<uint32_t> compW1; Basis12 tmp1 = base;
        for(int i=0;i<W1.r;i++){ uint32_t v=tmp1.red(W1.piv[i]); if(v){ tmp1.add(v); compW1.push_back(W1.piv[i]); } }
        if((int)compW1.size() < need1) continue;
        enum_gr_12(compW1, need1, [&](const uint32_t* E1b, int)->bool {
          if(stop) return true;
          Basis12 B12 = base; for(int i=0;i<need1;i++) B12.add(E1b[i]);
          if(!close_dual(B12, DqO, DfO, mf, dV) || !check_no_grow(B12)) return false;
          int rem2 = dV - B12.r;
          if(rem2 == 0){ if(emit(B12)) stop=true; return stop; }
          int b2_now = intersect_sub12(B12, W2).r;
          int need2 = max(0, r2_t - b2_now);
          if(need2 > rem2) return false;
          vector<uint32_t> compW2; Basis12 tmp2 = B12;
          for(int i=0;i<W2.r;i++){ uint32_t v=tmp2.red(W2.piv[i]); if(v){ tmp2.add(v); compW2.push_back(W2.piv[i]); } }
          if((int)compW2.size() < need2) return false;
          enum_gr_12(compW2, need2, [&](const uint32_t* E2b, int)->bool {
            if(stop) return true;
            Basis12 Bcur = B12; for(int i=0;i<need2;i++) Bcur.add(E2b[i]);
            if(!close_dual(Bcur, DqO, DfO, mf, dV) || !check_no_grow(Bcur)) return false;
            int rem3 = dV - Bcur.r;
            if(rem3 == 0){ if(emit(Bcur)) stop=true; return stop; }
            Basis12 tmp=Bcur; vector<uint32_t> comp;
            for(int b=0;b<12;b++){ uint32_t e=1u<<b; if(!tmp.contains(e)){ tmp.add(e); comp.push_back(e); } }
            int cm = (int)comp.size();
            if(rem3 == 1){
              for(int mask=1; mask<(1<<cm) && !stop; mask++){
                uint32_t v=0; for(int j=0;j<cm;j++) if(mask>>j&1) v^=comp[j];
                Basis12 V=Bcur; V.add(v);
                if(close_dual(V, DqO, DfO, mf, dV) && check_no_grow(V) && V.r==dV){
                  if(emit(V)) stop=true;
                }
              }
              return stop;
            }
            // Build monotone-valid coset pool `good`
            vector<uint32_t> good;
            for(int mask=1; mask<(1<<cm); mask++){
              uint32_t v=0; for(int j=0;j<cm;j++) if(mask>>j&1) v^=comp[j];
              Basis12 Vt = Bcur; Vt.add(v);
              if(!close_dual(Vt, DqO, DfO, mf, dV) || !check_no_grow(Vt)) continue;
              if(Vt.r == dV){ if(emit(Vt)) stop=true; continue; }
              good.push_back(v);
            }
            if(!stop) fill_monotone(Bcur, good, 0, dV, DqO, DfO, mf, emit, stop);
            return stop;
          });
          return stop;
        });
      }
    }
    if(stop) return true;
  }
  return false;
}

int main(int argc, char** argv){
  bool use_d1=true, use_satzp=true, use_pure=true, use_pure_red=true, use_y=true, use_cover=true, use_brent=true, only_uc1=false, verbose=false;
  int max_rho=2, only_id=-1, omega=17, sel_mod=1, sel_rem=0; long long max_exam=0;
  for(int i=1;i<argc;i++){
    string a=argv[i];
    if(a=="--no-d1") use_d1=false;
    else if(a=="--no-satzp") use_satzp=false;
    else if(a=="--no-pure") use_pure=false;
    else if(a=="--no-pure-red") use_pure_red=false;
    else if(a=="--no-y") use_y=false;
    else if(a=="--no-cover") use_cover=false;
    else if(a=="--no-brent") use_brent=false;
    else if(a=="--only-uc1") only_uc1=true;
    else if(a=="--verbose") verbose=true;
    else if(a=="--max-rho" && i+1<argc) max_rho=atoi(argv[++i]);
    else if(a=="--max-exam" && i+1<argc) max_exam=atoll(argv[++i]);
    else if(a=="--only-id" && i+1<argc) only_id=atoi(argv[++i]);
    else if(a=="--sel-mod" && i+1<argc) sel_mod=atoi(argv[++i]);
    else if(a=="--sel-rem" && i+1<argc) sel_rem=atoi(argv[++i]);
  }
  init_gl(); build_sub4();
  int th=0, dstr=0, K[3]={0}; vector<CapProf> profs; string tok;
  map<array<int,2>, array<int,5>> stats;
  map<array<int,2>, int> lims;
  struct OrbRes { bool kmcf, uc1, fx, surv, lim; };
  map<vector<int>, OrbRes> orb_cache;
  long long tot_uc1=0, tot_uc_fx=0, tot_exam=0;

  while(cin >> tok){
    if(tok=="JLIST"){ int n,nj; cin>>n>>nj; for(int i=0;i<nj;i++){ int d; cin>>d; for(int j=0;j<d;j++){ int x; cin>>x; } } }
    else if(tok=="TYPE"){
      int np; cin>>th>>dstr>>K[0]>>K[1]>>K[2]>>np; profs.resize(np);
      for(int i=0;i<np;i++){
        cin>>profs[i].need>>profs[i].rho; memset(profs[i].cap,0,sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv,qv,gv,lv1; cin>>tv>>qv>>gv>>lv1;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv; profs[i].gl1[c]=lv1;
          for(int lm=1;lm<4;lm++){ int v; cin>>v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok=="MASK"){
      int id,mth,mds,n,p0,p1,nr,nv,nk; cin>>id>>mth>>mds>>n>>p0>>p1>>nr>>nv>>nk;
      assert(n==2 && nr==2);
      CUR_P0=p0; CUR_P1=p1; CUR_D1=use_d1; CUR_PURE=use_pure;
      int sameY=(p0==p1)?1:0;
      vector<array<int,4>> refs(nr); int yk[2][2][3];
      for(int i=0;i<nr;i++){
        cin>>refs[i][0]>>refs[i][1]>>refs[i][2]>>refs[i][3];
        for(int m=0;m<2;m++) for(int c=0;c<3;c++) cin>>yk[i][m][c];
      }
      for(int i=0;i<nv;i++){ uint32_t d; cin>>d; }
      vector<RawKey> keys(nk); vector<KeyQ> kq(nk); uint32_t k_vx[64], k_vy[64];
      for(int i=0;i<nk;i++){
        int p,q,b,ir; cin>>p>>q>>b>>ir>>keys[i].e[0]>>keys[i].e[1]>>keys[i].e[2];
        keys[i].p=p; keys[i].q=q; keys[i].b=b; keys[i].is_ref=ir;
        keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
        for(int c=0;c<3;c++){ keys[i].lm[c]=(K[c]>>b&1)?0:coset_k(K[c],b); kq[i].eq[c]=keys[i].e[c]; }
        kq[i].p=p; kq[i].q=q; kq[i].b=b; kq[i].is_ref=ir;
        k_vx[i]=lift12_to_h6(kq[i].eq[0]); k_vy[i]=lift12_to_h6(kq[i].eq[1]);
      }
      if(only_id>=0 && id!=only_id) continue;
      auto& st = stats[{mds,sameY}]; st[0]++;

      vector<int> okey;
      for(const auto& g : ALL_GL){
        vector<int> cur; cur.push_back(mds); cur.push_back(sameY);
        for(int i=0;i<2;i++){
          cur.push_back(refs[i][0]);
          for(int c=0;c<3;c++) cur.push_back(refs[i][1+c]?g.map_pt(refs[i][1+c]):0);
          for(int m=0;m<2;m++) for(int c=0;c<3;c++) cur.push_back(yk[i][m][c]?g.map_f(yk[i][m][c]):0);
        }
        vector<array<int,7>> kt;
        for(auto& kk : keys){
          kt.push_back({g.map_pt(kk.p), g.map_pt(kk.q), (int)kk.b, (int)kk.is_ref,
                        (int)map_vec12(g,kk.e[0]), (int)map_vec12(g,kk.e[1]), (int)map_vec12(g,kk.e[2])});
        }
        sort(kt.begin(), kt.end());
        for(auto& t : kt) for(int x : t) cur.push_back(x);
        if(okey.empty() || cur < okey) okey = move(cur);
      }
      auto cit = orb_cache.find(okey);
      if(cit != orb_cache.end()){
        const auto& oc=cit->second;
        if(oc.kmcf) st[1]++;
        if(oc.uc1) st[2]++;
        if(oc.fx) st[3]++;
        if(oc.surv || oc.lim) st[4]++;
        if(oc.lim) lims[{mds,sameY}]++;
        continue;
      }
      auto maxs = maximal_satzp_h6(K, refs, keys, profs, use_satzp, max_rho);
      if(maxs.empty()){ orb_cache[okey]={false,false,false,false,false}; continue; }

      vector<GL3> full_stab; vector<vector<int>> stab_perm;
      for(const auto& g : ALL_GL){
        bool ok=true;
        for(int i=0;i<2;i++){
          for(int c=0;c<3;c++){ int v=refs[i][1+c]; if(v && g.map_pt(v)!=v) ok=false; }
          for(int m=0;m<2;m++) for(int c=0;c<3;c++){ int v=yk[i][m][c]; if(v && g.map_f(v)!=v) ok=false; }
        }
        if(!ok) continue;
        vector<int> perm(nk,-1);
        for(int i=0;i<nk;i++){
          int gp=g.map_pt(keys[i].p), gq=g.map_pt(keys[i].q);
          uint32_t ge0=map_vec12(g,keys[i].e[0]), ge1=map_vec12(g,keys[i].e[1]);
          for(int j=0;j<nk;j++){
            if(keys[j].p==gp && keys[j].q==gq && keys[j].b==keys[i].b && keys[j].e[0]==ge0 && keys[j].e[1]==ge1){ perm[i]=j; break; }
          }
          if(perm[i]<0){ ok=false; break; }
        }
        if(ok){ full_stab.push_back(g); stab_perm.push_back(move(perm)); }
      }
      auto map_mask=[&](const vector<int>& perm, Mask128 m)->Mask128 { Mask128 r; for(int i=0;i<nk;i++) if(m.get(i)) r.set(perm[i]); return r; };

      YRef yrs[2];
      for(int yi=0;yi<2;yi++){
        int nc=0, p=1; for(int c=0;c<3;c++){ if(refs[yi][1+c]==0) nc=c; else p=refs[yi][1+c]; }
        yrs[yi].p=p; yrs[yi].null_c=nc;
        for(int c=0;c<3;c++){
          uint32_t kh=0;
          for(int m=0;m<2;m++){
            uint32_t eps_g = (c==0)?(1u<<m):(c==1)?(1u<<(2+m)):((1u<<m)|(1u<<(2+m)));
            kh ^= tensAh(yk[yi][m][c], eps_g, 6);
          }
          yrs[yi].keil_h[c]=kh;
        }
      }
      vector<pair<Mask128,int>> uniq_sels;
      {
        set<pair<Mask128,int>> seen;
        for(const auto& item : maxs){
          pair<Mask128,int> best=item;
          for(const auto& perm : stab_perm){
            pair<Mask128,int> mm={map_mask(perm,item.first), item.second};
            if(mm < best) best=mm;
          }
          if(seen.insert(best).second) uniq_sels.push_back(item);
        }
      }

      bool any_kmcf=false, any_uc1=false, any_fx=false, ok_surv=false, any_lim=false;
      set<tuple<array<uint16_t,8>, Mask128, int>> seen_fx_all;
      long long exam = 0;

      int sel_idx = 0;
      for(const auto& item : uniq_sels){
        if(ok_surv || any_lim) break;
        int cur_sidx = sel_idx++;
        if(sel_mod > 1 && (cur_sidx % sel_mod) != sel_rem) continue;
        Mask128 sel=item.first; int need=item.second;
        Basis12 Dq, Dfq[8]; build_Dq(kq, sel, Dq, Dfq);
        if(12 - Dq.r > 8) continue;
        bool ok=true;
        for(int f=1;f<=7;f++){
          Basis12 Sf; Sf.clear(); for(int i=0;i<Dq.r;i++) Sf.add(fc4(f,Dq.piv[i]));
          Basis12 rhs=Dfq[f]; for(int i=0;i<Sf.r;i++) for(int j=0;j<3;j++) rhs.add(tens4(1<<j,Sf.piv[i]));
          if(12 - rhs.r > 8){ ok=false; break; }
          if(use_d1 && !dot3(f,p0) && !dot3(f,p1) && 12 - Dfq[f].r > 8){ ok=false; break; }
        }
        if(!ok) continue;
        any_kmcf=true;
        int mand_f=0; for(int f=1;f<=7;f++) if(!dot3(f,p0)&&!dot3(f,p1)){ mand_f=f; break; }
        long long sel_uc1=0, sel_fx=0, sel_ex=0;

        bool hit = enum_all_dual_uc1(Dq, Dfq, mand_f, use_d1, [&](const Basis12& U)->bool {
          any_uc1 = true; tot_uc1++; sel_uc1++;
          if(only_uc1) return false;
          // Double-check primal UC1 (zero-cost assertion safety)
          assert(check_uc1_d4(U, Dq, Dfq));
          Mask128 fx_mask; vector<uint64_t> qbasis;
          if(!uc23_fixpoint_d4(U, kq, sel, need, fx_mask, qbasis)) return false;
          any_fx = true; tot_uc_fx++; sel_fx++;
          tuple<array<uint16_t,8>, Mask128, int> ckey = {U.key8(), fx_mask, need};
          for(size_t si=0; si<full_stab.size(); si++){
            tuple<array<uint16_t,8>, Mask128, int> mk = {map_basis12(full_stab[si], U).key8(), map_mask(stab_perm[si], fx_mask), need};
            if(mk < ckey) ckey = mk;
          }
          if(!seen_fx_all.insert(ckey).second) return false;
          int k_val = 8 - U.r;
          if(k_val < 0 || k_val > 2) return false;
          vector<uint64_t> red_qb = (use_pure && use_pure_red) ? compute_Spure_d4(U, qbasis) : qbasis;
          Basis12 Tp[8];
          int ppC_sum = 0;
          for(int p=1;p<=7;p++){ Tp[p]=U; for(int b=0;b<4;b++) Tp[p].add(tens4(p, 1u<<b)); ppC_sum += (U.r + 4 - Tp[p].r); }
          int need_pp = 25 - 3 * k_val;
          int max_t = min(2, (int)red_qb.size());
          bool lhit = false;
          for(int t=0; t<=max_t && !lhit && !any_lim; t++){
            enum_gr_36(red_qb, t, [&](const uint64_t* Tb, int tt)->bool {
              exam++; tot_exam++; sel_ex++;
              if(max_exam>0 && exam>max_exam){ any_lim=true; return true; }
              if(use_pure && use_pure_red && !pure_width_T_ok_d4(Tb, tt, Tp, ppC_sum, need_pp)) return false;
              Basis18 Ubig; Ubig.clear();
              for(int i=0;i<U.r;i++) Ubig.add(lift12_to_h6(U.piv[i]));
              for(int j=0;j<tt;j++){
                uint64_t pl = Tb[j];
                for(int ii=0;ii<3;ii++){
                  uint32_t ci = (uint32_t)((pl>>(12*ii))&4095u);
                  Ubig.add(tensAh(1<<ii, 1u<<(4+j), 6) ^ lift12_to_h6(ci));
                }
              }
              for(int j=tt;j<2;j++) for(int ii=0;ii<3;ii++) Ubig.add(tensAh(1<<ii, 1u<<(4+j), 6));
              assert(Ubig.r == 14 - k_val);
              if(normal_check_dj0(Ubig, U, kq, fx_mask, need, k_vx, k_vy, yrs, k_val, omega, use_pure, use_y, use_cover, use_brent)){
                lhit = true; return true;
              }
              return false;
            });
          }
          return lhit || any_lim;
        });
        if(hit && !any_lim) ok_surv = true;
        if(verbose) fprintf(stderr, "  SEL done Dq=%d uc1=%lld fx=%lld ex=%lld surv=%d lim=%d\n", Dq.r, sel_uc1, sel_fx, sel_ex, (int)ok_surv, (int)any_lim);
      }
      orb_cache[okey]={any_kmcf, any_uc1, any_fx, ok_surv, any_lim};
      if(any_kmcf) st[1]++;
      if(any_uc1) st[2]++;
      if(any_fx) st[3]++;
      if((only_uc1 ? any_uc1 : ok_surv) || any_lim) st[4]++;
      if(any_lim) lims[{mds,sameY}]++;
      if(verbose && any_kmcf){
        fprintf(stderr, "DJ0_DUAL id=%d delta=%03d sameY=%d uc1=%d fx=%d surv=%d lim=%d exam=%lld\n",
                id, mds, sameY, (int)any_uc1, (int)any_fx, (int)(only_uc1 ? any_uc1 : ok_surv), (int)any_lim, exam);
      }
    }
  }
  printf("U0_N2_DJ0_DUAL max_rho=%d d1=%d satzp=%d only_uc1=%d pure=%d pure_red=%d y=%d cover=%d brent=%d max_exam=%lld orbits_uniq=%zu\n",
         max_rho, use_d1, use_satzp, only_uc1, use_pure, use_pure_red, use_y, use_cover, use_brent, max_exam, orb_cache.size());
  int T[5]={0,0,0,0,0}, TL=0;
  for(const auto& kv : stats){
    const auto& s=kv.second; for(int i=0;i<5;i++) T[i]+=s[i];
    int l=lims[kv.first]; TL+=l;
    printf("DJ0 delta=%03d sameY=%d in=%d kmcf=%d uc1=%d fx=%d surv=%d lim=%d\n",
           kv.first[0], kv.first[1], s[0], s[1], s[2], s[3], s[4], l);
  }
  printf("TOTAL in=%d kmcf=%d uc1=%d fx=%d surv=%d lim=%d uc1_ok=%lld uc_fx=%lld exam=%lld\n",
         T[0], T[1], T[2], T[3], T[4], TL, tot_uc1, tot_uc_fx, tot_exam);
  return 0;
}
