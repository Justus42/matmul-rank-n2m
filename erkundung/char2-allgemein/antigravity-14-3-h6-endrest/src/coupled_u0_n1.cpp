// Exact coupled image-space lift for H6 u = 0, n = 1 (126 masks, rho' in {0, 1, 2}):
//   beta = 25, |Omega| = 17, two Y-references, C <= N, h in {5, 6}, rank_F(U_C) >= 3 at v = 3.
// Includes exact GL3(F2) orbit canonicalization and exact pure-width reduction on S_L/shear.
//
// Flags:
//   --no-d1        disable mandatory-plane D1 (f through P, Q => U_C + Delta_f = A x C)
//   --no-satzp     disable Satz P filtering
//   --no-pure      skip pure-width/pure-price checks
//   --no-pure-red  disable pure-width reduction on S_L/shear
//   --no-y         skip Y-reference solvability check
//   --no-cover     skip normal-cover check
//   --no-brent     skip Brent image inclusion check
//   --max-rho R    restrict profiles to rho' <= R (default 2)
//   --max-exam N   per-(mask, pattern) lift limit (default 0 = unlimited)
//   --verbose      print per-orbit progress to stderr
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

struct Basis6 {
  int r = 0; uint8_t piv[6]; int pbit[6];
  void clear(){ r = 0; }
  void add(uint8_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  }
  uint8_t red(uint8_t v) const {
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    return v;
  }
  bool contains(uint8_t v) const { return red(v) == 0; }
  uint64_t key() const {
    uint64_t k = (uint64_t)r;
    for(int i=0;i<r;i++) k |= ((uint64_t)piv[i] << (4 + 6*i));
    return k;
  }
};
struct Basis12 {
  int r = 0; uint16_t piv[12]; int pbit[12];
  void clear(){ r = 0; }
  void add(uint16_t v){
    for(int i=0;i<r;i++) if(v & (1u << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 31 - __builtin_clz(v);
    for(int i=0;i<r;i++) if(piv[i] & (1u << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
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

static inline int cross3(int a, int b){
  int a0=a&1, a1=(a>>1)&1, a2=(a>>2)&1, b0=b&1, b1=(b>>1)&1, b2=(b>>2)&1;
  return ((a1&b2)^(a2&b1)) | (((a2&b0)^(a0&b2))<<1) | (((a0&b1)^(a1&b0))<<2);
}
static inline int dot3(int a, int b){ return __builtin_popcount(a & b) & 1; }
static inline uint8_t tensA2(int a, uint8_t c){
  uint8_t r = 0; for(int j=0;j<3;j++) if(a>>j&1) r |= (uint8_t)(c << (2*j)); return r;
}
static inline uint32_t tensAh(int a, uint32_t nu, int h){
  uint32_t r = 0; for(int j=0;j<3;j++) if(a>>j&1) r |= (nu << (h*j)); return r;
}
static inline uint64_t tensAh64(int a, uint64_t nu, int w){
  uint64_t r = 0; for(int j=0;j<3;j++) if(a>>j&1) r |= (nu << (w*j)); return r;
}
static inline uint32_t wedge_Ah(int a, uint32_t x, int h){
  uint32_t mask = (1u << h) - 1, r = 0;
  for(int j=0;j<3;j++) r ^= tensAh(cross3(a, 1<<j), (x >> (h*j)) & mask, h);
  return r;
}
static inline uint32_t lift2h(uint8_t x, int h){
  uint32_t r = 0; for(int j=0;j<3;j++) r |= (uint32_t)((x >> (2*j)) & 3u) << (h*j); return r;
}
static inline uint8_t fc2(int f, uint8_t x){
  uint8_t r = 0; for(int j=0;j<3;j++) if(f>>j&1) r ^= (uint8_t)((x >> (2*j)) & 3); return r;
}
static inline uint8_t map_vec6(const GL3& g, uint8_t x){
  uint8_t r = 0;
  for(int j=0;j<3;j++){ uint8_t c=(x>>(2*j))&3; if(c) r^=tensA2(g.map_pt(1<<j), c); }
  return r;
}
static inline Basis6 map_basis6(const GL3& g, const Basis6& B){
  Basis6 out; out.clear(); for(int i=0;i<B.r;i++) out.add(map_vec6(g, B.piv[i])); return out;
}
static inline Vec256 prod_vec(int p, int q, uint32_t x, uint32_t y, int h){
  int w = 9 * h; Vec256 v;
  v.set_bits(tensAh64(p, x, 3*h), 0);
  v.set_bits(tensAh64(p, y, 3*h), w);
  v.set_bits(tensAh64(q, x, 3*h), 2*w);
  v.set_bits(tensAh64(q, y, 3*h), 3*w);
  return v;
}
static inline Vec256 tau_vec(int p, uint32_t x, int h){
  int w = 9 * h; uint64_t t = tensAh64(p, x, 3*h);
  Vec256 v; v.set_bits(t, w); v.set_bits(t, 2*w); return v;
}
static inline int pmul(int a, int b){ int r=0; while(b){ if(b&1) r^=a; a<<=1; b>>=1; } return r; }
static inline int det2(int m[3][3], int i, int j, int k, int l){
  return pmul(m[i][k], m[j][l]) ^ pmul(m[i][l], m[j][k]);
}
int frank(const Basis6& U){
  int rows[6][3]; int nr = 0;
  for(int i=0;i<U.r;i++){
    int x = U.piv[i]; rows[nr][0]=x&3; rows[nr][1]=(x>>2)&3; rows[nr][2]=(x>>4)&3;
    if(rows[nr][0]||rows[nr][1]||rows[nr][2]) nr++;
  }
  if(!nr) return 0;
  int best = 1;
  for(int i=0;i<nr && best<2;i++) for(int j=i+1;j<nr && best<2;j++)
    for(auto kl : {pair<int,int>{0,1},{0,2},{1,2}}) if(det2(rows,i,j,kl.first,kl.second)){ best=2; break; }
  if(best < 2) return 1;
  for(int i=0;i<nr;i++) for(int j=i+1;j<nr;j++) for(int k=j+1;k<nr;k++){
    int m[3][3]={{rows[i][0],rows[i][1],rows[i][2]},{rows[j][0],rows[j][1],rows[j][2]},{rows[k][0],rows[k][1],rows[k][2]}};
    int d = pmul(m[0][0],det2(m,1,2,1,2))^pmul(m[0][1],det2(m,1,2,0,2))^pmul(m[0][2],det2(m,1,2,0,1));
    if(d) return 3;
  }
  return 2;
}
static inline bool is_uc_pure(const Basis6& UC){
  Basis6 P; P.clear();
  for(int p=1;p<=7;p++) for(uint8_t c=1;c<=3;c++){ uint8_t t=tensA2(p,c); if(UC.contains(t)) P.add(t); }
  return P.r == UC.r;
}

vector<Basis6> ALL_SUBS[6];
void build_all_subs(){
  for(int k=0;k<=5;k++){
    int p[6];
    function<void(int,int)> pick = [&](int idx, int start){
      if(idx == k){
        bool is_p[6]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
        int fb[6][6], nf[6];
        for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
        uint8_t rows[6];
        function<void(int)> fill = [&](int i){
          if(i == k){ Basis6 B; B.clear(); for(int r=0;r<k;r++) B.add(rows[r]); ALL_SUBS[k].push_back(B); return; }
          int lim = 1<<nf[i];
          for(int m=0;m<lim;m++){ uint8_t r=1u<<p[i]; for(int j=0;j<nf[i];j++) if(m>>j&1) r|=1u<<fb[i][j]; rows[i]=r; fill(i+1); }
        };
        fill(0); return;
      }
      for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; pick(idx+1, pos-1); }
    };
    pick(0, 5);
  }
}

static inline int count_act_m(const vector<RawKey>& ks, Mask128 mask){
  uint8_t seen[49]={0}; int tot=0;
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    int pq=(ks[i].p-1)*7+(ks[i].q-1); if(seen[pq]<2){ seen[pq]++; tot++; }
  }
  return tot;
}
static inline void build_D(const vector<RawKey>& ks, Mask128 mask, Basis6& D, Basis6 Df[8]){
  D.clear(); for(int f=1;f<=7;f++) Df[f].clear();
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& k=ks[i]; for(int c=0;c<3;c++) D.add((uint8_t)k.e[c]);
    for(int f=1;f<=7;f++){ int inn=-1,cnt=0; for(int c=0;c<3;c++) if(!dot3(f,k.l[c])){ inn=c; cnt++; } if(cnt==1) Df[f].add((uint8_t)k.e[inn]); }
  }
}
static int CUR_P0 = 0, CUR_P1 = 0; static bool CUR_D1 = true;
static inline bool uc1_holds(const Basis6& U, const Basis6& D, const Basis6 Df[8]){
  Basis6 tmp=U; for(int i=0;i<D.r;i++) tmp.add(D.piv[i]); if(tmp.r<6) return false;
  for(int f=1;f<=7;f++){
    Basis6 T=U; for(int i=0;i<Df[f].r;i++) T.add(Df[f].piv[i]);
    if(CUR_D1 && !dot3(f, CUR_P0) && !dot3(f, CUR_P1) && T.r < 6) return false;
    for(int i=0;i<U.r;i++){ uint8_t c=fc2(f,U.piv[i]); if(c) for(int j=0;j<3;j++) if(!T.contains(tensA2(1<<j,c))) return false; }
  }
  return true;
}

array<uint8_t,3> Lb[18];
static inline uint8_t Lp(const array<uint8_t,3>& L, int p){ uint8_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r^=L[j]; return r; }
static inline uint8_t packed_Lp(uint32_t pl, int p){ uint8_t r=0; for(int j=0;j<3;j++) if(p>>j&1) r^=(uint8_t)((pl>>(6*j))&63); return r; }
struct Row64 { uint64_t w[6]; };

vector<uint32_t> solve_SL_mod_shear(const Basis6& U, const Basis6 Df[8], vector<array<uint8_t,3>>& SL_out){
  Basis6 pivf[8]; for(int f=1;f<=7;f++){ pivf[f]=U; for(int i=0;i<Df[f].r;i++) pivf[f].add(Df[f].piv[i]); }
  Row64 piv[378]; int pbit[378]; uint32_t pcomb[378]; int npiv=0; SL_out.clear();
  for(int i=0;i<18;i++){
    Row64 row; memset(&row,0,sizeof row); int bit=0;
    for(int f=1;f<=7;f++) for(int a:{1,2,4}) for(int p:{1,2,4}){
      uint8_t x=tensA2(a,fc2(f,Lp(Lb[i],p))); if(dot3(f,p)) x^=Lp(Lb[i],a);
      uint64_t e=pivf[f].red(x); int wi=bit>>6, sh=bit&63;
      row.w[wi]|=(e<<sh); if(sh+6>64) row.w[wi+1]|=(e>>(64-sh)); bit+=6;
    }
    uint32_t comb=1u<<i;
    for(int pi=0;pi<npiv;pi++){ int b=pbit[pi]; if((row.w[b>>6]>>(b&63))&1){ for(int w=0;w<6;w++) row.w[w]^=piv[pi].w[w]; comb^=pcomb[pi]; } }
    int lead=-1; for(int w=5;w>=0;w--) if(row.w[w]){ lead=(w<<6)+(63-__builtin_clzll(row.w[w])); break; }
    if(lead<0){ array<uint8_t,3> L={0,0,0}; for(int j=0;j<18;j++) if(comb>>j&1) for(int c=0;c<3;c++) L[c]^=Lb[j][c]; SL_out.push_back(L); }
    else { piv[npiv]=row; pbit[npiv]=lead; pcomb[npiv]=comb; npiv++; }
  }
  auto packL=[&](const array<uint8_t,3>& L)->uint32_t { return (uint32_t)U.red(L[0])|((uint32_t)U.red(L[1])<<6)|((uint32_t)U.red(L[2])<<12); };
  Basis18 sh; sh.clear();
  for(uint8_t nu : {1,2}){ array<uint8_t,3> s={tensA2(1,nu),tensA2(2,nu),tensA2(4,nu)}; sh.add(packL(s)); }
  Basis18 modb=sh; vector<uint32_t> qbasis;
  for(const auto& L : SL_out){ uint32_t pl=packL(L); if(!modb.contains(pl)){ modb.add(pl); qbasis.push_back(pl); } }
  return qbasis;
}

bool uc23_fixpoint(const Basis6& U, const vector<RawKey>& ks, Mask128 init_mask, int need,
                   Mask128& out_mask, vector<uint32_t>& out_qbasis){
  Mask128 mask=init_mask;
  while(true){
    if(count_act_m(ks,mask)<need) return false;
    Basis6 D, Df[8]; build_D(ks,mask,D,Df);
    if(!(mask==init_mask) && !uc1_holds(U,D,Df)) return false;
    vector<array<uint8_t,3>> SL; out_qbasis = solve_SL_mod_shear(U, Df, SL);
    Mask128 nmask=mask;
    for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
      const auto& k=ks[i]; Basis12 G; G.clear();
      for(const auto& L : SL) G.add(((uint16_t)U.red(Lp(L,k.p))<<6)|U.red(Lp(L,k.q)));
      for(uint8_t nu : {1,2}) G.add(((uint16_t)U.red(tensA2(k.p,nu))<<6)|U.red(tensA2(k.q,nu)));
      uint16_t tgt=((uint16_t)U.red((uint8_t)k.e[0])<<6)|U.red((uint8_t)k.e[1]);
      int old=G.r; G.add(tgt); if(G.r>old) nmask.clr((int)i);
    }
    if(nmask==mask){
      int rgs=0; uint8_t gb[2]={0,0};
      auto addgb=[&](uint8_t v){ v&=3; for(int i=0;i<rgs;i++) v=min(v,(uint8_t)(v^gb[i])); if(v) gb[rgs++]=v; };
      for(int f=1;f<=7;f++) for(int i=0;i<U.r;i++) addgb(fc2(f,U.piv[i]));
      if(rgs<2){
        for(const auto& L : SL){
          uint8_t img[8]; for(int p=0;p<8;p++) img[p]=Lp(L,p);
          int one=-1;
          for(int f=1;f<=7;f++) for(int p=1;p<=7;p++){
            uint8_t g=fc2(f,img[p]);
            if(!dot3(f,p)) addgb(g); else if(one<0) one=g; else addgb(g^(uint8_t)one);
          }
          if(rgs==2) break;
        }
      }
      if(rgs<2) return false;
      out_mask=mask; return true;
    }
    mask=nmask;
  }
}

vector<uint32_t> compute_Spure(const Basis6& UC, const vector<uint32_t>& qb){
  int m=(int)qb.size(); if(m==0) return {};
  vector<uint32_t> Rp[8];
  for(int p=1;p<=7;p++){
    Basis6 T=UC; for(uint8_t nu : {1,2}) T.add(tensA2(p,nu));
    uint8_t piv[6]; int pbit[6]; uint32_t pcomb[6]; int np=0;
    for(int i=0;i<m;i++){
      uint8_t v=T.red(packed_Lp(qb[i],p)); uint32_t comb=1u<<i;
      for(int j=0;j<np;j++) if(v&(1u<<pbit[j])){ v^=piv[j]; comb^=pcomb[j]; }
      if(!v) Rp[p].push_back(comb);
      else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
    }
  }
  uint64_t kpiv[48]; int kpbit[48]; int kn=0;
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
  Row3 rpiv[48]; int rpbit[48]; uint32_t rpcomb[48]; int rnp=0; vector<uint32_t> out;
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

static inline bool pure_width_T_ok(const uint32_t* Tb, int t, const Basis6 Tp[8]){
  if(t==0) return true;
  uint32_t kpiv[12]; int kpbit[12]; int kn=0;
  auto addK=[&](uint32_t v){
    for(int i=0;i<kn;i++) if(v&(1u<<kpbit[i])) v^=kpiv[i];
    if(!v) return; int b=31-__builtin_clz(v);
    for(int i=0;i<kn;i++) if(kpiv[i]&(1u<<b)) kpiv[i]^=v;
    kpiv[kn]=v; kpbit[kn]=b; kn++;
  };
  for(int p=1;p<=7;p++){
    uint8_t piv[6]; int pbit[6]; uint8_t pcomb[6]; int np=0;
    for(int i=0;i<t;i++){
      uint8_t v=Tp[p].red(packed_Lp(Tb[i],p)); uint8_t comb=1u<<i;
      for(int j=0;j<np;j++) if(v&(1u<<pbit[j])){ v^=piv[j]; comb^=pcomb[j]; }
      if(!v){
        uint32_t ten=0; for(int a=0;a<3;a++) if(p>>a&1) ten|=((uint32_t)comb<<(t*a));
        addK(ten); if(kn==3*t) return true;
      } else { int b=31-__builtin_clz(v); piv[np]=v; pbit[np]=b; pcomb[np]=comb; np++; }
    }
  }
  return kn==3*t;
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

bool normal_check_u0(const Basis18& Ubig, const Basis6& UC, int h, int k, int omega,
                     const vector<RawKey>& ks, Mask128 mask, int need,
                     const YRef yrs[2], bool use_pure, bool use_y, bool use_cover, bool use_brent,
                     int& out_alive_cnt){
  Basis6 Pp[8];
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
  Mask128 alive=mask; pair<int, vector<uint8_t>> act_vs[64]; int nav=0;
  int lim_nu = 1<<h;
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& kk=ks[i];
    uint32_t vx=lift2h((uint8_t)kk.e[0],h), vy=lift2h((uint8_t)kk.e[1],h);
    vector<uint8_t> vs;
    for(int nu=0;nu<lim_nu;nu++){
      if(Ubig.contains(tensAh(kk.p,(uint32_t)nu,h)^vx) && Ubig.contains(tensAh(kk.q,(uint32_t)nu,h)^vy))
        vs.push_back((uint8_t)nu);
    }
    if(vs.empty()) alive.clr((int)i);
    else act_vs[nav++]={(int)i, move(vs)};
  }
  int cap_alive = count_act_m(ks, alive);
  if(cap_alive < need) return false;
  if(use_cover){
    Basis18 I; I.clear();
    for(int p=1;p<=7;p++) for(int q=p+1;q<=7;q++){
      for(int m=1;m<lim_nu;m++) if(Pp[p].contains((uint8_t)m) && Pp[q].contains((uint8_t)m))
        I.add(tensAh(cross3(p,q),(uint32_t)m,h));
    }
    if(I.r + cap_alive < nr) return false;
    Basis18 IA=I;
    for(int ai=0;ai<nav;ai++){
      const auto& kk=ks[act_vs[ai].first]; int pq=cross3(kk.p,kk.q);
      for(uint8_t nu : act_vs[ai].second) IA.add(tensAh(pq,(uint32_t)nu,h));
    }
    if(IA.r < nr) return false;
  }
  if(!(alive == mask)){
    Basis6 D2, Df2[8]; build_D(ks, alive, D2, Df2);
    if(!uc1_holds(UC, D2, Df2)) return false;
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
      for(int m=1;m<lim_nu;m++) if(Pp[p].contains((uint8_t)m) && Pp[q].contains((uint8_t)m))
        R.add(prod_vec(p,q,tensAh(p,(uint32_t)m,h),tensAh(q,(uint32_t)m,h),h));
    }
    for(int ai=0;ai<nav;ai++){
      const auto& kk=ks[act_vs[ai].first];
      uint32_t vx=lift2h((uint8_t)kk.e[0],h), vy=lift2h((uint8_t)kk.e[1],h);
      uint8_t v0=act_vs[ai].second[0];
      R.add(prod_vec(kk.p,kk.q,tensAh(kk.p,v0,h)^vx,tensAh(kk.q,v0,h)^vy,h));
      Basis6 diff; diff.clear();
      for(uint8_t nu : act_vs[ai].second) diff.add(nu^v0);
      for(int i=0;i<diff.r;i++){ uint32_t w=diff.piv[i]; R.add(prod_vec(kk.p,kk.q,tensAh(kk.p,w,h),tensAh(kk.q,w,h),h)); }
    }
    for(int p : {1,2,4}) for(int i=0;i<Ubig.r;i++){
      if(!R.contains(tau_vec(p,Ubig.piv[i],h))) return false;
    }
  }
  out_alive_cnt = cap_alive;
  return true;
}

bool enum_gr_18(const vector<uint32_t>& basis, int k, const function<bool(const uint32_t*, int)>& cb){
  int m=(int)basis.size(); if(k<0||k>m) return false; if(k==0) return cb(nullptr,0);
  int p[18];
  function<bool(int,int)> pick=[&](int idx, int start)->bool {
    if(idx==k){
      bool is_p[18]={false}; for(int i=0;i<k;i++) is_p[p[i]]=true;
      int fb[18][18], nf[18]; for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[18], out[18];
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

int main(int argc, char** argv){
  bool use_d1=true, use_satzp=true, use_pure=true, use_pure_red=true, use_y=true, use_cover=true, use_brent=true, verbose=false;
  int max_rho=2, max_exam=0, omega=17;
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
    else if(a=="--max-exam" && i+1<argc) max_exam=atoi(argv[++i]);
  }
  init_gl(); build_all_subs();
  int nl=0; for(int j=0;j<3;j++) for(int i=0;i<6;i++){ Lb[nl]={0,0,0}; Lb[nl][j]=1u<<i; nl++; }
  vector<uint8_t> OK_FRANK[6], IS_PURE[6];
  for(int d=0;d<=5;d++){
    OK_FRANK[d].resize(ALL_SUBS[d].size()); IS_PURE[d].resize(ALL_SUBS[d].size());
    for(size_t i=0;i<ALL_SUBS[d].size();i++){
      OK_FRANK[d][i]=(frank(ALL_SUBS[d][i])>=3)?1:0; // u=0: rank_F >= 3
      IS_PURE[d][i]=is_uc_pure(ALL_SUBS[d][i])?1:0;
    }
  }
  struct Pat { int k, v, dU; };
  vector<Pat> PATS;
  for(int k=0;k<=2;k++) for(int v=3;v<=5;v++){ int dU=14-k-3*v; if(dU>=0&&dU<=5) PATS.push_back({k,v,dU}); }
  int np=(int)PATS.size();

  struct OrbRes { uint32_t pat_ok; bool any_lim; vector<int> pat_lim_v; };
  map<vector<int>, OrbRes> orb_cache;
  map<array<int,2>, array<int,3>> tot; // (delta, sameY) -> (in, surv, lim)
  map<array<int,5>, int> pat_surv, pat_lim;
  int th=0, dstr=0, K[3]={0}; vector<CapProf> profs; string tok;

  while(cin >> tok){
    if(tok == "TYPE"){
      int npr; cin >> th >> dstr >> K[0] >> K[1] >> K[2] >> npr;
      profs.resize(npr);
      for(int i=0;i<npr;i++){
        cin >> profs[i].need >> profs[i].rho;
        memset(profs[i].cap,0,sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv,qv,gv,lv1; cin >> tv >> qv >> gv >> lv1;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv; profs[i].gl1[c]=lv1;
          for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok == "MASK"){
      int id,mth,mds,n,p0,p1,nr,nv,nk; cin >> id >> mth >> mds >> n >> p0 >> p1 >> nr >> nv >> nk;
      assert(n==1 && nr==2);
      CUR_P0=p0; CUR_P1=p1; CUR_D1=use_d1;
      int sameY=(p0==p1)?1:0;
      vector<array<int,4>> refs(nr); int yk[2][3];
      for(int i=0;i<nr;i++){
        cin >> refs[i][0] >> refs[i][1] >> refs[i][2] >> refs[i][3];
        cin >> yk[i][0] >> yk[i][1] >> yk[i][2];
      }
      for(int i=0;i<nv;i++){ uint32_t d; cin >> d; }
      vector<RawKey> keys(nk);
      for(int i=0;i<nk;i++){
        int p,q,b,ir; cin >> p >> q >> b >> ir >> keys[i].e[0] >> keys[i].e[1] >> keys[i].e[2];
        keys[i].p=p; keys[i].q=q; keys[i].b=b; keys[i].is_ref=ir;
        keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
        for(int c=0;c<3;c++) keys[i].lm[c]=(K[c]>>b&1)?0:coset_k(K[c],b);
      }
      auto& st=tot[{mds,sameY}]; st[0]++;
      // GL3 orbit canonicalization
      vector<int> okey;
      for(const auto& g : ALL_GL){
        vector<int> cur; cur.push_back(mds); cur.push_back(sameY);
        for(int i=0;i<2;i++){
          cur.push_back(refs[i][0]);
          for(int c=0;c<3;c++) cur.push_back(refs[i][1+c]?g.map_pt(refs[i][1+c]):0);
          for(int c=0;c<3;c++) cur.push_back(yk[i][c]?g.map_f(yk[i][c]):0);
        }
        vector<array<int,7>> kt;
        for(auto& kk : keys){
          kt.push_back({g.map_pt(kk.p), g.map_pt(kk.q), (int)kk.b, (int)kk.is_ref,
                        (int)map_vec6(g,(uint8_t)kk.e[0]), (int)map_vec6(g,(uint8_t)kk.e[1]), (int)map_vec6(g,(uint8_t)kk.e[2])});
        }
        sort(kt.begin(), kt.end());
        for(auto& t : kt) for(int x : t) cur.push_back(x);
        if(okey.empty() || cur < okey) okey = move(cur);
      }
      auto cit=orb_cache.find(okey);
      if(cit!=orb_cache.end()){
        const auto& oc=cit->second;
        if(oc.pat_ok){
          st[1]++; if(oc.any_lim) st[2]++;
          for(int pi=0;pi<np;pi++){
            if(oc.pat_ok>>pi&1) pat_surv[{mds,sameY,PATS[pi].k,PATS[pi].v,PATS[pi].dU}]++;
            if(oc.pat_lim_v[pi]) pat_lim[{mds,sameY,PATS[pi].k,PATS[pi].v,PATS[pi].dU}]++;
          }
        }
        continue;
      }
      vector<GL3> full_stab; vector<vector<int>> stab_perm;
      for(const auto& g : ALL_GL){
        bool ok=true;
        for(int i=0;i<2;i++){
          for(int c=0;c<3;c++){ int v=refs[i][1+c]; if(v && g.map_pt(v)!=v) ok=false; }
          for(int c=0;c<3;c++){ int v=yk[i][c]; if(v && g.map_f(v)!=v) ok=false; }
        }
        if(!ok) continue;
        vector<int> perm(nk,-1);
        for(int i=0;i<nk;i++){
          int gp=g.map_pt(keys[i].p), gq=g.map_pt(keys[i].q);
          uint32_t ge0=map_vec6(g,(uint8_t)keys[i].e[0]), ge1=map_vec6(g,(uint8_t)keys[i].e[1]);
          for(int j=0;j<nk;j++){
            if(keys[j].p==gp && keys[j].q==gq && keys[j].b==keys[i].b && keys[j].e[0]==ge0 && keys[j].e[1]==ge1){ perm[i]=j; break; }
          }
          if(perm[i]<0){ ok=false; break; }
        }
        if(ok){ full_stab.push_back(g); stab_perm.push_back(move(perm)); }
      }
      auto map_mask=[&](const vector<int>& perm, Mask128 m)->Mask128 { Mask128 r; for(int i=0;i<nk;i++) if(m.get(i)) r.set(perm[i]); return r; };

      YRef yr5[2], yr6[2];
      for(int yi=0;yi<2;yi++){
        int nc=0, p=1; for(int c=0;c<3;c++){ if(refs[yi][1+c]==0) nc=c; else p=refs[yi][1+c]; }
        yr5[yi].p=yr6[yi].p=p; yr5[yi].null_c=yr6[yi].null_c=nc;
        for(int c=0;c<3;c++){
          uint8_t k6=tensA2(yk[yi][c], (uint8_t)(c+1));
          yr5[yi].keil_h[c]=lift2h(k6,5); yr6[yi].keil_h[c]=lift2h(k6,6);
        }
      }
      auto maxs = maximal_satzp_h6(K, refs, keys, profs, use_satzp, max_rho);
      // Pareto-deduplicate under full_stab
      vector<pair<Mask128,int>> uniq_sels;
      {
        set<pair<Mask128,int>> seen;
        for(const auto& item : maxs){
          pair<Mask128,int> best=item;
          for(const auto& perm : stab_perm){
            pair<Mask128,int> mm={map_mask(perm,item.first), item.second};
            if(mm < best) best = mm;
          }
          if(seen.insert(best).second) uniq_sels.push_back(item);
        }
      }
      uint32_t pat_ok=0; bool any_lim=false; vector<int> pat_lim_v(np,0);
      for(int pi=0;pi<np;pi++){
        int k=PATS[pi].k, v=PATS[pi].v, dU=PATS[pi].dU, h=v+2;
        bool pat_hit=false, plim=false; long long pexam=0;
        set<tuple<uint64_t, Mask128, int>> seen_fx;
        for(const auto& item : uniq_sels){
          if(pat_hit || plim) break;
          Mask128 sel=item.first; int need=item.second;
          Basis6 D0, Df0[8]; build_D(keys, sel, D0, Df0);
          for(size_t ui=0; ui<ALL_SUBS[dU].size() && !pat_hit && !plim; ui++){
            if(v==3 && !OK_FRANK[dU][ui]) continue;
            const auto& UC=ALL_SUBS[dU][ui];
            if(!uc1_holds(UC, D0, Df0)) continue;
            Mask128 fx_mask; vector<uint32_t> qbasis;
            if(!uc23_fixpoint(UC, keys, sel, need, fx_mask, qbasis)) continue;
            tuple<uint64_t, Mask128, int> ckey={UC.key(), fx_mask, need};
            for(size_t si=0; si<full_stab.size(); si++){
              tuple<uint64_t, Mask128, int> mk={map_basis6(full_stab[si],UC).key(), map_mask(stab_perm[si],fx_mask), need};
              if(mk < ckey) ckey = mk;
            }
            if(!seen_fx.insert(ckey).second) continue;
            vector<uint32_t> red_qb = (use_pure && use_pure_red) ? compute_Spure(UC, qbasis) : qbasis;
            Basis6 Tp[8];
            for(int p=1;p<=7;p++){ Tp[p]=UC; for(uint8_t nu : {1,2}) Tp[p].add(tensA2(p,nu)); }
            int max_t=min(v, (int)red_qb.size());
            for(int t=0; t<=max_t && !pat_hit && !plim; t++){
              enum_gr_18(red_qb, t, [&](const uint32_t* Tb, int tt)->bool {
                pexam++; if(max_exam>0 && pexam>max_exam){ plim=true; return true; }
                if(use_pure && use_pure_red && !pure_width_T_ok(Tb, tt, Tp)) return false;
                Basis18 Ubig; Ubig.clear();
                for(int i=0;i<UC.r;i++) Ubig.add(lift2h(UC.piv[i],h));
                for(int j=0;j<tt;j++){
                  uint32_t pl=Tb[j];
                  for(int ii=0;ii<3;ii++){ uint8_t ci=(uint8_t)((pl>>(6*ii))&63); Ubig.add(tensAh(1<<ii,1u<<(2+j),h)^lift2h(ci,h)); }
                }
                for(int j=tt;j<v;j++) for(int ii=0;ii<3;ii++) Ubig.add(tensAh(1<<ii,1u<<(2+j),h));
                int alive_cnt=-1;
                if(normal_check_u0(Ubig, UC, h, k, omega, keys, fx_mask, need, h==5?yr5:yr6, use_pure, use_y, use_cover, use_brent, alive_cnt)){
                  pat_hit=true; return true;
                }
                return false;
              });
            }
          }
        }
        if(verbose){
          fprintf(stderr, "ORB id=%d delta=%03d sameY=%d pat=(%d,%d,%d) hit=%d lim=%d exam=%lld\n",
                  id, mds, sameY, k, v, dU, (int)pat_hit, (int)plim, pexam);
        }
        if(pat_hit || plim){ pat_ok|=(1u<<pi); if(plim){ any_lim=true; pat_lim_v[pi]=1; } }
      }
      orb_cache[okey]={pat_ok, any_lim, pat_lim_v};
      if(pat_ok){
        st[1]++; if(any_lim) st[2]++;
        for(int pi=0;pi<np;pi++){
          if(pat_ok>>pi&1) pat_surv[{mds,sameY,PATS[pi].k,PATS[pi].v,PATS[pi].dU}]++;
          if(pat_lim_v[pi]) pat_lim[{mds,sameY,PATS[pi].k,PATS[pi].v,PATS[pi].dU}]++;
        }
      }
    }
  }
  printf("U0_N1_COUPLED max_rho=%d d1=%d satzp=%d pure=%d pure_red=%d y=%d cover=%d brent=%d max_exam=%d orbits_uniq=%zu\n",
         max_rho, use_d1, use_satzp, use_pure, use_pure_red, use_y, use_cover, use_brent, max_exam, orb_cache.size());
  int Tin=0, Tsurv=0, Tlim=0;
  for(const auto& kv : tot){
    auto k=kv.first; auto s=kv.second; Tin+=s[0]; Tsurv+=s[1]; Tlim+=s[2];
    printf("COUPLED delta=%03d sameY=%d in=%d surv=%d lim=%d\n", k[0], k[1], s[0], s[1], s[2]);
    for(const auto& pk : pat_surv){
      if(pk.first[0]==k[0] && pk.first[1]==k[1])
        printf("  PAT (%d,%d,%d): %d (lim=%d)\n", pk.first[2], pk.first[3], pk.first[4], pk.second, pat_lim[pk.first]);
    }
  }
  printf("TOTAL in=%d surv=%d lim=%d\n", Tin, Tsurv, Tlim);
  return 0;
}
