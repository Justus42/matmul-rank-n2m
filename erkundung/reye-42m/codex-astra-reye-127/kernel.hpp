#pragma once
#include <bits/stdc++.h>
using namespace std;
int P = 10007;
int inv[10008], L, E, M, D;
mt19937 gen;
int pick(int n) { return gen() % n; }
int stars[16][3] = {{0, 1, 2},  {0, 3, 4},  {0, 5, 6},  {0, 7, 8},
                    {9, 1, 4},  {9, 3, 2},  {9, 7, 6},  {9, 5, 8},
                    {10, 1, 6}, {11, 1, 8}, {11, 3, 6}, {10, 3, 8},
                    {10, 7, 4}, {11, 5, 4}, {11, 7, 2}, {10, 5, 2}};
int pts[12][4] = {{1, 1},        {1, 0, 1},     {0, 1, -1},    {1, 0, -1},
                  {0, 1, 1},     {0, 1, 0, -1}, {1, 0, 0, 1},  {0, 1, 0, 1},
                  {1, 0, 0, -1}, {1, -1},       {0, 0, 1, -1}, {0, 0, 1, 1}};
// Incremental echelon form indexed by pivot column.
template <int N> struct Basis {
  int a[N][N], r = 0;
  bool used[N] = {};
  bool add(int *v, int n) {
    for (int i = 0; i < n; i++)
      if (v[i]) {
        if (!used[i]) {
          used[i] = true;
          r++;
          int u = inv[v[i]];
          for (int j = i; j < n; j++)
            a[i][j] = v[j] * u % P;
          return true;
        }
        int u = P - v[i];
        for (int j = i + 1; j < n; j++)
          v[j] = (v[j] + u * a[i][j]) % P;
      }
    return false;
  }
  void solve(int *v, int n) {
    for (int i = n - 1; i >= 0; i--)
      if (used[i]) {
        long long t = 0;
        for (int j = i + 1; j < n; j++)
          t += a[i][j] * v[j];
        v[i] = (P - t % P) % P;
      }
  }
};
struct Plan {
  int line[33], k[12], w[33][6], z, m;
};
// Treat a line and a star as adjacent orthogonal subspaces.
bool plant = false;
bool peel(Plan &b) {
  int dim[28] = {}, cost[28] = {}, order[28], n = 0;
  vector<int> adj[28];
  for (int t = 0; t < L; t++)
    dim[b.line[t]]++;
  for (int c = 0; c < 12; c++)
    dim[c + 16] = E - b.k[c];
  for (int i = 0; i < 16; i++)
    for (int c : stars[i]) {
      adj[i].push_back(c + 16);
      adj[c + 16].push_back(i);
      cost[i] += dim[c + 16];
      cost[c + 16] += dim[i];
    }
  for (int i = 0; i < 28; i++)
    cost[i] += dim[i];
  bool gone[28] = {};
  int center = -1;
  vector<int> circuit;
  while (true) {
    int i = 0;
    while (i < 28 && (!dim[i] || gone[i] || cost[i] > E))
      i++;
    if (i == 28) {
      if (!plant || center >= 0)
        break;
      // Pay for one excess dimension by prescribing a dependence
      // among one vector from each remaining neighbour.
      for (i = 0; i < 28; i++)
        if (dim[i] && !gone[i] && cost[i] == E + 1) {
          circuit.clear();
          for (int j : adj[i])
            if (dim[j] && !gone[j])
              circuit.push_back(j);
          if (circuit.size() >= 2)
            break;
        }
      if (i == 28)
        break;
      center = i;
      for (int j : circuit) {
        dim[j]--;
        cost[j]--;
      }
    }
    order[n++] = i;
    gone[i] = true;
    for (int j : adj[i])
      cost[j] -= dim[i];
  }
  for (int i = 0; i < 28; i++)
    if (dim[i] && !gone[i])
      return false;
  Basis<6> block[28], span[28];
  int t = 0;
  if (center >= 0) {
    int sum[6] = {};
    for (int j : circuit) {
      int v[6], u[6];
      for (int a = 0; a < E; a++) {
        v[a] = j == circuit.back() ? sum[a] : pick(P);
        sum[a] = (sum[a] + v[a]) % P;
      }
      copy_n(v, E, u);
      if (!span[j].add(u, E))
        return false;
      for (int h : adj[j]) {
        copy_n(v, E, u);
        block[h].add(u, E);
      }
      if (j < 16) {
        b.line[t] = j;
        copy_n(v, E, b.w[t++]);
      }
    }
  }
  while (n) {
    int i = order[--n];
    for (int j = 0; j < dim[i]; j++) {
      int v[6], u[6];
      for (int a = 0; a < E; a++)
        v[a] = pick(P);
      block[i].solve(v, E);
      copy_n(v, E, u);
      if (!span[i].add(u, E))
        return false;
      for (int h : adj[i]) {
        copy_n(v, E, u);
        block[h].add(u, E);
      }
      if (i < 16) {
        b.line[t] = i;
        copy_n(v, E, b.w[t++]);
      }
    }
  }
  for (int c = 0; c < 12; c++)
    if (block[c + 16].r != b.k[c])
      return false;
  return true;
}

