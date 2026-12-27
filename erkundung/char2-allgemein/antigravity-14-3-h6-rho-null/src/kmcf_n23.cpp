// Exact KMC-f verifier for u = 1, rho' = 0, kappa0 <= 11 (need = 7) at n in {2, 3}.
// Reads stream from feed_rho0_raw.py (mode n3 or n2) and runs exact Satz P DFS
// directly via rho0_satzp.hpp.
//
// Master inequality (KMC-f) for any J <= F2^{2n} (dim J <= n-1, a, b, a+b proj injective)
// and any C0 with V_vis + J <= C0 <= F2^{2n}:
//   In C = F2^{2n}/J (identified with coordinate complement via strict RREF),
//   let rm = n - dim J, dU_max = 3*rm + 2, dC0 = dim(C0/J), D_in = D_q cap (A x C0_q).
//   1. 3*dC0 - dim(D_in) <= dU_max
//   2. For every f in A* \ {0}:
//        3*dC0 - dim((D_f_q cap (A x C0_q)) + A x f(D_in)) <= dU_max.
//
// Counter-test flags:
//   --no-f       skip condition (2)
//   --no-c0      skip C0 intersection (use D_q, D_f_q directly)
//   --no-satzp   disable Satz P filtering
//   --need N     override minimum active Omega count (default 7)
#include "rho0_satzp.hpp"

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
};

// Strict back-substituted Zassenhaus intersection for up to 18 bits (2*18 = 36 <= 64).
static inline Basis18 intersect_sub(const Basis18& A, const Basis18& B, int nb){
  uint64_t piv[36]; int pbit[36]; int r = 0;
  auto add64 = [&](uint64_t v){
    for(int i=0;i<r;i++) if(v & (1ULL << pbit[i])) v ^= piv[i];
    if(!v) return;
    int b = 63 - __builtin_clzll(v);
    for(int i=0;i<r;i++) if(piv[i] & (1ULL << b)) piv[i] ^= v;
    piv[r] = v; pbit[r] = b; r++;
  };
  for(int i=0;i<A.r;i++){ uint64_t x = A.piv[i]; add64((x << nb) | x); }
  for(int i=0;i<B.r;i++){ uint64_t x = B.piv[i]; add64(x << nb); }
  uint64_t mask = (1ULL << nb) - 1;
  Basis18 out; out.clear();
  for(int i=0;i<r;i++) if(pbit[i] < nb) out.add((uint32_t)(piv[i] & mask));
  return out;
}

static inline uint32_t tens(int a, uint32_t v, int n){
  uint32_t r = 0;
  for(int j=0;j<3;j++) if(a>>j&1) r |= v << (2*n*j);
  return r;
}
static inline uint32_t fc(int f, uint32_t x, int n){
  uint32_t mask = (1u << (2*n)) - 1, r = 0;
  for(int j=0;j<3;j++) if(f>>j&1) r ^= (x >> (2*n*j)) & mask;
  return r;
}
static inline uint32_t qtens(uint32_t x, const Basis18& jpiv, int n){
  uint32_t mask = (1u << (2*n)) - 1, r = 0;
  for(int j=0;j<3;j++) r |= jpiv.red((x >> (2*n*j)) & mask) << (2*n*j);
  return r;
}
static inline int dot3(int a, int b){ return __builtin_popcount(a & b) & 1; }

vector<vector<uint32_t>> all_subspaces_small(const vector<uint32_t>& comp){
  int d = (int)comp.size();
  assert(d <= 5);
  set<uint64_t> seen;
  vector<vector<uint32_t>> out;
  vector<uint64_t> fr;
  seen.insert(1ULL); fr.push_back(1ULL); out.push_back({});
  for(size_t fi=0; fi<fr.size(); fi++){
    uint64_t S = fr[fi];
    for(int i=0;i<d;i++){
      if(S & (1ULL << (1<<i))) continue;
      uint64_t T = S;
      for(int m=0;m<(1<<d);m++) if(S>>m&1) T |= (1ULL << (m ^ (1<<i)));
      if(seen.insert(T).second){
        fr.push_back(T);
        Basis18 b; b.clear();
        vector<uint32_t> bv;
        for(int m=1;m<(1<<d);m++) if(T>>m&1){
          uint32_t v = 0;
          for(int j=0;j<d;j++) if(m>>j&1) v ^= comp[j];
          int old = b.r; b.add(v);
          if(b.r > old) bv.push_back(v);
        }
        out.push_back(bv);
      }
    }
  }
  return out;
}

