// Exact KMC-f + Satz P (+ optional D1 and UC1-UC3 on dim J = 1) verifier
// for u = 0, n = 2 (465 masks), rho' in {0, 1, 2}.
//
// Reads stream from feed_u0.py n2 and runs exact Satz P DFS via satzp_h6.hpp
// (applying Satz P colour-by-colour only where gap_c <= 1).
// Verifies V_vis = C (C <= N) directly on all 465 masks.
//
// Flags:
//   --no-f       skip f-contraction in KMC-f
//   --no-satzp   disable Satz P filtering
//   --d1         enforce mandatory-plane D1 (f through P, Q => U_C + Delta_f = A x C)
//                [depends on H5 §5 / H5NB §3 f(U) = N]
//   --only-dj1   require survival at dim J = 1 (with UC1-UC3 fixpoint)
//   --no-uc      skip UC1-UC3 check on dim J = 1
//   --max-rho R  restrict budget profiles to rho' <= R (default 2)
#include "satzp_h6.hpp"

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
static inline Basis12 intersect_sub(const Basis12& A, const Basis12& B, int nb){
  Basis24 Z; Z.clear();
  for(int i=0;i<A.r;i++){ uint32_t x = A.piv[i]; Z.add((x << nb) | x); }
  for(int i=0;i<B.r;i++){ uint32_t x = B.piv[i]; Z.add(x << nb); }
  uint32_t mask = (1u << nb) - 1;
  Basis12 out; out.clear();
  for(int i=0;i<Z.r;i++) if(Z.pbit[i] < nb) out.add(Z.piv[i] & mask);
  return out;
}
static inline uint32_t tens(int a, uint32_t v){
  uint32_t r = 0; for(int j=0;j<3;j++) if(a>>j&1) r |= v << (4*j); return r;
}
static inline uint32_t fc(int f, uint32_t x){
  uint32_t r = 0; for(int j=0;j<3;j++) if(f>>j&1) r ^= (x >> (4*j)) & 15u; return r;
}
static inline uint32_t qtens(uint32_t x, const Basis12& jpiv){
  uint32_t r = 0; for(int j=0;j<3;j++) r |= jpiv.red((x >> (4*j)) & 15u) << (4*j); return r;
}
static inline int dot3(int a, int b){ return __builtin_popcount(a & b) & 1; }

struct KeyQ { uint8_t p, q, b, is_ref; uint32_t eq[3]; };
static inline int count_act_q(const vector<KeyQ>& ks, Mask128 mask){
  uint8_t seen[49] = {0}; int tot = 0;
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    int pq = (ks[i].p-1)*7 + (ks[i].q-1);
    if(seen[pq] < 2){ seen[pq]++; tot++; }
  }
  return tot;
}
static inline void build_Dq(const vector<KeyQ>& ks, Mask128 mask, Basis12& Dq, Basis12 Dfq[8]){
  Dq.clear(); for(int f=1;f<=7;f++) Dfq[f].clear();
  for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
    const auto& k = ks[i];
    for(int c=0;c<3;c++) Dq.add(k.eq[c]);
    int l[3] = {k.p, k.q, k.p^k.q};
    for(int f=1;f<=7;f++){
      int inn = -1, cnt = 0;
      for(int c=0;c<3;c++) if(!dot3(f, l[c])){ inn = c; cnt++; }
      if(cnt == 1) Dfq[f].add(k.eq[inn]);
    }
  }
}

static int CUR_P0 = 0, CUR_P1 = 0;
static bool CUR_D1 = false;
static inline bool check_uc1(const Basis12& U, const Basis12& Dq, const Basis12 Dfq[8]){
  Basis12 tmp = U; for(int i=0;i<Dq.r;i++) tmp.add(Dq.piv[i]);
  if(tmp.r < 9) return false;
  for(int f=1;f<=7;f++){
    Basis12 T = U; for(int i=0;i<Dfq[f].r;i++) T.add(Dfq[f].piv[i]);
    if(CUR_D1 && !dot3(f, CUR_P0) && !dot3(f, CUR_P1) && T.r < 9) return false;
    for(int i=0;i<U.r;i++){
      uint32_t c = fc(f, U.piv[i]);
      if(c){ for(int j=0;j<3;j++) if(!T.contains(tens(1<<j, c))) return false; }
    }
  }
  return true;
}

