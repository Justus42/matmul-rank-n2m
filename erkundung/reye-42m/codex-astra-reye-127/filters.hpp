#pragma once
#include "kernel.hpp"
vector<array<int, 3>> triangles;
int meet(int i, int j) {
  for (int c : stars[i])
    for (int d : stars[j])
      if (c == d)
        return c;
  return -1;
}
int energy(Plan &b, int cutoff = 7) {
  int penalty = bound(b);
  if (penalty >= 4 || !peel(b))
    return 999;
  // Directions at a star can be taken as e1,e2,e3,(1,1,1).
  for (int c = 0; c < 12; c++) {
    Basis<18> local;
    int i = -1;
    for (int l = 0; l < 16; l++)
      if (find(stars[l], stars[l] + 3, c) != stars[l] + 3) {
        ++i;
        for (int t = 0; t < L; t++)
          if (b.line[t] == l) {
            for (int j = 0; j < 3; j++)
              if (i < 3 ? i != j : j < 2) {
                int v[18] = {};
                for (int a = 0; a < E; a++) {
                  v[j * E + a] = b.w[t][a];
                  if (i == 3)
                    v[2 * E + a] = (P - b.w[t][a]) % P;
                }
                local.add(v, 3 * E);
              }
          }
      }
    penalty += 3 * b.k[c] - local.r;
    if (penalty >= cutoff)
      return 999;
  }
  Basis<6> spaces[16], ann[16];
  for (int t = 0; t < L; t++) {
    int v[6];
    copy_n(b.w[t], E, v);
    spaces[b.line[t]].add(v, E);
  }
  for (int l = 0; l < 16; l++)
    for (int a = 0; a < E; a++)
      if (!spaces[l].used[a]) {
        int v[6] = {};
        v[a] = 1;
        spaces[l].solve(v, E);
        ann[l].add(v, E);
      }
  for (auto tri : triangles) {
    Basis<6> B;
    for (int l : tri) {
      for (int a = 0; a < E; a++)
        if (ann[l].used[a]) {
          int v[6] = {};
          copy(ann[l].a[a] + a, ann[l].a[a] + E, v + a);
          B.add(v, E);
        }
      if (B.r == E)
        break;
    }
    penalty += 2 * (E - B.r);
  }
  return penalty;
}
void init_triangles() {
  for (int i = 0; i < 16; i++)
    for (int j = 0; j < i; j++)
      for (int k = 0; k < j; k++)
        if (meet(i, j) >= 0 && meet(i, k) >= 0 && meet(j, k) >= 0 &&
            meet(i, j) != meet(i, k))
          triangles.push_back({i, j, k});
}
