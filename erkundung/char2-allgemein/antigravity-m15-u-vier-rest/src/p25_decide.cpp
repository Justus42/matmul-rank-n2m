// Exact 9-bit signature enumeration and fixed-(P25, W_P) lift for
// <3,2,15> over F_2, model 15.10 (4,2,2), Qp, u = 4, dim K_0 = 1,
// residual symmetry class T = (32, 1024, 32768), B* = 27, sigma = 0, c = 3.
//
// Reads the 368,293 normalized pure codim-2 masks from
//   ../chatgpt-m15-u-vier/ref/p27-remaining.txt
// reduces them under the 168 exact GL_3(I) automorphisms to 154,926 orbits,
// enumerates all refined 9-bit signature subspaces W_P <= F_2^9 of dim <= 4
// covering the 20-dim target Z / tau(P25) (with exact coset decomposition),
// filters by (R4): D(W_P) + S(W_P) >= 45, and runs the exact fixed-(P25, W_P)
// E_Y directness + (R4) quotient lift over all 17 chi=1 types.
//
// Options:
//   --threads N      number of worker threads (default: 2)
//   --stride S       sample stride over raw masks (default: 1 = full GL3(I) run)
//   --limit L        max sampled masks when stride > 1
//   --verify-b29     cross-check every target-20 hit with a direct 29-bit basis
//   --false-r4       deliberately drop (R4) budget check in lift (expects exit 7)
//   --false-direct   deliberately drop E_Y directness check in lift (expects exit 7)
//   --false-sig      deliberately drop s_P signature forcing in lift (expects exit 7)

#include <bits/stdc++.h>
using namespace std;

typedef uint64_t U;

static inline int par(U x) { return __builtin_parityll(x); }
static inline int cross3(int a, int b) {
  int x = 0;
  for (int i = 0; i < 3; i++) {
    int j = (i + 1) % 3, k = (i + 2) % 3;
    x |= ((((a >> j) & 1) & ((b >> k) & 1)) ^ (((a >> k) & 1) & ((b >> j) & 1))) << i;
  }
  return x;
}
static inline U ax(int a, U x) {
  U r = 0;
  for (int i = 0; i < 3; i++) if (a >> i & 1) r ^= x << (18 * i);
  return r;
}
static inline U pe(int p, int eta) {
  U r = 0;
  for (int i = 0; i < 3; i++) if (p >> i & 1) r |= (U)eta << (6 * i);
  return r;
}
static inline U sq(int p, int eta) { return ax(p, pe(p, eta)); }

struct SmallBasis {
  U b[64];
  int rk = 0;
  SmallBasis() { memset(b, 0, sizeof b); }
  bool add(U x) {
    while (x) {
      int k = 63 - __builtin_clzll(x);
      if (b[k]) x ^= b[k];
      else { b[k] = x; rk++; return true; }
    }
    return false;
  }
  U red(U x) const {
    for (int k = 63; k >= 0; k--) if (b[k] && (x >> k & 1)) x ^= b[k];
    return x;
  }
  bool has(U x) const { return red(x) == 0; }
};

struct FastBasis20 {
  uint32_t b[20];
  int rk = 0;
  FastBasis20() { memset(b, 0, sizeof b); }
  inline void add(uint32_t x) {
    while (x) {
      int k = 31 - __builtin_clz(x);
      if (b[k]) x ^= b[k];
      else { b[k] = x; rk++; return; }
    }
  }
};

struct FastBasis25 {
  uint32_t b[25];
  int rk = 0;
  FastBasis25() { memset(b, 0, sizeof b); }
  inline bool add(uint32_t x) {
    while (x) {
      int k = 31 - __builtin_clz(x);
      if (b[k]) x ^= b[k];
      else { b[k] = x; rk++; return true; }
    }
    return false;
  }
  inline bool has(uint32_t x) const {
    while (x) {
      int k = 31 - __builtin_clz(x);
      if (b[k]) x ^= b[k];
      else return false;
    }
    return true;
  }
};

struct B29 {
  uint32_t b[29];
  int rk = 0;
  B29() { memset(b, 0, sizeof b); }
  inline bool add(uint32_t x) {
    while (x) {
      int k = 31 - __builtin_clz(x);
      if (b[k]) x ^= b[k];
      else { b[k] = x; rk++; return true; }
    }
    return false;
  }
  // Exact target coverage check in R_all / Ymax(P25) = F_2^9 (sig) (+) F_2^20 (target).
  // Target is covered iff dim(ker pi_sig) = rk(B) - rk(pi_sig(B)) == 20.
  inline bool target_ok() const {
    if (rk < 23) return false;
    uint32_t ub[9] = {};
    int urk = 0;
    for (int k = 28; k >= 20; k--) {
      if (b[k]) {
        uint32_t x = b[k] >> 20;
        while (x) {
          int j = 31 - __builtin_clz(x);
          if (ub[j]) x ^= ub[j];
          else { ub[j] = x; urk++; break; }
        }
      }
    }
    return rk - urk == 20;
  }
};

struct E75 {
  U lo = 0, hi = 0;
  inline void x(const E75& o) { lo ^= o.lo; hi ^= o.hi; }
  inline bool zero() const { return !lo && !hi; }
  inline int lead() const {
    return hi ? 64 + 63 - __builtin_clzll(hi) : lo ? 63 - __builtin_clzll(lo) : -1;
  }
  inline int get(int k) const { return (int)((k < 64 ? (lo >> k) : (hi >> (k - 64))) & 1); }
};

static inline E75 make_e75(uint32_t c0, uint32_t c1, uint32_t c2) {
  return {(U)c0 | ((U)c1 << 25) | (((U)c2 & 0x3fff) << 50), (U)c2 >> 14};
}

struct BE75 {
  E75 b[75];
  int rk = 0;
  inline bool add(E75 x) {
    while (!x.zero()) {
      int k = x.lead();
      if (!b[k].zero()) x.x(b[k]);
      else { b[k] = x; rk++; return true; }
    }
    return false;
  }
};

template<int W> struct BV {
  U w[W];
  BV() { memset(w, 0, sizeof w); }
  void x(const BV& o) { for (int i = 0; i < W; i++) w[i] ^= o.w[i]; }
  bool zero() const { for (int i = 0; i < W; i++) if (w[i]) return false; return true; }
  int lead() const {
    for (int i = W - 1; i >= 0; i--) if (w[i]) return i * 64 + 63 - __builtin_clzll(w[i]);
    return -1;
  }
  int get(int k) const { return (int)((w[k >> 6] >> (k & 63)) & 1); }
  void flip(int k) { w[k >> 6] ^= 1ULL << (k & 63); }
  bool operator==(const BV& o) const {
    for (int i = 0; i < W; i++) if (w[i] != o.w[i]) return false;
    return true;
  }
};