bool enum_gr(const vector<uint32_t>& basis, int k, const function<bool(const vector<uint32_t>&)>& cb){
  int m = (int)basis.size();
  if(k < 0 || k > m) return false;
  if(k == 0) return cb({});
  int p[12];
  function<bool(int,int)> pick = [&](int idx, int start) -> bool {
    if(idx == k){
      bool is_p[12] = {false}; for(int i=0;i<k;i++) is_p[p[i]] = true;
      int fb[12][12], nf[12];
      for(int i=0;i<k;i++){ nf[i]=0; for(int b=0;b<p[i];b++) if(!is_p[b]) fb[i][nf[i]++]=b; }
      uint32_t rows[12];
      function<bool(int)> fill = [&](int i) -> bool {
        if(i == k){
          vector<uint32_t> out(k);
          for(int r=0;r<k;r++){
            uint32_t v = 0;
            for(int b=0;b<m;b++) if(rows[r]>>b&1) v ^= basis[b];
            out[r] = v;
          }
          return cb(out);
        }
        int lim = 1 << nf[i];
        for(int mask=0;mask<lim;mask++){
          uint32_t row = 1u << p[i];
          for(int j=0;j<nf[i];j++) if(mask>>j&1) row |= 1u << fb[i][j];
          rows[i] = row;
          if(fill(i+1)) return true;
        }
        return false;
      };
      return fill(0);
    }
    for(int pos=start; pos>=k-1-idx; pos--){ p[idx]=pos; if(pick(idx+1, pos-1)) return true; }
    return false;
  };
  return pick(0, m - 1);
}

struct Row64 { uint64_t w[9]; };
bool check_uc23_fixpoint(const Basis12& U, const vector<KeyQ>& ks, Mask128 init_mask,
                         const vector<uint32_t>& Cbasis, int need){
  int c2idx[16]; memset(c2idx, -1, sizeof c2idx);
  for(int m=0;m<8;m++){
    uint32_t v = 0; for(int j=0;j<3;j++) if(m>>j&1) v ^= Cbasis[j];
    c2idx[v] = m;
  }
  auto enc9 = [&](uint32_t x) -> uint32_t {
    uint32_t r = 0; for(int j=0;j<3;j++) r |= (uint32_t)c2idx[(x >> (4*j)) & 15] << (3*j); return r;
  };
  array<uint32_t,3> Lb[27]; int nl = 0;
  for(int ii=0;ii<3;ii++) for(int a=0;a<3;a++) for(int c=0;c<3;c++){
    Lb[nl] = {0,0,0}; Lb[nl][ii] = tens(1<<a, Cbasis[c]); nl++;
  }
  auto Lp = [](const array<uint32_t,3>& L, int p) -> uint32_t {
    uint32_t r = 0; for(int j=0;j<3;j++) if(p>>j&1) r ^= L[j]; return r;
  };
  Mask128 mask = init_mask;
  while(true){
    if(count_act_q(ks, mask) < need) return false;
    Basis12 Dq, Dfq[8]; build_Dq(ks, mask, Dq, Dfq);
    if(!(mask == init_mask) && !check_uc1(U, Dq, Dfq)) return false;
    Basis12 pivf[8];
    for(int f=1;f<=7;f++){ pivf[f]=U; for(int i=0;i<Dfq[f].r;i++) pivf[f].add(Dfq[f].piv[i]); }
    Row64 piv[567]; int pbit[567]; uint32_t pcomb[567]; int npiv = 0;
    vector<array<uint32_t,3>> SL;
    for(int i=0;i<27;i++){
      Row64 row; memset(&row, 0, sizeof row);
      int bit = 0;
      for(int f=1;f<=7;f++) for(int a : {1,2,4}) for(int p : {1,2,4}){
        uint32_t x = tens(a, fc(f, Lp(Lb[i], p)));
        if(dot3(f, p)) x ^= Lp(Lb[i], a);
        uint32_t e = enc9(pivf[f].red(x));
        int wi = bit >> 6, sh = bit & 63;
        row.w[wi] |= ((uint64_t)e << sh);
        if(sh + 9 > 64) row.w[wi+1] |= ((uint64_t)e >> (64 - sh));
        bit += 9;
      }
      uint32_t comb = 1u << i;
      for(int pi=0;pi<npiv;pi++){
        int b = pbit[pi];
        if((row.w[b>>6] >> (b&63)) & 1){
          for(int w=0;w<9;w++) row.w[w] ^= piv[pi].w[w];
          comb ^= pcomb[pi];
        }
      }
      int lead = -1;
      for(int w=8;w>=0;w--) if(row.w[w]){ lead = (w<<6) + (63 - __builtin_clzll(row.w[w])); break; }
      if(lead < 0){
        array<uint32_t,3> L = {0,0,0};
        for(int j=0;j<27;j++) if(comb>>j&1) for(int c=0;c<3;c++) L[c] ^= Lb[j][c];
        SL.push_back(L);
      } else { piv[npiv]=row; pbit[npiv]=lead; pcomb[npiv]=comb; npiv++; }
    }
    Mask128 nmask = mask;
    for(size_t i=0;i<ks.size();i++) if(mask.get((int)i)){
      const auto& k = ks[i];
      Basis24 G; G.clear();
      for(const auto& L : SL) G.add((enc9(U.red(Lp(L, k.p))) << 9) | enc9(U.red(Lp(L, k.q))));
      for(uint32_t nu : Cbasis) G.add((enc9(U.red(tens(k.p, nu))) << 9) | enc9(U.red(tens(k.q, nu))));
      uint32_t tgt = (enc9(U.red(k.eq[0])) << 9) | enc9(U.red(k.eq[1]));
      int old = G.r; G.add(tgt);
      if(G.r > old) nmask.clr((int)i);
    }
    if(nmask == mask){
      Basis12 NC; NC.clear();
      for(int f=1;f<=7;f++) for(int i=0;i<U.r;i++) NC.add(fc(f, U.piv[i]));
      if(NC.r == 3) return true;
      for(const auto& L : SL){
        uint32_t img[8]; for(int p=0;p<8;p++) img[p] = Lp(L, p);
        int one = -1;
        for(int f=1;f<=7;f++) for(int p=1;p<=7;p++){
          uint32_t g = fc(f, img[p]);
          if(!dot3(f, p)) NC.add(g);
          else if(one < 0) one = (int)g;
          else NC.add(g ^ (uint32_t)one);
        }
        if(NC.r == 3) return true;
      }
      return NC.r == 3;
    }
    mask = nmask;
  }
}

