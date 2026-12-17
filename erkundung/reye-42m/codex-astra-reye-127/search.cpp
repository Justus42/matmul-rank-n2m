#include "kernel.hpp"
int main(int argc, char **argv) {
  if (argc < 4 || (string(argv[1]) != "20" && string(argv[1]) != "28" &&
                   string(argv[1]) != "33"))
    return 2;
  L = atoi(argv[1]);
  E = L == 20 ? 4 : (L - 3) / 5;
  M = (2 * L - E) / 3;
  D = 2 * L - M + E;
  if (argc > 6)
    P = atoi(argv[6]);
  if (P < 3 || P > 10007)
    return 2;
  dual = argc > 4;
  prune = argc > 5;
  gen.seed(atoi(argv[2]));
  inv[1] = 1;
  for (int i = 2; i < P; i++)
    inv[i] = P - P / i * inv[P % i] % P;
  if (argc > 6) {
    Plan b{};
    int i, z;
    while (cin >> i >> z) {
      for (int &k : b.k)
        cin >> k;
      for (int t = 0; t < L; t++)
        cin >> b.line[t];
      for (int t = 0; t < L; t++)
        for (int j = 0; j < E; j++)
          cin >> b.w[t][j];
    }
    for (int it = 0; it < atoi(argv[3]); it++) {
      Plan trial = b;
      if (score(trial) == 0) {
        print(trial, it);
        return 0;
      }
    }
    return 1;
  }
  int best = 999, cur = 999;
  Plan a{};
  for (int it = 0; it < atoi(argv[3]); it++) {
    int step = it % (dual ? 15000 : 120000);
    if (!step)
      cur = 999;
    Plan b = a;
    if (cur == 999) {
      int n[12] = {};
      for (int t = 0; t < L; t++)
        for (int c : stars[b.line[t] = pick(16)])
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
      int u = pick(dual ? 7 : 10);
      if (u < 4) {
        int t, l;
        if (prune || (dual && string(argv[4]) == "alternate")) {
          t = pick(L);
          l = pick(16);
        } else {
          l = pick(16);
          t = pick(L);
        }
        if (prune && pick(2)) {
          int i = stars[b.line[t]][pick(3)], j = stars[l][pick(3)];
          if (b.k[i] <= 1 || b.k[j] >= E)
            continue;
          b.k[i]--;
          b.k[j]++;
        }
        b.line[t] = l;
      } else if (u < 6 || dual) {
        int i = pick(12), j = pick(12);
        if (b.k[i] <= 1 || b.k[j] >= E)
          continue;
        b.k[i]--;
        b.k[j]++;
      } else
        swap(b.line[pick(L)], b.line[pick(L)]);
    }
    if (prune) {
      int bad = bound(b);
      if (bad == 999)
        continue;
      if (bad > 0 &&
          ((cur != 999 && bad >= 3) || cur <= 4 || (bad == 2 && cur <= 8)))
        continue;
    }
    int x = score(b);
    if (x == 999)
      continue;
    double T = 2.8 * exp(-2.0 * step / (dual ? 15000 : 120000));
    if (x <= cur || pick(1000000) < 1e6 * exp((cur - x) / T))
      a = b, cur = x;
    if (x < best) {
      best = x;
      print(b, it);
      if (!b.z)
        return 0;
    }
  }
  return 0;
}