typedef BV<4> Big;
typedef BV<3> Sig;

template<int W> struct BasisT {
  vector<BV<W>> b;
  vector<int> h;
  int rk = 0;
  BasisT() { h.assign(W * 64, -1); }
  bool add(BV<W> x) {
    int k;
    while ((k = x.lead()) >= 0) {
      if (h[k] >= 0) x.x(b[h[k]]);
      else { h[k] = (int)b.size(); b.push_back(x); rk++; return true; }
    }
    return false;
  }
  BV<W> red(BV<W> x) const {
    for (int k = W * 64 - 1; k >= 0; k--) if (h[k] >= 0 && x.get(k)) x.x(b[h[k]]);
    return x;
  }
};

static Big tensor(int a0, int a1, U b0, U b1) {
  Big r;
  int a[2] = {a0, a1};
  U b[2] = {b0, b1};
  for (int j = 0; j < 2; j++)
    for (int i = 0; i < 3; i++)
      if (a[j] >> i & 1)
        for (int jj = 0; jj < 2; jj++)
          for (int q = 0; q < 18; q++)
            if (b[jj] >> q & 1)
              r.flip((j * 3 + i) * 36 + jj * 18 + q);
  return r;
}

static const int VZ[3][2] = {{1, 0}, {0, 1}, {1, 1}};
static const int KF[3][2] = {{0, 1}, {1, 0}, {1, 1}};

static Sig eps(const Big& x) {
  Sig s;
  for (int pos = 0; pos < 216; pos++) {
    if (x.get(pos)) {
      int jjq = pos % 36, ji = pos / 36;
      int j = ji / 3, i = ji % 3, jj = jjq / 18, q = jjq % 18;
      for (int v = 0; v < 3; v++) {
        int lv = VZ[v][j];
        int rv = jj == 0 ? VZ[v][1] : VZ[v][0];
        if (lv && rv) s.flip(v * 54 + i * 18 + q);
      }
    }
  }
  return s;
}

static Sig slotVec(int p, int v, int eta) {
  Sig s;
  U e = ax(p, pe(p, eta));
  for (int q = 0; q < 54; q++) if (e >> q & 1) s.flip(v * 54 + q);
  return s;
}

static void pairProducts(int p, int v, int eta, Big out[2]) {
  int u[2], k = 0;
  for (int w = 0; w < 3; w++) if (w != v) u[k++] = w;
  U b = pe(p, eta);
  for (int s = 0; s < 2; s++) {
    int a = u[s], bb = u[1 - s];
    int A0 = KF[a][0] ? p : 0, A1 = KF[a][1] ? p : 0;
    U B0 = KF[bb][1] ? b : 0, B1 = KF[bb][0] ? b : 0;
    out[s] = tensor(A0, A1, B0, B1);
  }
}

static U wOf(const Big& x) {
  U w = 0;
  for (int i = 0; i < 3; i++)
    for (int q = 0; q < 18; q++)
      if (x.get(i * 36 + q)) w |= 1ULL << (i * 18 + q);
  return w;
}

struct Coord {
  SmallBasis span;
  U piv[64] = {};
  vector<U> vec;
  bool add(U x) {
    U y = x, a = 1ULL << vec.size();
    while (y) {
      int k = 63 - __builtin_clzll(y);
      if (span.b[k]) { y ^= span.b[k]; a ^= piv[k]; }
      else { span.add(y); piv[k] = a; vec.push_back(x); return true; }
    }
    return false;
  }
  bool get(U x, U& a) const {
    a = 0;
    while (x) {
      int k = 63 - __builtin_clzll(x);
      if (!span.b[k]) return false;
      x ^= span.b[k];
      a ^= piv[k];
    }
    return true;
  }
};

template<int W> struct BigCoord {
  BasisT<W> b;
  vector<U> pay;
  U add(BV<W> x) {
    U a = 0;
    while (!x.zero()) {
      int j = x.lead(), k = b.h[j];
      if (k < 0) {
        assert(b.rk < 63);
        U q = 1ULL << b.rk;
        b.add(x);
        pay.push_back(a ^ q);
        return q;
      }
      x.x(b.b[k]);
      a ^= pay[k];
    }
    return a;
  }
  U coord(BV<W> x) const {
    U a = 0;
    while (!x.zero()) {
      int k = b.h[x.lead()];
      assert(k >= 0);
      x.x(b.b[k]);
      a ^= pay[k];
    }
    return a;
  }
};

struct RawItem {
  int s0, tid;
  U u_eps[3];
  U w_perp, w_pstar;
};

struct Flags {
  bool verify_b29 = false;
  bool false_r4 = false;
  bool false_direct = false;
  bool false_sig = false;
};

struct Stats {
  long long c3 = 0, tp = 0, d3_tp = 0, r4 = 0;
  long long lift_out = 0, lift_leaf = 0, lift_limit = 0, lift_capI = 0;
  long long max_nodes = 0, sum_nodes = 0;
  long long masks = 0, masks_tp = 0, masks_d3 = 0, masks_r4 = 0, masks_leaf = 0, masks_limit = 0;
  vector<array<U, 7>> survivors;
  void merge(const Stats& o) {
    c3 += o.c3; tp += o.tp; d3_tp += o.d3_tp; r4 += o.r4;
    lift_out += o.lift_out; lift_leaf += o.lift_leaf; lift_limit += o.lift_limit; lift_capI += o.lift_capI;
    max_nodes = max(max_nodes, o.max_nodes); sum_nodes += o.sum_nodes;
    masks += o.masks; masks_tp += o.masks_tp; masks_d3 += o.masks_d3; masks_r4 += o.masks_r4;
    masks_leaf += o.masks_leaf; masks_limit += o.masks_limit;
    survivors.insert(survivors.end(), o.survivors.begin(), o.survivors.end());
  }
};

struct Case3 {
  U T[3] = {32, 1024, 32768};
  int pfull[6] = {0, 0, 0, 6, 2, 3};
  bool OK[8][64] = {};
  Coord pyco;
  U slot_co[8][64] = {};
  BasisT<3> P3;
  vector<RawItem> raw;
  int type_s0[17];
  bool s0_viable[128] = {};
  uint8_t type_viable[1 << 17];
  U t_coords[17] = {};
  SmallBasis tq;
  array<int, 8> gl_eta[168];