int main(int argc, char** argv){
  bool use_f = true, use_c0 = true, use_satzp = true;
  int need = 7;
  for(int i=1;i<argc;i++){
    string a = argv[i];
    if(a == "--no-f") use_f = false;
    else if(a == "--no-c0") use_c0 = false;
    else if(a == "--no-satzp") use_satzp = false;
    else if(a == "--need" && i+1<argc) need = atoi(argv[++i]);
  }
  map<int, vector<vector<uint32_t>>> JLIST;
  map<array<int,3>, array<int,6>> stats; // (th, delta, n) -> (kmc_in, satzp_ok, kmcf_ok, dJ0, dJ1, dJ2)
  int th = 0, dstr = 0, K[3] = {0};
  vector<CapProf> profs;
  string tok;
  while(cin >> tok){
    if(tok == "JLIST"){
      int n, nj; cin >> n >> nj;
      auto& vec = JLIST[n]; vec.clear();
      for(int i=0;i<nj;i++){
        int d; cin >> d;
        vector<uint32_t> jb(d);
        for(int j=0;j<d;j++) cin >> jb[j];
        vec.push_back(jb);
      }
    } else if(tok == "TYPE"){
      int np; cin >> th >> dstr >> K[0] >> K[1] >> K[2] >> np;
      profs.resize(np);
      for(int i=0;i<np;i++){
        memset(profs[i].cap, 0, sizeof profs[i].cap);
        for(int c=0;c<3;c++){
          int tv, qv, gv; cin >> tv >> qv >> gv;
          profs[i].t[c] = tv; profs[i].Q[c] = qv; profs[i].g0[c] = gv;
          for(int lm=1;lm<4;lm++){ int v; cin >> v; profs[i].cap[c][lm] = v; }
        }
      }
    } else if(tok == "MASK"){
      int id, mth, mds, n, nr, nv, nk;
      cin >> id >> mth >> mds >> n >> nr >> nv >> nk;
      vector<array<int,4>> refs(nr);
      for(int i=0;i<nr;i++) cin >> refs[i][0] >> refs[i][1] >> refs[i][2] >> refs[i][3];
      Basis18 vv; vv.clear();
      for(int i=0;i<nv;i++){ uint32_t v; cin >> v; vv.add(v); }
      vector<RawKey> keys(nk);
      for(int i=0;i<nk;i++){
        int p, q, b, ir;
        cin >> p >> q >> b >> ir >> keys[i].e[0] >> keys[i].e[1] >> keys[i].e[2];
        keys[i].p = p; keys[i].q = q; keys[i].b = b; keys[i].is_ref = ir;
        keys[i].l[0] = p; keys[i].l[1] = q; keys[i].l[2] = p ^ q;
        for(int c=0;c<3;c++) keys[i].lm[c] = (K[c]>>b&1) ? 0 : coset_k(K[c], b);
      }
      auto& st = stats[{mth, mds, n}];
      st[0]++;
      auto maxs = maximal_satzp_selections(K, refs, keys, profs, need, use_satzp);
      if(maxs.empty()) continue;
      st[1]++;
      int nb = 6 * n;
      const auto& JT = JLIST[n];
      int hit_dJ = -1;
      for(const auto& sel : maxs){
        if(hit_dJ >= 0) break;
        vector<uint32_t> D, Df[8];
        for(int i=0;i<nk;i++) if(sel.get(i)){
          const auto& k = keys[i];
          for(int c=0;c<3;c++) D.push_back(k.e[c]);
          for(int f=1;f<=7;f++){
            int inn = -1, cnt = 0;
            for(int c=0;c<3;c++) if(!dot3(f, k.l[c])){ inn = c; cnt++; }
            if(cnt == 1) Df[f].push_back(k.e[inn]);
          }
        }
        for(const auto& Jb : JT){
          Basis18 jpiv; jpiv.clear();
          for(uint32_t x : Jb) jpiv.add(x);
          int dJ = jpiv.r;
          int dU_max = 3 * (n - dJ) + 2;
          Basis18 vq; vq.clear();
          for(int i=0;i<vv.r;i++) vq.add(jpiv.red(vv.piv[i]));
          Basis18 Dq; Dq.clear();
          for(uint32_t d : D) Dq.add(qtens(d, jpiv, n));
          if(3 * vq.r - dU_max > Dq.r) continue;
          if(!use_f){ hit_dJ = dJ; break; }
          if(!use_c0){
            bool ok = true;
            for(int f=1;f<=7;f++){
              Basis18 Sf; Sf.clear();
              for(int i=0;i<Dq.r;i++) Sf.add(fc(f, Dq.piv[i], n));
              Basis18 rhs; rhs.clear();
              for(uint32_t d : Df[f]) rhs.add(qtens(d, jpiv, n));
              for(int i=0;i<Sf.r;i++) for(int j=0;j<3;j++) rhs.add(tens(1<<j, Sf.piv[i], n));
              if(3 * vq.r - rhs.r > dU_max){ ok = false; break; }
            }
            if(ok){ hit_dJ = dJ; break; }
            continue;
          }
          Basis18 VJ = jpiv;
          for(int i=0;i<vv.r;i++) VJ.add(vv.piv[i]);
          vector<uint32_t> comp;
          for(int b=0;b<2*n;b++){ uint32_t e = 1u<<b; if(VJ.red(e)) comp.push_back(e); }
          for(const auto& extra : all_subspaces_small(comp)){
            Basis18 C0q = vq;
            for(uint32_t e : extra) C0q.add(jpiv.red(e));
            int dC0 = C0q.r;
            if(3 * dC0 - Dq.r > dU_max) continue;
            Basis18 AC0; AC0.clear();
            for(int i=0;i<C0q.r;i++) for(int j=0;j<3;j++) AC0.add(tens(1<<j, C0q.piv[i], n));
            Basis18 Din = intersect_sub(Dq, AC0, nb);
            if(3 * dC0 - Din.r > dU_max) continue;
            bool ok = true;
            for(int f=1;f<=7;f++){
              Basis18 Sf; Sf.clear();
              for(int i=0;i<Din.r;i++) Sf.add(fc(f, Din.piv[i], n));
              Basis18 Dfq; Dfq.clear();
              for(uint32_t d : Df[f]) Dfq.add(qtens(d, jpiv, n));
              Basis18 Dfin = intersect_sub(Dfq, AC0, nb);
              Basis18 rhs = Dfin;
              for(int i=0;i<Sf.r;i++) for(int j=0;j<3;j++) rhs.add(tens(1<<j, Sf.piv[i], n));
              if(3 * dC0 - rhs.r > dU_max){ ok = false; break; }
            }
            if(ok){ hit_dJ = dJ; break; }
          }
          if(hit_dJ >= 0) break;
        }
      }
      if(hit_dJ >= 0){ st[2]++; if(hit_dJ < 3) st[3 + hit_dJ]++; }
    }
  }
  for(const auto& kv : stats){
    const auto& k = kv.first; const auto& s = kv.second;
    printf("KMCF th=%d delta=%03d n=%d kmc_in=%d satzp=%d surv=%d by_dJ=(%d,%d,%d)\n",
           k[0], k[1], k[2], s[0], s[1], s[2], s[3], s[4], s[5]);
  }
  return 0;
}
