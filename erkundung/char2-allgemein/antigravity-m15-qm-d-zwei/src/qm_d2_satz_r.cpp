// Fast exact Satz R (with exact Gamma subspace O0^Gamma for u=1) across ALL
// 295 surviving u=1 pairs (127 tables) and ALL 404 surviving u=0 tables
// in the h=6, c=4 branch of the six 15.10 D=2 Qm rows (nr 26, 28, 30, 34, 36, 38).
//
// Universal Satz R bound (proven using G = span(e_1, ..., e_{P_b}) <= E_Y cap (P*)^3,
// on which Sigma is injective, plus dim(E_Y / G) = (29 - u) - P_b):
//   Dmax + S0 + (29 - u - P_b) >= 45
// independent of d - d_Omega and of whether triples/singles have g=0 or g=n.
//
// Reads lines from qm_d2_tables (stdin).
// Usage: qm_d2_satz_r [--false-r4-44] < tables_dump.txt
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;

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
  int a = 0; for (int i = 0; i < 3; i++) a |= ((x >> (i * 6 + g)) & 1) << i; return a;
}

static vector<U> kernel(const vector<U>& eqs, int n) {
  vector<U> piv(n, 0);
  for (U e : eqs) {
    U x = e;
    while (x) {
      int k = 63 - __builtin_clzll(x);
      if (piv[k]) x ^= piv[k]; else { piv[k] = x; break; }
    }
  }
  for (int k = 0; k < n; k++) if (piv[k])
    for (int j = k + 1; j < n; j++) if (piv[j] && (piv[j] >> k & 1)) piv[j] ^= piv[k];
  vector<U> res;
  for (int f = 0; f < n; f++) if (!piv[f]) {
    U x = 1ULL << f;
    for (int k = 0; k < n; k++) if (piv[k] && (piv[k] >> f & 1)) x |= 1ULL << k;
    res.push_back(x);
  }
  return res;
}

struct SmallBasis {
  U b[64]; int rk = 0;
  SmallBasis() { memset(b, 0, sizeof b); }
  bool add(U x) {
    while (x) {
      int k = 63 - __builtin_clzll(x);
      if (b[k]) x ^= b[k]; else { b[k] = x; rk++; return true; }
    }
    return false;
  }
};

struct Big { U w[4]; };
static inline void bx(Big& a, const Big& b) { for (int i = 0; i < 4; i++) a.w[i] ^= b.w[i]; }
static inline int blead(const Big& x) {
  for (int i = 3; i >= 0; i--) if (x.w[i]) return i * 64 + 63 - __builtin_clzll(x.w[i]);
  return -1;
}
struct BigBasis {
  Big b[216]; bool h[216]; int rk = 0;
  BigBasis() { memset(h, 0, sizeof h); }
  bool add(Big x) {
    int k;
    while ((k = blead(x)) >= 0) {
      if (h[k]) bx(x, b[k]); else { b[k] = x; h[k] = 1; rk++; return true; }
    }
    return false;
  }
};

static Big tensor(int a0, int a1, U b0, U b1) {
  Big r{{0, 0, 0, 0}}; int a[2] = {a0, a1}; U b[2] = {b0, b1};
  for (int j = 0; j < 2; j++) for (int i = 0; i < 3; i++) if (a[j] >> i & 1)
    for (int jj = 0; jj < 2; jj++) for (int q = 0; q < 18; q++) if (b[jj] >> q & 1) {
      int pos = (j * 3 + i) * 36 + jj * 18 + q;
      r.w[pos >> 6] ^= 1ULL << (pos & 63);
    }
  return r;
}