  void init() {
    int ng = 0;
    for (int a = 1; a < 8; a++)
      for (int b = 1; b < 8; b++) if (a != b)
        for (int c = 1; c < 8; c++) if (c != a && c != b && c != (a ^ b)) {
          array<int, 8> perm{};
          for (int x = 0; x < 8; x++) {
            int y = 0;
            if (x & 1) y ^= a;
            if (x & 2) y ^= b;
            if (x & 4) y ^= c;
            perm[x] = y;
          }
          gl_eta[ng++] = perm;
        }
    assert(ng == 168);

    vector<U> X;
    {
      vector<U> piv(18, 0);
      for (U e : T) {
        U x = e;
        while (x) {
          int k = 63 - __builtin_clzll(x);
          if (piv[k]) x ^= piv[k];
          else { piv[k] = x; break; }
        }
      }
      for (int k = 0; k < 18; k++) if (piv[k])
        for (int j = k + 1; j < 18; j++) if (piv[j] && (piv[j] >> k & 1)) piv[j] ^= piv[k];
      for (int f = 0; f < 18; f++) if (!piv[f]) {
        U x = 1ULL << f;
        for (int k = 0; k < 18; k++) if (piv[k] && (piv[k] >> f & 1)) x |= 1ULL << k;
        X.push_back(x);
      }
    }
    assert(X.size() == 15);
    vector<Big> targets;
    for (int pp = 0; pp < 3; pp++)
      for (U y : X) {
        Big t = tensor(1 << pp, 0, y, 0);
        t.x(tensor(0, 1 << pp, 0, y));
        targets.push_back(t);
      }
    for (int p = 1; p < 8; p++)
      for (int e = 0; e < 64; e++) {
        U x = pe(p, e);
        bool yes = true;
        for (U t : T) yes &= !par(t & x);
        OK[p][e] = yes;
      }

    // Build P* basis directly from the squares (p^2 (x) eta) with eta in L_p
    Big ys[3][27];
    for (int p = 1; p < 8; p++)
      for (int e = 1; e < 64; e++)
        if (OK[p][e]) {
          if (pyco.add(sq(p, e))) {
            int j = (int)pyco.vec.size() - 1;
            for (int v = 0; v < 3; v++) {
              Big pp[2];
              pairProducts(p, v, e, pp);
              ys[v][j] = pp[0];
            }
          }
        }
    assert(pyco.vec.size() == 27);
    for (int p = 1; p < 8; p++)
      for (int e = 0; e < 64; e++)
        if (OK[p][e]) {
          if (e) assert(pyco.get(sq(p, e), slot_co[p][e]));
          for (int v = 0; v < 3; v++) P3.add(slotVec(p, v, e));
        }

    Coord allco;
    for (U w : pyco.vec) assert(allco.add(w));
    for (auto& t : targets) allco.add(wOf(t));
    assert(allco.vec.size() == 45);

    U p0 = 0, p1 = 0, p2 = 0;
    for (int g = 0; g < 6; g++) {
      p0 |= (U)(pfull[g] & 1) << g;
      p1 |= (U)((pfull[g] >> 1) & 1) << g;
      p2 |= (U)((pfull[g] >> 2) & 1) << g;
    }
    auto valid = [&](U x) { for (U t : T) if (par(t & x)) return false; return true; };

    struct Tmp { Big x; Sig e; Sig bs; int tid; };
    vector<Tmp> tmps;
    int ntypes = 0;
    for (int a = 1; a < 8; a++)
      for (int b = 1; b < 8; b++) if (a != b) {
        int N = cross3(a, b), tid = -1;
        for (int e = 0; e < 64; e++) {
          if (e && OK[a][e] && OK[b][e]) {
            Big z = tensor(a, b, pe(b, e), pe(a, e));
            Sig ev = eps(z), sg = P3.red(ev);
            assert(sg.zero());
            tmps.push_back({z, ev, sg, -1});
          }
          U x = pe(a, p2) ^ pe(b, e), y = pe(a, e ^ p1) ^ pe(b, p0);
          if (!valid(x) || !valid(y)) continue;
          if (tid < 0) tid = ntypes++;
          Big z = tensor(a, b, x, y);
          Sig ev = eps(z), sg = P3.red(ev);
          for (int k = 0; k < 3; k++) if (N >> k & 1) sg.flip(162 + k);
          tmps.push_back({z, ev, sg, tid});
        }
      }
    assert(ntypes == 17);
    assert(tmps.size() == 646);

    BigCoord<3> bsco;
    for (auto& t : tmps) if (t.tid >= 0) bsco.add(t.bs);
    assert(bsco.b.rk == 3);

    BasisT<4> YQ;
    for (int p = 1; p < 8; p++)
      for (int e = 1; e < 64; e++) if (OK[p][e])
        for (int v = 0; v < 3; v++) {
          Big pp[2];
          pairProducts(p, v, e, pp);
          YQ.add(pp[0]);
          YQ.add(pp[1]);
        }
    for (auto& t : tmps) if (t.tid < 0) YQ.add(t.x);
    BigCoord<4> yqco;
    for (auto& t : tmps) if (t.tid >= 0) yqco.add(YQ.red(t.x));
    assert(yqco.b.rk == 9);
    for (auto& t : targets) tq.add(yqco.add(YQ.red(t)));
    assert(tq.rk == 6);

    for (int i = 0; i < 17; i++) type_s0[i] = -1;
    for (auto& t : tmps) {
      int s0 = (t.tid < 0) ? 0 : (int)bsco.coord(t.bs);
      if (t.tid >= 0 && type_s0[t.tid] < 0) {
        type_s0[t.tid] = s0;
        t_coords[t.tid] = yqco.coord(YQ.red(t.x));
      }
      RawItem ri;
      ri.s0 = s0;
      ri.tid = t.tid;
      Sig rem = P3.red(t.e);
      Sig ep = t.e;
      ep.x(rem);
      Big rm = t.x;
      for (int v = 0; v < 3; v++) {
        U w = 0;
        for (int k = 0; k < 54; k++) w |= (U)ep.get(54 * v + k) << k;
        U u = 0;
        assert(pyco.get(w, u));
        ri.u_eps[v] = u;
        for (int k = 0; k < 27; k++) if (u >> k & 1) rm.x(ys[v][k]);
      }
      assert(eps(rm) == rem);
      U wc = 0;
      assert(allco.get(wOf(rm), wc));
      ri.w_pstar = wc & ((1ULL << 27) - 1);
      ri.w_perp = wc >> 27;
      raw.push_back(ri);
    }

    for (int m = 0; m < 128; m++) {
      SmallBasis B;
      for (int i = 0; i < 17; i++) if (m & (1 << (type_s0[i] - 1))) B.add(t_coords[i]);
      bool ok = true;
      for (U tb : tq.b) if (tb && !B.has(tb)) { ok = false; break; }
      s0_viable[m] = ok;
    }
    memset(type_viable, 0, sizeof type_viable);
    for (int m = 0; m < (1 << 17); m++) {
      if (__builtin_popcount((unsigned)m) < 9) continue;
      SmallBasis B;
      for (int i = 0; i < 17; i++) if (m >> i & 1) B.add(t_coords[i]);
      bool ok = true;
      for (U tb : tq.b) if (tb && !B.has(tb)) { ok = false; break; }
      if (ok) type_viable[m] = 1;
    }
  }

