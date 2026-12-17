// Exhaust all extensions by five weights, raising eight distinct caps.
#include "filters.hpp"
bool fast;
int best = 999;
long long plans, filtered, sampled;
void extend(Plan b, int t, int first) {
  if (t < L) {
    for (int l = first; l < 16; l++) {
      b.line[t] = l;
      extend(b, t + 1, l);
    }
    return;
  }
  plans++;
  if (bound(b))
    return;
  filtered++;
  if (fast && energy(b, 1))
    return;
  int x = score(b);
  if (x < 999)
    sampled++;
  if (x < best) {
    best = x;
    print(b, plans);
    if (!x)
      exit(0);
  }
}
int main(int argc, char **) {
  fast = argc > 1;
  init_triangles();
  L = 33;
  E = 6;
  M = 20;
  D = 52;
  dual = true;
  gen.seed(17);
  inv[1] = 1;
  for (int i = 2; i < P; i++)
    inv[i] = P - P / i * inv[P % i] % P;
  Plan base{};
  int i, z;
  while (cin >> i >> z) {
    for (int &k : base.k)
      cin >> k;
    for (int t = 0; t < 28; t++)
      cin >> base.line[t];
    for (int t = 0; t < 28; t++)
      for (int j = 0; j < 5; j++)
        cin >> base.w[t][j];
  }
  for (int mask = 0; mask < 4096; mask++)
    if (__builtin_popcount(mask) == 8) {
      Plan b = base;
      for (int c = 0; c < 12; c++)
        b.k[c] += (mask >> c) & 1;
      extend(b, 28, 0);
    }
  cerr << plans << " " << filtered << " " << sampled << endl;
}
