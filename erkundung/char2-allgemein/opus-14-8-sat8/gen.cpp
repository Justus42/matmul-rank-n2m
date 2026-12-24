// Y-tables for h=7, u=1,2 in the dim V_sat=7 models.
// W_G = L_1(G;z) T_1 + L_2(G;z) T_2 with K_0=0 and dim K_1=2.  On every extra
// Y-block at point p with right form rho(z) the divided error p x G rho(z) equals
// delta_b(L(G;z)) for a linear delta_b: F2^2 -> p^perp; the delta_b are jointly
// injective.  Either one delta_b is bijective (family A1) or two blocks have
// rank-one delta_b with different kernels (family A2).  Every Y-table
// M=(L_1,L_2) is generated up to row GL2, inner GL2 and the model shifts.
#include "common.hpp"

struct Ctx {
  const Model& m;
  vector<U> shiftvec(U M) const {  // translation vectors of the shifts at M
    vector<U> out;
    for (auto& s : m.shifts) {
      U w = 0;
      for (auto [i, j] : s)
        for (int k = 0; k < 2; k++) for (int r = 0; r < 2; r++)
          if (M >> (k * 14 + r * 7 + j) & 1) w ^= 1ull << (k * 14 + r * 7 + i);
      out.push_back(w);
    }
    return out;
  }
  U shiftred(U M) const {
    Lin L(28); for (U w : shiftvec(M)) L.add(w);
    return L.red(M);
  }
};
// apply inner S (z -> S z) to a linear form f (bit0 z0, bit1 z1): f(Sz)
static int innerf(int f, int S) {  // S as 4 bits: column images of z0,z1
  // f(S z) = f0*(S z)_0 + f1*(S z)_1 ; (S z)_i = S_i0 z0 + S_i1 z1
  int s00 = S & 1, s01 = S >> 1 & 1, s10 = S >> 2 & 1, s11 = S >> 3 & 1;
  int f0 = f & 1, f1 = f >> 1 & 1;
  int c0 = (f0 & s00) ^ (f1 & s10), c1 = (f0 & s01) ^ (f1 & s11);
  return c0 | (c1 << 1);
}
static const int GL2[6] = {0b1001, 0b0110, 0b1011, 0b1101, 0b0111, 0b1110};
static U transform(U M, int R, int S) {  // row matrix R, inner S
  int q[2][7];
  for (int r = 0; r < 2; r++) for (int g = 0; g < 7; g++) q[r][g] = innerf(qent(M, r, g), S);
  int r00 = R & 1, r01 = R >> 1 & 1, r10 = R >> 2 & 1, r11 = R >> 3 & 1;
  U out = 0;
  for (int g = 0; g < 7; g++) {
    int n0 = (r00 ? q[0][g] : 0) ^ (r01 ? q[1][g] : 0), n1 = (r10 ? q[0][g] : 0) ^ (r11 ? q[1][g] : 0);
    int n[2] = {n0, n1};
    for (int r = 0; r < 2; r++) for (int k = 0; k < 2; k++) if (n[r] >> k & 1) out |= 1ull << (k * 14 + r * 7 + g);
  }
  return out;
}
static int detq(U M, int a, int b) { return pmul(qent(M, 0, a), qent(M, 1, b)) ^ pmul(qent(M, 1, a), qent(M, 0, b)); }

