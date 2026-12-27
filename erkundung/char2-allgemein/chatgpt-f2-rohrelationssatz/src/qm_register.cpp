// Complete c=4, h=6, K0=0, dim K1=1, k_H=15 relation/key register for the
// six 15.10 D=2 Qm rows (nr 26, 28, 30, 34, 36, 38) and the h=6,c=4 subcase
// of 15.9 nr 7 (1,1,1).
//
// Optimized version: computes per-left-type unconstrained kernel ONCE per table T,
// then filters the tiny kernel vectors for each u=0 plane (7 planes) and each
// u=1 triple (n, u0, u1) (112 triples). Runs full B*>=25 (5301 tables) in seconds.
//
// Model: V = H0 + <G4, G5>, dim V = 6, c = 4.
//   W_{G_i}(z) = 0             for i = 0..3
//   W_{G_4}(z) = z1 * T(z)
//   W_{G_5}(z) = z0 * T(z)
//   On Omega (rk A = 2): T_t(z) = (xi0 * z0 + xi1 * z1) * N_t,  N_t = a0 x a1.
//   On Y     (rk A = 1): ell_t(z) = kappa_t(z) * p_t, T_t(z) = kappa_t(z) * g_t,
//                        with g_t in A, p_t . g_t = 0.
//
// Usage: qm_linear6 [minB] [mode]
//   mode 0: normal
//   mode 1: counter-check -- drop k_H=15 det condition
//   mode 2: counter-check -- drop J2 swap in rho
//   mode 3: counter-check -- drop Y g_t in {0,n} restriction in u=1 filter
//   mode 4: verify GL2(F2) invariance of (p4, p5) on orbit 0 (all 6 ordered bases)
//   mode 5: detailed dump of all surviving (n, u0, u1) for u=1, B*>=27
//
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;

static const int C = 4, MM = 2;

