// Complete ThetaEnum + Q-form filter + Satz R (with exact Gamma subspace O0^Gamma)
// for the pure-hyperplane theta registers of:
//   - nr 38 (1,2,0), h=6, c=4, B*=28: T=(32,1024,65536), (n,u0,u1)=(2,4,4)  [544 classes]
//   - nr 38 (1,2,0), h=6, c=4, B*=27, triple (26,1,0):
//       T=(8288,1024,65536), (2,4,0)  [3657 classes, brute=20521]
//       T=(8288,1024,65536), (2,4,4)  [3657 classes, brute=20521]
//       T=(96,1024,65536),   (4,2,2)  [2067 classes, brute=252963]
//   - nr 30 (0,2,0), h=6, c=4, B*=28, (27,0,2):
//       T=(32,1024,65536), plane a=1  [544 classes, no-Y conservative bound]
//
// Usage: qm_d2_theta [--false-r4-44] [--false-no-q]
//   Normal mode returns exit code 0.
//   Countercheck modes assert the expected jump and return exit code 7.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;

static inline int par(U x) { return __builtin_parityll(x); }
static inline int dot3(int a, int b) { return __builtin_popcount(a & b) & 1; }
static inline int cross3(int a, int b) {
  int x = 0;
  for (int i = 0; i < 3; i++) {
    int j = (i + 1) % 3, k = (i + 2) % 3;
    x |= ((((a >> j) & 1) & ((b >> k) & 1)) ^ (((a >> k) & 1) & ((b >> j) & 1))) << i;
  }
  return x;
}
static inline int colg(U x, int g) {
  int a = 0;
  for (int i = 0; i < 3; i++) a |= ((x >> (i * 6 + g)) & 1) << i;
  return a;
}

static vector<U> kernel(const vector<U>& eqs, int n) {
  vector<U> piv(n, 0);
  for (U e : eqs) {
    U x = e;
    while (x) {
      int k = 63 - __builtin_clzll(x);
      if (piv[k]) x ^= piv[k];
      else { piv[k] = x; break; }
    }
  }
  for (int k = 0; k < n; k++)
    if (piv[k])
      for (int j = k + 1; j < n; j++)
        if (piv[j] && (piv[j] >> k & 1)) piv[j] ^= piv[k];
  vector<U> res;
  for (int f = 0; f < n; f++)
    if (!piv[f]) {
      U x = 1ULL << f;
      for (int k = 0; k < n; k++)
        if (piv[k] && (piv[k] >> f & 1)) x |= 1ULL << k;
      res.push_back(x);
    }
  return res;
}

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
  bool has(U x) const {
    while (x) {
      int k = 63 - __builtin_clzll(x);
      if (!b[k]) return false;
      x ^= b[k];
    }
    return true;
  }
};

static bool solveAffine(const vector<U>& rows, const vector<int>& rhs, int n, U& sol) {
  const U vars = (1ULL << n) - 1;
  vector<U> piv(n, 0);
  for (size_t i = 0; i < rows.size(); i++) {
    U x = rows[i] | ((U)rhs[i] << n);
    while (x & vars) {
      int k = 63 - __builtin_clzll(x & vars);
      if (piv[k]) x ^= piv[k];
      else { piv[k] = x; break; }
    }
    if (!(x & vars) && x) return false;
  }
  sol = 0;
  for (int k = 0; k < n; k++)
    if (piv[k]) {
      int v = (piv[k] >> n) & 1;
      v ^= par(piv[k] & sol & ((1ULL << k) - 1));
      if (v) sol |= 1ULL << k;
    }
  return true;
}

struct Big { U w[4]; };
static inline void bx(Big& a, const Big& b) { for (int i = 0; i < 4; i++) a.w[i] ^= b.w[i]; }
static inline int blead(const Big& x) {
  for (int i = 3; i >= 0; i--)
    if (x.w[i]) return i * 64 + 63 - __builtin_clzll(x.w[i]);
  return -1;
}
struct BigBasis {
  Big b[216];
  bool h[216];
  int rk = 0;
  BigBasis() { memset(h, 0, sizeof h); }
  bool add(Big x) {
    int k;
    while ((k = blead(x)) >= 0) {
      if (h[k]) bx(x, b[k]);
      else { b[k] = x; h[k] = 1; rk++; return true; }
    }
    return false;
  }
};

static Big tensor(int a0, int a1, U b0, U b1) {
  Big r{{0, 0, 0, 0}};
  int a[2] = {a0, a1};
  U b[2] = {b0, b1};
  for (int j = 0; j < 2; j++)
    for (int i = 0; i < 3; i++)
      if (a[j] >> i & 1)
        for (int jj = 0; jj < 2; jj++)
          for (int q = 0; q < 18; q++)
            if (b[jj] >> q & 1) {
              int pos = (j * 3 + i) * 36 + jj * 18 + q;
              r.w[pos >> 6] ^= 1ULL << (pos & 63);
            }
  return r;
}

static Big epsOf(int a0, int a1, U b0, U b1) {
  Big r{{0, 0, 0, 0}};
  int v0[3] = {1, 0, 1}, v1[3] = {0, 1, 1};
  for (int c = 0; c < 3; c++) {
    int l = (v0[c] ? a0 : 0) ^ (v1[c] ? a1 : 0);
    U rb = (v1[c] ? b0 : 0) ^ (v0[c] ? b1 : 0);
    if (l && rb)
      for (int i = 0; i < 3; i++)
        if (l >> i & 1)
          for (int q = 0; q < 18; q++)
            if (rb >> q & 1) {
              int pos = c * 54 + i * 18 + q;
              r.w[pos >> 6] ^= 1ULL << (pos & 63);
            }
  }
  return r;
}

static U sigmaOf(const Big& e) {
  U m54 = (1ULL << 54) - 1;
  return (e.w[0] & m54) ^ (((e.w[0] >> 54) | (e.w[1] << 10)) & m54) ^
         (((e.w[1] >> 44) | (e.w[2] << 20)) & m54);
}