  struct P25Ctx {
    U f1, f2;
    int p_bit[8] = {};
    vector<int> ishifts;
    uint32_t u2p[27] = {};
    uint8_t slot_p[25] = {}, slot_e[25] = {};
    uint32_t all_eta_co[8][64] = {};

    void init(const Case3& C, const array<U, 7>& m, U _f1, U _f2) {
      f1 = _f1;
      f2 = _f2;
      U capI = m[0] & m[1] & m[2] & m[3] & m[4] & m[5] & m[6];
      for (int e = 0; e < 64; e++) if (capI >> e & 1) ishifts.push_back(e);
      Coord pco;
      for (int p = 1; p < 8; p++) {
        U x = m[p - 1];
        while (x) {
          int e = __builtin_ctzll(x);
          x &= x - 1;
          if (e && pco.add(sq(p, e))) {
            int d = (int)pco.vec.size() - 1;
            slot_p[d] = (uint8_t)p;
            slot_e[d] = (uint8_t)e;
            p_bit[p] |= 1U << d;
          }
        }
      }
      assert(pco.vec.size() == 25);
      for (int p = 1; p < 8; p++) {
        U x = m[p - 1];
        while (x) {
          int e = __builtin_ctzll(x);
          x &= x - 1;
          if (e) {
            U a = 0;
            assert(pco.get(sq(p, e), a));
            all_eta_co[p][e] = (uint32_t)a;
          }
        }
      }
      int piv1 = 63 - __builtin_clzll(f1);
      U g1 = f1, g2 = f2;
      if (g2 >> piv1 & 1) g2 ^= g1;
      int piv2 = 63 - __builtin_clzll(g2);
      if (g1 >> piv2 & 1) g1 ^= g2;
      for (int k = 0; k < 27; k++) {
        if (k == piv1 || k == piv2) continue;
        U u = 1ULL << k;
        if (g1 >> k & 1) u ^= 1ULL << piv1;
        if (g2 >> k & 1) u ^= 1ULL << piv2;
        U w = 0;
        for (int j = 0; j < 27; j++) if (u >> j & 1) w ^= C.pyco.vec[j];
        U a = 0;
        assert(pco.get(w, a));
        u2p[k] = (uint32_t)a;
      }
    }

    inline uint32_t to_p25(U u) const {
      uint32_t res = 0;
      while (u) {
        int k = __builtin_ctzll(u);
        u &= u - 1;
        res ^= u2p[k];
      }
      return res;
    }
  };

