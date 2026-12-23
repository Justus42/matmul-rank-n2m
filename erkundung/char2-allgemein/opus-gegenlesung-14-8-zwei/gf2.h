// Small GF(2) / GF(4) helpers shared by the own programs of this review.
// Own code; nothing is taken from the report folders.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

template <int W> struct Vec {
  u64 w[W];
  Vec() { memset(w, 0, sizeof w); }
  bool get(int b) const { return (w[b >> 6] >> (b & 63)) & 1; }
  void flip(int b) { w[b >> 6] ^= 1ull << (b & 63); }
  void operator^=(const Vec& o) { for (int i = 0; i < W; i++) w[i] ^= o.w[i]; }
  bool zero() const { for (int i = 0; i < W; i++) if (w[i]) return false; return true; }
  int top() const { for (int i = W - 1; i >= 0; i--) if (w[i]) return i * 64 + 63 - __builtin_clzll(w[i]); return -1; }
  bool operator<(const Vec& o) const { for (int i = W - 1; i >= 0; i--) if (w[i] != o.w[i]) return w[i] < o.w[i]; return false; }
  bool operator==(const Vec& o) const { for (int i = 0; i < W; i++) if (w[i] != o.w[i]) return false; return true; }
};

// echelon basis keyed by the highest set bit
template <int W> struct Ech {
  vector<Vec<W>> b; vector<char> has; int rk = 0;
  Ech() : b(W * 64), has(W * 64, 0) {}
  Vec<W> red(Vec<W> x) const {
    for (int t = W * 64 - 1; t >= 0; t--) if (x.get(t) && has[t]) x ^= b[t];
    return x;
  }
  bool add(Vec<W> x) {
    x = red(x); int t = x.top(); if (t < 0) return false;
    b[t] = x; has[t] = 1; rk++; return true;
  }
  bool in(const Vec<W>& x) const { return red(x).zero(); }
};

// rank of a list of small vectors (up to 64 bits)
static inline int rank64(vector<u64> v) {
  int r = 0;
  for (int bit = 63; bit >= 0; bit--) {
    int piv = -1;
    for (int i = r; i < (int)v.size(); i++) if (v[i] >> bit & 1) { piv = i; break; }
    if (piv < 0) continue;
    swap(v[r], v[piv]);
    for (int i = 0; i < (int)v.size(); i++) if (i != r && (v[i] >> bit & 1)) v[i] ^= v[r];
    r++;
  }
  return r;
}

// null space of equations (each a mask over n<=64 unknowns): returns basis of solutions
static inline vector<u64> nullspace64(const vector<u64>& eqs, int n) {
  vector<u64> rows; vector<int> pc;
  for (u64 e : eqs) {
    for (size_t r = 0; r < rows.size(); r++) if (e >> pc[r] & 1) e ^= rows[r];
    if (!e) continue;
    int p = 63 - __builtin_clzll(e);
    for (size_t r = 0; r < rows.size(); r++) if (rows[r] >> p & 1) rows[r] ^= e;
    rows.push_back(e); pc.push_back(p);
  }
  vector<char> isp(n, 0); for (int p : pc) isp[p] = 1;
  vector<u64> out;
  for (int f = 0; f < n; f++) if (!isp[f]) {
    u64 x = 1ull << f;
    for (size_t r = 0; r < rows.size(); r++) if (rows[r] >> f & 1) x |= 1ull << pc[r];
    out.push_back(x);
  }
  return out;
}

static inline int par(u64 x) { return __builtin_parityll(x); }
// cross product in F2^3 (bit i = coordinate i)
static inline int crs(int a, int b) {
  int r = 0;
  for (int i = 0; i < 3; i++) {
    int j = (i + 1) % 3, k = (i + 2) % 3;
    r |= (((a >> j) & (b >> k) & 1) ^ ((a >> k) & (b >> j) & 1)) << i;
  }
  return r;
}

// GF(4): 0,1,2=w,3=w^2=w+1
static inline int f4m(int a, int b) {
  static const int T[4][4] = {{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};
  return T[a][b];
}
static inline int f4inv(int a) { return a == 1 ? 1 : a == 2 ? 3 : 2; }
static inline int rank4(vector<vector<int>> M) {
  int r = 0, n = M.size(); if (!n) return 0; int m = M[0].size();
  for (int c = 0; c < m && r < n; c++) {
    int p = -1; for (int i = r; i < n; i++) if (M[i][c]) { p = i; break; }
    if (p < 0) continue; swap(M[r], M[p]);
    int iv = f4inv(M[r][c]); for (int& x : M[r]) x = f4m(x, iv);
    for (int i = 0; i < n; i++) if (i != r && M[i][c]) { int f = M[i][c]; for (int j = 0; j < m; j++) M[i][j] ^= f4m(f, M[r][j]); }
    r++;
  }
  return r;
}
// kernel of n x m matrix over GF(4): all nonzero solutions up to scalar, returned as list
static inline vector<vector<int>> ker4(const vector<vector<int>>& M, int m) {
  vector<vector<int>> out; int total = 1; for (int i = 0; i < m; i++) total *= 4;
  for (int x = 1; x < total; x++) {
    vector<int> c(m); int y = x; for (int i = 0; i < m; i++) { c[i] = y & 3; y >>= 2; }
    int lead = 0; for (int i = 0; i < m; i++) if (c[i]) { lead = c[i]; break; }
    if (lead != 1) continue;  // projective normalisation
    bool ok = true;
    for (auto& row : M) { int s = 0; for (int i = 0; i < m; i++) s ^= f4m(row[i], c[i]); if (s) { ok = false; break; } }
    if (ok) out.push_back(c);
  }
  return out;
}
