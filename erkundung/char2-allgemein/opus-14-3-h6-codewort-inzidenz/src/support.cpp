// Enumerate supports of a codeword M in ker T_in (H6, u=0): multisets of
// oriented lines (types (p,q), r=p+q) over F2^3 with
//   weight in [wmin,wmax], every colour-point group hit 0 or >=2 times,
//   (Lemma L) every hit group meets >=2 distinct lines,
//   cost n0+n1+n2 <= costmax,
//   raw K4 on the M rows,
// up to GL3(F2) (optionally GL3 x S3 on colours).
// Usage: support wmin wmax costmax [nok4] [nolines] [s3]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <algorithm>
#include <array>
using namespace std;
typedef unsigned __int128 u128;
static int TP[42], TQ[42];          // type -> p,q
static int tidx[8][8];               // (p,q) -> type
static int wmin, wmax, costmax; static bool doK4 = true, doLines = true, useS3 = false;
static vector<vector<int>> gperm;    // group elements as permutations of types
static int cnt[42];
static long long leaves = 0, leavesK4 = 0, leavesLfail = 0, leavesK4failLok = 0;
struct Cls { int orbit; long long hits; };
static map<string, Cls> classes;

static int dot(int a, int b) { return __builtin_popcount(a & b) & 1; }
static int lineOf(int t) { int p = TP[t], q = TQ[t]; return (1 << p) | (1 << q) | (1 << (p ^ q)); }

static bool groupsOK() {
  // colour c point of type t
  for (int c = 0; c < 3; c++) for (int P = 1; P < 8; P++) {
    int n = 0; int lines = 0, nl = 0;
    for (int t = 0; t < 42; t++) if (cnt[t]) {
      int pt = c == 0 ? TP[t] : c == 1 ? TQ[t] : (TP[t] ^ TQ[t]);
      if (pt != P) continue;
      n += cnt[t]; int L = lineOf(t);
      // record distinct lines as set of masks
      static int seen[3]; bool f = false;
      for (int k = 0; k < nl; k++) if (seen[k] == L) f = true;
      if (!f) seen[nl++] = L;
    }
    if (n == 1) return false;
    if (doLines && n >= 2 && nl < 2) return false;
  }
  return true;
}

static int insertv(u128 *basis, u128 v, int nb) {
  for (int b = nb - 1; b >= 0; b--) if ((v >> b) & 1) { if (basis[b]) v ^= basis[b]; else { basis[b] = v; return 1; } }
  return 0;
}

// raw K4: formal space A (x) F2^{2w}; returns true if cross classes independent
static bool rawK4(bool &lemmaL) {
  vector<int> mem; for (int t = 0; t < 42; t++) for (int k = 0; k < cnt[t]; k++) mem.push_back(t);
  int w = mem.size(), F = 2 * w, nb = 3 * F;
  u128 basis[72]; memset(basis, 0, sizeof basis);
  auto tens = [&](int x, u128 f) { u128 v = 0; for (int k = 0; k < 3; k++) if ((x >> k) & 1) v |= f << (k * F); return v; };
  u128 one = 1;
  for (int i = 0; i < w; i++) {
    int p = TP[mem[i]], q = TQ[mem[i]];
    u128 a = one << (2 * i), b = one << (2 * i + 1);
    insertv(basis, tens(p, a), nb); insertv(basis, tens(q, b), nb); insertv(basis, tens(p ^ q, a | b), nb);
  }
  for (int c = 0; c < 3; c++) for (int P = 1; P < 8; P++) {
    u128 f = 0;
    for (int i = 0; i < w; i++) {
      int p = TP[mem[i]], q = TQ[mem[i]]; int pt = c == 0 ? p : c == 1 ? q : p ^ q;
      if (pt != P) continue;
      u128 a = one << (2 * i), b = one << (2 * i + 1);
      f |= c == 0 ? a : c == 1 ? b : (a | b);
    }
    if (f) for (int k = 0; k < 3; k++) insertv(basis, tens(1 << k, f), nb);
  }
  int inc = 0;
  for (int i = 0; i < w; i++) inc += insertv(basis, tens(TQ[mem[i]], one << (2 * i)), nb);
  lemmaL = true;
  return inc == w;
}