  int lift_wp(const P25Ctx& P, const int wmap[8], int q0, Stats& st, const Flags& fl, int max_nodes = 2000000) const {
    if (fl.verify_b29) {
      B29 bt;
      SmallBasis bs;
      for (const auto& ri : raw) {
        int c6 = (par(P.f1 & ri.u_eps[0]) | (par(P.f2 & ri.u_eps[0]) << 1))
               | ((par(P.f1 & ri.u_eps[1]) | (par(P.f2 & ri.u_eps[1]) << 1)) << 2)
               | ((par(P.f1 & ri.u_eps[2]) | (par(P.f2 & ri.u_eps[2]) << 1)) << 4);
        int rr = c6 ^ wmap[ri.s0];
        if (rr != 0 && rr != q0) continue;
        uint32_t s9 = ri.s0 | (c6 << 3);
        uint32_t wp2 = (uint32_t)(par(P.f1 & ri.w_pstar) | (par(P.f2 & ri.w_pstar) << 1));
        bt.add((s9 << 20) | (uint32_t)ri.w_perp | (wp2 << 18));
        bs.add(s9);
      }
      assert(bt.rk - bs.rk == 20);
    }

    struct Opt { int s9; U ue[3]; uint32_t val20; };
    Opt c1_opts[17][16];
    int c1_cnt[17] = {};
    B29 YQ;
    struct Vec { U ue[3]; U wp, wps; int s9; };
    Vec spiv[9];
    bool shas[9] = {};
    Vec p0[646];
    int np0 = 0;
    SmallBasis S0b;

    for (const auto& ri : raw) {
      int c6 = (par(P.f1 & ri.u_eps[0]) | (par(P.f2 & ri.u_eps[0]) << 1))
             | ((par(P.f1 & ri.u_eps[1]) | (par(P.f2 & ri.u_eps[1]) << 1)) << 2)
             | ((par(P.f1 & ri.u_eps[2]) | (par(P.f2 & ri.u_eps[2]) << 1)) << 4);
      int r = c6 ^ wmap[ri.s0];
      if (r != 0 && r != q0) continue;
      int s9 = ri.s0 | (c6 << 3);
      uint32_t val20 = (uint32_t)ri.w_perp | ((uint32_t)(par(P.f1 & ri.w_pstar) | (par(P.f2 & ri.w_pstar) << 1)) << 18);
      if (ri.tid < 0) YQ.add(((uint32_t)s9 << 20) | val20);
      else c1_opts[ri.tid][c1_cnt[ri.tid]++] = {s9, {ri.u_eps[0], ri.u_eps[1], ri.u_eps[2]}, val20};

      Vec v{{ri.u_eps[0], ri.u_eps[1], ri.u_eps[2]}, ri.w_perp, ri.w_pstar, s9};
      while (v.s9) {
        int k = 31 - __builtin_clz(v.s9);
        if (!shas[k]) { shas[k] = true; spiv[k] = v; break; }
        v.s9 ^= spiv[k].s9;
        v.ue[0] ^= spiv[k].ue[0]; v.ue[1] ^= spiv[k].ue[1]; v.ue[2] ^= spiv[k].ue[2];
        v.wp ^= spiv[k].wp; v.wps ^= spiv[k].wps;
      }
      if (!v.s9) {
        uint32_t c0 = P.to_p25(v.ue[0]), c1 = P.to_p25(v.ue[1]), c2 = P.to_p25(v.ue[2]);
        S0b.add(c0 ^ c1 ^ c2);
        p0[np0++] = v;
      }
    }

    int S = S0b.rk;
    if (!fl.false_r4 && 33 + S < 45) return 0;

    BE75 E0_bas;
    struct EV { U a, b, wp, wps; };
    EV eb[81];
    int el[81];
    int neb = 0;
    SmallBasis W0b;
    for (int i = 0; i < np0; i++) {
      uint32_t c0 = P.to_p25(p0[i].ue[0]), c1 = P.to_p25(p0[i].ue[1]), c2 = P.to_p25(p0[i].ue[2]);
      E0_bas.add(make_e75(c0, c1, c2));
      EV e{p0[i].ue[0] | (p0[i].ue[1] << 27), p0[i].ue[2], p0[i].wp, p0[i].wps};
      for (int k = 0; k < neb; k++) {
        int l = el[k];
        if (l < 54 ? (e.a >> l & 1) : (e.b >> (l - 54) & 1)) {
          e.a ^= eb[k].a; e.b ^= eb[k].b; e.wp ^= eb[k].wp; e.wps ^= eb[k].wps;
        }
      }
      if (!e.a && !e.b) W0b.add(e.wp | ((U)(par(P.f1 & e.wps) | (par(P.f2 & e.wps) << 1)) << 18));
      else {
        int l = e.b ? (54 + 63 - __builtin_clzll(e.b)) : (63 - __builtin_clzll(e.a));
        eb[neb] = e; el[neb] = l; neb++;
      }
    }
    int D = 25 + W0b.rk;
    if (!fl.false_r4 && D + S < 45) return 0;
    st.r4++;
    bool has_ishifts = P.ishifts.size() > 1;
    if (has_ishifts) st.lift_capI++;

    int active_t[17], nact = 0;
    for (int i = 0; i < 17; i++) if (c1_cnt[i] > 0) active_t[nact++] = i;
    sort(active_t, active_t + nact, [&](int a, int b) { return c1_cnt[a] < c1_cnt[b]; });

    E75 er_slot[3][25];
    uint32_t sr_slot[25];
    for (int d = 0; d < 25; d++) {
      sr_slot[d] = (uint32_t)S0b.red(1ULL << d);
      for (int v = 0; v < 3; v++) {
        E75 r = make_e75(v == 0 ? (1U << d) : 0, v == 1 ? (1U << d) : 0, v == 2 ? (1U << d) : 0);
        for (int k = 74; k >= 0; k--) if (!E0_bas.b[k].zero() && r.get(k)) r.x(E0_bas.b[k]);
        er_slot[v][d] = r;
      }
    }
    int rmax = D - 20, rem_sl = D + S - 45;

    struct BState {
      FastBasis25 all, cv[3], cp[8], ss;
      BE75 er;
      B29 cov;
      int bs_s9[4];
      U bs_ue[4][3];
      int nbs = 0;
    };
    long long nodes = 0;
    bool limit = false;

    auto add_part = [&](BState& s, int v, int p, uint32_t wp) -> bool {
      if (!fl.false_direct) {
        if (s.cp[p].has(wp)) return s.cv[v].has(wp);
        if (!s.all.add(wp)) return false;
      } else {
        s.all.add(wp);
      }
      s.cp[p].add(wp);
      s.cv[v].add(wp);
      E75 e0;
      uint32_t z = 0, tw = wp;
      while (tw) { int d = __builtin_ctz(tw); tw &= tw - 1; e0.x(er_slot[v][d]); z ^= sr_slot[d]; }
      s.er.add(e0);
      s.ss.add(z);
      if (fl.false_r4) return true;
      return !(s.all.rk - s.ss.rk > S || s.er.rk > rmax || s.er.rk - s.ss.rk > rem_sl);
    };

    function<bool(int, const BState&)> dfs;
    auto force_colour = [&](int idx, const BState& s0, const uint32_t u[3], int v, auto& self) -> bool {
      if (v == 3) return dfs(idx + 1, s0);
      if (!has_ishifts) {
        BState nx = s0;
        for (int p = 1; p < 8; p++) {
          uint32_t wp = u[v] & P.p_bit[p];
          if (wp && !add_part(nx, v, p, wp)) return false;
        }
        return self(idx, nx, u, v + 1, self);
      }
      if (u[v] == 0) return self(idx, s0, u, v + 1, self);
      int eta[8] = {};
      uint32_t tu = u[v];
      while (tu) { int d = __builtin_ctz(tu); tu &= tu - 1; eta[P.slot_p[d]] ^= P.slot_e[d]; }
      for (int d : P.ishifts) {
        BState nx = s0;
        bool ok = true;
        for (int p = 1; p < 8; p++) {
          int l = eta[p] ^ d;
          if (l && !add_part(nx, v, p, P.all_eta_co[p][l])) { ok = false; break; }
        }
        if (ok && self(idx, nx, u, v + 1, self)) return true;
      }
      return false;
    };

    dfs = [&](int idx, const BState& s0) -> bool {
      if (++nodes > max_nodes) { limit = true; return true; }
      B29 pot = s0.cov;
      for (int i = idx; i < nact; i++) {
        int tid = active_t[i];
        for (int j = 0; j < c1_cnt[tid]; j++)
          pot.add(((uint32_t)c1_opts[tid][j].s9 << 20) | c1_opts[tid][j].val20);
      }
      if (!pot.target_ok()) return false;
      if (idx == nact) {
        return s0.nbs >= 3 && s0.cov.target_ok();
      }
      int tid = active_t[idx];
      for (int j = 0; j < c1_cnt[tid]; j++) {
        const auto& o = c1_opts[tid][j];
        int s = o.s9;
        U ue[3] = {o.ue[0], o.ue[1], o.ue[2]};
        for (int k = 0; k < s0.nbs; k++) {
          int ld = 31 - __builtin_clz(s0.bs_s9[k]);
          if (s >> ld & 1) {
            s ^= s0.bs_s9[k];
            ue[0] ^= s0.bs_ue[k][0]; ue[1] ^= s0.bs_ue[k][1]; ue[2] ^= s0.bs_ue[k][2];
          }
        }
        BState nx = s0;
        nx.cov.add(((uint32_t)o.s9 << 20) | o.val20);
        if (s == 0) {
          if (fl.false_sig) {
            if (dfs(idx + 1, nx)) return true;
          } else {
            uint32_t u25[3] = {P.to_p25(ue[0]), P.to_p25(ue[1]), P.to_p25(ue[2])};
            if (force_colour(idx, nx, u25, 0, force_colour)) return true;
          }
        } else {
          if (nx.nbs >= 4) abort();
          int pos = nx.nbs++;
          nx.bs_s9[pos] = s;
          nx.bs_ue[pos][0] = ue[0]; nx.bs_ue[pos][1] = ue[1]; nx.bs_ue[pos][2] = ue[2];
          int nld = 31 - __builtin_clz(s);
          for (int k = 0; k < pos; k++) if (nx.bs_s9[k] >> nld & 1) {
            nx.bs_s9[k] ^= s;
            for (int c = 0; c < 3; c++) nx.bs_ue[k][c] ^= ue[c];
          }
          while (pos > 0 && (31 - __builtin_clz(nx.bs_s9[pos - 1])) < (31 - __builtin_clz(nx.bs_s9[pos]))) {
            swap(nx.bs_s9[pos - 1], nx.bs_s9[pos]);
            swap(nx.bs_ue[pos - 1], nx.bs_ue[pos]);
            pos--;
          }
          if (dfs(idx + 1, nx)) return true;
        }
      }
      return dfs(idx + 1, s0);
    };

    BState init_s;
    init_s.cov = YQ;
    bool hit = dfs(0, init_s);
    st.sum_nodes += nodes;
    if (nodes > st.max_nodes) st.max_nodes = nodes;
    if (limit) { st.lift_limit++; return 2; }
    if (hit) { st.lift_leaf++; return 1; }
    st.lift_out++;
    return 0;
  }

