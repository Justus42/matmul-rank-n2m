// o18.cpp -- own implementation of the full output lift (O18) of DE par. 4 for u = 3,
// Y' = Y_pure (all Y products pure, DE par. 1.2 / UZ par. 6.1), linear six-space models.
// Also reports the normal rank l = rank L^T and the best value of rank(a,z) - rank(z).
// Input: lines "qi rep t0 t1 t2 t3" (own layout, see linreg.cpp) on stdin.
#include "model.h"
typedef Vec<4> K256;

static inline int Qk(int q, int i, int j) { return q >> (3 * j + i) & 1; }
// polynomials over F2 in z as bitmasks
static u64 pm(u64 a, u64 b) { u64 r = 0; while (b) { if (b & 1) r ^= a; a <<= 1; b >>= 1; } return r; }

// argv[1] (optional, default 7): bit 0 keeps d in the key, bit 1 keeps xi, bit 2 keeps E (diagnostic only).
int main(int argc, char** argv) {
  int keep = argc > 1 ? atoi(argv[1]) : 7;
  string line; int cnt = 0, pass18 = 0;
  map<int,int> lhist, besth, fullh;
  while (getline(cin, line)) {
    istringstream is(line); int qi, rep; array<int,4> t; if (!(is >> qi >> rep >> t[0] >> t[1] >> t[2] >> t[3])) continue;
    Model M = make_model(t); cnt++;
    // ---- relation R(z) on the chart v = (1,z): moving coefficients (s_i, z s_i)
    u64 E[3][4];
    for (int i = 0; i < 3; i++) for (int k = 0; k < 4; k++) { int m = (t[k] >> 12) & 63; E[i][k] = (Qk(m, i, 1) ? 1 : 0) ^ (Qk(m, i, 0) ? 2 : 0); }
    u64 r[4] = {};
    for (int k = 0; k < 4; k++) { int c[3], n = 0; for (int j = 0; j < 4; j++) if (j != k) c[n++] = j;
      int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
      for (auto& pp : perm) r[k] ^= pm(pm(E[0][c[pp[0]]], E[1][c[pp[1]]]), E[2][c[pp[2]]]); }
    assert(r[0] | r[1] | r[2] | r[3]);
    u64 R[3][6] = {};
    for (int i = 0; i < 3; i++) for (int g = 0; g < 6; g++) for (int k = 0; k < 4; k++) if (t[k] >> (3 * g + i) & 1) R[i][g] ^= r[k];
    for (int i = 0; i < 3; i++) { assert(pm(R[i][4], 2) == R[i][5]); }
    for (int i = 0; i < 3; i++) { u64 s = 0; for (int k = 0; k < 4; k++) s ^= pm(r[k], E[i][k]); assert(s == 0); }
    // ---- Y_pure, B*, target map
    Ech<3> Yp; Ech<2> YpP;
    for (int a = 1; a < 64; a++) {
      int a0 = a & 7, a1 = a >> 3; if (crs(a0, a1)) continue;
      int p = a0 ? a0 : a1;
      // pure: both rho slots in W_p* : add equations G_g x_j x p = 0
      vector<u64> eqs;
      for (int j = 0; j < 2; j++) for (int g = 0; g < 6; g++) for (int o = 0; o < 3; o++) { u64 e = 0; for (int s = 0; s < 14; s++) if (crs(p, M.GX[s][g]) >> o & 1) e ^= 1ull << (j * 14 + s); eqs.push_back(e); }
      auto ns = nullspace64(eqs, 28);
      for (u64 c : ns) { P168 v = prod(a0, a1, c); Yp.add(v); YpP.add(path(v)); }
    }
    int ytk = Yp.rk - YpP.rk;
    // target slices mod Y_pure, with their L^T images
    vector<P168> TA(168); vector<char> has(168, 0); vector<int> TAn(168, 0); vector<int> TAidx(168, 0); int rta = 0;
    for (int i = 0; i < 3; i++) for (int s = 0; s < 14; s++) {
      P168 v = Yp.red(target(i, s));
      int n = 0; for (int g = 0; g < 6; g++) { int c = crs(1 << i, M.GX[s][g]); for (int o = 0; o < 3; o++) if (c >> o & 1) n |= 1 << (3 * g + o); }
      for (int b = 167; b >= 0; b--) if (v.get(b)) { if (has[b]) { v ^= TA[b]; n ^= TAn[b]; } else { TA[b] = v; has[b] = 1; TAn[b] = n; TAidx[b] = 1 << rta; rta++; break; } }
      if (v.zero()) assert(n == 0);
    }
    // L^T rank l (normal rank)
    vector<u64> Lt; for (int i = 0; i < 3; i++) for (int s = 0; s < 14; s++) { int n = 0; for (int g = 0; g < 6; g++) { int c = crs(1 << i, M.GX[s][g]); for (int o = 0; o < 3; o++) if (c >> o & 1) n |= 1 << (3 * g + o); } Lt.push_back(n); }
    int l = rank64(Lt); lhist[l]++;
    // ---- Omega candidates
    map<K256, vector<int>> grp18;  // key -> list of a_t (18-bit coordinates)
    for (int a = 1; a < 64; a++) {
      int a0 = a & 7, a1 = a >> 3; int N = crs(a0, a1); if (!N) continue;
      auto sol = allowed(M, a0, a1);
      int d = sol.size();
      for (int m = 1; m < (1 << d); m++) {
        u64 c = 0; for (int i = 0; i < d; i++) if (m >> i & 1) c ^= sol[i];
        int Gx[2][6] = {};
        for (int j = 0; j < 2; j++) for (int g = 0; g < 6; g++) for (int s = 0; s < 14; s++) if (c >> (j * 14 + s) & 1) Gx[j][g] ^= M.GX[s][g];
        int lam = 0;
        for (int g = 0; g < 4; g++) { assert(Gx[0][g] == 0 || Gx[0][g] == a0); assert(Gx[1][g] == (Gx[0][g] ? a1 : 0)); if (Gx[0][g]) lam |= 1 << g; }
        int e0 = Gx[0][4] ? 1 : 0, e1 = Gx[1][5] ? 1 : 0;
        assert(Gx[0][4] == (e0 ? a0 : 0) && Gx[1][5] == (e1 ? a1 : 0) && (Gx[1][4] ^ Gx[0][5]) == ((e0 ? a1 : 0) ^ (e1 ? a0 : 0)));
        lam |= e0 << 4 | e1 << 5;
        int n = 0; for (int g = 0; g < 6; g++) if (lam >> g & 1) for (int o = 0; o < 3; o++) if (N >> o & 1) n |= 1 << (3 * g + o);
        // xi(z)
        u64 gp[3] = {};
        for (int i = 0; i < 3; i++) { for (int g = 0; g < 4; g++) if (lam >> g & 1) gp[i] ^= R[i][g]; gp[i] ^= pm(R[i][4], (u64)(e0 | e1 << 1)); }
        u64 xi = 0, x0 = 0; for (int i = 0; i < 3; i++) { if (a1 >> i & 1) xi ^= gp[i]; if (a0 >> i & 1) x0 ^= gp[i]; }
        assert(x0 == pm(xi, 2)); assert(xi < 32);
        // raw error T(z) = W_G0 / z1 = W_G1 / z0, six bits
        assert(crs(a0, Gx[0][4]) == 0 && crs(a1, Gx[1][5]) == 0);
        int ez0 = crs(a0, Gx[1][4]) ^ crs(a1, Gx[0][4]), ez1 = crs(a1, Gx[1][4]);
        assert(ez0 == crs(a0, Gx[0][5]) && ez1 == (crs(a0, Gx[1][5]) ^ crs(a1, Gx[0][5])));
        int err = ez0 | ez1 << 3;
        // s, r, d for O18
        P168 v = Yp.red(prod(a0, a1, c)); int sidx = 0, Mn = 0;
        for (int b = 167; b >= 0; b--) if (v.get(b) && has[b]) { v ^= TA[b]; sidx ^= TAidx[b]; Mn ^= TAn[b]; }
        int dd = n ^ Mn;
        K256 key; for (int b = 0; b < 168; b++) if (v.get(b)) key.flip(b);
        if (keep & 1) for (int b = 0; b < 18; b++) if (dd >> b & 1) key.flip(168 + b);
        if (keep & 2) for (int b = 0; b < 5; b++) if (xi >> b & 1) key.flip(186 + b);
        if (keep & 4) for (int b = 0; b < 6; b++) if (err >> b & 1) key.flip(191 + b);
        grp18[key].push_back(sidx);
      }
    }
    assert(rta == 18);
    // enumerate key spaces of dim <= 3 spanned by group keys
    int best = -1;
    auto test = [&](map<K256, vector<int>>& grp, int need) {
      vector<K256> keys; for (auto& [k, v] : grp) if (!k.zero()) keys.push_back(k);
      auto ok = [&](vector<K256> gens) {
        vector<K256> el{K256()}; for (auto& g : gens) { int n = el.size(); for (int i = 0; i < n; i++) { K256 x = el[i]; x ^= g; el.push_back(x); } }
        vector<u64> rows, crow;
        for (int i = 0; i < (int)el.size(); i++) { auto it = grp.find(el[i]); if (it == grp.end()) continue; crow.push_back(i); for (int s : it->second) rows.push_back((u64)s | ((u64)i << 18)); }
        int v = rank64(rows) - rank64(crow); best = max(best, v);
        return v >= need;
      };
      if (ok({})) return true;
      int n = keys.size();
      for (int i = 0; i < n; i++) { if (ok({keys[i]})) return true;
        for (int j = i + 1; j < n; j++) { if (ok({keys[i], keys[j]})) return true;
          for (int k = j + 1; k < n; k++) { K256 x = keys[i]; x ^= keys[j]; if (x == keys[k]) continue; if (ok({keys[i], keys[j], keys[k]})) return true; } } }
      return false;
    };
    bool p18 = test(grp18, 18);
    // unrestricted value: all candidates, key space = span of all keys
    Ech<4> AZ, Z; for (auto& [k, v] : grp18) { Z.add(k); for (int a : v) { K256 x = k; for (int b = 0; b < 18; b++) if (a >> b & 1) x.flip(200 + b); AZ.add(x); } }
    int full = AZ.rk - Z.rk; fullh[full]++;
    printf("table %d %d %d %d (Q %d%s): Y_pure target kernel %d, l %d, groups %zu, best rank(a,z)-rank(z) %d (all keys %d), O18 %s\n", t[0], t[1], t[2], t[3], qi, rep ? " rep" : "", ytk, l, grp18.size(), best, full, p18 ? "passes" : "fails");
    besth[best]++;
    pass18 += p18;
  }
  printf("key parts %d, models %d, O18 (u=3, Y'=Y_pure) passes %d\n", keep, cnt, pass18);
  printf("best rank(a,z)-rank(z):"); for (auto [a, b] : besth) printf(" %d:%d", a, b); printf("\n");
  printf("all keys rank(a,z)-rank(z):"); for (auto [a, b] : fullh) printf(" %d:%d", a, b); printf("\n");
  printf("normal rank l:"); for (auto [a, b] : lhist) printf(" %d:%d", a, b); printf("\n");
}