static string key(const int *c) { string s(42, 0); for (int t = 0; t < 42; t++) s[t] = (char)c[t]; return s; }

static void leaf() {
  leaves++;
  bool L; bool ok = doK4 ? rawK4(L) : true;
  if (!ok) return;
  leavesK4++;
  string best; int stab = 0; int img[42];
  for (auto &g : gperm) {
    for (int t = 0; t < 42; t++) img[g[t]] = cnt[t];
    string k = key(img);
    if (best.empty() || k < best) { best = k; }
  }
  for (auto &g : gperm) { for (int t = 0; t < 42; t++) img[g[t]] = cnt[t]; if (key(img) == best) stab++; }
  auto it = classes.find(best);
  if (it == classes.end()) classes[best] = {(int)gperm.size() / stab, 1};
  else it->second.hits++;
}

// search by point sets S0,S1,S2 (orbit representatives), then multisets of
// allowed types covering each point of S_c exactly with >=2 members
static vector<vector<int>> ptperm;   // group elements acting on (colour,point)
static int S[3];
static vector<int> allowed;
static int cov[3][8];
static long long setReps = 0, weighted = 0; static long long curOrbit = 0, curPass = 0;

static bool deficitOK(int rem) {
  for (int c = 0; c < 3; c++) { int d = 0; for (int P = 1; P < 8; P++) if ((S[c] >> P) & 1) d += cov[c][P] >= 2 ? 0 : 2 - cov[c][P]; if (d > rem) return false; }
  return true;
}
static void rec2(int k, int w) {
  if (!deficitOK(wmax - w)) return;
  if (w >= wmin) {
    bool ok = true;
    for (int c = 0; c < 3 && ok; c++) for (int P = 1; P < 8; P++) if (((S[c] >> P) & 1) && cov[c][P] < 2) { ok = false; break; }
    if (ok && groupsOK()) { long long before = leavesK4; leaf(); curPass += leavesK4 - before; }
  }
  if (w == wmax) return;
  for (int j = k; j < (int)allowed.size(); j++) {
    int t = allowed[j]; int p = TP[t], q = TQ[t], r = p ^ q;
    cnt[t]++; cov[0][p]++; cov[1][q]++; cov[2][r]++;
    rec2(j, w + 1);
    cnt[t]--; cov[0][p]--; cov[1][q]--; cov[2][r]--;
  }
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: support wmin wmax costmax [nok4] [nolines] [s3]\n"); return 2; }
  wmin = atoi(argv[1]); wmax = atoi(argv[2]); costmax = atoi(argv[3]);
  for (int i = 4; i < argc; i++) { if (!strcmp(argv[i], "nok4")) doK4 = false; if (!strcmp(argv[i], "nolines")) doLines = false; if (!strcmp(argv[i], "s3")) useS3 = true; }
  int n = 0;
  for (int p = 1; p < 8; p++) for (int q = 1; q < 8; q++) if (q != p) { TP[n] = p; TQ[n] = q; tidx[p][q] = n; n++; }
  // GL3: images of basis vectors e1,e2,e4 (columns) independent
  vector<vector<int>> mats;
  for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c = 1; c < 8; c++) {
    if (b == a || c == a || c == b || c == (a ^ b)) continue;
    vector<int> m(8, 0); for (int x = 0; x < 8; x++) m[x] = ((x & 1) ? a : 0) ^ ((x & 2) ? b : 0) ^ ((x & 4) ? c : 0);
    mats.push_back(m);
  }
  if (mats.size() != 168) { fprintf(stderr, "GL3 size %zu\n", mats.size()); return 1; }
  int sig[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for (auto &m : mats) for (int s = 0; s < (useS3 ? 6 : 1); s++) {
    vector<int> g(42);
    for (int t = 0; t < 42; t++) {
      int pts[3] = {m[TP[t]], m[TQ[t]], m[TP[t] ^ TQ[t]]};
      g[t] = tidx[pts[sig[s][0]]][pts[sig[s][1]]];
    }
    gperm.push_back(g);
  }
  // action on point-set triples
  vector<pair<vector<int>, array<int,3>>> acts;
  for (auto &m : mats) for (int s = 0; s < (useS3 ? 6 : 1); s++) acts.push_back({m, {sig[s][0], sig[s][1], sig[s][2]}});
  auto img = [&](const vector<int> &m, int mask) { int r = 0; for (int P = 1; P < 8; P++) if ((mask >> P) & 1) r |= 1 << m[P]; return r; };
  long long orbitCheck = 0;
  for (int a = 0; a < 256; a += 2) for (int b = 0; b < 256; b += 2) for (int c = 0; c < 256; c += 2) {
    int ca = __builtin_popcount(a), cb = __builtin_popcount(b), cc = __builtin_popcount(c);
    if (ca < 2 || cb < 2 || cc < 2 || ca + cb + cc > costmax) continue;
    int T[3] = {a, b, c}; long long me = ((long long)a << 16) | (b << 8) | c; bool minimal = true; int stab = 0;
    for (auto &g : acts) {
      int U[3]; for (int k = 0; k < 3; k++) U[k] = img(g.first, T[g.second[k]]);
      long long v = ((long long)U[0] << 16) | (U[1] << 8) | U[2];
      if (v < me) { minimal = false; break; }
      if (v == me) stab++;
    }
    if (!minimal) continue;
    setReps++;
    S[0] = a; S[1] = b; S[2] = c; allowed.clear();
    for (int t = 0; t < 42; t++) if (((a >> TP[t]) & 1) && ((b >> TQ[t]) & 1) && ((c >> (TP[t] ^ TQ[t])) & 1)) allowed.push_back(t);
    curPass = 0; rec2(0, 0);
    weighted += curPass * (long long)(acts.size() / stab);
  }
  long long orbsum = 0; for (auto &kv : classes) orbsum += kv.second.orbit;
  long long passFull = weighted;
  printf("# support wmin=%d wmax=%d costmax=%d K4=%d lines=%d group=%s\n", wmin, wmax, costmax, (int)doK4, (int)doLines, useS3 ? "GL3xS3" : "GL3");
  printf("setreps %lld leaves %lld passK4 %lld classes %zu orbitsum %lld weighted %lld\n", setReps, leaves, leavesK4, classes.size(), orbsum, passFull);
  if (orbsum != passFull) { printf("ORBIT MISMATCH\n"); return 1; }
  for (auto &kv : classes) {
    const string &s = kv.first; int w = 0; int pts[3] = {0, 0, 0}; int lines = 0;
    for (int t = 0; t < 42; t++) if (s[t]) { w += s[t]; pts[0] |= 1 << TP[t]; pts[1] |= 1 << TQ[t]; pts[2] |= 1 << (TP[t] ^ TQ[t]); lines |= 1 << 0; }
    int lm[8] = {0}; int nlines = 0; vector<int> Ls;
    for (int t = 0; t < 42; t++) if (s[t]) { int L = lineOf(t); if (find(Ls.begin(), Ls.end(), L) == Ls.end()) Ls.push_back(L); }
    nlines = Ls.size(); (void)lm;
    printf("C w=%d n=%d,%d,%d cost=%d lines=%d orbit=%d types=", w, __builtin_popcount(pts[0]), __builtin_popcount(pts[1]), __builtin_popcount(pts[2]),
           __builtin_popcount(pts[0]) + __builtin_popcount(pts[1]) + __builtin_popcount(pts[2]), nlines, kv.second.orbit);
    bool first = true;
    for (int t = 0; t < 42; t++) for (int k = 0; k < s[t]; k++) { printf("%s%d%d", first ? "" : ",", TP[t], TQ[t]); first = false; }
    printf("\n");
  }
  return 0;
}
