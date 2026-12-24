// Independent check of the two linear kernels used by lift.cpp.
// For the first 300 Y-tables of every model it takes random elements of
//  * the Omega kernel omega(a): right pair B=(x0,x1) and raw values T_1, T_2,
//  * the block kernel blocks(p): right pair (x0,x1) and divided error (d1,d2),
// and recomputes the defining polynomial identities directly:
//   ell(z) x G rho(z) = L_1(G;z) T_1(z) + L_2(G;z) T_2(z),  ell . T_i = 0,
//   p x G rho(z)      = d1 L_1(G;z) + d2 L_2(G;z)    (coefficientwise in z).
#define main lift_main
#include "lift.cpp"
#undef main

int main(int argc, char** argv) {
  ginit();
  ifstream mf(argv[1]);
  auto ms = read_models(mf);
  mt19937 rng(1);
  long checked = 0;
  for (auto& m : ms) {
    ifstream yf("ytables-" + m.name + ".txt");
    string line;
    int n = 0;
    while (getline(yf, line) && n < 300) {
      n++;
      istringstream is(line); U M; int c; is >> M >> c;
      Lifter Lf(m, M, c);
      auto Lpoly = [&](int i, int g) { return Lf.L(i, 0, g) | (Lf.L(i, 1, g) << 1); };
      for (int a = 1; a < 64; a++) {
        if (!cross(a & 7, a >> 3)) continue;
        auto K = Lf.omega(a);
        for (int rep = 0; rep < 4 && K.size(); rep++) {
          U z = 0; for (U k : K) if (rng() & 1) z ^= k;
          U B = z & ((1ull << 28) - 1), x0 = B & 16383, x1 = B >> 14;
          int a0 = a & 7, a1 = a >> 3, t[2][2];
          for (int i = 0; i < 2; i++) { t[i][0] = z >> (28 + 6 * i) & 7; t[i][1] = z >> (31 + 6 * i) & 7; }
          for (int i = 0; i < 2; i++)
            assert(!par(a0 & t[i][0]) && !par(a1 & t[i][1]) && par(a0 & t[i][1]) == par(a1 & t[i][0]));
          for (int g = 0; g < 7; g++) {
            int w[3] = {cross(a0, m.Gx(g, x0)), cross(a0, m.Gx(g, x1)) ^ cross(a1, m.Gx(g, x0)), cross(a1, m.Gx(g, x1))};
            int r[3] = {0, 0, 0};
            for (int i = 0; i < 2; i++) {
              int l = Lpoly(i, g);
              for (int e = 0; e < 2; e++) if (l >> e & 1) for (int s = 0; s < 2; s++) r[e + s] ^= t[i][s];
            }
            for (int k = 0; k < 3; k++) assert(w[k] == r[k]);
          }
          checked++;
        }
      }
      for (int p = 1; p < 8; p++)
        for (U s : Lf.blocks(p)) {
          U x0 = s & 16383, x1 = s >> 14 & 16383; int d1 = s >> 28 & 7, d2 = s >> 31 & 7;
          for (int g = 0; g < 7; g++) for (int k = 0; k < 2; k++) {
            int y = cross(p, m.Gx(g, k ? x1 : x0));
            int r = (Lf.L(0, k, g) ? d1 : 0) ^ (Lf.L(1, k, g) ? d2 : 0);
            assert(y == r);
          }
          checked++;
        }
    }
  }
  printf("checked %ld\n", checked);
}