struct Basis {
  U b[64];
  int rk = 0;
  Basis() { memset(b, 0, sizeof b); }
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

static vector<U> kernel(const vector<U>& eqs, int n) {
  U piv[64];
  memset(piv, 0, sizeof piv);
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

struct Big { U w[4]; };
struct BigBasis {
  Big b[256];
  bool h[256];
  int rk = 0;
  BigBasis() { memset(h, 0, sizeof h); }
  static int lead(const Big& x) {
    for (int i = 3; i >= 0; i--)
      if (x.w[i]) return i * 64 + 63 - __builtin_clzll(x.w[i]);
    return -1;
  }
  bool add(Big x) {
    int k;
    while ((k = lead(x)) >= 0) {
      if (h[k]) {
        for (int i = 0; i < 4; i++) x.w[i] ^= b[k].w[i];
      } else {
        b[k] = x;
        h[k] = 1;
        rk++;
        return true;
      }
    }
    return false;
  }
  bool contains(Big x) const {
    int k;
    while ((k = lead(x)) >= 0) {
      if (!h[k]) return false;
      for (int i = 0; i < 4; i++) x.w[i] ^= b[k].w[i];
    }
    return true;
  }
};

static Big tensor(int A, U B) {
  Big r{{0, 0, 0, 0}};
  for (int s = 0; s < 6; s++)
    if (A >> s & 1)
      for (int q = 0; q < 36; q++)
        if (B >> q & 1) {
          int pos = s * 36 + q;
          r.w[pos >> 6] ^= 1ULL << (pos & 63);
        }
  return r;
}

static inline int cross3(int a, int b) {
  int x = 0;
  for (int i = 0; i < 3; i++) {
    int j = (i + 1) % 3, k = (i + 2) % 3;
    x |= ((((a >> j) & 1) & ((b >> k) & 1)) ^ (((a >> k) & 1) & ((b >> j) & 1))) << i;
  }
  return x;
}

static inline int parity(int x) { return __builtin_parity(x); }
static inline int colg(U x, int g) {
  int a = 0;
  for (int i = 0; i < 3; i++) a |= ((x >> (i * 6 + g)) & 1) << i;
  return a;
}
static U pmul(U a, U b) {
  U r = 0;
  while (b) { if (b & 1) r ^= a; a <<= 1; b >>= 1; }
  return r;
}

static void subspaces(int n, int kmax, vector<vector<int>>& out) {
  for (int k = 0; k <= kmax; k++) {
    vector<int> piv(k);
    function<void(int, int)> ch = [&](int i, int st) {
      if (i == k) {
        vector<pair<int, int>> fr;
        for (int r = 0; r < k; r++)
          for (int j = piv[r] + 1; j < n; j++) {
            bool isp = false;
            for (int s = 0; s < k; s++) if (piv[s] == j) isp = true;
            if (!isp) fr.push_back({r, j});
          }
        int F = fr.size();
        for (long m = 0; m < (1L << F); m++) {
          vector<int> rows(k);
          for (int r = 0; r < k; r++) rows[r] = 1 << piv[r];
          for (int t = 0; t < F; t++)
            if (m >> t & 1) rows[fr[t].first] |= 1 << fr[t].second;
          out.push_back(rows);
        }
        return;
      }
      for (int p = st; p <= n - (k - i); p++) { piv[i] = p; ch(i + 1, p + 1); }
    };
    ch(0, 0);
  }
}

static vector<int> canon(const vector<int>& v) {
  vector<int> b;
  for (int x : v) {
    for (int y : b) { int k = 31 - __builtin_clz(y); if (x >> k & 1) x ^= y; }
    if (x) {
      int k = 31 - __builtin_clz(x);
      for (int& y : b) if (y >> k & 1) y ^= x;
      b.push_back(x);
    }
  }
  sort(b.begin(), b.end());
  return b;
}

static U keyof(const vector<int>& b) {
  U k = 0;
  for (size_t i = 0; i < b.size(); i++) k |= (U)b[i] << (12 * i);
  return k;
}

static int rowAdd(int m, int i, int j) {
  int r = m;
  for (int g = 0; g < MM; g++) if (m >> (j * MM + g) & 1) r ^= 1 << (i * MM + g);
  return r;
}
static int colAdd(int m, int i, int j) {
  int r = m;
  for (int a = 0; a < 3; a++) if (m >> (a * MM + j) & 1) r ^= 1 << (a * MM + i);
  return r;
}

static vector<vector<int>> qOrbitReps(long& total) {
  set<U> all;
  vector<vector<int>> ss;
  subspaces(3 * MM, 3, ss);
  for (auto& v : ss) if (v.size() == 3) all.insert(keyof(canon(v)));
  total = all.size();
  vector<vector<int>> reps;
  set<U> seen;
  for (U k0 : all) {
    if (seen.count(k0)) continue;
    vector<int> b0 = {int(k0 & 4095), int(k0 >> 12 & 4095), int(k0 >> 24 & 4095)};
    reps.push_back(b0);
    vector<vector<int>> st = {b0};
    seen.insert(k0);
    while (!st.empty()) {
      auto cur = st.back();
      st.pop_back();
      for (int side = 0; side < 2; side++) {
        int n = side ? MM : 3;
        for (int i = 0; i < n; i++)
          for (int j = 0; j < n; j++)
            if (i != j) {
              vector<int> nb;
              for (int x : cur) nb.push_back(side ? colAdd(x, i, j) : rowAdd(x, i, j));
              auto cb = canon(nb);
              U k = keyof(cb);
              if (!seen.count(k)) { seen.insert(k); st.push_back(cb); }
            }
      }
    }
  }
  if (seen.size() != all.size()) { fprintf(stderr, "orbit cover error\n"); exit(2); }
  return reps;
}

static U detLinear(const U T[3], int p4, int p5) {
  U M[3][3];
  for (int i = 0; i < 3; i++)
    for (int k = 0; k < 3; k++) {
      U s = 0;
      if (T[k] >> (i * 6 + 4) & 1) s ^= (U)p4;
      if (T[k] >> (i * 6 + 5) & 1) s ^= (U)p5;
      M[i][k] = s;
    }
  return pmul(M[0][0], pmul(M[1][1], M[2][2]) ^ pmul(M[1][2], M[2][1]))
       ^ pmul(M[0][1], pmul(M[1][0], M[2][2]) ^ pmul(M[1][2], M[2][0]))
       ^ pmul(M[0][2], pmul(M[1][0], M[2][1]) ^ pmul(M[1][1], M[2][0]));
}

static int rank1Transporters(const U T[3]) {
  Basis tb;
  for (int k = 0; k < 3; k++) tb.add(T[k]);
  int cnt = 0;
  for (int lam = 1; lam < 64; lam++) {
    for (int j = 0; j < 3; j++) {
      bool ok = true;
      for (int i = 0; i < 3; i++)
        if (i != j && !tb.has((U)lam << (6 * i))) ok = false;
      if (ok) { cnt++; break; }
    }
  }
  return cnt;
}

static int koszulMoving(const U T[3]) {
  int cnt = 0;
  U maskMov = 0;
  for (int i = 0; i < 3; i++) maskMov |= 0x30ULL << (6 * i);
  for (int m = 1; m < 8; m++) {
    U v = 0;
    for (int k = 0; k < 3; k++) if (m >> k & 1) v ^= T[k];
    if ((v & ~maskMov) == 0) cnt++;
  }
  return cnt;
}

struct TypeData {
  int A, a0, a1;
  bool isY;
  int pY, kap, N;
  int nAux;
  vector<U> baseEqs;
};

static TypeData buildType(int A, int p4, int p5, int mode) {
  TypeData td;
  td.A = A;
  td.a0 = A & 7;
  td.a1 = A >> 3;
  td.N = cross3(td.a0, td.a1);
  td.isY = (td.N == 0);
  if (td.isY) {
    td.pY = td.a0 ? td.a0 : td.a1;
    td.kap = (td.a0 ? 1 : 0) | (td.a1 ? 2 : 0);
    td.nAux = 3;
  } else {
    td.pY = 0;
    td.kap = 0;
    td.nAux = 2;
  }
  for (int g = 0; g < 6; g++) {
    U co[3][3];
    memset(co, 0, sizeof co);
    for (int q = 0; q < 36; q++) {
      U b0 = q < 18 ? (1ULL << q) : 0;
      U b1 = q >= 18 ? (1ULL << (q - 18)) : 0;
      int y0 = colg(b0, g), y1 = colg(b1, g);
      int W[3];
      if (mode != 2) {
        W[0] = cross3(td.a0, y1);
        W[1] = cross3(td.a0, y0) ^ cross3(td.a1, y1);
        W[2] = cross3(td.a1, y0);
      } else {
        W[0] = cross3(td.a0, y0);
        W[1] = cross3(td.a0, y1) ^ cross3(td.a1, y0);
        W[2] = cross3(td.a1, y1);
      }
      for (int m = 0; m < 3; m++)
        for (int l = 0; l < 3; l++)
          if (W[m] >> l & 1) co[m][l] |= 1ULL << q;
    }
    int pg = (g < 4) ? 0 : (g == 4 ? p4 : p5);
    for (int m = 0; m < 3; m++) {
      for (int l = 0; l < 3; l++) {
        U e = co[m][l];
        if (pg) {
          if (!td.isY) {
            if (td.N >> l & 1) {
              if (m == 0 && (pg & 1)) e |= 1ULL << 36;
              if (m == 1) {
                if (pg & 2) e |= 1ULL << 36;
                if (pg & 1) e |= 1ULL << 37;
              }
              if (m == 2 && (pg & 2)) e |= 1ULL << 37;
            }
          } else {
            int cprod = ((m == 0 && (pg & 1) && (td.kap & 1)) ||
                         (m == 1 && (((pg & 1) && (td.kap & 2)) ^ ((pg & 2) && (td.kap & 1)))) ||
                         (m == 2 && (pg & 2) && (td.kap & 2))) ? 1 : 0;
            if (cprod) e |= 1ULL << (36 + l);
          }
        }
        if (e) td.baseEqs.push_back(e);
      }
    }
  }
  if (td.isY) {
    U e = 0;
    for (int l = 0; l < 3; l++) if (td.pY >> l & 1) e |= 1ULL << (36 + l);
    td.baseEqs.push_back(e);
  }
  return td;
}

// Per-type cached kernel of (baseEqs + T[0..2]) split into:
//   - zero-aux part: tensors with aux == 0 (always allowed in every filter!)
//   - aux-coset representatives: at most 2 (Omega) or 3 (Y) vectors, each carrying
//     its aux tag (2-bit xi or 3-bit g) and its 216-bit tensor!
struct TypeCache {
  int A, N, pY;
  bool isY;
  vector<Big> zeroTens;      // aux == 0 kernel tensors
  vector<int> auxTag;        // length r <= 3 (linearly independent aux tags)
  vector<Big> auxTens;       // matching tensor for each auxTag[i]
  // Precomputed subset mask helper: for any allowed aux subspace mask, just XOR!
};

static vector<TypeCache> buildCache(const vector<TypeData>& tds, const U T[3]) {
  vector<TypeCache> out;
  out.reserve(tds.size());
  for (const auto& td : tds) {
    vector<U> eqs = td.baseEqs;
    for (int k = 0; k < 3; k++) {
      eqs.push_back(T[k]);
      eqs.push_back(T[k] << 18);
    }
    int nv = 36 + td.nAux;
    auto ker = kernel(eqs, nv);
    TypeCache tc;
    tc.A = td.A;
    tc.N = td.N;
    tc.pY = td.pY;
    tc.isY = td.isY;
    // Eliminate on aux bits (36..36+nAux-1) so at most nAux vectors have nonzero aux!
    vector<pair<int, U>> auxPiv; // (aux_bits, full_vec)
    for (U v : ker) {
      int a = (int)(v >> 36);
      U cur = v;
      for (auto& [pa, pv] : auxPiv) {
        int bit = 31 - __builtin_clz(pa);
        if (a >> bit & 1) { a ^= pa; cur ^= pv; }
      }
      if (a) {
        int bit = 31 - __builtin_clz(a);
        for (auto& [pa, pv] : auxPiv) {
          if (pa >> bit & 1) { pa ^= a; pv ^= cur; }
        }
        auxPiv.push_back({a, cur});
      } else {
        U B = cur & ((1ULL << 36) - 1);
        if (B) tc.zeroTens.push_back(tensor(td.A, B));
      }
    }
    for (auto& [pa, pv] : auxPiv) {
      tc.auxTag.push_back(pa);
      tc.auxTens.push_back(tensor(td.A, pv & ((1ULL << 36) - 1)));
    }
    out.push_back(move(tc));
  }
  return out;
}

static inline void addBig(BigBasis& S, const Big& x) { S.add(x); }

static int checkTargets(const BigBasis& baseS, const vector<Big>& targetVecs) {
  BigBasis S = baseS;
  int grow = 0;
  for (const auto& t : targetVecs)
    if (S.add(t)) grow++;
  return 45 - grow;
}

// Fast add of the subspace of tc.auxTag constrained to satisfy linear equations on aux:
// For u=0 plane a:
//   Omega: if parity(N & a) => aux must be 0.
//   Y:     aux g must satisfy parity(g & a) == 0.
// For u=1 (n, u0, u1):
//   Omega: exists r in {0,1} such that xi0*N == r*u0 (mod n) and xi1*N == r*u1 (mod n).
//          Since dim(auxTag) <= 2, there are only 2^dim <= 4 possible aux values!
//          Just check each nonzero aux in span(auxTag) directly!
//   Y:     g in {0, n} (and if pY.n == 1, g must be 0).
//          Only at most 2^dim <= 8 possible aux values!

static bool targetOkWithCache(const BigBasis& zeroS, const vector<TypeCache>& caches,
                              const vector<Big>& targets,
                              int filterType, int planeA, int nY, int u0, int u1, int mode,
                              int* outDim = nullptr) {
  BigBasis S = zeroS;
  for (const auto& tc : caches) {
    int r = (int)tc.auxTag.size();
    if (r == 0) continue;
    if (filterType == 0) {
      for (int i = 0; i < r; i++) S.add(tc.auxTens[i]);
    } else if (filterType == 3) {
      continue;
    } else if (filterType == 4) {
      if (tc.isY) for (int i = 0; i < r; i++) S.add(tc.auxTens[i]);
    } else if (filterType == 1) {
      if (!tc.isY) {
        if (!parity(tc.N & planeA))
          for (int i = 0; i < r; i++) S.add(tc.auxTens[i]);
      } else {
        // Check which subset masks of aux satisfy parity(g & planeA) == 0
        // Since r <= 3, just iterate basis or all nonzero linear combinations in 2^r <= 8
        for (int m = 1; m < (1 << r); m++) {
          int g = 0;
          for (int i = 0; i < r; i++) if (m >> i & 1) g ^= tc.auxTag[i];
          if (!parity(g & planeA)) {
            Big t{{0, 0, 0, 0}};
            for (int i = 0; i < r; i++) if (m >> i & 1)
              for (int w = 0; w < 4; w++) t.w[w] ^= tc.auxTens[i].w[w];
            S.add(t);
          }
        }
      }
    } else if (filterType == 2) {
      if (!tc.isY) {
        // Check each nonzero xi in span(auxTag) (<= 3 values!)
        for (int m = 1; m < (1 << r); m++) {
          int xi = 0;
          for (int i = 0; i < r; i++) if (m >> i & 1) xi ^= tc.auxTag[i];
          int x0 = xi & 1, x1 = (xi >> 1) & 1;
          int v0 = x0 ? tc.N : 0;
          int v1 = x1 ? tc.N : 0;
          // Check r=0: v0 in <nY> and v1 in <nY>
          bool ok0 = ((v0 == 0 || v0 == nY) && (v1 == 0 || v1 == nY));
          // Check r=1: (v0 ^ u0) in <nY> and (v1 ^ u1) in <nY>
          int d0 = v0 ^ u0, d1 = v1 ^ u1;
          bool ok1 = ((d0 == 0 || d0 == nY) && (d1 == 0 || d1 == nY));
          if (ok0 || ok1) {
            Big t{{0, 0, 0, 0}};
            for (int i = 0; i < r; i++) if (m >> i & 1)
              for (int w = 0; w < 4; w++) t.w[w] ^= tc.auxTens[i].w[w];
            S.add(t);
          }
        }
      } else {
        if (mode == 3) {
          // Falsified counter-check: allow all Y g_t in u=1
          for (int i = 0; i < r; i++) S.add(tc.auxTens[i]);
        } else if (!parity(tc.pY & nY)) {
          // g must be 0 or nY
          for (int m = 1; m < (1 << r); m++) {
            int g = 0;
            for (int i = 0; i < r; i++) if (m >> i & 1) g ^= tc.auxTag[i];
            if (g == nY) {
              Big t{{0, 0, 0, 0}};
              for (int i = 0; i < r; i++) if (m >> i & 1)
                for (int w = 0; w < 4; w++) t.w[w] ^= tc.auxTens[i].w[w];
              S.add(t);
            }
          }
        }
      }
    }
  }
  int grow = 0;
  for (const auto& t : targets) {
    if (!S.contains(t)) {
      if (!outDim) return false;
      S.add(t);
      grow++;
    }
  }
  if (outDim) *outDim = 45 - grow;
  return grow == 0;
}

int main(int argc, char** argv) {
  int MINB = argc > 1 ? atoi(argv[1]) : 25;
  int MODE = argc > 2 ? atoi(argv[2]) : 0;

  long totalQ = 0;
  auto reps = qOrbitReps(totalQ);
  fprintf(stderr, "c=4 moving=2 Qspaces=%ld orbits=%zu minB=%d mode=%d\n",
          totalQ, reps.size(), MINB, MODE);

  vector<TypeData> tds;
  for (int A = 1; A < 64; A++) tds.push_back(buildType(A, 2, 1, MODE));

  // Verify GL2(F2) invariance on orbit 0 if mode == 4
  if (MODE == 4) {
    vector<pair<int, int>> bases;
    for (int p4 = 1; p4 <= 3; p4++)
      for (int p5 = 1; p5 <= 3; p5++)
        if (p4 != p5) bases.push_back({p4, p5});
    auto& Q = reps[0];
    vector<int> mcol(MM, 0);
    for (int k = 0; k < 3; k++)
      for (int i = 0; i < 3; i++)
        for (int j = 0; j < MM; j++)
          if (Q[k] >> (i * MM + j) & 1) mcol[j] |= 1 << (k * 3 + i);
    auto rb = canon(mcol);
    set<int> pivs;
    for (int y : rb) pivs.insert(31 - __builtin_clz(y));
    vector<int> comp;
    for (int i = 0; i < 9; i++) if (!pivs.count(i)) comp.push_back(1 << i);
    vector<vector<int>> subs;
    subspaces(comp.size(), C, subs);
    int checked = 0;
    for (auto& L : subs) {
      vector<int> ccol(C, 0);
      for (size_t r = 0; r < L.size(); r++) {
        int v = 0;
        for (size_t t = 0; t < comp.size(); t++) if (L[r] >> t & 1) v ^= comp[t];
        ccol[r] = v;
      }
      U T[3] = {0, 0, 0};
      for (int k = 0; k < 3; k++)
        for (int i = 0; i < 3; i++) {
          for (int g = 0; g < C; g++) if (ccol[g] >> (k * 3 + i) & 1) T[k] |= 1ULL << (i * 6 + g);
          for (int j = 0; j < MM; j++) if (Q[k] >> (i * MM + j) & 1) T[k] |= 1ULL << (i * 6 + C + j);
        }
      int sum = 0;
      Basis all;
      for (int p = 1; p < 8; p++) {
        Basis lp;
        for (int k = 0; k < 3; k++) {
          U z = 0;
          for (int i = 0; i < 3; i++) if (p >> i & 1) z ^= (T[k] >> (6 * i)) & 63;
          lp.add(z); all.add(z);
        }
        sum += lp.rk;
      }
      int Bs = 36 - sum + all.rk;
      if (Bs < 27) continue;
      vector<U> teq(T, T + 3);
      vector<U> X = kernel(teq, 18);
      if (X.size() != 15) continue;
      vector<Big> targets;
      for (int p = 0; p < 3; p++)
        for (U y : X) {
          Big t = tensor(1 << p, y);
          Big t2 = tensor(1 << (3 + p), y << 18);
          for (int i = 0; i < 4; i++) t.w[i] ^= t2.w[i];
          targets.push_back(t);
        }
      set<int> dims;
      for (auto [p4, p5] : bases) {
        if (detLinear(T, p4, p5) == 0) continue;
        vector<TypeData> t2;
        for (int A = 1; A < 64; A++) t2.push_back(buildType(A, p4, p5, 0));
        auto caches = buildCache(t2, T);
        BigBasis zeroS;
        for (auto& tc : caches) for (auto& zt : tc.zeroTens) zeroS.add(zt);
        int d = 0;
        targetOkWithCache(zeroS, caches, targets, 0, 0, 0, 0, 0, 0, &d);
        dims.insert(d);
      }
      checked++;
      if (dims.size() > 1) {
        printf("NON_INVARIANT T=%llu,%llu,%llu Bs=%d dims_size=%zu\n",
               (unsigned long long)T[0], (unsigned long long)T[1], (unsigned long long)T[2], Bs, dims.size());
        return 2;
      }
    }
    printf("GL2_CHECK orbit0 checked=%d OK\n", checked);
    return 0;
  }

  vector<vector<pair<int, int>>> u1pairs(8);
  for (int n = 1; n < 8; n++) {
    int piv = 31 - __builtin_clz(n);
    vector<int> bits;
    for (int i = 0; i < 3; i++) if (i != piv) bits.push_back(i);
    vector<int> repsA;
    for (int m = 0; m < 4; m++)
      repsA.push_back(((m & 1) << bits[0]) | (((m >> 1) & 1) << bits[1]));
    for (int a : repsA)
      for (int b : repsA)
        u1pairs[n].push_back({a, b});
  }

  long long nT = 0, nInj = 0, nB = 0, nDet = 0;
  long long nUniv45 = 0, nOm0 = 0, nPure45 = 0, nU0 = 0, nU0_kosz = 0, nU1 = 0;
  map<int, long long> byB_b, byB_det, byB_univ, byB_u0, byB_u1, histUniv;

  for (size_t qi = 0; qi < reps.size(); qi++) {
    auto& Q = reps[qi];
    vector<int> mcol(MM, 0);
    for (int k = 0; k < 3; k++)
      for (int i = 0; i < 3; i++)
        for (int j = 0; j < MM; j++)
          if (Q[k] >> (i * MM + j) & 1) mcol[j] |= 1 << (k * 3 + i);
    auto rb = canon(mcol);
    set<int> pivs;
    for (int y : rb) pivs.insert(31 - __builtin_clz(y));
    vector<int> comp;
    for (int i = 0; i < 9; i++) if (!pivs.count(i)) comp.push_back(1 << i);
    vector<vector<int>> subs;
    subspaces(comp.size(), C, subs);
    for (auto& L : subs) {
      vector<int> ccol(C, 0);
      for (size_t r = 0; r < L.size(); r++) {
        int v = 0;
        for (size_t t = 0; t < comp.size(); t++) if (L[r] >> t & 1) v ^= comp[t];
        ccol[r] = v;
      }
      U T[3] = {0, 0, 0};
      for (int k = 0; k < 3; k++)
        for (int i = 0; i < 3; i++) {
          for (int g = 0; g < C; g++) if (ccol[g] >> (k * 3 + i) & 1) T[k] |= 1ULL << (i * 6 + g);
          for (int j = 0; j < MM; j++) if (Q[k] >> (i * MM + j) & 1) T[k] |= 1ULL << (i * 6 + C + j);
        }
      nT++;
      {
        Basis tb;
        for (int k = 0; k < 3; k++) tb.add(T[k]);
        bool bad = false;
        for (int lam = 1; lam < 64; lam++) {
          bool all3 = true;
          for (int i = 0; i < 3; i++) if (!tb.has((U)lam << (6 * i))) all3 = false;
          if (all3) bad = true;
        }
        if (bad) continue;
      }
      nInj++;
      int sum = 0;
      Basis all;
      for (int p = 1; p < 8; p++) {
        Basis lp;
        for (int k = 0; k < 3; k++) {
          U z = 0;
          for (int i = 0; i < 3; i++) if (p >> i & 1) z ^= (T[k] >> (6 * i)) & 63;
          lp.add(z); all.add(z);
        }
        sum += lp.rk;
      }
      int Bs = 36 - sum + all.rk;
      if (Bs < MINB) continue;
      nB++;
      if(MODE==5) printf("TABLE %d %zu %llu %llu %llu det=%d\n", Bs, qi,(unsigned long long)T[0],(unsigned long long)T[1],(unsigned long long)T[2],detLinear(T,2,1)!=0);
      byB_b[Bs]++;
      if (MODE != 1 && detLinear(T, 2, 1) == 0) continue;
      nDet++;
      byB_det[Bs]++;

      vector<U> teq(T, T + 3);
      vector<U> X = kernel(teq, 18);
      if (X.size() != 15) { fprintf(stderr, "rank error\n"); exit(2); }
      vector<Big> targets;
      targets.reserve(45);
      for (int p = 0; p < 3; p++)
        for (U y : X) {
          Big t = tensor(1 << p, y);
          Big t2 = tensor(1 << (3 + p), y << 18);
          for (int i = 0; i < 4; i++) t.w[i] ^= t2.w[i];
          targets.push_back(t);
        }

      auto caches = buildCache(tds, T);
      BigBasis zeroS;
      for (auto& tc : caches) for (auto& zt : tc.zeroTens) zeroS.add(zt);

      int du = 0;
      targetOkWithCache(zeroS, caches, targets, 0, 0, 0, 0, 0, MODE, &du);
      histUniv[du]++;
      if (du < 45) continue;
      nUniv45++;
      byB_univ[Bs]++;

      if (targetOkWithCache(zeroS, caches, targets, 3, 0, 0, 0, 0, MODE)) nPure45++;
      if (targetOkWithCache(zeroS, caches, targets, 4, 0, 0, 0, 0, MODE)) nOm0++;

      int plMask = 0;
      for (int a = 1; a < 8; a++)
        if (targetOkWithCache(zeroS, caches, targets, 1, a, 0, 0, 0, MODE)) plMask |= 1 << a;
      if (plMask) {
        if(MODE==5) printf("U0_PL %d %zu %llu %llu %llu pl=%d\n", Bs, qi, (unsigned long long)T[0], (unsigned long long)T[1], (unsigned long long)T[2],plMask);
        nU0++;
        byB_u0[Bs]++;
        if (koszulMoving(T) > 0) nU0_kosz++;
      }

      int u1cnt = 0;
      for (int n = 1; n < 8; n++) {
        for (auto [u0, u1] : u1pairs[n]) {
          if (targetOkWithCache(zeroS, caches, targets, 2, 0, n, u0, u1, MODE)) {
            u1cnt++;
            if (MODE == 5) {
              printf("U1_PAIR %d %zu %llu %llu %llu n=%d u0=%d u1=%d\n",
                     Bs, qi, (unsigned long long)T[0], (unsigned long long)T[1], (unsigned long long)T[2], n, u0, u1);
            } else if (MODE != 5) {
              break;
            }
          }
        }
        if (u1cnt && MODE != 5) break;
      }
      if (u1cnt) { nU1++; byB_u1[Bs]++; }

      if ((MODE == 0 || MODE == 5) && Bs >= 27 && u1cnt) {
        printf("U1_SURV %d %zu %llu %llu %llu | pl=%d u1=%d r1=%d kosz=%d\n",
               Bs, qi, (unsigned long long)T[0], (unsigned long long)T[1], (unsigned long long)T[2],
               plMask, u1cnt, rank1Transporters(T), koszulMoving(T));
      }
    }
  }

  printf("STATS mode=%d minB=%d Q=%ld orb=%zu T=%lld inj=%lld B=%lld det=%lld univ45=%lld om0=%lld pure45=%lld u0=%lld u0_kosz=%lld u1=%lld\n",
         MODE, MINB, totalQ, reps.size(), nT, nInj, nB, nDet, nUniv45, nOm0, nPure45, nU0, nU0_kosz, nU1);
  printf("BY_B_B"); for (auto& [k, v] : byB_b) printf(" %d:%lld", k, v); printf("\n");
  printf("BY_B_DET"); for (auto& [k, v] : byB_det) printf(" %d:%lld", k, v); printf("\n");
  printf("BY_B_UNIV"); for (auto& [k, v] : byB_univ) printf(" %d:%lld", k, v); printf("\n");
  printf("BY_B_U0"); for (auto& [k, v] : byB_u0) printf(" %d:%lld", k, v); printf("\n");
  printf("BY_B_U1"); for (auto& [k, v] : byB_u1) printf(" %d:%lld", k, v); printf("\n");
  printf("HIST_UNIV"); for (auto& [k, v] : histUniv) printf(" %d:%lld", k, v); printf("\n");
  return 0;
}