static Big epsOf(int a0, int a1, U b0, U b1) {
  Big r{{0, 0, 0, 0}}; int v0[3] = {1, 0, 1}, v1[3] = {0, 1, 1};
  for (int c = 0; c < 3; c++) {
    int l = (v0[c] ? a0 : 0) ^ (v1[c] ? a1 : 0);
    U rb = (v1[c] ? b0 : 0) ^ (v0[c] ? b1 : 0);
    if (l && rb)
      for (int i = 0; i < 3; i++) if (l >> i & 1)
        for (int q = 0; q < 18; q++) if (rb >> q & 1) {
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
    U v = (t.w[wi] >> sh); if (sh + 18 > 64) v |= (t.w[wi + 1] << (64 - sh));
    w |= (v & m18) << (18 * i);
  }
  return w;
}

struct EpsTau {
  Big eb[162]; U tb[162]; bool eh[162]; SmallBasis w_piv; vector<Big> e_vecs;
  EpsTau() { memset(eh, 0, sizeof eh); }
  void add(Big e, Big prod) {
    U t = tauOf(prod); int k;
    while ((k = blead(e)) >= 0) {
      if (eh[k]) { bx(e, eb[k]); t ^= tb[k]; } else { eb[k] = e; tb[k] = t; eh[k] = 1; return; }
    }
    if (t) w_piv.add(t);
  }
  void finalize() {
    e_vecs.clear();
    for (int k = 0; k < 162; k++) if (eh[k]) e_vecs.push_back(eb[k]);
  }
};

static int computeS0(const vector<Big>& e_vecs, const BigBasis& p3) {
  struct Row { Big red; U sig; };
  Row piv[162]; bool ph[162]; memset(ph, 0, sizeof ph); SmallBasis s0;
  for (const Big& e : e_vecs) {
    Big r = e;
    for (int k = 161; k >= 0; k--) if (p3.h[k] && (r.w[k >> 6] >> (k & 63) & 1)) bx(r, p3.b[k]);
    U sg = sigmaOf(e); int k;
    while ((k = blead(r)) >= 0) {
      if (ph[k]) { bx(r, piv[k].red); sg ^= piv[k].sig; } else { piv[k] = {r, sg}; ph[k] = 1; break; }
    }
    if (k < 0) s0.add(sg);
  }
  return s0.rk;
}

// Precompute base equations per A in 1..63 (independent of T)
static vector<U> BASE_EQS[64];
static int BASE_NV[64], BASE_PY[64], BASE_KAP[64], BASE_N[64];
static bool BASE_ISY[64];

static void initBase() {
  int p4 = 2, p5 = 1;
  for (int A = 1; A < 64; A++) {
    int a0 = A & 7, a1 = A >> 3, N = cross3(a0, a1);
    bool is_y = (N == 0);
    int pY = a0 ? a0 : a1, kap = (a0 ? 1 : 0) | (a1 ? 2 : 0);
    BASE_ISY[A] = is_y; BASE_NV[A] = is_y ? 39 : 38;
    BASE_PY[A] = pY; BASE_KAP[A] = kap; BASE_N[A] = N;
    vector<U>& eqs = BASE_EQS[A];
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
  }
}

static BigBasis buildPstar3(const U T[3], int expected_bs) {
  SmallBasis ps;
  for (int p = 1; p < 8; p++) {
    vector<U> eqs;
    for (int k = 0; k < 3; k++) {
      U z = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) z ^= (T[k] >> (6 * i)) & 63;
      eqs.push_back(z);
    }
    for (U eta : kernel(eqs, 6)) {
      U r = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) r |= eta << (6 * i);
      U w = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) w |= r << (18 * i);
      ps.add(w);
    }
  }
  assert(ps.rk == expected_bs);
  BigBasis p3;
  for (int k = 0; k < 54; k++) if (ps.b[k]) {
    U v = ps.b[k];
    for (int c = 0; c < 3; c++) {
      Big r{{0, 0, 0, 0}}; int pos = 54 * c;
      r.w[pos >> 6] |= (v << (pos & 63));
      if ((pos & 63) + 54 > 64) r.w[(pos >> 6) + 1] |= (v >> (64 - (pos & 63)));
      p3.add(r);
    }
  }
  return p3;
}

