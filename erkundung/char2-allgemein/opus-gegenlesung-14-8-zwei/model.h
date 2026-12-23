// model.h -- one linear six-space model: X, allowed right spaces, products, targets, paths.
// Own code (see linreg.cpp for the layout).
#pragma once
#include "gf2.h"
typedef Vec<3> P168; typedef Vec<2> P126;
// ---------- tests on one table ----------
struct Model {
  array<int,4> t; vector<int> X;  // X basis, 18-bit embedded
  int GX[14][6];                   // G_g X_s, 3 bits
};
static Model make_model(const array<int,4>& t) {
  Model M; M.t = t;
  vector<u64> eq(t.begin(), t.end());
  auto ns = nullspace64(eq, 18);
  for (u64 x : ns) M.X.push_back((int)x);
  assert(M.X.size() == 14);
  for (int s = 0; s < 14; s++) for (int g = 0; g < 6; g++) M.GX[s][g] = (M.X[s] >> (3 * g)) & 7;
  return M;
}
// allowed right spaces for left (a0,a1): unknowns c bit j*14+s
static vector<u64> allowed(const Model& M, int a0, int a1) {
  vector<u64> eqs;
  auto addeq = [&](vector<pair<int,int>> terms) { // terms: (a, slot j, label g) meaning a x G_g x_j
    for (int o = 0; o < 3; o++) { u64 e = 0; for (auto [a, jg] : terms) { int j = jg >> 3, g = jg & 7; for (int s = 0; s < 14; s++) if (crs(a, M.GX[s][g]) >> o & 1) e ^= 1ull << (j * 14 + s); } eqs.push_back(e); }
  };
  for (int g = 0; g < 4; g++) {
    addeq({{a0, 0 << 3 | g}});
    addeq({{a0, 1 << 3 | g}, {a1, 0 << 3 | g}});
    addeq({{a1, 1 << 3 | g}});
  }
  addeq({{a0, 0 << 3 | 4}});
  addeq({{a0, 1 << 3 | 4}, {a0, 0 << 3 | 5}, {a1, 0 << 3 | 4}});
  addeq({{a0, 1 << 3 | 5}, {a1, 1 << 3 | 4}, {a1, 0 << 3 | 5}});
  addeq({{a1, 1 << 3 | 5}});
  return nullspace64(eqs, 28);
}
static P168 prod(int a0, int a1, u64 c) {
  P168 v;
  for (int k = 0; k < 2; k++) { int a = k ? a1 : a0; for (int i = 0; i < 3; i++) if (a >> i & 1) for (int j = 0; j < 2; j++) for (int s = 0; s < 14; s++) if (c >> (j * 14 + s) & 1) v.flip(((k * 3 + i) * 2 + j) * 14 + s); }
  return v;
}
static P168 target(int i, int s) { P168 v; v.flip(((0 * 3 + i) * 2 + 1) * 14 + s); v.flip(((1 * 3 + i) * 2 + 0) * 14 + s); return v; }
static P126 path(const P168& x) {
  P126 r;
  for (int k = 0; k < 2; k++) for (int i = 0; i < 3; i++) for (int j = 0; j < 2; j++) for (int s = 0; s < 14; s++)
    if (x.get(((k * 3 + i) * 2 + j) * 14 + s)) {
      if (k == 0 && j == 0) r.flip(0 * 42 + i * 14 + s);
      if (k == 1 && j == 1) r.flip(1 * 42 + i * 14 + s);
      r.flip(2 * 42 + i * 14 + s);
    }
  return r;
}
static int bstar_direct(const Model& M) {
  vector<u64> vecs;
  for (int p = 1; p < 8; p++) {
    vector<u64> eqs;
    for (int g = 0; g < 6; g++) for (int o = 0; o < 3; o++) { u64 e = 0; for (int s = 0; s < 14; s++) if (crs(p, M.GX[s][g]) >> o & 1) e |= 1ull << s; eqs.push_back(e); }
    for (u64 y : nullspace64(eqs, 14)) { u64 v = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) v |= y << (14 * i); vecs.push_back(v); }
  }
  return rank64(vecs);
}