bool prune;
int bound(Plan &b) {
  int r[16] = {}, s[12] = {}, mx[12] = {};
  for (int t = 0; t < L; t++)
    r[b.line[t]]++;
  for (int l = 0; l < 16; l++)
    for (int c : stars[l]) {
      s[c] += r[l];
      mx[c] = max(mx[c], r[l]);
    }
  int bad = 0;
  for (int c = 0; c < 12; c++) {
    int k = b.k[c];
    if (mx[c] > k || s[c] < k)
      return 999;
    bad += max({0, 3 * k - 2 * s[c], mx[c] + k - s[c]});
  }
  return bad;
}
bool dual;
int score(Plan &b) {
  if (dual) {
    if (!peel(b))
      return 999;
  } else {
    Basis<6> S[12], G[16];
    int d = 0;
    for (int t = 0; t < L; t++) {
      int l = b.line[t];
      Basis<6> A;
      for (int c : stars[l])
        if (S[c].r == b.k[c]) {
          for (int j = 0; j < E; j++)
            if (!S[c].used[j]) {
              int v[6] = {};
              v[j] = 1;
              S[c].solve(v, E);
              A.add(v, E);
            }
        }
      if (A.r == E)
        return 999;
      int *w = b.w[t];
      for (int i = 0; i < E; i++)
        w[i] = 1 + pick(P - 1);
      A.solve(w, E);
      int v[6];
      copy_n(w, E, v);
      if (!G[l].add(v, E))
        return 999;
      for (int c : stars[l]) {
        copy_n(w, E, v);
        d += S[c].add(v, E);
      }
    }
    if (d != D)
      return 999;
  }
  Basis<66> R;
  for (int c = 0; c < 12; c++)
    for (int j = 0; j < E; j++) {
      int v[66] = {};
      for (int t = 0; t < L; t++) {
        int *s = stars[b.line[t]], x = b.w[t][j];
        if (s[0] == c)
          v[2 * t + 1] = x;
        if (s[1] == c)
          v[2 * t] = x;
        if (s[2] == c)
          v[2 * t] = x, v[2 * t + 1] = (P - x) % P;
      }
      R.add(v, 2 * L);
    }
  if (2 * L - R.r != M)
    return 999;
  int phi[20][66] = {}, m = 0;
  for (int j = 0; j < 2 * L; j++)
    if (!R.used[j]) {
      phi[m][j] = 1;
      R.solve(phi[m++], 2 * L);
    }
  // Each colour has independent points. Rank within a star
  // equals the rank of the corresponding rows of Phi.
  Basis<80> U;
  int z = L, loss = 0;
  for (int c = 0; c < 12; c++) {
    Basis<20> B;
    int n = 0;
    for (int t = 0; t < L; t++) {
      int *s = stars[b.line[t]];
      if (c != s[0] && c != s[1] && c != s[2])
        continue;
      n++;
      int v[20], q[80];
      for (int j = 0; j < m; j++) {
        int x = phi[j][2 * t], y = phi[j][2 * t + 1];
        v[j] = c == s[0] ? y : c == s[1] ? x : (P + x - y) % P;
        for (int i = 0; i < 4; i++)
          q[i * m + j] = (P + pts[c][i] * v[j]) % P;
      }
      if (B.add(v, m))
        U.add(q, 4 * m);
    }
    z += B.r;
    loss += n - b.k[c] - B.r;
  }
  for (int t = 0; t < L; t++) {
    int q[80];
    for (int i = 0; i < 4; i++)
      for (int j = 0; j < m; j++)
        q[i * m + j] = (P + pts[stars[b.line[t]][0]][i] * phi[j][2 * t]) % P;
    U.add(q, 4 * m);
  }
  b.z = z - U.r;
  b.m = m;
  return 4 * b.z + loss;
}
void print(Plan &b, int it) {
  cout << it << " " << b.z;
  for (int i = 0; i < 12; i++)
    cout << " " << b.k[i];
  for (int t = 0; t < L; t++)
    cout << " " << b.line[t];
  for (int t = 0; t < L; t++)
    for (int i = 0; i < E; i++)
      cout << " " << b.w[t][i];
  cout << endl;
}