static U tauOf(const Big& t) {
  U m18 = (1ULL << 18) - 1, w = 0;
  for (int i = 0; i < 3; i++) {
    int pos = 36 * i, wi = pos >> 6, sh = pos & 63;
    U v = (t.w[wi] >> sh);
    if (sh + 18 > 64) v |= (t.w[wi + 1] << (64 - sh));
    w |= (v & m18) << (18 * i);
  }
  return w;
}

static const int MONO[6][2] = {{0, 0}, {1, 1}, {2, 2}, {0, 1}, {0, 2}, {1, 2}};
static U upperLift(U q) {
  U F = 0;
  for (int k = 0; k < 6; k++)
    F |= ((q >> (6 * k)) & 63ULL) << ((MONO[k][0] * 3 + MONO[k][1]) * 6);
  return F;
}
static inline U bilinRow(U Phi, int a) {
  U m = 0;
  for (int i = 0; i < 3; i++)
    if (a >> i & 1) m ^= (Phi >> (18 * i)) & 0x3FFFFULL;
  return m;
}
static inline int psiOf(U Phi, int a0, int a1, U b0, U b1) {
  U r0 = bilinRow(Phi, a0), r1 = bilinRow(Phi, a1);
  return par(r0 & b1) | ((par(r0 & b0) ^ par(r1 & b1)) << 1) | (par(r1 & b0) << 2);
}

struct EpsTau {
  Big eb[162];
  U tb[162];
  bool eh[162];
  SmallBasis w_piv;
  vector<Big> e_vecs;
  EpsTau() { memset(eh, 0, sizeof eh); }
  void add(Big e, Big prod) {
    U t = tauOf(prod);
    int k;
    while ((k = blead(e)) >= 0) {
      if (eh[k]) { bx(e, eb[k]); t ^= tb[k]; }
      else { eb[k] = e; tb[k] = t; eh[k] = 1; return; }
    }
    if (t) w_piv.add(t);
  }
  void finalize() {
    e_vecs.clear();
    for (int k = 0; k < 162; k++)
      if (eh[k]) e_vecs.push_back(eb[k]);
  }
};

static int computeS0(const vector<Big>& e_vecs, const vector<U>& p_ker_54) {
  BigBasis p3;
  for (int c = 0; c < 3; c++)
    for (U v : p_ker_54) {
      Big r{{0, 0, 0, 0}};
      int pos = 54 * c;
      r.w[pos >> 6] |= (v << (pos & 63));
      if ((pos & 63) + 54 > 64) r.w[(pos >> 6) + 1] |= (v >> (64 - (pos & 63)));
      p3.add(r);
    }
  struct Row { Big red; U sig; };
  Row piv[162];
  bool ph[162];
  memset(ph, 0, sizeof ph);
  SmallBasis s0;
  for (const Big& e : e_vecs) {
    Big r = e;
    for (int k = 161; k >= 0; k--)
      if (p3.h[k] && (r.w[k >> 6] >> (k & 63) & 1)) bx(r, p3.b[k]);
    U sg = sigmaOf(e);
    int k;
    while ((k = blead(r)) >= 0) {
      if (ph[k]) { bx(r, piv[k].red); sg ^= piv[k].sig; }
      else { piv[k] = {r, sg}; ph[k] = 1; break; }
    }
    if (k < 0) s0.add(sg);
  }
  return s0.rk;
}

static inline bool isMultipleOfKap(int ps, int kap) {
  if (ps == 0) return true;
  if (kap == 1) return (ps == 1 || ps == 2 || ps == 3);
  if (kap == 2) return (ps == 2 || ps == 4 || ps == 6);
  return (ps == 3 || ps == 6 || ps == 5);
}

struct Cand { int t[8]; long long orb; };

static vector<Cand> enumTheta(const int Tp[8][3], const vector<int>& cst_v,
                              const vector<int>& ts_v, int expected_pdim) {
  vector<int> extraGen[8];
  for (int pt = 1; pt < 8; pt++) {
    SmallBasis b;
    for (int k = 0; k < 3; k++) b.add(Tp[pt][k]);
    for (int g : ts_v)
      if (b.add(1ULL << g)) extraGen[pt].push_back(1 << g);
  }
  int d = cst_v.size();
  vector<Cand> cands;
  for (int k = 1; k <= d && k <= 6; k++) {
    for (int S = 1; S < 128; S++) {
      if (__builtin_popcount(S) != k + 1) continue;
      vector<int> pts;
      for (int i = 0; i < 7; i++) if (S >> i & 1) pts.push_back(i + 1);
      vector<int> hs;
      int s = 0;
      for (int i = 0; i < k; i++) { hs.push_back(1 << cst_v[i]); s ^= (1 << cst_v[i]); }
      hs.push_back(s);
      long long orb = 1;
      for (int i = 0; i < k; i++) orb *= ((1LL << d) - (1LL << i));
      int nopt = 1;
      vector<int> sz;
      for (int pt : pts) { sz.push_back(1 << extraGen[pt].size()); nopt *= sz.back(); }
      for (int code = 0; code < nopt; code++) {
        Cand c;
        memset(c.t, 0, sizeof c.t);
        c.orb = orb;
        int r = code;
        for (size_t i = 0; i < pts.size(); i++) {
          int e = r % sz[i]; r /= sz[i];
          int ex = 0;
          for (size_t t = 0; t < extraGen[pts[i]].size(); t++)
            if (e >> t & 1) ex ^= extraGen[pts[i]][t];
          c.t[pts[i]] = hs[i] ^ ex;
        }
        cands.push_back(c);
      }
    }
  }
  for (int pt = 1; pt < 8; pt++)
    for (int e = 1; e < (1 << extraGen[pt].size()); e++) {
      Cand c;
      memset(c.t, 0, sizeof c.t);
      c.orb = 1;
      int ex = 0;
      for (size_t t = 0; t < extraGen[pt].size(); t++)
        if (e >> t & 1) ex ^= extraGen[pt][t];
      c.t[pt] = ex;
      cands.push_back(c);
    }
  // Check pureDim == expected_pdim on every representative
  for (const Cand& c : cands) {
    int tot = 0;
    vector<U> all;
    for (int pt = 1; pt < 8; pt++) {
      vector<U> rows;
      for (int k = 0; k < 3; k++) rows.push_back(Tp[pt][k]);
      rows.push_back(c.t[pt]);
      tot += (int)kernel(rows, 6).size();
      for (U r : rows) all.push_back(r);
    }
    int pd = tot - (int)kernel(all, 6).size();
    assert(pd == expected_pdim);
  }
  return cands;
}

