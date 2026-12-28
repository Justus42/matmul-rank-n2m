// Fast exact coupled image-space lift for H6 u = 0, n = 2, dim J = 1
// (d = 3, h = 6, v = 3, beta = 25, |Omega| = 17, two Y-references, dim U_C = 5 - k in F2^9).
//
// Upgrades over antigravity-14-3-h6-endrest/src/coupled_u0_n2.cpp:
//   - Exact GL3(F2) orbit canonicalization of masks (preserving refs, yk, keys, and J)
//   - Exact full_stab deduplication of (sel, need) and (U_C, fx_mask, need)
//   - Exact O(1) intersection Pp[p] cap Pp[q] and exact 6-step affine solver for act_vs
//     (zero 0..63 enumeration loops in normal_check_n2!)
//   - NO is_uc_pure shortcut!
//
// Flags:
//   --no-d1        disable D1 (mandatory plane)
//   --no-satzp     disable Satz P filtering
//   --no-pure      skip pure-width/pure-price checks
//   --no-pure-red  disable pure-width reduction on S_L/shear
//   --no-y         skip Y-reference solvability check
//   --no-cover     skip normal-cover check
//   --no-brent     skip Brent image inclusion check
//   --max-rho R    restrict profiles to rho' <= R (default 2)
//   --max-exam N   per-(orbit, J) lift limit (default 0 = unlimited)
//   --only-id ID   only run on mask with given global id
//   --only-j JVAL  only run on J type with Jb[0] == JVAL
//   --verbose      print per-mask/orbit details to stderr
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
    if(c){
      int ma = g.map_pt(1<<a);
      for(int b=0;b<3;b++) if(ma>>b&1) r ^= (c << (4*b));
    }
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
};
static inline Basis12 map_basis12(const GL3& g, const Basis12& B){
  Basis12 out; out.clear();
  for(int i=0;i<B.r;i++) out.add(map_vec12(g, B.piv[i]));
  return out;
}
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
struct Basis27 {
  int r = 0; uint32_t piv[27]; int pbit[27];
  void clear(){ r = 0; }
  void add(uint32_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  bool contains(uint32_t v) const {
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    return v == 0;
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
};
struct Vec256 {
  uint64_t w[4] = {0, 0, 0, 0};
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

static inline Basis12 intersect_sub(const Basis12& A, const Basis12& B, int nb){
  Basis24 Z; Z.clear();
  for(int i=0;i<A.r;i++){ uint32_t x = A.piv[i]; Z.add((x << nb) | x); }
  for(int i=0;i<B.r;i++){ uint32_t x = B.piv[i]; Z.add(x << nb); }
  uint32_t mask = (1u << nb) - 1;
  Basis12 out; out.clear();
  for(int i=0;i<Z.r;i++) if(Z.pbit[i] < nb) out.add(Z.piv[i] & mask);
  return out;
}
static inline int cross3(int a, int b){
  int a0=a&1, a1=(a>>1)&1, a2=(a>>2)&1, b0=b&1, b1=(b>>1)&1, b2=(b>>2)&1;
  return ((a1&b2)^(a2&b1)) | (((a2&b0)^(a0&b2))<<1) | (((a0&b1)^(a1&b0))<<2);
}
static inline int dot3(int a, int b){ return __builtin_popcount(a & b) & 1; }
static inline uint32_t tens4(int a, uint32_t v){ uint32_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=v<<(4*j); return r; }
static inline uint32_t fc4(int f, uint32_t x){ uint32_t r=0; for(int j=0;j<3;j++) if(f>>j&1) r^=(x>>(4*j))&15u; return r; }
static inline uint32_t qtens(uint32_t x, const Basis12& jpiv){ uint32_t r=0; for(int j=0;j<3;j++) r|=jpiv.red((x>>(4*j))&15u)<<(4*j); return r; }
static inline uint32_t tensAh(int a, uint32_t nu, int h){ uint32_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=(nu<<(h*j)); return r; }
static inline uint64_t tensAh64(int a, uint64_t nu, int w){ uint64_t r=0; for(int j=0;j<3;j++) if(a>>j&1) r|=(nu<<(w*j)); return r; }
static inline uint32_t wedge_Ah(int a, uint32_t x, int h){
  uint32_t mask=(1u<<h)-1, r=0;
  for(int j=0;j<3;j++) r^=tensAh(cross3(a,1<<j),(x>>(h*j))&mask,h);
  return r;
}
static inline Vec256 prod_vec(int p, int q, uint32_t x, uint32_t y, int h){
  int w=9*h; Vec256 v;
  v.set_bits(tensAh64(p,x,3*h),0);
  v.set_bits(tensAh64(p,y,3*h),w);
  v.set_bits(tensAh64(q,x,3*h),2*w);
  v.set_bits(tensAh64(q,y,3*h),3*w);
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
static inline bool check_uc1(const Basis12& U, const Basis12& Dq, const Basis12 Dfq[8]){
  Basis12 tmp=U; for(int i=0;i<Dq.r;i++) tmp.add(Dq.piv[i]); if(tmp.r<9) return false;
  for(int f=1;f<=7;f++){
    Basis12 T=U; for(int i=0;i<Dfq[f].r;i++) T.add(Dfq[f].piv[i]);
    if(CUR_D1 && !dot3(f,CUR_P0) && !dot3(f,CUR_P1) && T.r<9) return false;
    for(int i=0;i<U.r;i++){
      uint32_t c=fc4(f,U.piv[i]);
      if(c) for(int j=0;j<3;j++) if(!T.contains(tens4(1<<j,c))) return false;
    }
  }
  return true;
}

bool enum_gr_12(const vector<uint32_t>& basis, int k, const function<bool(const vector<uint32_t>&)>& cb){
  int m=(int)basis.size(); if(k<0||k>m) return false; if(k==0) return cb({});
  int p[12];
  function<bool(int,int)> pick=[&](int idx, int start)->bool {
    if(idx==k){
      bool is_p[12]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[12][12], nf[12]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[12];
      function<bool(int)> fill=[&](int i)->bool {
        if(i==k){
          vector<uint32_t> out(k);
          for(int r=0;r<k;r++){ uint32_t v=0; for(int b=0;b<m;b++) if(rows[r]>>b&1) v^=basis[b]; out[r]=v; }
          return cb(out);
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
bool enum_gr_27(const vector<uint32_t>& basis, int k, const function<bool(const uint32_t*, int)>& cb){
  int m=(int)basis.size(); if(k<0||k>m) return false; if(k==0) return cb(nullptr,0);
  int p[27];
  function<bool(int,int)> pick=[&](int idx, int start)->bool {
    if(idx==k){
      bool is_p[27]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[27][27], nf[27]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[27], out[27];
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

struct Row64 { uint64_t w[9]; };
struct YRef { int p, null_c; uint32_t keil_h[3]; };
static inline uint32_t packed_Lp9(uint32_t pl, int p){ uint32_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r^=((pl>>(9*j))&511u); return r; }
static inline uint32_t lift9_to_h6(uint32_t e9){ uint32_t r=0; for(int j=0;j<3;j++) r|=((e9>>(3*j))&7u)<<(6*j); return r; }

bool uc23_fixpoint_qbasis(const Basis12& U, const vector<KeyQ>& ks, Mask128 init_mask,
                          const vector<uint32_t>& Cbasis, int need,
                          Mask128& out_mask, vector<uint32_t>& out_qbasis,
                          function<uint32_t(uint32_t)>& enc9_out){
  int c2idx[16]; memset(c2idx,-1,sizeof c2idx);
  for(int m=0;m<8;m++){ uint32_t v=0; for(int j=0;j<3;j++) if(m>>j&1) v^=Cbasis[j]; c2idx[v]=m; }
  auto enc9=[&](uint32_t x)->uint32_t {
    uint32_t r=0; for(int j=0;j<3;j++) r|=(uint32_t)c2idx[(x>>(4*j))&15u]<<(3*j); return r;
  };
  enc9_out=enc9;
  array<uint32_t,3> Lb[27]; int nl=0;
  for(int ii=0;ii<3;ii++) for(int a=0;a<3;a++) for(int c=0;c<3;c++){ Lb[nl]={0,0,0}; Lb[nl][ii]=tens4(1<<a,Cbasis[c]); nl++; }
  auto Lp=[](const array<uint32_t,3>& L, int p)->uint32_t { uint32_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r^=L[j]; return r; };

  Mask128 mask=init_mask;
  while(true){
    if(count_act_q(ks,mask)<need) return false;
    Basis12 Dq, Dfq[8]; build_Dq(ks,mask,Dq,Dfq);
    if(!(mask==init_mask) && !check_uc1(U,Dq,Dfq)) return false;
    Basis12 pivf[8]; for(int f=1;f<=7;f++){ pivf[f]=U; for(int i=0;i<Dfq[f].r;i++) pivf[f].add(Dfq[f].piv[i]); }
    Row64 piv[27]; int pbit[27]; uint32_t pcomb[27]; int npiv=0; vector<array<uint32_t,3>> SL;
    for(int i=0;i<27;i++){
      Row64 row; memset(&row,0,sizeof row); int bit=0;
      for(int f=1;f<=7;f++) for(int a:{1,2,4}) for(int p:{1,2,4}){
        uint32_t x=tens4(a,fc4(f,Lp(Lb[i],p))); if(dot3(f,p)) x^=Lp(Lb[i],a);
        uint32_t e=enc9(pivf[f].red(x)); int wi=bit>>6, sh=bit&63;
        row.w[wi]|=((uint64_t)e<<sh); if(sh+9>64) row.w[wi+1]|=((uint64_t)e>>(64-sh)); bit+=9;
      }
      uint32_t comb=1u<<i;
      for(int pi=0;pi<npiv;pi++){ int b=pbit[pi]; if((row.w[b>>6]>>(b&63))&1){ for(int w=0;w<9;w++) row.w[w]^=piv[pi].w[w]; comb^=pcomb[pi]; } }
      int lead=-1; for(int w=8;w>=0;w--) if(row.w[w]){ lead=(w<<6)+(63-__builtin_clzll(row.w[w])); break; }
      if(lead<0){ array<uint32_t,3> L={0,0,0}; for(int j=0;j<27;j++) if(comb>>j&1) for(int c=0;c<3;c++) L[c]^=Lb[j][c]; SL.push_back(L); }
      else { piv[npiv]=row; pbit[npiv]=lead; pcomb[npiv]=comb; npiv++; }
    }
    Mask128 nmask=mask;
    for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
      const auto& k=ks[i]; Basis24 G; G.clear();
      for(const auto& L : SL) G.add((enc9(U.red(Lp(L,k.p)))<<9)|enc9(U.red(Lp(L,k.q))));
      for(uint32_t nu : Cbasis) G.add((enc9(U.red(tens4(k.p,nu)))<<9)|enc9(U.red(tens4(k.q,nu))));
      uint32_t tgt=(enc9(U.red(k.eq[0]))<<9)|enc9(U.red(k.eq[1]));
      int old=G.r; G.add(tgt); if(G.r>old) nmask.clr((int)i);
    }
    if(nmask==mask){
      Basis12 NC; NC.clear();
      for(int f=1;f<=7;f++) for(int i=0;i<U.r;i++) NC.add(fc4(f,U.piv[i]));
      if(NC.r < 3){
        for(const auto& L : SL){
          uint32_t img[8]; for(int p=0;p<8;p++) img[p]=Lp(L,p);
          int one=-1;
          for(int f=1;f<=7;f++) for(int p=1;p<=7;p++){
            uint32_t g=fc4(f,img[p]);
            if(!dot3(f,p)) NC.add(g); else if(one<0) one=(int)g; else NC.add(g^(uint32_t)one);
          }
          if(NC.r==3) break;
        }
      }
      if(NC.r < 3) return false;
      auto packL=[&](const array<uint32_t,3>& L)->uint32_t {
        return enc9(U.red(L[0])) | (enc9(U.red(L[1]))<<9) | (enc9(U.red(L[2]))<<18);
      };
      Basis27 sh; sh.clear();
      for(uint32_t nu : Cbasis){
        array<uint32_t,3> s={tens4(1,nu), tens4(2,nu), tens4(4,nu)};
        sh.add(packL(s));
      }
      Basis27 modb=sh; out_qbasis.clear();
      for(const auto& L : SL){
        uint32_t pl=packL(L);
        if(!modb.contains(pl)){ modb.add(pl); out_qbasis.push_back(pl); }
      }
      out_mask=mask; return true;
    }
    mask=nmask;
  }
}

vector<uint32_t> compute_Spure_d3(const Basis12& UC, const vector<uint32_t>& Cbasis,
                                  const vector<uint32_t>& qb, const function<uint32_t(uint32_t)>& enc9){
  int m=(int)qb.size(); if(m==0) return {};
  if(m>20) return qb;
  vector<uint32_t> Rp[8];
  for(int p=1;p<=7;p++){
    Basis12 T=UC; for(uint32_t nu : Cbasis) T.add(tens4(p,nu));
    Basis12 T9; T9.clear(); for(int i=0;i<T.r;i++) T9.add(enc9(T.piv[i]));
    uint32_t piv[9]; int pbit[9]; uint32_t pcomb[9]; int np=0;
    for(int i=0;i<m;i++){
      uint32_t v=T9.red(packed_Lp9(qb[i],p)), comb=1u<<i;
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
  for(int p=1;p<=7;p++) for(uint32_t c : Rp[p]) addK(tensAm(p,c));
  if(kn==3*m) return qb;
  struct Row3 { uint64_t w[3]; };
  Row3 rpiv[60]; int rpbit[60]; uint32_t rpcomb[60]; int rnp=0; vector<uint32_t> out;
  for(int i=0;i<m;i++){
    Row3 row={{redK(tensAm(1,1u<<i)), redK(tensAm(2,1u<<i)), redK(tensAm(4,1u<<i))}};
    uint32_t comb=1u<<i;
    for(int j=0;j<rnp;j++){
      int b=rpbit[j];
      if((row.w[b>>6]>>(b&63))&1ULL){ for(int k=0;k<3;k++) row.w[k]^=rpiv[j].w[k]; comb^=rpcomb[j]; }
    }
    int lead=-1; for(int k=2;k>=0;k--) if(row.w[k]){ lead=(k<<6)+(63-__builtin_clzll(row.w[k])); break; }
    if(lead<0){ uint32_t pl=0; for(int j=0;j<m;j++) if(comb>>j&1) pl^=qb[j]; out.push_back(pl); }
    else { rpiv[rnp]=row; rpbit[rnp]=lead; rpcomb[rnp]=comb; rnp++; }
  }
  return out;
}

static inline bool pure_width_T_ok_d3(const uint32_t* Tb, int t, const Basis12 T9p[8]){
  if(t==0) return true;
  uint32_t kpiv[12]; int kpbit[12]; int kn=0;
  auto addK=[&](uint32_t v){
    for(int i=0;i<kn;i++) if(v&(1u<<kpbit[i])) v^=kpiv[i];
    if(!v) return; int b=31-__builtin_clz(v);
    for(int i=0;i<kn;i++) if(kpiv[i]&(1u<<b)) kpiv[i]^=v;
    kpiv[kn]=v; kpbit[kn]=b; kn++;
  };
  for(int p=1;p<=7;p++){
    uint32_t piv[9]; int pbit[9]; uint8_t pcomb[9]; int np=0;
    for(int i=0;i<t;i++){
      uint32_t v=T9p[p].red(packed_Lp9(Tb[i],p)); uint8_t comb=1u<<i;
      for(int j=0;j<np;j++) if(v&(1u<<pbit[j])){ v^=piv[j]; comb^=pcomb[j]; }
      if(!v){
        uint32_t ten=0; for(int a=0;a<3;a++) if(p>>a&1) ten|=((uint32_t)comb<<(t*a));
        addK(ten); if(kn==3*t) return true;
      } else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
    }
  }
  return kn==3*t;
}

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

// Fast exact 6-step affine solver for:
//   p x nu + vx in Ubig AND q x nu + vy in Ubig  (nu in F2^6, h = 6)
static inline bool solve_act_affine(int p, int q, uint32_t vx, uint32_t vy, const Basis18& Ubig,
                                    uint8_t& v0, Basis8& diff){
  const int h = 6;
  uint64_t piv[6]; int pbit[6]; uint8_t pcomb[6]; int np = 0;
  diff.clear();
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
  v0 = z;
  return true;
}

struct ActAff { int idx; uint8_t v0; Basis8 diff; };

bool normal_check_n2_fast(const Basis18& Ubig, const Basis12& UC, const vector<KeyQ>& ks, Mask128 mask, int need,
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
    const auto& kk=ks[i];
    uint8_t v0; Basis8 diff;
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
      int pq = cross3(p, q);
      for(int i=0;i<Ppq[p][q].r;i++) I.add(tensAh(pq, Ppq[p][q].piv[i], h));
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
    if(!check_uc1(UC, D2, Df2)) return false;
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

int main(int argc, char** argv){
  bool use_d1=true, use_satzp=true, use_pure=true, use_pure_red=true, use_y=true, use_cover=true, use_brent=true, verbose=false;
  int max_rho=2, omega=17, only_id=-1, only_j=-1; long long max_exam=0;
  for(int i=1;i<argc;i++){
    string a=argv[i];
    if(a=="--no-d1") use_d1=false;
    else if(a=="--no-satzp") use_satzp=false;
    else if(a=="--no-pure") use_pure=false;
    else if(a=="--no-pure-red") use_pure_red=false;
    else if(a=="--no-y") use_y=false;
    else if(a=="--no-cover") use_cover=false;
    else if(a=="--no-brent") use_brent=false;
    else if(a=="--verbose") verbose=true;
    else if(a=="--max-rho" && i+1<argc) max_rho=atoi(argv[++i]);
    else if(a=="--max-exam" && i+1<argc) max_exam=atoll(argv[++i]);
    else if(a=="--only-id" && i+1<argc) only_id=atoi(argv[++i]);
    else if(a=="--only-j" && i+1<argc) only_j=atoi(argv[++i]);
  }
  init_gl();
  vector<vector<uint32_t>> JT;
  int th=0, dstr=0, K[3]={0}; vector<CapProf> profs; string tok;
  map<array<int,2>, array<int,4>> stats; // (delta, sameY) -> (in, dj1_kmcf, surv, lim)
  struct OrbRes { bool kmcf, surv, lim; };
  map<vector<int>, OrbRes> orb_cache;
  long long tot_exam=0, tot_uc_seen=0, tot_uc_fx=0;
  int skipped_f0=0;

  while(cin >> tok){
    if(tok == "JLIST"){
      int n, nj; cin >> n >> nj; assert(n==2); JT.clear();
      for(int i=0;i<nj;i++){ int d; cin >> d; vector<uint32_t> jb(d); for(int j=0;j<d;j++) cin >> jb[j]; JT.push_back(jb); }
    } else if(tok == "TYPE"){
      int np; cin >> th >> dstr >> K[0] >> K[1] >> K[2] >> np; profs.resize(np);
      for(int i=0;i<np;i++){
        cin >> profs[i].need >> profs[i].rho; memset(profs[i].cap,0,sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv,qv,gv,lv1; cin >> tv >> qv >> gv >> lv1;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv; profs[i].gl1[c]=lv1;
          for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok == "MASK"){
      int id,mth,mds,n,p0,p1,nr,nv,nk; cin >> id >> mth >> mds >> n >> p0 >> p1 >> nr >> nv >> nk;
      assert(n==2 && nr==2);
      CUR_P0=p0; CUR_P1=p1; CUR_D1=use_d1;
      int sameY=(p0==p1)?1:0;
      vector<array<int,4>> refs(nr); int yk[2][2][3];
      for(int i=0;i<nr;i++){
        cin >> refs[i][0] >> refs[i][1] >> refs[i][2] >> refs[i][3];
        for(int m=0;m<2;m++) for(int c=0;c<3;c++) cin >> yk[i][m][c];
      }
      for(int i=0;i<nv;i++){ uint32_t d; cin >> d; }
      vector<RawKey> keys(nk);
      for(int i=0;i<nk;i++){
        int p,q,b,ir; cin >> p >> q >> b >> ir >> keys[i].e[0] >> keys[i].e[1] >> keys[i].e[2];
        keys[i].p=p; keys[i].q=q; keys[i].b=b; keys[i].is_ref=ir;
        keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
        for(int c=0;c<3;c++) keys[i].lm[c]=(K[c]>>b&1)?0:coset_k(K[c],b);
      }
      if(only_id>=0 && id!=only_id) continue;
      auto& st=stats[{mds,sameY}]; st[0]++;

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
        if(oc.surv || oc.lim) st[2]++;
        if(oc.lim) st[3]++;
        continue;
      }

      auto maxs = maximal_satzp_h6(K, refs, keys, profs, use_satzp, max_rho);
      if(maxs.empty()){ orb_cache[okey]={false,false,false}; continue; }

      // Compute full stabilizer in GL3(F2)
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

      bool any_dj1_kmcf=false, ok_surv=false, any_lim=false;
      long long mask_exam=0;
      for(const auto& Jb : JT){
        if(ok_surv) break;
        Basis12 jpiv; jpiv.clear(); for(uint32_t x : Jb) jpiv.add(x);
        if(jpiv.r != 1) continue;
        if(only_j >= 0 && (int)Jb[0] != only_j) continue;
        vector<uint32_t> Cbasis; Basis12 Cq; Cq.clear();
        for(int b=0;b<4;b++){ uint32_t e=jpiv.red(1u<<b); if(e && !Cq.contains(e)){ Cq.add(e); Cbasis.push_back(e); } }
        assert((int)Cbasis.size()==3);
        int c2idx[16]; memset(c2idx,-1,sizeof c2idx);
        for(int m=0;m<8;m++){ uint32_t v=0; for(int j=0;j<3;j++) if(m>>j&1) v^=Cbasis[j]; c2idx[v]=m; }
        auto enc9=[&](uint32_t x)->uint32_t {
          uint32_t r=0; for(int j=0;j<3;j++) r|=(uint32_t)c2idx[(x>>(4*j))&15u]<<(3*j); return r;
        };
        YRef yrs[2];
        for(int yi=0;yi<2;yi++){
          int nc=0, p=1; for(int c=0;c<3;c++){ if(refs[yi][1+c]==0) nc=c; else p=refs[yi][1+c]; }
          yrs[yi].p=p; yrs[yi].null_c=nc;
          for(int c=0;c<3;c++){
            uint32_t kh=0;
            for(int m=0;m<2;m++){
              uint32_t eps_g = (c==0)?(1u<<m):(c==1)?(1u<<(2+m)):((1u<<m)|(1u<<(2+m)));
              kh ^= tensAh(yk[yi][m][c], (uint32_t)c2idx[jpiv.red(eps_g)], 6);
            }
            yrs[yi].keil_h[c]=kh;
          }
        }
        vector<KeyQ> kq(nk); uint32_t k_vx[64], k_vy[64];
        for(int i=0;i<nk;i++){
          kq[i].p=keys[i].p; kq[i].q=keys[i].q; kq[i].b=keys[i].b; kq[i].is_ref=keys[i].is_ref;
          for(int c=0;c<3;c++) kq[i].eq[c]=qtens(keys[i].e[c], jpiv);
          k_vx[i]=lift9_to_h6(enc9(kq[i].eq[0]));
          k_vy[i]=lift9_to_h6(enc9(kq[i].eq[1]));
        }
        set<tuple<array<uint16_t,5>, Mask128, int>> seen_uc_sel_all;
        long long j_exam=0;
        for(const auto& item : uniq_sels){
          if(ok_surv || any_lim) break;
          Mask128 sel=item.first; int need=item.second;
          Basis12 Dq, Dfq[8]; build_Dq(kq, sel, Dq, Dfq);
          if(9 - Dq.r > 5) continue;
          bool kmcf_ok=true;
          for(int f=1;f<=7;f++){
            Basis12 Sf; Sf.clear(); for(int i=0;i<Dq.r;i++) Sf.add(fc4(f,Dq.piv[i]));
            Basis12 rhs=Dfq[f]; for(int i=0;i<Sf.r;i++) for(int j=0;j<3;j++) rhs.add(tens4(1<<j,Sf.piv[i]));
            if(9 - rhs.r > 5){ kmcf_ok=false; break; }
            if(use_d1 && !dot3(f,p0) && !dot3(f,p1) && 9 - Dfq[f].r > 5){ kmcf_ok=false; break; }
          }
          if(!kmcf_ok) continue;
          any_dj1_kmcf=true;
          int dU_max=5;
          int f0=1; for(int f=2;f<=7;f++) if(Dfq[f].r < Dfq[f0].r) f0=f;
          if(Dfq[f0].r > 3){ skipped_f0++; any_lim=true; continue; }
          int kf0[2], nkf=0; for(int a=1;a<8;a++) if(!dot3(f0,a)){ if(nkf==0) kf0[nkf++]=a; else if(a!=kf0[0]){ kf0[nkf++]=a; break; } }
          Basis12 f0Dq; f0Dq.clear(); for(int i=0;i<Dq.r;i++) f0Dq.add(fc4(f0,Dq.piv[i]));
          int max_dW=min(3, (dU_max+Dfq[f0].r)/3);
          set<array<uint16_t,5>> seen_U_sel;
          auto make_ukey=[](const Basis12& U)->array<uint16_t,5>{
            array<uint16_t,5> uk={0,0,0,0,0};
            for(int i=0;i<U.r && i<5;i++) uk[i]=(uint16_t)U.piv[i];
            sort(uk.begin(), uk.begin()+min(U.r,5));
            return uk;
          };
          auto test_U=[&](const Basis12& U)->bool {
            if(U.r > 5) return false;
            auto uk=make_ukey(U);
            if(!seen_U_sel.insert(uk).second) return false;
            tot_uc_seen++;
            if(!check_uc1(U, Dq, Dfq)) return false;
            Mask128 fx_mask; vector<uint32_t> qbasis;
            function<uint32_t(uint32_t)> enc_fn;
            if(!uc23_fixpoint_qbasis(U, kq, sel, Cbasis, need, fx_mask, qbasis, enc_fn)) return false;
            tuple<array<uint16_t,5>, Mask128, int> ckey={uk, fx_mask, need};
            for(size_t si=0; si<full_stab.size(); si++){
              tuple<array<uint16_t,5>, Mask128, int> mk={make_ukey(map_basis12(full_stab[si],U)), map_mask(stab_perm[si],fx_mask), need};
              if(mk < ckey) ckey=mk;
            }
            if(!seen_uc_sel_all.insert(ckey).second) return false;
            tot_uc_fx++;
            int k_val = 5 - U.r;
            if(k_val < 0 || k_val > 2) return false;
            vector<uint32_t> red_qb = (use_pure && use_pure_red) ? compute_Spure_d3(U, Cbasis, qbasis, enc_fn) : qbasis;
            Basis12 T9p[8];
            for(int p=1;p<=7;p++){
              Basis12 T=U; for(uint32_t nu : Cbasis) T.add(tens4(p,nu));
              T9p[p].clear(); for(int i=0;i<T.r;i++) T9p[p].add(enc_fn(T.piv[i]));
            }
            int max_t=min(3, (int)red_qb.size());
            bool hit=false;
            for(int t=0; t<=max_t && !hit && !any_lim; t++){
              enum_gr_27(red_qb, t, [&](const uint32_t* Tb, int tt)->bool {
                j_exam++; mask_exam++; tot_exam++;
                if(max_exam>0 && j_exam>max_exam){ any_lim=true; return true; }
                if(use_pure && use_pure_red && !pure_width_T_ok_d3(Tb, tt, T9p)) return false;
                Basis18 Ubig; Ubig.clear();
                for(int i=0;i<U.r;i++) Ubig.add(lift9_to_h6(enc_fn(U.piv[i])));
                for(int j=0;j<tt;j++){
                  uint32_t pl=Tb[j];
                  for(int ii=0;ii<3;ii++){
                    uint32_t ci=(pl>>(9*ii))&511u;
                    Ubig.add(tensAh(1<<ii, 1u<<(3+j), 6) ^ lift9_to_h6(ci));
                  }
                }
                for(int j=tt;j<3;j++) for(int ii=0;ii<3;ii++) Ubig.add(tensAh(1<<ii, 1u<<(3+j), 6));
                assert(Ubig.r == 14 - k_val);
                if(normal_check_n2_fast(Ubig, U, kq, fx_mask, need, k_vx, k_vy, yrs, k_val, omega, use_pure, use_y, use_cover, use_brent)){
                  hit=true; return true;
                }
                return false;
              });
            }
            return hit;
          };
          for(int dW=0; dW<=max_dW && !ok_surv && !any_lim; dW++){
            bool found=enum_gr_12(Cbasis, dW, [&](const vector<uint32_t>& Wb)->bool {
              Basis12 W=f0Dq; for(uint32_t w : Wb) W.add(w); if(W.r<3) return false;
              Basis12 AW; AW.clear(); vector<uint32_t> AWb;
              for(uint32_t w : Wb) for(int j=0;j<3;j++){ uint32_t t=tens4(1<<j,w); AW.add(t); AWb.push_back(t); }
              Basis12 H=AW; for(int j=0;j<2;j++) for(uint32_t c : Cbasis) H.add(tens4(kf0[j],c));
              Basis12 DH=H; for(int i=0;i<Dq.r;i++) DH.add(Dq.piv[i]); if(DH.r<9) return false;
              if(dW==2 && Dfq[f0].r==1){
                if(!AW.contains(Dfq[f0].piv[0])) return false;
                Basis12 DAW=AW; for(int i=0;i<Dq.r;i++) DAW.add(Dq.piv[i]); if(DAW.r<9) return false;
                return enum_gr_12(AWb, 5, [&](const vector<uint32_t>& Ub)->bool {
                  Basis12 U; U.clear(); for(uint32_t x : Ub) U.add(x); return test_U(U);
                });
              }
              Basis12 Df0_in_H=intersect_sub(Dfq[f0], H, 12);
              int max_codim=Df0_in_H.r;
              if(AW.r - max_codim > dU_max) return false;
              int min_dK0=max(0, AW.r - max_codim), max_dK0=min(AW.r, dU_max);
              for(int dK0=max_dK0; dK0>=min_dK0 && !any_lim; dK0--){
                bool ok_k0=enum_gr_12(AWb, dK0, [&](const vector<uint32_t>& K0b)->bool {
                  Basis12 K0; K0.clear(); for(uint32_t x : K0b) K0.add(x);
                  Basis12 tmp=K0; vector<uint32_t> comp;
                  for(int i=0;i<H.r;i++){ uint32_t v=tmp.red(H.piv[i]); if(v){ tmp.add(v); comp.push_back(H.piv[i]); } }
                  Basis12 DK=K0; for(int i=0;i<Dq.r;i++) DK.add(Dq.piv[i]);
                  int min_dQ=max({0, 9-DK.r, AW.r-Dfq[f0].r-dK0}), max_dQ=dU_max-dK0;
                  if(min_dQ>max_dQ) return false;
                  for(int dQ=max_dQ; dQ>=min_dQ && !any_lim; dQ--){
                    bool ok_q=enum_gr_12(comp, dQ, [&](const vector<uint32_t>& Qb)->bool {
                      Basis12 U=K0; for(uint32_t x : Qb) U.add(x); return test_U(U);
                    });
                    if(ok_q) return true;
                  }
                  return false;
                });
                if(ok_k0) return true;
              }
              return false;
            });
            if(found) ok_surv=true;
          }
        }
        if(verbose) fprintf(stderr, "  J=%u done exam=%lld surv=%d lim=%d\n", Jb[0], j_exam, (int)ok_surv, (int)any_lim);
      }
      orb_cache[okey]={any_dj1_kmcf, ok_surv, any_lim};
      if(any_dj1_kmcf) st[1]++;
      if(ok_surv || any_lim) st[2]++;
      if(any_lim) st[3]++;
      if(verbose && any_dj1_kmcf){
        fprintf(stderr, "N2_DJ1 id=%d delta=%03d sameY=%d surv=%d lim=%d exam=%lld\n", id, mds, sameY, (int)ok_surv, (int)any_lim, mask_exam);
      }
    }
  }
  printf("U0_N2_DJ1_FAST max_rho=%d d1=%d satzp=%d pure=%d pure_red=%d y=%d cover=%d brent=%d max_exam=%lld orbits_uniq=%zu skipped_f0=%d\n",
         max_rho, use_d1, use_satzp, use_pure, use_pure_red, use_y, use_cover, use_brent, max_exam, orb_cache.size(), skipped_f0);
  int T[4]={0,0,0,0};
  for(const auto& kv : stats){
    const auto& s=kv.second; for(int i=0;i<4;i++) T[i]+=s[i];
    printf("COUPLED_N2_DJ1 delta=%03d sameY=%d in=%d dj1_kmcf=%d surv=%d lim=%d\n",
           kv.first[0], kv.first[1], s[0], s[1], s[2], s[3]);
  }
  printf("TOTAL in=%d dj1_kmcf=%d surv=%d lim=%d uc_seen=%lld uc_fx=%lld exam=%lld\n",
         T[0], T[1], T[2], T[3], tot_uc_seen, tot_uc_fx, tot_exam);
  return 0;
}