int main(int argc, char** argv) {
  // optional arguments: a model name, and -fault=<stage> for the counter-checks
  string only, FAULT;
  for (int i = 1; i < argc; i++) { string a = argv[i]; if (a.rfind("-fault=", 0) == 0) FAULT = a.substr(7); else only = a; }
  auto ms = read_models(cin);
  for (auto& m : ms) {
    if (!only.empty() && m.name != only) continue;
    Ctx C{m};
    int k = m.k();
    vector<int> ro; for (int i = k; i < 7; i++) ro.push_back(i);
    auto rankone_ok = [&](U M) {
      for (size_t a = 0; a < ro.size(); a++) for (size_t b = a + 1; b < ro.size(); b++)
        if (!ev(detq(M, ro[a], ro[b])) && FAULT != "minor") return false;
      return true;
    };
    auto canon = [&](U M) {
      U best = ~0ull;
      for (int R : GL2) for (int S : GL2) best = min(best, C.shiftred(transform(M, R, S)));
      return best;
    };
    // pure hull dimension
    Big Btau; vector<U> W[8];
    for (int p = 1; p < 8; p++) {
      Lin L(14);
      for (int g = 0; g < 7; g++) for (int j = 0; j < 3; j++) {
        U w = 0; for (int i = 0; i < 3; i++) if (cross(p, 1 << i) >> j & 1) w ^= m.G[g][i];
        L.add(w);
      }
      W[p] = L.ker();
      for (U x : W[p]) Btau.add(xo(ten(p, x << 14), ten(p << 3, x)));
    }
    unordered_map<U, string> found;
    long gen1 = 0, gen2 = 0;
    // ---- family A1: one block with bijective delta
    for (int p = 1; p < 8; p++) {
      int d[2], c = 0; for (int y = 1; y < 8; y++) if (!par(y & p) && c < 2) d[c++] = y;
      auto coord = [&](int y) { // y in p^perp = c0 d0 + c1 d1
        for (int c0 = 0; c0 < 2; c0++) for (int c1 = 0; c1 < 2; c1++) if (((c0 ? d[0] : 0) ^ (c1 ? d[1] : 0)) == y) return c0 | (c1 << 1);
        assert(false); return 0;
      };
      map<U, U> img;  // value (two 7-bit rows) -> representative x
      for (U x = 0; x < (1u << 14); x++) {
        U v = 0;
        for (int g = 0; g < 7; g++) { int cc = coord(cross(p, m.Gx(g, x))); v |= U(cc & 1) << g; v |= U(cc >> 1) << (7 + g); }
        img.emplace(v, x);
      }
      vector<pair<U, U>> iv(img.begin(), img.end());
      for (auto& [v0, x0] : iv) for (auto& [v1, x1] : iv) {
        U M = v0 | (v1 << 14);
        if (!rankone_ok(M)) continue;
        if (C.shiftred(M) != M) continue;
        gen1++;
        U cm = canon(M);
        if (!found.count(cm)) found[cm] = "A1 p=" + to_string(p) + " x0=" + to_string(x0) + " x1=" + to_string(x1);
      }
    }
    // ---- family A2: two blocks with rank-one delta and different kernels
    for (int i : ro) for (int j : ro) if (i != j)
      for (int pb = 1; pb < 8; pb++) for (int pc = 1; pc < 8; pc++) {
        int ai = m.pts[i - k], aj = m.pts[j - k];
        if (pb == ai || pc == aj) continue;
        int db = cross(pb, ai), dc = cross(pc, aj);
        auto rows = [&](int p, int dd) {
          map<U, U> R;
          for (U x = 0; x < (1u << 14); x++) {
            bool ok = true; U r = 0;
            for (int g = 0; g < 7 && ok; g++) {
              int w = m.Gx(g, x);
              if (par(w & dd)) { ok = false; break; }
              int y = cross(p, w);
              if (y) { assert(y == dd); r |= 1ull << g; }
            }
            if (ok) R.emplace(r, x);
          }
          return vector<pair<U, U>>(R.begin(), R.end());
        };
        auto Rb = rows(pb, db), Rc = rows(pc, dc);
        for (auto& [r0, x0] : Rb) { if (!(r0 >> i & 1)) continue;
         for (auto& [r1, x1] : Rb) { if (r1 >> i & 1) continue;   // L_1(G_i) = z0
          for (auto& [s0, y0] : Rc) for (auto& [s1, y1] : Rc) {
            int f = (s0 >> j & 1) | ((s1 >> j & 1) << 1);
            if (f != 1 && f != 2) continue;                       // L_2(G_j) in {z0,z1}
            U M = r0 | (s0 << 7) | (r1 << 14) | (s1 << 21);
            if (!rankone_ok(M)) continue;
            if (C.shiftred(M) != M) continue;
            gen2++;
            U cm = canon(M);
            if (!found.count(cm)) found[cm] = "A2 i=" + to_string(i) + " j=" + to_string(j) + " pb=" + to_string(pb) + " pc=" + to_string(pc) + " x=" + to_string(x0) + "," + to_string(x1) + " y=" + to_string(y0) + "," + to_string(y1);
          }}}
      }
    // ---- filters: c, H0 rows, h=7, F4 rank 14 and relation rank 3
    int cnt[5] = {}; vector<pair<U, int>> out;
    vector<U> keys; for (auto& [M, s] : found) keys.push_back(M);
    sort(keys.begin(), keys.end());
    for (U M : keys) {
      cnt[0]++;
      // coefficient map V -> F2^4
      Lin Cm(7); vector<U> colv(7);
      for (int g = 0; g < 7; g++) { U v = 0; for (int r = 0; r < 2; r++) for (int kk = 0; kk < 2; kk++) v |= U(M >> (kk * 14 + r * 7 + g) & 1) << (2 * r + kk); colv[g] = v; }
      Lin rowsp(4); for (int g = 0; g < 7; g++) rowsp.add(colv[g]);
      int c = 7 - rowsp.rk;
      if (c > 4) continue;
      // H0 basis: kernel of G -> colv
      vector<U> H0;
      for (U s = 1; s < 128; s++) { U v = 0; for (int g = 0; g < 7; g++) if (s >> g & 1) v ^= colv[g]; if (!v) H0.push_back(s); }
      Lin h0(7); vector<U> h0b; for (U s : H0) if (h0.add(s)) h0b.push_back(s);
      assert((int)h0b.size() == c);
      Lin rf(14); int rr = 0;
      for (U s : h0b) for (int jj = 0; jj < 3; jj++) { U f = 0; for (int g = 0; g < 7; g++) if (s >> g & 1) f ^= m.G[g][jj]; rr += rf.add(f); }
      if (rr != 3 * c && FAULT != "h0") continue;
      cnt[1]++;
      int q[2][7]; for (int r = 0; r < 2; r++) for (int g = 0; g < 7; g++) q[r][g] = qent(M, r, g);
      auto det = [&](int a, int b) { return pmul(q[0][a], q[1][b]) ^ pmul(q[1][a], q[0][b]); };
      int i0 = -1, i1 = -1;
      for (int a = 0; a < 7 && i0 < 0; a++) for (int b = a + 1; b < 7; b++) if (ev(det(a, b))) { i0 = a; i1 = b; break; }
      if (i0 < 0) { assert(FAULT == "minor"); continue; }
      int syz[5][7] = {}; vector<int> oth; for (int a = 0; a < 7; a++) if (a != i0 && a != i1) oth.push_back(a);
      Lin Wc(7);
      for (int kk = 0; kk < 5; kk++) {
        int a = oth[kk]; syz[kk][a] = det(i0, i1); syz[kk][i0] = det(a, i1); syz[kk][i1] = det(i0, a);
        for (int l = 0; l < 3; l++) { U v = 0; for (int g = 0; g < 7; g++) if (syz[kk][g] >> l & 1) v |= 1ull << g; Wc.add(v); }
      }
      if (Wc.rk < 7 && FAULT != "h7") continue;
      cnt[2]++;
      GF ff; U rel = 0; int sz = 0;
      for (int kk = 0; kk < 5; kk++) for (int jj = 0; jj < 3; jj++) {
        U v = 0;
        for (int g = 0; g < 7; g++) { U zz = 0; for (int a = 0; a < 14; a++) if (m.G[g][jj] >> a & 1) zz ^= 1ull << (2 * a); v ^= fm(ev(syz[kk][g]), zz); }
        U t = ff.add(v, 1ull << (2 * sz)); if (t) rel = t; sz++;
      }
      if (ff.rk != 14 && FAULT != "f4") continue;
      GF fr; for (int jj = 0; jj < 3; jj++) { U w = 0; for (int kk = 0; kk < 5; kk++) w |= ((rel >> (2 * (3 * kk + jj))) & 3) << (2 * kk); fr.add(w); }
      if (fr.rk != 3 && FAULT != "f4") continue;
      cnt[3]++;
      out.push_back({M, c});
    }
    cout << "MODEL " << m.name << " Bstar " << Btau.rk << " generated A1 " << gen1 << " A2 " << gen2
         << " classes " << cnt[0] << " c<=4,H0 " << cnt[1] << " h=7 " << cnt[2] << " F4 " << cnt[3] << "\n";
    map<int, int> byc; for (auto [M, c] : out) byc[c]++;
    for (auto [c, n] : byc) cout << "  c=" << c << " " << n << "\n";
    cerr << m.name << " " << out.size() << "\n";
    ofstream f("ytables-" + m.name + ".txt");
    for (auto [M, c] : out) f << M << " " << c << " " << found[M] << "\n";
  }
}