  void run_mask(const array<U, 7>& m, Stats& st, const Flags& fl) const {
    st.masks++;
    SmallBasis B;
    for (int p = 1; p < 8; p++) {
      U x = m[p - 1];
      while (x) {
        int e = __builtin_ctzll(x);
        x &= x - 1;
        if (e) B.add(slot_co[p][e]);
      }
    }
    assert(B.rk == 25);
    U piv[27] = {};
    for (int k = 0; k < 64; k++) if (B.b[k]) {
      U x = B.b[k];
      while (x) {
        int j = 63 - __builtin_clzll(x);
        if (piv[j]) x ^= piv[j];
        else { piv[j] = x; break; }
      }
    }
    for (int k = 0; k < 27; k++) if (piv[k])
      for (int j = k + 1; j < 27; j++) if (piv[j] && (piv[j] >> k & 1)) piv[j] ^= piv[k];
    U fs[2];
    int nf = 0;
    for (int f = 0; f < 27; f++) if (!piv[f]) {
      U x = 1ULL << f;
      for (int k = 0; k < 27; k++) if (piv[k] && (piv[k] >> f & 1)) x |= 1ULL << k;
      fs[nf++] = x;
    }
    assert(nf == 2);
    U f1 = fs[0], f2 = fs[1];

    // Exact coset decomposition for every 9-bit signature s9:
    //   span{(s9, v_0), ..., (s9, v_k)} = span{(s9, g_piv[s9])} (+) span{(0, v_i ^ g_piv[s9])}.
    uint32_t g_piv[512] = {};
    uint32_t g_diff[512][20];
    int g_dsz[512] = {};
    int g_tmask[512] = {};
    U s9_by_s0[8] = {};
    uint8_t avail_c6[8][64];
    int navail[8] = {};

    for (const auto& ri : raw) {
      int c6 = (par(f1 & ri.u_eps[0]) | (par(f2 & ri.u_eps[0]) << 1))
             | ((par(f1 & ri.u_eps[1]) | (par(f2 & ri.u_eps[1]) << 1)) << 2)
             | ((par(f1 & ri.u_eps[2]) | (par(f2 & ri.u_eps[2]) << 1)) << 4);
      int s9 = ri.s0 | (c6 << 3);
      if (ri.tid >= 0) g_tmask[s9] |= 1 << ri.tid;
      uint32_t wp2 = (uint32_t)(par(f1 & ri.w_pstar) | (par(f2 & ri.w_pstar) << 1));
      uint32_t val = (uint32_t)ri.w_perp | (wp2 << 18);
      if (!(s9_by_s0[ri.s0] >> c6 & 1)) {
        s9_by_s0[ri.s0] |= 1ULL << c6;
        avail_c6[ri.s0][navail[ri.s0]++] = (uint8_t)c6;
        g_piv[s9] = val;
      } else {
        uint32_t d = val ^ g_piv[s9];
        for (int j = 0; j < g_dsz[s9]; j++) {
          uint32_t bv = g_diff[s9][j];
          int k = 31 - __builtin_clz(bv);
          if (d >> k & 1) d ^= bv;
        }
        if (d) {
          int k = 31 - __builtin_clz(d);
          int pos = g_dsz[s9]++;
          while (pos > 0 && (31 - __builtin_clz(g_diff[s9][pos - 1])) < k) {
            g_diff[s9][pos] = g_diff[s9][pos - 1];
            pos--;
          }
          g_diff[s9][pos] = d;
        }
      }
    }

    FastBasis20 B0;
    if (s9_by_s0[0] & 1) {
      B0.add(g_piv[0]);
      for (int j = 0; j < g_dsz[0]; j++) B0.add(g_diff[0][j]);
    }
    bool ctx_ready = false;
    P25Ctx P;

    int ord[7] = {1, 2, 3, 4, 5, 6, 7};
    sort(ord, ord + 7, [&](int a, int b) { return navail[a] < navail[b]; });
    long long tp_b = st.tp, d3_b = st.d3_tp, r4_b = st.r4, leaf_b = st.lift_leaf, lim_b = st.lift_limit;

    // Partition all W_P (dim <= 4, rank(pi_0(W_P)) == 3) by their unique greedy-first
    // basis (b1, b2, b3) in ord[0..6] among s0 values hit by S_avail cap W_P.
    for (int ii = 0; ii < 7; ii++) {
      int b1 = ord[ii];
      for (int jj = ii + 1; jj < 7; jj++) {
        int b2 = ord[jj];
        int dep12 = b1 ^ b2;
        for (int kk = jj + 1; kk < 7; kk++) {
          int b3 = ord[kk];
          if (b3 == dep12) continue;
          int allowed_mask = 127;
          for (int t = 0; t < kk; t++)
            if (t != ii && t != jj && ord[t] != dep12)
              allowed_mask &= ~(1 << (ord[t] - 1));
          if (!s0_viable[allowed_mask]) continue;

          int b12 = b1 ^ b2, b13 = b1 ^ b3, b23 = b2 ^ b3, b123 = b1 ^ b2 ^ b3;
          bool f13 = !(allowed_mask & (1 << (b13 - 1)));
          bool f23 = !(allowed_mask & (1 << (b23 - 1)));
          bool f123 = !(allowed_mask & (1 << (b123 - 1)));

          for (int i1 = 0; i1 < navail[b1]; i1++) {
            int c1 = avail_c6[b1][i1];
            uint32_t v1 = g_piv[b1 | (c1 << 3)];
            for (int i2 = 0; i2 < navail[b2]; i2++) {
              int c2 = avail_c6[b2][i2];
              int c12 = c1 ^ c2;
              uint32_t v2 = g_piv[b2 | (c2 << 3)];
              for (int i3 = 0; i3 < navail[b3]; i3++) {
                int c3 = avail_c6[b3][i3];
                int c13 = c1 ^ c3, c23 = c2 ^ c3, c123 = c12 ^ c3;
                if (f13 && (s9_by_s0[b13] >> c13 & 1)) continue;
                if (f23 && (s9_by_s0[b23] >> c23 & 1)) continue;
                if (f123 && (s9_by_s0[b123] >> c123 & 1)) continue;

                st.c3++;
                int wmap[8] = {};
                wmap[b1] = c1; wmap[b2] = c2; wmap[b3] = c3;
                wmap[b12] = c12; wmap[b13] = c13; wmap[b23] = c23; wmap[b123] = c123;

                int hit_s0_3 = 0, hit_t3 = 0, add_b3 = B0.rk;
                for (int s = 1; s < 8; s++) {
                  if (s9_by_s0[s] >> wmap[s] & 1) {
                    hit_s0_3 |= 1 << (s - 1);
                    int s9 = s | (wmap[s] << 3);
                    hit_t3 |= g_tmask[s9];
                    add_b3 += 1 + g_dsz[s9];
                  }
                }
                bool t3_ok = type_viable[hit_t3];

                int res_s0[64] = {};
                int res_t[64] = {};
                int res_add[64] = {};
                U seen_r = 0;
                for (int s = 1; s < 8; s++) {
                  U bm = s9_by_s0[s];
                  int ws = wmap[s];
                  int bit = 1 << (s - 1);
                  bool forb_s = !(allowed_mask & bit);
                  while (bm) {
                    int c6 = __builtin_ctzll(bm);
                    bm &= bm - 1;
                    int r = c6 ^ ws;
                    if (!r) continue;
                    if (forb_s) res_s0[r] = -1;
                    else if (res_s0[r] >= 0) {
                      int s9 = s | (c6 << 3);
                      res_s0[r] |= bit;
                      res_t[r] |= g_tmask[s9];
                      res_add[r] += 1 + g_dsz[s9];
                      seen_r |= 1ULL << r;
                    }
                  }
                }
                // Include residuals q0 that appear only at s0 = 0 (Q products).
                if (t3_ok) {
                  U bm = s9_by_s0[0] & ~1ULL;
                  while (bm) {
                    int r = __builtin_ctzll(bm);
                    bm &= bm - 1;
                    if (res_s0[r] >= 0) seen_r |= 1ULL << r;
                  }
                }

                bool do_dim3 = t3_ok && add_b3 >= 20;
                int cand_r[64], ncand = 0;
                U sr = seen_r;
                while (sr) {
                  int r = __builtin_ctzll(sr);
                  sr &= sr - 1;
                  if (res_s0[r] < 0) continue;
                  if (!type_viable[hit_t3 | res_t[r]]) continue;
                  int add0 = (s9_by_s0[0] >> r & 1) ? (1 + g_dsz[r << 3]) : 0;
                  if (add_b3 + res_add[r] + add0 - 1 < 20) continue;
                  cand_r[ncand++] = r;
                }
                if (!do_dim3 && ncand == 0) continue;

                uint32_t v3 = g_piv[b3 | (c3 << 3)];
                uint32_t pv[8] = {};
                pv[b1] = v1; pv[b2] = v2; pv[b3] = v3;
                pv[b12] = v1 ^ v2; pv[b13] = v1 ^ v3; pv[b23] = v2 ^ v3; pv[b123] = v1 ^ v2 ^ v3;

                FastBasis20 B3 = B0;
                for (int s = 1; s < 8; s++) if (hit_s0_3 & (1 << (s - 1))) {
                  int s9 = s | (wmap[s] << 3);
                  B3.add(g_piv[s9] ^ pv[s]);
                  for (int j = 0; j < g_dsz[s9]; j++) B3.add(g_diff[s9][j]);
                }
                if (do_dim3 && B3.rk == 20) {
                  st.tp++;
                  st.d3_tp++;
                  if (!ctx_ready) { P.init(*this, m, f1, f2); ctx_ready = true; }
                  lift_wp(P, wmap, 0, st, fl);
                }
                for (int ri = 0; ri < ncand; ri++) {
                  int r = cand_r[ri];
                  int add0 = (s9_by_s0[0] >> r & 1) ? (1 + g_dsz[r << 3]) : 0;
                  if (B3.rk + res_add[r] + add0 - 1 < 20) continue;
                  FastBasis20 B4 = B3;
                  bool have_vr = false;
                  uint32_t vr = 0;
                  for (int s = 0; s < 8; s++) {
                    int c6 = wmap[s] ^ r;
                    if (!(s9_by_s0[s] >> c6 & 1)) continue;
                    int s9 = s | (c6 << 3);
                    uint32_t x = g_piv[s9] ^ pv[s];
                    if (!have_vr) { vr = x; have_vr = true; }
                    else B4.add(x ^ vr);
                    for (int j = 0; j < g_dsz[s9]; j++) B4.add(g_diff[s9][j]);
                  }
                  if (B4.rk == 20) {
                    st.tp++;
                    if (!ctx_ready) { P.init(*this, m, f1, f2); ctx_ready = true; }
                    lift_wp(P, wmap, r, st, fl);
                  }
                }
              }
            }
          }
        }
      }
    }

    if (st.tp > tp_b) st.masks_tp++;
    if (st.d3_tp > d3_b) st.masks_d3++;
    if (st.r4 > r4_b) st.masks_r4++;
    if (st.lift_leaf > leaf_b) st.masks_leaf++;
    if (st.lift_limit > lim_b) st.masks_limit++;
    if (st.lift_leaf > leaf_b || st.lift_limit > lim_b || st.d3_tp > d3_b)
      st.survivors.push_back(m);
  }
};