static void runU1B28(int thr, bool noQ) {
  U T[3] = {32, 1024, 65536};
  int n_y = 2, u0 = 4, u1 = 4, p4 = 2, p5 = 1;
  vector<U> X = kernel({T[0], T[1], T[2]}, 18);
  assert(X.size() == 15);
  vector<Big> targets;
  for (int pp = 0; pp < 3; pp++)
    for (U y : X) {
      Big t = tensor(1 << pp, 0, y, 0);
      bx(t, tensor(0, 1 << pp, 0, y));
      targets.push_back(t);
    }
  int Tp[8][3];
  vector<int> Lp[8];
  for (int pt = 1; pt < 8; pt++) {
    vector<U> rows;
    for (int k = 0; k < 3; k++) {
      int z = 0;
      for (int i = 0; i < 3; i++) if (pt >> i & 1) z ^= (T[k] >> (6 * i)) & 63;
      Tp[pt][k] = z; rows.push_back(z);
    }
    for (U x : kernel(rows, 6)) Lp[pt].push_back((int)x);
  }
  auto cands = enumTheta(Tp, {0, 1, 2, 3}, {4, 5}, 27);
  long long osum = 0;
  for (auto& c : cands) osum += c.orb;

  struct Y0Item { int a0, a1; U b0, b1; Big prod; };
  vector<Y0Item> y0_items;
  for (int p = 1; p < 8; p++)
    for (int eta : Lp[p]) {
      U b = 0;
      for (int i = 0; i < 3; i++) if (p >> i & 1) b |= ((U)eta << (6 * i));
      y0_items.push_back({p, 0, b, 0, tensor(p, 0, b, 0)});
      y0_items.push_back({p, 0, 0, b, tensor(p, 0, 0, b)});
      y0_items.push_back({0, p, b, 0, tensor(0, p, b, 0)});
      y0_items.push_back({0, p, 0, b, tensor(0, p, 0, b)});
    }
  struct OItem { int a0, a1, rb; U b0, b1; Big prod, eps; };
  struct OType { int a0, a1; vector<OItem> items; };
  vector<OType> otypes;
  struct YItem { int a0, a1, pY, kap; U b0, b1; Big prod, eps; };
  vector<YItem> yn_items;
  for (int A = 1; A < 64; A++) {
    int a0 = A & 7, a1 = A >> 3, N = cross3(a0, a1);
    bool is_y = (N == 0);
    int pY = a0 ? a0 : a1, kap = (a0 ? 1 : 0) | (a1 ? 2 : 0);
    vector<U> eqs;
    for (int k = 0; k < 3; k++) { eqs.push_back(T[k]); eqs.push_back(T[k] << 18); }
    if (is_y) { U e = 0; for (int l = 0; l < 3; l++) if (pY >> l & 1) e |= 1ULL << (36 + l); eqs.push_back(e); }
    for (int g = 0; g < 6; g++) {
      int pg = g < 4 ? 0 : (g == 4 ? p4 : p5);
      for (int m = 0; m < 3; m++)
        for (int l = 0; l < 3; l++) {
          U e = 0;
          for (int qv = 0; qv < 36; qv++) {
            U b0 = qv < 18 ? (1ULL << qv) : 0, b1 = qv >= 18 ? (1ULL << (qv - 18)) : 0;
            int y0 = colg(b0, g), y1 = colg(b1, g);
            int w = m == 0 ? cross3(a0, y1) : (m == 1 ? (cross3(a0, y0) ^ cross3(a1, y1)) : cross3(a1, y0));
            if (w >> l & 1) e |= 1ULL << qv;
          }
          if (pg) {
            if (!is_y) {
              if (N >> l & 1) {
                if (m == 0 && (pg & 1)) e |= 1ULL << 36;
                if (m == 1) { if (pg & 2) e |= 1ULL << 36; if (pg & 1) e |= 1ULL << 37; }
                if (m == 2 && (pg & 2)) e |= 1ULL << 37;
              }
            } else {
              bool cp = (m == 0 && (pg & 1) && (kap & 1)) ||
                        (m == 1 && (((pg & 1) && (kap & 2)) ^ ((pg & 2) && (kap & 1)))) ||
                        (m == 2 && (pg & 2) && (kap & 2));
              if (cp) e |= 1ULL << (36 + l);
            }
          }
          if (e) eqs.push_back(e);
        }
    }
    if (!is_y) {
      for (int a = 1; a < 8; a++) {
        if (dot3(a, n_y)) continue;
        U e0 = (dot3(a, N) ? (1ULL << 36) : 0) | (dot3(a, u0) ? (1ULL << 38) : 0);
        U e1 = (dot3(a, N) ? (1ULL << 37) : 0) | (dot3(a, u1) ? (1ULL << 38) : 0);
        if (e0) eqs.push_back(e0);
        if (e1) eqs.push_back(e1);
      }
      OType ot; ot.a0 = a0; ot.a1 = a1;
      for (U v : kernel(eqs, 39)) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        int rb = (v >> 38) & 1;
        if (b0 || b1) ot.items.push_back({a0, a1, rb, b0, b1, tensor(a0, a1, b0, b1), epsOf(a0, a1, b0, b1)});
      }
      if (!ot.items.empty()) otypes.push_back(ot);
    } else if (!dot3(pY, n_y)) {
      vector<U> eq1 = eqs;
      for (int l = 0; l < 3; l++) eq1.push_back((1ULL << (36 + l)) | (n_y >> l & 1 ? (1ULL << 39) : 0));
      for (U v : kernel(eq1, 40))
        if (v >> 39 & 1) {
          U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
          if (b0 || b1) yn_items.push_back({a0, a1, pY, kap, b0, b1, tensor(a0, a1, b0, b1), epsOf(a0, a1, b0, b1)});
        }
    }
  }
  int c0 = 2;
  U g4_f = 0, g5_f = 0;
  for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
      if (dot3(c0, cross3(1 << i, 1 << j))) {
        g4_f |= 1ULL << (18 * i + 6 * j + 4);
        g5_f |= 1ULL << (18 * i + 6 * j + 5);
      }

  // Note: for single (27,0,1), P_pair = P_ker (dim 27) is a pure hyperplane of P* (dim 28).
  // For triple (26,1,0), P_pair (dim 26) is a hyperplane of P_0 = P_ker (dim 27); we test
  // the conservative superset P_ker (allowing any shift of Y_n by p_5 x L_5, exact for all kap in {1,2,3}).
  int q_pass = 0, r4_single = 0, r4_triple = 0;
  map<int, int> hist_s, hist_t;
  for (size_t ci = 0; ci < cands.size(); ci++) {
    const Cand& c = cands[ci];
    U q;
    vector<U> rows;
    vector<int> rhs;
    for (int pt = 1; pt < 8; pt++)
      for (int eta : Lp[pt]) {
        U row = 0;
        for (int k = 0; k < 6; k++)
          if ((pt >> MONO[k][0] & 1) && (pt >> MONO[k][1] & 1)) row ^= (U)eta << (6 * k);
        rows.push_back(row);
        rhs.push_back(par((U)(eta & c.t[pt])));
      }
    assert(solveAffine(rows, rhs, 36, q));
    U Phi0 = upperLift(q);

    SmallBasis pker;
    vector<U> pker_list;
    {
      U piv54 = 0; bool hp = false;
      for (int p = 1; p < 8; p++)
        for (int eta : Lp[p]) {
          U b = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) b |= ((U)eta << (6 * i));
          U w = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) w |= (b << (18 * i));
          if (par(bilinRow(Phi0, p) & b)) {
            if (hp) { w ^= piv54; if (pker.add(w)) pker_list.push_back(w); }
            else { piv54 = w; hp = true; }
          } else { if (pker.add(w)) pker_list.push_back(w); }
        }
    }
    assert(pker.rk == 27);

    BigBasis y0_ker;
    for (int blk = 0; blk < 4; blk++) {
      Big vp_t; bool vp_h = false;
      for (auto& yi : y0_items) {
        if (((yi.a1 ? 2 : 0) | (yi.b1 ? 1 : 0)) != blk) continue;
        int a = yi.a0 ? yi.a0 : yi.a1; U b = yi.b0 ? yi.b0 : yi.b1;
        Big cur = yi.prod;
        if (par(bilinRow(Phi0, a) & b)) {
          if (vp_h) { bx(cur, vp_t); y0_ker.add(cur); }
          else { vp_t = cur; vp_h = true; }
        } else y0_ker.add(cur);
      }
    }
    assert(y0_ker.rk == 108);

    BigBasis p3;
    for (int cc = 0; cc < 3; cc++)
      for (U v : pker_list) {
        Big r{{0, 0, 0, 0}}; int pos = 54 * cc;
        r.w[pos >> 6] |= (v << (pos & 63));
        if ((pos & 63) + 54 > 64) r.w[(pos >> 6) + 1] |= (v >> (64 - (pos & 63)));
        p3.add(r);
      }

    bool ok_q = false;
    int best_s = 0, best_t = 0;
    for (int ab = 0; ab < 4; ab++) {
      U Phi = Phi0 ^ (ab & 1 ? g4_f : 0) ^ (ab & 2 ? g5_f : 0);
      // Include yn_items whose psi is achievable after adding p_5 x L_5 (always if c.t[5]!=0 and multiple of kap)
      BigBasis y_ab = y0_ker;
      int yn_ok = 0;
      for (auto& yn : yn_items) {
        int ps = psiOf(Phi, yn.a0, yn.a1, yn.b0, yn.b1);
        bool ok = noQ || (ps == 0) || (c.t[5] != 0 && isMultipleOfKap(ps, yn.kap));
        if (ok) { y_ab.add(yn.prod); yn_ok++; }
      }
      if (!noQ && yn_ok == 0) continue;

      vector<vector<tuple<int, int, Big, Big>>> osig(otypes.size());
      for (size_t oi = 0; oi < otypes.size(); oi++)
        for (auto& it : otypes[oi].items)
          osig[oi].push_back({it.rb, noQ ? 0 : psiOf(Phi, it.a0, it.a1, it.b0, it.b1), it.prod, it.eps});

      for (int qr = 0; qr < (noQ ? 1 : 8); qr++) {
        BigBasis piv = y_ab;
        for (auto& lst : osig) {
          int vp_x[3] = {0, 0, 0}; Big vp_t[3]; bool vp_h[3] = {0, 0, 0};
          for (auto& [rb, ps, pr, ep] : lst) {
            int x = noQ ? 0 : (ps ^ (rb ? qr : 0)); Big cur = pr;
            while (x) {
              int b = 31 - __builtin_clz(x);
              if (vp_h[b]) { x ^= vp_x[b]; bx(cur, vp_t[b]); }
              else { vp_x[b] = x; vp_t[b] = cur; vp_h[b] = 1; break; }
            }
            if (!x) piv.add(cur);
          }
        }
        int miss = 0;
        for (auto& tg : targets) if (piv.add(tg)) miss++;
        if (miss != 0) continue;
        ok_q = true;

        EpsTau et;
        bool has_ref = false; Big ref_pr, ref_ep;
        for (auto& lst : osig) {
          int vp_x[3] = {0, 0, 0}; Big vp_pr[3], vp_ep[3]; bool vp_h[3] = {0, 0, 0}; int vp_r[3] = {0, 0, 0};
          for (auto& [rb, ps, pr, ep] : lst) {
            int x = noQ ? 0 : (ps ^ (rb ? qr : 0)); Big cp = pr, ce = ep; int cr = rb;
            while (x) {
              int b = 31 - __builtin_clz(x);
              if (vp_h[b]) { x ^= vp_x[b]; bx(cp, vp_pr[b]); bx(ce, vp_ep[b]); cr ^= vp_r[b]; }
              else { vp_x[b] = x; vp_pr[b] = cp; vp_ep[b] = ce; vp_r[b] = cr; vp_h[b] = 1; break; }
            }
            if (!x) {
              if (cr) {
                if (!has_ref) { ref_pr = cp; ref_ep = ce; has_ref = true; }
                else { bx(cp, ref_pr); bx(ce, ref_ep); et.add(ce, cp); }
              } else et.add(ce, cp);
            }
          }
        }
        et.finalize();
        SmallBasis dmax = pker;
        for (int k = 0; k < 54; k++) if (et.w_piv.b[k]) dmax.add(et.w_piv.b[k]);
        int S0 = computeS0(et.e_vecs, pker_list);
        // Check yn_items (exact) for single: +1 always if c.t[5]!=0 (since p_5 x L_5 can adjust eps),
        // or only if yn.eps in et.e_vecs / pker^3 when c.t[5]==0.
        int add_s = 1;
        if (!noQ && c.t[5] == 0) {
          BigBasis qe;
          for (auto& e : et.e_vecs) {
            Big r = e; for (int kk = 161; kk >= 0; kk--) if (p3.h[kk] && (r.w[kk >> 6] >> (kk & 63) & 1)) bx(r, p3.b[kk]);
            qe.add(r);
          }
          add_s = 0;
          for (auto& yn : yn_items)
            if (psiOf(Phi, yn.a0, yn.a1, yn.b0, yn.b1) == 0) {
              Big r = yn.eps; for (int kk = 161; kk >= 0; kk--) if (p3.h[kk] && (r.w[kk >> 6] >> (kk & 63) & 1)) bx(r, p3.b[kk]);
              BigBasis tmp = qe;
              if (!tmp.add(r)) { add_s = 1; break; }
            }
        }
        int bs = dmax.rk + S0 + add_s;
        int bt = dmax.rk + S0 + (yn_ok >= 3 ? 2 : 0);
        if (bs > best_s) best_s = bs;
        if (bt > best_t) best_t = bt;
      }
    }
    if (ok_q) {
      q_pass++;
      hist_s[best_s]++;
      hist_t[best_t]++;
      if (best_s >= thr) r4_single++;
      if (best_t >= thr) r4_triple++;
    }
  }
  printf("THETA_NR38_B28 T=(32,1024,65536) (2,4,4) thr=%d noQ=%d cands=%zu orb_sum=%lld q_pass=%d r4_single=%d r4_triple=%d\n",
         thr, (int)noQ, cands.size(), osum, q_pass, r4_single, r4_triple);
  printf("  HIST_SINGLE"); for (auto& [k, v] : hist_s) printf(" %d:%d", k, v); printf("\n");
  printf("  HIST_TRIPLE"); for (auto& [k, v] : hist_t) printf(" %d:%d", k, v); printf("\n");
}

