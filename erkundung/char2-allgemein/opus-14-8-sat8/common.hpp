// Shared exact F_2 / F_4 helpers for the h=7 lift (opus-14-8-siebener).
#pragma once
#include <bits/stdc++.h>
using namespace std;
using U = uint64_t;
using V3 = array<U, 3>;  // 168-bit product tensors: left 6 bits x right 28 bits

inline int par(U x) { return __builtin_popcountll(x) & 1; }
inline int cross(int a, int b) {
  int x = 0;
  for (int i = 0; i < 3; i++) {
    int j = (i + 1) % 3, k = (i + 2) % 3;
    x |= (((a >> j & 1) & (b >> k & 1)) ^ ((a >> k & 1) & (b >> j & 1))) << i;
  }
  return x;
}
// carry-less product of small polynomials (coefficient i = power of z1)
inline int pmul(int a, int b) {
  int x = 0;
  while (b) { if (b & 1) x ^= a; b >>= 1; a <<= 1; }
  return x;
}
// evaluate a binary form in (z0,z1) at (1,omega): F4 element 0,1,2=w,3=w^2
inline int ev(int a) {
  int r = 0;
  for (int k = 0; k < 8; k++) if (a >> k & 1) r ^= (k % 3 == 0 ? 1 : k % 3 == 1 ? 2 : 3);
  return r;
}
// F4 packed arithmetic (2 bits per coordinate)
inline U fm(int a, U x) {
  U mask = 0x5555555555555555ULL, lo = x & mask, hi = (x >> 1) & mask;
  return (a & 1 ? x : 0) ^ (a & 2 ? (hi | ((hi ^ lo) << 1)) : 0);
}
struct GF {
  U b[32] = {}; U tag[32] = {}; int rk = 0;
  U add(U x, U t = 0) {
    while (x) {
      int i = (63 - __builtin_clzll(x)) / 2, k = (x >> (2 * i)) & 3;
      if (b[i]) { x ^= fm(k, b[i]); t ^= fm(k, tag[i]); }
      else { int v = k == 1 ? 1 : 5 - k; b[i] = fm(v, x); tag[i] = fm(v, t); rk++; return 0; }
    }
    return t;
  }
};
struct Lin {  // binary span, <=64 bits
  int n; vector<U> b; int rk = 0;
  Lin(int n = 64) : n(n), b(n) {}
  bool add(U x) {
    while (x) { int i = 63 - __builtin_clzll(x); if (b[i]) x ^= b[i]; else { b[i] = x; rk++; return true; } }
    return false;
  }
  U red(U x) const { for (int i = n - 1; i >= 0; i--) if ((x >> i & 1) && b[i]) x ^= b[i]; return x; }
  vector<U> ker() const {
    vector<U> r;
    for (int j = 0; j < n; j++) if (!b[j]) {
      U x = 1ull << j;
      for (int i = 0; i < n; i++) if (b[i] && par(b[i] & x)) x |= 1ull << i;
      r.push_back(x);
    }
    return r;
  }
};
inline V3 xo(V3 x, const V3& y) { for (int i = 0; i < 3; i++) x[i] ^= y[i]; return x; }
inline bool zero3(const V3& x) { return !(x[0] | x[1] | x[2]); }
struct Big {  // binary span in F2^168
  array<V3, 168> b{}; int rk = 0;
  bool add(V3 x) {
    for (int i = 2; i >= 0; i--)
      while (x[i]) {
        int k = i * 64 + 63 - __builtin_clzll(x[i]);
        if (b[k][i]) for (int j = 0; j <= i; j++) x[j] ^= b[k][j];
        else { b[k] = x; rk++; return true; }
      }
    return false;
  }
  V3 red(V3 x) const {
    for (int i = 2; i >= 0; i--)
      while (x[i]) {
        int k = i * 64 + 63 - __builtin_clzll(x[i]);
        if (!b[k][i]) return x;  // cannot reduce leading bit: stop (not canonical)
        for (int j = 0; j <= i; j++) x[j] ^= b[k][j];
      }
    return x;
  }
  V3 fullred(V3 x) const {  // canonical remainder
    for (int k = 167; k >= 0; k--)
      if ((x[k / 64] >> (k % 64) & 1) && b[k][k / 64]) x = xo(x, b[k]);
    return x;
  }
  bool has(V3 x) const { return zero3(fullred(x)); }
};
// product tensor a (6 bits: a0 = coefficient of z0, a1<<3) times right pair b (28 bits)
inline V3 ten(int a, U b) {
  V3 x{};
  for (int i = 0; i < 6; i++) if (a >> i & 1) {
    int q = 28 * i / 64, r = 28 * i % 64;
    x[q] ^= b << r;
    if (r > 36) x[q + 1] ^= b >> (64 - r);
  }
  return x;
}
// Brent target tau_{i,j} (rho order: right row swap)
inline V3 target(int i, int j) { return xo(ten(1 << i, 1ull << (14 + j)), ten(1 << (i + 3), 1ull << j)); }

struct Model {
  string name; int s; int pts[3]; U G[7][3];
  vector<vector<pair<int, int>>> shifts;
  int k() const { return 7 - s; }
  int Gx(int g, U x) const { int w = 0; for (int i = 0; i < 3; i++) w |= par(G[g][i] & x) << i; return w; }
};
inline vector<Model> read_models(istream& in) {
  int n; in >> n; vector<Model> ms(n);
  for (auto& m : ms) {
    in >> m.name >> m.s; for (int i = 0; i < m.s; i++) in >> m.pts[i];
    for (auto& g : m.G) for (auto& r : g) in >> r;
    int ns; in >> ns; m.shifts.resize(ns);
    for (auto& s : m.shifts) { int l; in >> l; s.resize(l); for (auto& p : s) in >> p.first >> p.second; }
  }
  return ms;
}
// Y-table M: bit index k*14 + r*7 + g (k: coefficient of z_k, r: row, g: column)
inline int qent(U M, int r, int g) { return (M >> (r * 7 + g) & 1) | ((M >> (14 + r * 7 + g) & 1) << 1); }