int SKIPPED_UC = 0;
bool exists_uc123_dim3(const Basis12& C0q, const vector<KeyQ>& ks, Mask128 init_mask,
                       const Basis12& Dq, const Basis12 Dfq[8], int need){
  vector<uint32_t> Cbasis = {C0q.piv[0], C0q.piv[1], C0q.piv[2]};
  int dU_max = 5;
  if(9 - Dq.r > dU_max) return false;
  int f0 = 1; for(int f=2;f<=7;f++) if(Dfq[f].r < Dfq[f0].r) f0 = f;
  if(Dfq[f0].r > 3){ SKIPPED_UC++; return true; }
  int kf0[2], nk = 0;
  for(int a=1;a<8;a++) if(!dot3(f0, a)){
    if(nk == 0) kf0[nk++] = a;
    else if(a != kf0[0]){ kf0[nk++] = a; break; }
  }
  Basis12 f0Dq; f0Dq.clear();
  for(int i=0;i<Dq.r;i++) f0Dq.add(fc(f0, Dq.piv[i]));
  int max_dW = min(3, (dU_max + Dfq[f0].r) / 3);
  for(int dW = 0; dW <= max_dW; dW++){
    bool found = enum_gr(Cbasis, dW, [&](const vector<uint32_t>& Wb) -> bool {
      Basis12 W = f0Dq; for(uint32_t w : Wb) W.add(w);
      if(W.r < 3) return false;
      Basis12 AW; AW.clear(); vector<uint32_t> AWb;
      for(uint32_t w : Wb) for(int j=0;j<3;j++){
        uint32_t t = tens(1<<j, w); AW.add(t); AWb.push_back(t);
      }
      Basis12 H = AW;
      for(int j=0;j<2;j++) for(uint32_t c : Cbasis) H.add(tens(kf0[j], c));
      Basis12 DH = H; for(int i=0;i<Dq.r;i++) DH.add(Dq.piv[i]);
      if(DH.r < 9) return false;
      if(dW == 2 && Dfq[f0].r == 1){
        if(!AW.contains(Dfq[f0].piv[0])) return false;
        Basis12 DAW = AW; for(int i=0;i<Dq.r;i++) DAW.add(Dq.piv[i]);
        if(DAW.r < 9) return false;
        return enum_gr(AWb, 5, [&](const vector<uint32_t>& Ub) -> bool {
          Basis12 U; U.clear(); for(uint32_t x : Ub) U.add(x);
          return check_uc1(U, Dq, Dfq) && check_uc23_fixpoint(U, ks, init_mask, Cbasis, need);
        });
      }
      Basis12 Df0_in_H = intersect_sub(Dfq[f0], H, 12);
      int max_codim = Df0_in_H.r;
      if(AW.r - max_codim > dU_max) return false;
      int min_dK0 = max(0, AW.r - max_codim), max_dK0 = min(AW.r, dU_max);
      for(int dK0 = max_dK0; dK0 >= min_dK0; dK0--){
        bool ok_k0 = enum_gr(AWb, dK0, [&](const vector<uint32_t>& K0b) -> bool {
          Basis12 K0; K0.clear(); for(uint32_t x : K0b) K0.add(x);
          Basis12 tmp = K0; vector<uint32_t> comp;
          for(int i=0;i<H.r;i++){
            uint32_t v = tmp.red(H.piv[i]);
            if(v){ tmp.add(v); comp.push_back(H.piv[i]); }
          }
          Basis12 DK = K0; for(int i=0;i<Dq.r;i++) DK.add(Dq.piv[i]);
          int min_dQ = max({0, 9 - DK.r, AW.r - Dfq[f0].r - dK0});
          int max_dQ = dU_max - dK0;
          if(min_dQ > max_dQ) return false;
          for(int dQ = max_dQ; dQ >= min_dQ; dQ--){
            bool ok_q = enum_gr(comp, dQ, [&](const vector<uint32_t>& Qb) -> bool {
              Basis12 U = K0; for(uint32_t x : Qb) U.add(x);
              return check_uc1(U, Dq, Dfq) && check_uc23_fixpoint(U, ks, init_mask, Cbasis, need);
            });
            if(ok_q) return true;
          }
          return false;
        });
        if(ok_k0) return true;
      }
      return false;
    });
    if(found) return true;
  }
  return false;
}