static int analyzeU1(const U T[3], int bs, int n_y, int u0, int u1) {
  BigBasis p3 = buildPstar3(T, bs);
  EpsTau y_et, o_et;
  bool has_ref = false; Big ref_pr, ref_ep;
  bool r_nonfunc = false;
  for (int A = 1; A < 64; A++) {
    int a0 = A & 7, a1 = A >> 3;
    vector<U> eqs = BASE_EQS[A];
    for (int k = 0; k < 3; k++) { eqs.push_back(T[k]); eqs.push_back(T[k] << 18); }
    if (!BASE_ISY[A]) {
      int N = BASE_N[A];
      for (int a = 1; a < 8; a++) {
        if (dot3(a, n_y)) continue;
        U e0 = (dot3(a, N) ? (1ULL << 36) : 0) | (dot3(a, u0) ? (1ULL << 38) : 0);
        U e1 = (dot3(a, N) ? (1ULL << 37) : 0) | (dot3(a, u1) ? (1ULL << 38) : 0);
        if (e0) eqs.push_back(e0);
        if (e1) eqs.push_back(e1);
      }
      for (U v : kernel(eqs, 39)) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        int rb = (v >> 38) & 1;
        if (!b0 && !b1) { if (rb) r_nonfunc = true; continue; }
        Big pr = tensor(a0, a1, b0, b1), ep = epsOf(a0, a1, b0, b1);
        if (rb) {
          if (!has_ref) { ref_pr = pr; ref_ep = ep; has_ref = true; }
          else { bx(pr, ref_pr); bx(ep, ref_ep); o_et.add(ep, pr); }
        } else o_et.add(ep, pr);
      }
    } else {
      vector<U> eq0 = eqs;
      eq0.push_back(1ULL << 36); eq0.push_back(1ULL << 37); eq0.push_back(1ULL << 38);
      for (U v : kernel(eq0, 39)) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        if (b0 || b1) y_et.add(epsOf(a0, a1, b0, b1), tensor(a0, a1, b0, b1));
      }
      if (!dot3(BASE_PY[A], n_y)) {
        vector<U> eq1 = eqs;
        for (int l = 0; l < 3; l++) eq1.push_back((1ULL << (36 + l)) | (n_y >> l & 1 ? (1ULL << 39) : 0));
        for (U v : kernel(eq1, 40)) if (v >> 39 & 1) {
          U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
          if (b0 || b1) y_et.add(epsOf(a0, a1, b0, b1), tensor(a0, a1, b0, b1));
        }
      }
    }
  }
  assert(!r_nonfunc);
  o_et.finalize();
  SmallBasis dmax = y_et.w_piv;
  for (int k = 0; k < 54; k++) if (o_et.w_piv.b[k]) dmax.add(o_et.w_piv.b[k]);
  int S0 = computeS0(o_et.e_vecs, p3);
  return dmax.rk + S0;
}

static int analyzeU0(const U T[3], int bs, int a_pl) {
  BigBasis p3 = buildPstar3(T, bs);
  EpsTau y_et, o_et;
  for (int A = 1; A < 64; A++) {
    int a0 = A & 7, a1 = A >> 3;
    vector<U> eqs = BASE_EQS[A];
    for (int k = 0; k < 3; k++) { eqs.push_back(T[k]); eqs.push_back(T[k] << 18); }
    if (!BASE_ISY[A]) {
      if (dot3(BASE_N[A], a_pl)) { eqs.push_back(1ULL << 36); eqs.push_back(1ULL << 37); }
      for (U v : kernel(eqs, 38)) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        if (b0 || b1) o_et.add(epsOf(a0, a1, b0, b1), tensor(a0, a1, b0, b1));
      }
    } else {
      U ea = 0; for (int l = 0; l < 3; l++) if (a_pl >> l & 1) ea |= 1ULL << (36 + l);
      eqs.push_back(ea);
      for (U v : kernel(eqs, 39)) {
        U b0 = v & ((1ULL << 18) - 1), b1 = (v >> 18) & ((1ULL << 18) - 1);
        if (b0 || b1) y_et.add(epsOf(a0, a1, b0, b1), tensor(a0, a1, b0, b1));
      }
    }
  }
  o_et.finalize();
  SmallBasis dmax = y_et.w_piv;
  for (int k = 0; k < 54; k++) if (o_et.w_piv.b[k]) dmax.add(o_et.w_piv.b[k]);
  int S0 = computeS0(o_et.e_vecs, p3);
  return dmax.rk + S0;
}