static int runU1B27Triple(U T0, int n_y, int u0, int u1, const vector<int>& cst_v,
                          const vector<int>& ts_v, int thr, bool noQ) {
  U T[3] = {T0, 1024, 65536};
  int p4 = 2, p5 = 1;
  vector<U> X = kernel({T[0], T[1], T[2]}, 18);
  assert(X.size() == 15);
  vector<Big> targets;
  for (int pp = 0; pp < 3; pp++)
    for (U y : X) {
      Big t = tensor(1 << pp, 0, y, 0);
      bx(t, tensor(0, 1 << pp, 0, y));
      targets.push_back(t);
    }
  int Tp[8][3];
  vector<int> Lp[8];
  for (int pt = 1; pt < 8; pt++) {
    vector<U> rows;
    for (int k = 0; k < 3; k++) {
      int z = 0;
      for (int i = 0; i < 3; i++) if (pt >> i & 1) z ^= (T[k] >> (6 * i)) & 63;
      Tp[pt][k] = z; rows.push_back(z);
    }
    for (U x : kernel(rows, 6)) Lp[pt].push_back((int)x);
  }
  SmallBasis at;
  for (int i = 0; i < 3; i++) for (int k = 0; k < 3; k++) at.add(T[k] << (18 * i));
  SmallBasis mod_alt = at;
  for (int c : {1, 2, 4}) for (int g0 = 0; g0 < 6; g0++) {
    U phi = 0;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++)
      if (dot3(c, cross3(1 << i, 1 << j))) phi |= 1ULL << (18 * i + 6 * j + g0);
    mod_alt.add(phi);
  }
  assert(mod_alt.rk - 9 == 17);
  SmallBasis pstar_b;
  for (int p = 1; p < 8; p++) for (int eta : Lp[p]) {
    U b = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) b |= ((U)eta << (6 * i));
    U w = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) w |= (b << (18 * i));
    pstar_b.add(w);
  }
  assert(pstar_b.rk == 27);
  vector<U> pstar_rows;
  for (int k = 0; k < 54; k++) if (pstar_b.b[k]) pstar_rows.push_back(pstar_b.b[k]);
  U phi0 = 0;
  for (U f : kernel(pstar_rows, 54))
    if (mod_alt.add(f)) { assert(!phi0); phi0 = f; }
  assert(phi0);

  auto cands = enumTheta(Tp, cst_v, ts_v, 26);
  long long osum = 0;
  for (auto& c : cands) osum += c.orb;

  struct Y0Item { int a0, a1; U b0, b1; Big prod; };
  vector<Y0Item> y0_items;
  for (int p = 1; p < 8; p++) for (int eta : Lp[p]) {
    U b = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) b |= ((U)eta << (6 * i));
    y0_items.push_back({p, 0, b, 0, tensor(p, 0, b, 0)});
    y0_items.push_back({p, 0, 0, b, tensor(p, 0, 0, b)});
    y0_items.push_back({0, p, b, 0, tensor(0, p, b, 0)});
    y0_items.push_back({0, p, 0, b, tensor(0, p, 0, b)});
  }
  struct OItem { int a0, a1, rb; U b0, b1; Big prod, eps; };
  struct OType { int a0, a1; vector<OItem> items; };
  vector<OType> otypes;
  vector<Big> yn_prods;
  for (int A = 1; A < 64; A++) {
    int a0 = A & 7, a1 = A >> 3, N = cross3(a0, a1);
    bool is_y = (N == 0); int pY = a0 ? a0 : a1, kap = (a0 ? 1 : 0) | (a1 ? 2 : 0);
    vector<U> eqs;
    for (int k = 0; k < 3; k++) { eqs.push_back(T[k]); eqs.push_back(T[k] << 18); }
    if (is_y) { U e = 0; for (int l = 0; l < 3; l++) if (pY >> l & 1) e |= 1ULL << (36 + l); eqs.push_back(e); }
    for (int g = 0; g < 6; g++) {
      int pg = g < 4 ? 0 : (g == 4 ? p4 : p5);
      for (int m = 0; m < 3; m++) for (int l = 0; l < 3; l++) {
        U e = 0;
        for (int qv = 0; qv < 36; qv++) {
          U b0 = qv < 18 ? (1ULL << qv) : 0, b1 = qv >= 18 ? (1ULL << (qv - 18)) : 0;
          int y0 = colg(b0, g), y1 = colg(b1, g);
          int w = m == 0 ? cross3(a0, y1) : (m == 1 ? (cross3(a0, y0) ^ cross3(a1, y1)) : cross3(a1, y0));
          if (w >> l & 1) e |= 1ULL << qv;
        }
        if (pg) {
          if (!is_y) {
            if (N >> l & 1) {
              if (m == 0 && (pg & 1)) e |= 1ULL << 36;
              if (m == 1) { if (pg & 2) e |= 1ULL << 36; if (pg & 1) e |= 1ULL << 37; }
              if (m == 2 && (pg & 2)) e |= 1ULL << 37;
            }
          } else {
            bool cp = (m == 0 && (pg & 1) && (kap & 1)) ||
                      (m == 1 && (((pg & 1) && (kap & 2)) ^ ((pg & 2) && (kap & 1)))) ||
                      (m == 2 && (pg & 2) && (kap & 2));
            if (cp) e |= 1ULL << (36 + l);
          }
        }
        if (e) eqs.push_back(e);
      }
    }
    if (!is_y) {
      for (int a = 1; a < 8; a++) {
        if (dot3(a, n_y)) continue;
        U e0 = (dot3(a, N) ? (1ULL << 36) : 0) | (dot3(a, u0) ? (1ULL << 38) : 0);
        U e1 = (dot3(a, N) ? (1ULL << 37) : 0) | (dot3(a, u1) ? (1ULL << 38) : 0);
        if (e0) eqs.push_back(e0);
        if (e1) eqs.push_back(e1);
      }
      OType ot; ot.a0 = a0; ot.a1 = a1;
      for (U v : kernel(eqs, 39)) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        int rb = (v >> 38) & 1;
        if (b0 || b1) ot.items.push_back({a0, a1, rb, b0, b1, tensor(a0, a1, b0, b1), epsOf(a0, a1, b0, b1)});
      }
      if (!ot.items.empty()) otypes.push_back(ot);
    } else if (!dot3(pY, n_y)) {
      vector<U> eq1 = eqs;
      for (int l = 0; l < 3; l++) eq1.push_back((1ULL << (36 + l)) | (n_y >> l & 1 ? (1ULL << 39) : 0));
      for (U v : kernel(eq1, 40))
        if (v >> 39 & 1) {
          U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
          if (b0 || b1) yn_prods.push_back(tensor(a0, a1, b0, b1));
        }
    }
  }
  int c0 = (n_y & 1) ? 1 : ((n_y & 2) ? 2 : 4);
  U g4_f = 0, g5_f = 0;
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++)
    if (dot3(c0, cross3(1 << i, 1 << j))) {
      g4_f |= 1ULL << (18 * i + 6 * j + 4);
      g5_f |= 1ULL << (18 * i + 6 * j + 5);
    }

  int q_pass = 0, r4_pass = 0;
  for (size_t ci = 0; ci < cands.size(); ci++) {
    const Cand& c = cands[ci];
    U q; vector<U> rows; vector<int> rhs;
    for (int pt = 1; pt < 8; pt++) for (int eta : Lp[pt]) {
      U row = 0; for (int k = 0; k < 6; k++) if ((pt >> MONO[k][0] & 1) && (pt >> MONO[k][1] & 1)) row ^= (U)eta << (6 * k);
      rows.push_back(row); rhs.push_back(par((U)(eta & c.t[pt])));
    }
    assert(solveAffine(rows, rhs, 36, q));
    U Phi_th = upperLift(q);

    SmallBasis pker; vector<U> pker_list;
    {
      U piv54 = 0; bool hp = false;
      for (int p = 1; p < 8; p++) for (int eta : Lp[p]) {
        U b = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) b |= ((U)eta << (6 * i));
        U w = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) w |= (b << (18 * i));
        if (par(bilinRow(Phi_th, p) & b)) {
          if (hp) { w ^= piv54; if (pker.add(w)) pker_list.push_back(w); }
          else { piv54 = w; hp = true; }
        } else { if (pker.add(w)) pker_list.push_back(w); }
      }
    }
    assert(pker.rk == 26);

    BigBasis y0_ker;
    for (int blk = 0; blk < 4; blk++) {
      Big vp_t; bool vp_h = false;
      for (auto& yi : y0_items) {
        if (((yi.a1 ? 2 : 0) | (yi.b1 ? 1 : 0)) != blk) continue;
        int a = yi.a0 ? yi.a0 : yi.a1; U b = yi.b0 ? yi.b0 : yi.b1;
        Big cur = yi.prod;
        if (par(bilinRow(Phi_th, a) & b)) {
          if (vp_h) { bx(cur, vp_t); y0_ker.add(cur); }
          else { vp_t = cur; vp_h = true; }
        } else y0_ker.add(cur);
      }
    }
    assert(y0_ker.rk == 104);
    BigBasis y_base = y0_ker;
    for (auto& pr : yn_prods) y_base.add(pr);

    bool ok_q = false, ok_r4 = false;
    for (int alp = 0; alp < 2; alp++) {
      U Pb = Phi_th ^ (alp ? phi0 : 0);
      for (int ab = 0; ab < 4; ab++) {
        U Phi = Pb ^ (ab & 1 ? g4_f : 0) ^ (ab & 2 ? g5_f : 0);
        vector<vector<tuple<int, int, Big, Big>>> osig(otypes.size());
        for (size_t oi = 0; oi < otypes.size(); oi++)
          for (auto& it : otypes[oi].items)
            osig[oi].push_back({it.rb, noQ ? 0 : psiOf(Phi, it.a0, it.a1, it.b0, it.b1), it.prod, it.eps});
        for (int qr = 0; qr < (noQ ? 1 : 8); qr++) {
          BigBasis piv = y_base;
          for (auto& lst : osig) {
            int vp_x[3] = {0, 0, 0}; Big vp_t[3]; bool vp_h[3] = {0, 0, 0};
            for (auto& [rb, ps, pr, ep] : lst) {
              int x = noQ ? 0 : (ps ^ (rb ? qr : 0)); Big cur = pr;
              while (x) { int b = 31 - __builtin_clz(x); if (vp_h[b]) { x ^= vp_x[b]; bx(cur, vp_t[b]); } else { vp_x[b] = x; vp_t[b] = cur; vp_h[b] = 1; break; } }
              if (!x) piv.add(cur);
            }
          }
          int miss = 0; for (auto& tg : targets) if (piv.add(tg)) miss++;
          if (miss != 0) continue;
          ok_q = true;

          EpsTau et; bool has_ref = false; Big ref_pr, ref_ep;
          for (auto& lst : osig) {
            int vp_x[3] = {0, 0, 0}; Big vp_pr[3], vp_ep[3]; bool vp_h[3] = {0, 0, 0}; int vp_r[3] = {0, 0, 0};
            for (auto& [rb, ps, pr, ep] : lst) {
              int x = noQ ? 0 : (ps ^ (rb ? qr : 0)); Big cp = pr, ce = ep; int cr = rb;
              while (x) { int b = 31 - __builtin_clz(x); if (vp_h[b]) { x ^= vp_x[b]; bx(cp, vp_pr[b]); bx(ce, vp_ep[b]); cr ^= vp_r[b]; } else { vp_x[b] = x; vp_pr[b] = cp; vp_ep[b] = ce; vp_r[b] = cr; vp_h[b] = 1; break; } }
              if (!x) {
                if (cr) {
                  if (!has_ref) { ref_pr = cp; ref_ep = ce; has_ref = true; }
                  else { bx(cp, ref_pr); bx(ce, ref_ep); et.add(ce, cp); }
                } else et.add(ce, cp);
              }
            }
          }
          et.finalize();
          // For triple (26,1,0): Y0_tau <= P* (dim 27), P_pair = pker (dim 26).
          // S0 = dim(Sigma(e0 cap pker^3)), add = 28 - 26 = 2.
          SmallBasis dmax = pstar_b;
          for (int k = 0; k < 54; k++) if (et.w_piv.b[k]) dmax.add(et.w_piv.b[k]);
          int S0 = computeS0(et.e_vecs, pker_list);
          if (dmax.rk + S0 + 2 >= thr) { ok_r4 = true; break; }
        }
        if (ok_r4) break;
      }
      if (ok_r4) break;
    }
    if (ok_q) q_pass++;
    if (ok_r4) r4_pass++;
  }
  printf("THETA_NR38_B27_TRIPLE T=(%llu,1024,65536) (%d,%d,%d) thr=%d noQ=%d cands=%zu orb_sum=%lld q_pass=%d r4_triple=%d\n",
         (unsigned long long)T0, n_y, u0, u1, thr, (int)noQ, cands.size(), osum, q_pass, r4_pass);
  return r4_pass;
}