int main(int argc, char** argv){
  int max_rho = 2;
  bool use_satzp = true, use_f = true, use_uc = true, use_d1 = false, only_dj1 = false;
  for(int i=1;i<argc;i++){
    string a = argv[i];
    if(a == "--max-rho" && i+1<argc) max_rho = atoi(argv[++i]);
    else if(a == "--no-satzp") use_satzp = false;
    else if(a == "--no-f") use_f = false;
    else if(a == "--no-uc") use_uc = false;
    else if(a == "--d1") use_d1 = true;
    else if(a == "--only-dj1") only_dj1 = true;
  }
  vector<vector<uint32_t>> JT;
  int th = 0, dstr = 0, K[3] = {0};
  vector<CapProf> profs;
  string tok;
  map<array<int,2>, array<int,6>> stats; // (delta, sameY) -> (in, satzp, kmcf, dJ0, dJ1, surv)
  int vvis_not_full = 0;

  while(cin >> tok){
    if(tok == "JLIST"){
      int n, nj; cin >> n >> nj; assert(n == 2);
      JT.clear();
      for(int i=0;i<nj;i++){
        int d; cin >> d; vector<uint32_t> jb(d);
        for(int j=0;j<d;j++) cin >> jb[j];
        JT.push_back(jb);
      }
    } else if(tok == "TYPE"){
      int np; cin >> th >> dstr >> K[0] >> K[1] >> K[2] >> np;
      profs.resize(np);
      for(int i=0;i<np;i++){
        cin >> profs[i].need >> profs[i].rho;
        memset(profs[i].cap, 0, sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv, qv, gv, lv1; cin >> tv >> qv >> gv >> lv1;
          profs[i].t[c]=tv; profs[i].Q[c]=qv; profs[i].g0[c]=gv; profs[i].gl1[c]=lv1;
          for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm]=v; }
        }
      }
    } else if(tok == "MASK"){
      int id, mth, mds, n, p0, p1, nr, nv, nk;
      cin >> id >> mth >> mds >> n >> p0 >> p1 >> nr >> nv >> nk;
      assert(n == 2);
      CUR_P0 = p0; CUR_P1 = p1; CUR_D1 = use_d1;
      vector<array<int,4>> refs(nr);
      for(int i=0;i<nr;i++) cin >> refs[i][0] >> refs[i][1] >> refs[i][2] >> refs[i][3];
      Basis12 vv; vv.clear();
      for(int i=0;i<nv;i++){ uint32_t v; cin >> v; vv.add(v); }
      if(vv.r != 4) vvis_not_full++;
      vector<RawKey> keys(nk);
      for(int i=0;i<nk;i++){
        int p, q, b, ir;
        cin >> p >> q >> b >> ir >> keys[i].e[0] >> keys[i].e[1] >> keys[i].e[2];
        keys[i].p=p; keys[i].q=q; keys[i].b=b; keys[i].is_ref=ir;
        keys[i].l[0]=p; keys[i].l[1]=q; keys[i].l[2]=p^q;
        for(int c=0;c<3;c++) keys[i].lm[c] = (K[c]>>b&1) ? 0 : coset_k(K[c], b);
      }
      int sameY = (p0 == p1) ? 1 : 0;
      auto& st = stats[{mds, sameY}]; st[0]++;
      auto maxs = maximal_satzp_h6(K, refs, keys, profs, use_satzp, max_rho);
      if(maxs.empty()) continue;
      st[1]++;
      bool ok_kmcf = false, ok_dJ0 = false, ok_dJ1 = false, ok_uc = false;
      for(const auto& item : maxs){
        if(!only_dj1 && ok_kmcf && ok_dJ0 && ok_dJ1 && ok_uc) break;
        if(only_dj1 && ok_dJ1 && ok_uc) break;
        Mask128 sel = item.first; int need = item.second;
        for(const auto& Jb : JT){
          Basis12 jpiv; jpiv.clear(); for(uint32_t x : Jb) jpiv.add(x);
          int dJ = jpiv.r, dC = 4 - dJ, dU_max = 3 * (2 - dJ) + 2; // 8 for dJ=0, 5 for dJ=1
          Basis12 Cq; Cq.clear();
          for(int b=0;b<4;b++){ uint32_t e = jpiv.red(1u<<b); if(e) Cq.add(e); }
          assert(Cq.r == dC);
          vector<KeyQ> kq(nk);
          for(int i=0;i<nk;i++){
            kq[i].p=keys[i].p; kq[i].q=keys[i].q; kq[i].b=keys[i].b; kq[i].is_ref=keys[i].is_ref;
            for(int c=0;c<3;c++) kq[i].eq[c] = qtens(keys[i].e[c], jpiv);
          }
          Basis12 Dq, Dfq[8]; build_Dq(kq, sel, Dq, Dfq);
          if(3 * dC - Dq.r > dU_max) continue;
          bool kmcf_pass = true;
          if(use_f){
            for(int f=1;f<=7;f++){
              Basis12 Sf; Sf.clear();
              for(int i=0;i<Dq.r;i++) Sf.add(fc(f, Dq.piv[i]));
              Basis12 rhs = Dfq[f];
              for(int i=0;i<Sf.r;i++) for(int j=0;j<3;j++) rhs.add(tens(1<<j, Sf.piv[i]));
              if(3 * dC - rhs.r > dU_max){ kmcf_pass = false; break; }
            }
          }
          if(use_d1){
            for(int f=1;f<=7;f++) if(!dot3(f, p0) && !dot3(f, p1)){
              if(3 * dC - Dfq[f].r > dU_max){ kmcf_pass = false; break; }
            }
          }
          if(!kmcf_pass) continue;
          ok_kmcf = true;
          if(dJ == 0){ ok_dJ0 = true; if(!only_dj1) ok_uc = true; }
          else {
            ok_dJ1 = true;
            if(use_uc){
              if(exists_uc123_dim3(Cq, kq, sel, Dq, Dfq, need)) ok_uc = true;
            } else ok_uc = true;
          }
        }
      }
      if(ok_kmcf) st[2]++;
      if(ok_dJ0) st[3]++;
      if(ok_dJ1) st[4]++;
      if(ok_uc) st[5]++;
    }
  }
  printf("SUMMARY max_rho=%d use_satzp=%d use_f=%d use_d1=%d only_dj1=%d use_uc=%d vvis_not_full=%d skipped_uc=%d\n",
         max_rho, use_satzp, use_f, use_d1, only_dj1, use_uc, vvis_not_full, SKIPPED_UC);
  int T[6] = {0};
  for(const auto& kv : stats){
    const auto& s = kv.second; for(int i=0;i<6;i++) T[i] += s[i];
    printf("U0_N2 delta=%03d sameY=%d in=%d satzp=%d kmcf=%d dJ0=%d dJ1=%d surv=%d\n",
           kv.first[0], kv.first[1], s[0], s[1], s[2], s[3], s[4], s[5]);
  }
  printf("TOTAL in=%d satzp=%d kmcf=%d dJ0=%d dJ1=%d surv=%d\n", T[0], T[1], T[2], T[3], T[4], T[5]);
  return 0;
}