int main(int argc, char** argv) {
  bool false_r4 = (argc > 1 && string(argv[1]) == "--false-r4-44");
  int thr = false_r4 ? 44 : 45;
  initBase();

  struct U1Pair { int bs; U T[3]; int n, u0, u1; };
  struct U0Tbl { int bs; U T[3]; int pl; };
  vector<U1Pair> u1_pairs;
  vector<U0Tbl> u0_tbls;

  string line;
  while (getline(cin, line)) {
    istringstream is(line);
    string tag;
    if (!(is >> tag)) continue;
    if (tag == "U1_PAIR") {
      U1Pair p; size_t qi; string sn, su0, su1;
      is >> p.bs >> qi >> p.T[0] >> p.T[1] >> p.T[2] >> sn >> su0 >> su1;
      p.n = stoi(sn.substr(2)); p.u0 = stoi(su0.substr(3)); p.u1 = stoi(su1.substr(3));
      u1_pairs.push_back(p);
    } else if (tag == "U0_SURV") {
      U0Tbl t; size_t qi; string spl;
      is >> t.bs >> qi >> t.T[0] >> t.T[1] >> t.T[2] >> spl;
      t.pl = stoi(spl.substr(3));
      u0_tbls.push_back(t);
    }
  }
  assert(u1_pairs.size() == 295 && u0_tbls.size() == 404);

  // U1 Satz R across all 295 pairs / 127 tables
  map<int, map<int, int>> u1_hist;
  map<tuple<int, U, U, U>, int> u1_tbl_max;
  for (auto& p : u1_pairs) {
    int val = analyzeU1(p.T, p.bs, p.n, p.u0, p.u1);
    u1_hist[p.bs][val]++;
    auto key = make_tuple(p.bs, p.T[0], p.T[1], p.T[2]);
    u1_tbl_max[key] = max(u1_tbl_max[key], val);
  }
  assert(u1_tbl_max.size() == 127);

  printf("U1_SATZ_R thr=%d (295 pairs, 127 tables):\n", thr);
  for (int bs : {28, 27, 26, 25}) {
    printf("  B*=%d:", bs);
    for (auto& [k, v] : u1_hist[bs]) printf(" %d:%d", k, v);
    printf("\n");
  }
  // Compute and print surviving (pairs, tables) for each (row, P_b)
  vector<int> u1_vals;
  u1_vals.reserve(u1_pairs.size());
  for (auto& p : u1_pairs) u1_vals.push_back(analyzeU1(p.T, p.bs, p.n, p.u0, p.u1));
  for (auto [nr, B_row] : vector<pair<int, int>>{{38, 27}, {36, 26}, {34, 25}}) {
    for (int pb = B_row; pb >= B_row - 2; pb--) {
      int add = 28 - pb;
      int ps = 0, pt = 0;
      set<tuple<int, U, U, U>> t_all, t_ok;
      for (size_t i = 0; i < u1_pairs.size(); i++) {
        auto& p = u1_pairs[i];
        if (p.bs < B_row) continue;
        pt++;
        auto key = make_tuple(p.bs, p.T[0], p.T[1], p.T[2]);
        t_all.insert(key);
        if (u1_vals[i] + add >= thr) { ps++; t_ok.insert(key); }
      }
      printf("  NR%d P_b=%d (add=%d): pairs=%d/%d tables=%zu/%zu\n", nr, pb, add, ps, pt, t_ok.size(), t_all.size());
    }
  }

  if (false_r4) {
    int k38_s = 0, k38_t = 0;
    for (size_t i = 0; i < u1_pairs.size(); i++) {
      if (u1_pairs[i].bs >= 27) {
        if (u1_vals[i] + 1 < 44) k38_s++;
        if (u1_vals[i] + 2 < 44) k38_t++;
      }
    }
    assert(k38_t == 0 && k38_s == 6);
    printf("COUNTERCHECK_FALSE_R4_44 OK nr38_kill_s=%d nr38_kill_t=%d\n", k38_s, k38_t);
    return 7;
  }

  // U0 Satz R across all 404 tables
  map<int, map<int, int>> u0_hist;
  vector<int> u0_vals;
  u0_vals.reserve(u0_tbls.size());
  for (auto& t : u0_tbls) {
    int best = 0;
    for (int a = 1; a < 8; a++)
      if (t.pl >> a & 1) best = max(best, analyzeU0(t.T, t.bs, a));
    u0_vals.push_back(best);
    u0_hist[t.bs][best]++;
  }
  printf("U0_SATZ_R thr=%d (404 tables):\n", thr);
  for (int bs : {28, 27, 26, 25}) {
    printf("  B*=%d:", bs);
    for (auto& [k, v] : u0_hist[bs]) printf(" %d:%d", k, v);
    printf("\n");
  }
  for (auto [nr, B_row] : vector<pair<int, int>>{{30, 27}, {28, 26}, {26, 25}}) {
    for (int pb = B_row; pb >= B_row - 2; pb--) {
      int add = 29 - pb;
      int ts = 0, tt = 0;
      for (size_t i = 0; i < u0_tbls.size(); i++) {
        if (u0_tbls[i].bs < B_row) continue;
        tt++;
        if (u0_vals[i] + add >= thr) ts++;
      }
      printf("  NR%d P_b=%d (add=%d): tables=%d/%d\n", nr, pb, add, ts, tt);
    }
  }
  return 0;
}