static void runU0B28() {
  U T[3] = {32, 1024, 65536};
  int a_pl = 1, p4 = 2, p5 = 1;
  vector<U> X = kernel({T[0], T[1], T[2]}, 18);
  vector<Big> targets;
  for (int pp = 0; pp < 3; pp++)
    for (U y : X) { Big t = tensor(1 << pp, 0, y, 0); bx(t, tensor(0, 1 << pp, 0, y)); targets.push_back(t); }
  int Tp[8][3]; vector<int> Lp[8];
  for (int pt = 1; pt < 8; pt++) {
    vector<U> rows;
    for (int k = 0; k < 3; k++) { int z = 0; for (int i = 0; i < 3; i++) if (pt >> i & 1) z ^= (T[k] >> (6 * i)) & 63; Tp[pt][k] = z; rows.push_back(z); }
    for (U x : kernel(rows, 6)) Lp[pt].push_back((int)x);
  }
  auto cands = enumTheta(Tp, {0, 1, 2, 3}, {4, 5}, 27);
  U shifts[4]; int si = 0;
  for (int c : {2, 4}) for (int g0 : {4, 5}) {
    U f = 0; for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (dot3(c, cross3(1 << i, 1 << j))) f |= 1ULL << (18 * i + 6 * j + g0);
    shifts[si++] = f;
  }
  struct Y0Item { int a0, a1; U b0, b1; Big prod; };
  vector<Y0Item> y0_items;
  for (int p = 1; p < 8; p++) for (int eta : Lp[p]) {
    U b = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) b |= ((U)eta << (6 * i));
    y0_items.push_back({p, 0, b, 0, tensor(p, 0, b, 0)}); y0_items.push_back({p, 0, 0, b, tensor(p, 0, 0, b)});
    y0_items.push_back({0, p, b, 0, tensor(0, p, b, 0)}); y0_items.push_back({0, p, 0, b, tensor(0, p, 0, b)});
  }
  struct Item { int a0, a1; U b0, b1; Big prod; };
  vector<Big> y_gn_prods;
  vector<vector<Item>> o_types;
  for (int A = 1; A < 64; A++) {
    int a0 = A & 7, a1 = A >> 3, N = cross3(a0, a1);
    bool is_y = (N == 0); int pY = a0 ? a0 : a1, kap = (a0 ? 1 : 0) | (a1 ? 2 : 0);
    vector<U> eqs; for (int k = 0; k < 3; k++) { eqs.push_back(T[k]); eqs.push_back(T[k] << 18); }
    if (is_y) { U e = 0; for (int l = 0; l < 3; l++) if (pY >> l & 1) e |= 1ULL << (36 + l); eqs.push_back(e); }
    for (int g = 0; g < 6; g++) {
      int pg = g < 4 ? 0 : (g == 4 ? p4 : p5);
      for (int m = 0; m < 3; m++) for (int l = 0; l < 3; l++) {
        U e = 0;
        for (int qv = 0; qv < 36; qv++) {
          U b0 = qv < 18 ? (1ULL << qv) : 0, b1 = qv >= 18 ? (1ULL << (qv - 18)) : 0;
          int y0 = colg(b0, g), y1 = colg(b1, g);
          int w = m == 0 ? cross3(a0, y1) : (m == 1 ? (cross3(a0, y0) ^ cross3(a1, y1)) : cross3(a1, y0));
          if (w >> l & 1) e |= 1ULL << qv;
        }
        if (pg) {
          if (!is_y) { if (N >> l & 1) { if (m == 0 && (pg & 1)) e |= 1ULL << 36; if (m == 1) { if (pg & 2) e |= 1ULL << 36; if (pg & 1) e |= 1ULL << 37; } if (m == 2 && (pg & 2)) e |= 1ULL << 37; } }
          else { bool cp = (m == 0 && (pg & 1) && (kap & 1)) || (m == 1 && (((pg & 1) && (kap & 2)) ^ ((pg & 2) && (kap & 1)))) || (m == 2 && (pg & 2) && (kap & 2)); if (cp) e |= 1ULL << (36 + l); }
        }
        if (e) eqs.push_back(e);
      }
    }
    if (is_y) {
      U ea = 0; for (int l = 0; l < 3; l++) if (a_pl >> l & 1) ea |= 1ULL << (36 + l); eqs.push_back(ea);
      for (U v : kernel(eqs, 39)) if ((v >> 36) != 0) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        if (b0 || b1) y_gn_prods.push_back(tensor(a0, a1, b0, b1));
      }
    } else {
      if (dot3(N, a_pl)) { eqs.push_back(1ULL << 36); eqs.push_back(1ULL << 37); }
      vector<Item> lst;
      for (U v : kernel(eqs, 38)) { U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1); if (b0 || b1) lst.push_back({a0, a1, b0, b1, tensor(a0, a1, b0, b1)}); }
      if (!lst.empty()) o_types.push_back(lst);
    }
  }
  int surv_noY = 0;
  for (auto& c : cands) {
    U q; vector<U> rows; vector<int> rhs;
    for (int pt = 1; pt < 8; pt++) for (int eta : Lp[pt]) {
      U row = 0; for (int k = 0; k < 6; k++) if ((pt >> MONO[k][0] & 1) && (pt >> MONO[k][1] & 1)) row ^= (U)eta << (6 * k);
      rows.push_back(row); rhs.push_back(par((U)(eta & c.t[pt])));
    }
    assert(solveAffine(rows, rhs, 36, q));
    U Phi0 = upperLift(q);
    BigBasis y0_ker;
    for (int blk = 0; blk < 4; blk++) {
      Big vp_t; bool vp_h = false;
      for (auto& yi : y0_items) {
        if (((yi.a1 ? 2 : 0) | (yi.b1 ? 1 : 0)) != blk) continue;
        int a = yi.a0 ? yi.a0 : yi.a1; U b = yi.b0 ? yi.b0 : yi.b1; Big cur = yi.prod;
        if (par(bilinRow(Phi0, a) & b)) { if (vp_h) { bx(cur, vp_t); y0_ker.add(cur); } else { vp_t = cur; vp_h = true; } }
        else y0_ker.add(cur);
      }
    }
    assert(y0_ker.rk == 108);
    for (auto& pr : y_gn_prods) y0_ker.add(pr);
    bool ok = false;
    for (int m = 0; m < 16; m++) {
      U Phi = Phi0; for (int i = 0; i < 4; i++) if (m >> i & 1) Phi ^= shifts[i];
      BigBasis pn = y0_ker;
      for (auto& lst : o_types) {
        int vp_x[3] = {0, 0, 0}; Big vp_t[3]; bool vp_h[3] = {0, 0, 0};
        for (auto& it : lst) {
          int x = psiOf(Phi, it.a0, it.a1, it.b0, it.b1); Big cur = it.prod;
          while (x) { int b = 31 - __builtin_clz(x); if (vp_h[b]) { x ^= vp_x[b]; bx(cur, vp_t[b]); } else { vp_x[b] = x; vp_t[b] = cur; vp_h[b] = 1; break; } }
          if (!x) pn.add(cur);
        }
      }
      int mn = 0; for (auto& tg : targets) if (pn.add(tg)) mn++;
      if (mn == 0) { ok = true; break; }
    }
    if (ok) surv_noY++;
  }
  printf("THETA_NR30_B28 T=(32,1024,65536) (27,0,2) a=1 cands=%zu surv_noY=%d\n", cands.size(), surv_noY);
}

