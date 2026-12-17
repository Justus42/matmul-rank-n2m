#include "filters.hpp"
int main(int argc, char **argv) {
  if (argc < 4 || (string(argv[1]) != "20" && string(argv[1]) != "33"))
    return 2;
  plant = argc > 4;
  L = atoi(argv[1]);
  E = L == 33 ? 6 : 4;
  M = (2 * L - E) / 3;
  D = 2 * L - M + E;
  gen.seed(atoi(argv[2]));
  inv[1] = 1;
  for (int i = 2; i < P; i++)
    inv[i] = P - P / i * inv[P % i] % P;
  init_triangles();
  int cur = 999, best = 999, count = 0, passed = 0;
  Plan a{};
  int omit = 0;
  for (int it = 0; it < atoi(argv[3]); it++) {
    if (it % 25000 == 0) {
      if (argc > 5)
        omit = 1 + pick(3);
      cur = 999;
    }
    Plan b = a;
    if (cur == 999) {
      int n[12] = {};
      for (int t = 0; t < L; t++)
        for (int c : stars[b.line[t] = pick(16 - omit)])
          n[c]++;
      for (int c = 0; c < 12; c++)
        b.k[c] = min(E, n[c] * 2 / 3);
      int d = accumulate(b.k, b.k + 12, 0);
      if (d < D || *min_element(b.k, b.k + 12) == 0)
        continue;
      while (d > D) {
        int c = pick(12);
        if (b.k[c] > 1)
          b.k[c]--, d--;
      }
    } else {
      int u = pick(10), t = pick(L), l = pick(16 - omit);
      if (u >= 4) {
        int i = u < 7 ? stars[b.line[t]][pick(3)] : pick(12);
        int j = u < 7 ? stars[l][pick(3)] : pick(12);
        if (b.k[i] <= 1 || b.k[j] >= E)
          continue;
        b.k[i]--;
        b.k[j]++;
      }
      if (u < 7)
        b.line[t] = l;
      if (bound(b) > 0 && cur <= 3)
        continue;
    }
    int x = energy(b);
    if (x == 999)
      continue;
    count++;
    if (!x) {
      passed++;
      Plan trial = b;
      int y = score(trial);
      if (y < best) {
        best = y;
        print(trial, it);
        if (!y)
          break;
      }
      x = min(5, y / 2);
    }
    double temp = 1.6 * exp(-1.6 * (it % 25000) / 25000);
    if (x <= cur || pick(1000000) < 1e6 * exp((cur - x) / temp))
      a = b, cur = x;
  }
  cerr << count << " " << passed << endl;
}