static array<U, 7> apply_gl(const array<U, 7>& m, const array<int, 8>& perm) {
  array<U, 7> out{};
  for (int i = 0; i < 7; i++) {
    U x = m[i], y = 0;
    while (x) {
      int e = __builtin_ctzll(x);
      x &= x - 1;
      y |= 1ULL << ((e & ~7) | perm[e & 7]);
    }
    out[i] = y;
  }
  return out;
}

int main(int argc, char** argv) {
  int nthreads = 2, stride = 1, limit = 1000000;
  string p27_path = "../chatgpt-m15-u-vier/ref/p27-remaining.txt";
  Flags fl;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    if (a == "--threads" && i + 1 < argc) nthreads = atoi(argv[++i]);
    else if (a == "--stride" && i + 1 < argc) stride = atoi(argv[++i]);
    else if (a == "--limit" && i + 1 < argc) limit = atoi(argv[++i]);
    else if (a == "--input" && i + 1 < argc) p27_path = argv[++i];
    else if (a == "--verify-b29") fl.verify_b29 = true;
    else if (a == "--false-r4") fl.false_r4 = true;
    else if (a == "--false-direct") fl.false_direct = true;
    else if (a == "--false-sig") fl.false_sig = true;
    else { cerr << "unknown arg: " << a << "\n"; return 2; }
  }

  Case3 C;
  C.init();

  ifstream rin(p27_path);
  if (!rin) { cerr << "cannot open " << p27_path << "\n"; return 2; }
  vector<array<U, 7>> raw_masks;
  {
    array<U, 7> m;
    while (rin >> m[0] >> m[1] >> m[2] >> m[3] >> m[4] >> m[5] >> m[6]) raw_masks.push_back(m);
  }

  // Deliberate counterprobes: run relaxed checks on known tight survivors (must exit 7).
  if (fl.false_r4 || fl.false_direct || fl.false_sig) {
    size_t idx = fl.false_sig ? 353280 : 335984;
    assert(raw_masks.size() > idx);
    Stats st;
    C.run_mask(raw_masks[idx], st, fl);
    string mode = fl.false_sig ? "false_sig" : (fl.false_r4 && fl.false_direct) ? "false_r4_direct" : fl.false_r4 ? "false_r4" : "false_direct";
    cout << mode << " m[" << idx << "] tp=" << st.tp << " r4=" << st.r4
         << " leaf=" << st.lift_leaf << " limit=" << st.lift_limit
         << " out=" << st.lift_out << "\n";
    bool detected = false;
    if (fl.false_sig && st.lift_leaf > 0) detected = true;
    if (fl.false_r4 && !fl.false_direct && st.r4 > 24) detected = true;
    if (fl.false_r4 && fl.false_direct && st.lift_leaf > 0) detected = true;
    if (detected) {
      cout << mode << ": relaxation detected (exit 7)\n";
      return 7;
    }
    cout << mode << ": relaxation NOT detected\n";
    return 0;
  }

  auto t0 = chrono::steady_clock::now();
  vector<array<U, 7>> orbits;
  if (stride == 1) {
    orbits.reserve(160000);
    set<array<U, 7>> seen;
    for (auto& m : raw_masks) {
      array<U, 7> best = m;
      for (int g = 1; g < 168; g++) {
        auto gm = apply_gl(m, C.gl_eta[g]);
        if (gm < best) best = gm;
      }
      if (seen.insert(best).second) orbits.push_back(best);
    }
    cout << "raw_masks " << raw_masks.size() << " gl3_orbits " << orbits.size() << "\n";
  } else {
    for (size_t i = 0; i < raw_masks.size() && (int)orbits.size() < limit; i += stride)
      orbits.push_back(raw_masks[i]);
    cout << "sample_masks " << orbits.size() << " stride " << stride << "\n";
  }
  double t_prep = chrono::duration<double>(chrono::steady_clock::now() - t0).count();

  auto t1 = chrono::steady_clock::now();
  atomic<size_t> next_idx{0};
  vector<Stats> tstats(nthreads);
  vector<thread> threads;
  for (int ti = 0; ti < nthreads; ti++) {
    threads.emplace_back([&, ti]() {
      Stats& st = tstats[ti];
      while (true) {
        size_t i = next_idx.fetch_add(64);
        if (i >= orbits.size()) break;
        size_t end = min(i + 64, orbits.size());
        for (size_t k = i; k < end; k++) C.run_mask(orbits[k], st, fl);
      }
    });
  }
  for (auto& th : threads) th.join();
  Stats tot;
  for (auto& s : tstats) tot.merge(s);
  double t_run = chrono::duration<double>(chrono::steady_clock::now() - t1).count();

  cout << "threads " << nthreads << " prep_sec " << fixed << setprecision(3) << t_prep
       << " run_sec " << t_run << "\n";
  cout << "masks " << tot.masks << " c3 " << tot.c3
       << " masks_tp " << tot.masks_tp << " tp " << tot.tp
       << " masks_d3 " << tot.masks_d3 << " d3_tp " << tot.d3_tp << "\n";
  cout << "masks_r4 " << tot.masks_r4 << " r4 " << tot.r4
       << " lift_out " << tot.lift_out << " lift_leaf " << tot.lift_leaf
       << " lift_limit " << tot.lift_limit << " lift_capI " << tot.lift_capI << "\n";
  cout << "masks_leaf " << tot.masks_leaf << " masks_limit " << tot.masks_limit
       << " max_nodes " << tot.max_nodes << " sum_nodes " << tot.sum_nodes << "\n";
  for (const auto& s : tot.survivors) {
    cout << "SURVIVOR";
    for (int j = 0; j < 7; j++) cout << " " << s[j];
    cout << "\n";
  }
  return (tot.masks_leaf || tot.masks_limit || tot.masks_d3) ? 1 : 0;
}