int main(int argc, char** argv) {
  bool false_r4 = (argc > 1 && string(argv[1]) == "--false-r4-44");
  bool false_noq = (argc > 1 && string(argv[1]) == "--false-no-q");
  int thr = false_r4 ? 44 : 45;
  if (false_r4) {
    int r = runU1B27Triple(8288, 2, 4, 0, {2, 3}, {0, 1, 4, 5}, 44, false);
    assert(r == 792);
    printf("COUNTERCHECK_FALSE_R4_44 OK r4_triple=%d\n", r);
    return 7;
  }
  if (false_noq) {
    int r = runU1B27Triple(8288, 2, 4, 4, {2, 3}, {0, 1, 4, 5}, 45, true);
    assert(r > 654);
    printf("COUNTERCHECK_FALSE_NO_Q OK r4_triple=%d\n", r);
    return 7;
  }
  runU1B28(thr, false);
  int r0 = runU1B27Triple(8288, 2, 4, 0, {2, 3}, {0, 1, 4, 5}, thr, false);
  assert(r0 == 0);
  int r0_noq = runU1B27Triple(8288, 2, 4, 0, {2, 3}, {0, 1, 4, 5}, thr, true);
  assert(r0_noq == 0);
  runU1B27Triple(8288, 2, 4, 4, {2, 3}, {0, 1, 4, 5}, thr, false);
  runU1B27Triple(96, 4, 2, 2, {1, 2, 3}, {0, 4, 5}, thr, false);
  runU0B28();
  return 0;
}
