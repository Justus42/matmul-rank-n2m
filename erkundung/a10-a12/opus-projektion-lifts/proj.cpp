// Independent rebuild of the projection step for C12 No. 2, degree one.
//
//   case 1: single atom   (21 good pairs, signature plane of dimension 2)
//   case 2: triple atom   (20 good pairs, signature space of dimension 3)
//
// Written from the prose of chatgpt-c12-gemeinsamer-lift.md section 2,
// chatgpt-c12-atomreste.md section 2 and codex-astra-c12-rest3.md section 2,
// without reading projection.cpp or trio.cpp.
//
// Usage:
//   ./proj orbits                 orbit count of matrix spaces, h = 1..5
//   ./proj 1 [opts]               case 1 over all orbit representatives
//   ./proj 2 [opts]               case 2 over all orbit representatives
//   ./proj 1 space 160,1 [opts]   case 1 on one explicit space (basis list)
// Options:
//   nosurj      do not require the contraction V (x) D -> V to be onto
//   bothd       count d and d+P as different atoms (raw trials)
//   verbose     print every survivor
//   nospan      drop the condition dim sum P (x) D_P >= 3h-4 (Lemma S input)
//   nobudget    drop the condition sum_P (5-h+dim D_P) >= budget
//   hone        also test h = 1 (excluded in the prose by an argument)
//
// Conventions.  V = F_2^3, a vector is a 3-bit integer (point 1 = e0,
// 2 = e1, 4 = e2).  A 3x3 matrix is a 9-bit integer, column j in bits
// 3j..3j+2 (column j is the image of e_j).  So 1 is e0 -> e0 and 160 is
// e1 -> e2, e2 -> e1.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

static int mulMV(int m, int v) {               // m * v
  int r = 0;
  for (int j = 0; j < 3; j++) if (v >> j & 1) r ^= (m >> (3 * j)) & 7;
  return r;
}
static int mulMM(int g, int m) {               // g * m
  int r = 0;
  for (int j = 0; j < 3; j++) r |= mulMV(g, (m >> (3 * j)) & 7) << (3 * j);
  return r;
}
static int cross(int u, int v) {               // u x v over F_2
  auto b = [](int x, int i) { return x >> i & 1; };
  int c0 = (b(u, 1) & b(v, 2)) ^ (b(u, 2) & b(v, 1));
  int c1 = (b(u, 2) & b(v, 0)) ^ (b(u, 0) & b(v, 2));
  int c2 = (b(u, 0) & b(v, 1)) ^ (b(u, 1) & b(v, 0));
  return c0 | c1 << 1 | c2 << 2;
}

// ---------- linear algebra over F_2 on 64-bit rows ----------
struct Basis {                                  // echelon basis, keyed by top bit
  u64 row[64];
  int n = 0;
  Basis() { memset(row, 0, sizeof row); }
  u64 reduce(u64 v) const {
    for (int b = 63; b >= 0; b--) if ((v >> b & 1) && row[b]) v ^= row[b];
    return v;
  }
  bool add(u64 v) {
    v = reduce(v);
    if (!v) return false;
    int b = 63 - __builtin_clzll(v);
    row[b] = v; n++;
    return true;
  }
};

// canonical key of a subspace of F_2^9 given by generators: reduced echelon
static u64 keyOf(vector<int> g) {
  int piv[9]; int rows[9]; int n = 0;
  for (int v : g) {
    for (int i = 0; i < n; i++) if (v >> piv[i] & 1) v ^= rows[i];
    if (!v) continue;
    int p = 31 - __builtin_clz(v);
    for (int i = 0; i < n; i++) if (rows[i] >> p & 1) rows[i] ^= v;
    piv[n] = p; rows[n++] = v;
  }
  sort(rows, rows + n);
  u64 k = 0;
  for (int i = 0; i < n; i++) k = k << 10 | (u64)rows[i];
  return k << 4 | n;
}
static vector<int> basisOfKey(u64 k) {
  int n = k & 15; k >>= 4;
  vector<int> b(n);
  for (int i = n - 1; i >= 0; i--) { b[i] = k & 1023; k >>= 10; }
  return b;
}

// generators of GL3 x GL3 acting on matrices: m -> T m and m -> m T with
// all six elementary transvections T (they generate GL3(F_2) = SL3(F_2)).
static vector<int> transv;
static void initTransv() {
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (i != j) {
    int T = 0;
    for (int c = 0; c < 3; c++) {
      int col = 1 << c;
      if (c == j) col ^= 1 << i;
      T |= col << (3 * c);
    }
    transv.push_back(T);
  }
}

struct OrbitData { vector<vector<int>> reps; vector<long> sizes; };

static vector<OrbitData> computeOrbits(int maxh) {
  vector<OrbitData> out(maxh + 1);
  out[0].reps.push_back({});
  out[0].sizes.push_back(1);
  for (int h = 1; h <= maxh; h++) {
    unordered_set<u64> seen;
    seen.reserve(4000000);
    for (auto &rep : out[h - 1].reps) {
      for (int m = 1; m < 512; m++) {
        vector<int> g = rep; g.push_back(m);
        u64 k = keyOf(g);
        if ((k & 15) != (u64)h || seen.count(k)) continue;
        // new orbit: mark by BFS
        vector<u64> st{k};
        seen.insert(k);
        long size = 0;
        while (!st.empty()) {
          u64 c = st.back(); st.pop_back(); size++;
          vector<int> b = basisOfKey(c);
          for (int T : transv) for (int side = 0; side < 2; side++) {
            vector<int> nb;
            for (int x : b) nb.push_back(side ? mulMM(x, T) : mulMM(T, x));
            u64 nk = keyOf(nb);
            if (seen.insert(nk).second) st.push_back(nk);
          }
        }
        out[h].reps.push_back(basisOfKey(k));
        out[h].sizes.push_back(size);
      }
    }
  }
  return out;
}

// ---------- one matrix space D ----------
struct Space {
  int h;
  vector<int> bas;            // basis matrices
  int mat[32];                // element with coordinates c -> matrix
  vector<int> DP[8];          // coordinates c with mat(c) P = 0
  int dimDP[8];
};
static int dimOfList(const vector<int> &els) { int n = 0; while ((1 << n) < (int)els.size() + 1) n++; return n; }

static Space makeSpace(const vector<int> &bas) {
  Space S; S.h = bas.size(); S.bas = bas;
  for (int c = 0; c < (1 << S.h); c++) {
    int m = 0;
    for (int k = 0; k < S.h; k++) if (c >> k & 1) m ^= bas[k];
    S.mat[c] = m;
  }
  for (int P = 1; P < 8; P++) {
    for (int c = 1; c < (1 << S.h); c++) if (mulMV(S.mat[c], P) == 0) S.DP[P].push_back(c);
    S.dimDP[P] = dimOfList(S.DP[P]);
  }
  return S;
}

// tensor u (x) v (x) D-element c, bit index (3i+j)*h + k
static u64 ten(const Space &S, int u, int v, int c) {
  u64 r = 0;
  for (int i = 0; i < 3; i++) if (u >> i & 1)
    for (int j = 0; j < 3; j++) if (v >> j & 1)
      for (int k = 0; k < S.h; k++) if (c >> k & 1) r ^= 1ULL << ((3 * i + j) * S.h + k);
  return r;
}
// tensor P (x) m as element of V (x) D, bit index i*h + k
static u64 vd(const Space &S, int u, int c) {
  u64 r = 0;
  for (int i = 0; i < 3; i++) if (u >> i & 1)
    for (int k = 0; k < S.h; k++) if (c >> k & 1) r ^= 1ULL << (i * S.h + k);
  return r;
}

// point conditions
struct PointInfo { int sumLam; int spanPD; int contrRank; };
static PointInfo pointInfo(const Space &S) {
  PointInfo I;
  I.sumLam = 0;
  for (int P = 1; P < 8; P++) I.sumLam += (5 - S.h) + S.dimDP[P];
  Basis b;
  for (int P = 1; P < 8; P++) for (int c : S.DP[P]) b.add(vd(S, P, c));
  I.spanPD = b.n;
  // contraction V (x) D -> V, e_i (x) m_k -> m_k e_i
  Basis r;
  for (int i = 0; i < 3; i++) for (int k = 0; k < S.h; k++) r.add((u64)mulMV(S.bas[k], 1 << i));
  I.contrRank = r.n;
  return I;
}

// determinant of x + z y over F_2[z] (polynomials as bit masks)
static int pmul(int a, int b) { int r = 0; for (int i = 0; i < 8; i++) if (b >> i & 1) r ^= a << i; return r; }
static int detPencil(int x, int y) {
  int e[3][3];
  for (int r = 0; r < 3; r++) for (int c = 0; c < 3; c++)
    e[r][c] = ((x >> (3 * c + r)) & 1) | (((y >> (3 * c + r)) & 1) << 1);
  int d = 0;
  int perm[6][3] = {{0,1,2},{1,2,0},{2,0,1},{0,2,1},{2,1,0},{1,0,2}};
  for (auto &p : perm) d ^= pmul(pmul(e[0][p[0]], e[1][p[1]]), e[2][p[2]]);
  return d;   // sign irrelevant in characteristic 2
}

// ---------- products in the projected model ----------
struct Prod {
  int sig;                    // (a x d) in bits 0..2, (b x d) in bits 3..5
  u64 path[3];                // reduced modulo B'
  u64 fourth;                 // reduced modulo F
  int a, b, d, eta;           // for printing
};

struct Ctx {
  const Space *S;
  Basis Bp, F;
  int dimE;                   // dim V (x) X'
  int x, y;                   // coordinates in D of the pencil coefficients
};

static bool solve(const Space &S, int u, int target, int &sol) { // mat(c) u = target
  for (int c = 0; c < (1 << S.h); c++) if (mulMV(S.mat[c], u) == target) { sol = c; return true; }
  return false;
}

// Omega product of degree one: q = a eta + d x, p = b eta + d y
static bool omegaProduct(const Ctx &C, int a, int b, int d, Prod &w) {
  const Space &S = *C.S;
  int ty = mulMV(S.mat[C.x], d), tz = mulMV(S.mat[C.y], d);
  int eta = -1;
  for (int c = 0; c < (1 << S.h); c++)
    if (mulMV(S.mat[c], a) == ty && mulMV(S.mat[c], b) == tz) { eta = c; break; }
  if (eta < 0) return false;
  w.a = a; w.b = b; w.d = d; w.eta = eta;
  w.sig = cross(a, d) | cross(b, d) << 3;
  w.path[0] = C.Bp.reduce(ten(S, a, a, eta) ^ ten(S, a, d, C.x));
  w.path[1] = C.Bp.reduce(ten(S, b, b, eta) ^ ten(S, b, d, C.y));
  w.path[2] = C.Bp.reduce(ten(S, a ^ b, a ^ b, eta) ^ ten(S, a ^ b, d, C.x ^ C.y));
  w.fourth = C.F.reduce(ten(S, a, b, eta) ^ ten(S, a, d, C.y));
  return true;
}

// general product with A = s a + t b, q, p given as V (x) D elements through
// lists of (vector, D-coordinate) terms
typedef vector<pair<int,int>> VD;
static u64 tenVD(const Space &S, int u, const VD &t) { u64 r = 0; for (auto &e : t) r ^= ten(S, u, e.first, e.second); return r; }
static VD addVD(VD a, const VD &b) { a.insert(a.end(), b.begin(), b.end()); return a; }
static Prod general(const Ctx &C, int a, int b, const VD &q, const VD &p, int sig) {
  const Space &S = *C.S;
  Prod w; w.a = a; w.b = b; w.d = -1; w.eta = -1; w.sig = sig;
  w.path[0] = C.Bp.reduce(tenVD(S, a, q));
  w.path[1] = C.Bp.reduce(tenVD(S, b, p));
  w.path[2] = C.Bp.reduce(tenVD(S, a ^ b, addVD(q, p)));
  w.fourth = C.F.reduce(tenVD(S, a, p));
  return w;
}

static int rankRows(const vector<const Prod *> &rows) {
  Basis b;
  for (auto *w : rows) b.add(w->fourth | (u64)w->sig << 56);
  return b.n;
}

// ---------- main test ----------
struct Counters { long spaces = 0, regular = 0, atoms = 0, trials = 0, rank = 0, compatible = 0; };

static int CASE = 1; static bool NOSURJ = false, BOTHD = false, VERBOSE = false, NOSPAN = false, NOBUDGET = false, HONE = false;
static map<string, long> survivorLines;

static void testSpace(const Space &S, Counters &K, const string &label) {
  PointInfo I = pointInfo(S);
  int budget = CASE == 1 ? 21 : 20;
  if (S.h < 2 && !HONE) return;
  if (!NOBUDGET && I.sumLam < budget) return;
  if (!NOSPAN && I.spanPD < 3 * S.h - 4) return;
  if (!NOSURJ && I.contrRank < 3) return;
  K.spaces++;
  int sigdim = CASE == 1 ? 2 : 3;
  for (int x = 0; x < (1 << S.h); x++) for (int y = 0; y < (1 << S.h); y++) {
    if (detPencil(S.mat[x], S.mat[y]) == 0) continue;
    K.regular++;
    Ctx C; C.S = &S; C.x = x; C.y = y;
    for (int P = 1; P < 8; P++) for (int c : S.DP[P]) C.Bp.add(ten(S, P, P, c));
    C.F = C.Bp;
    for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c : S.DP[a])
      if (mulMV(S.mat[c], b) == 0) C.F.add(ten(S, a, b, c));
    C.dimE = 3 * (3 * S.h - I.contrRank);
    int target = sigdim + C.dimE - C.F.n;
    // all active Omega products, grouped by signature
    vector<Prod> bank;
    for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) if (a != b)
      for (int d = 1; d < 8; d++) { Prod w; if (omegaProduct(C, a, b, d, w)) bank.push_back(w); }
    // atoms
    for (int P = 1; P < 8; P++) for (int d = 1; d < 8; d++) {
      if (cross(P, d) == 0) continue;
      if (!BOTHD && d > (d ^ P)) continue;                 // d modulo P
      int tau, ups;
      if (!solve(S, P, mulMV(S.mat[x], d), tau)) continue;
      if (!solve(S, P, mulMV(S.mat[y], d), ups)) continue;
      K.atoms++;
      int n = cross(P, d);
      VD L = {{P, tau}, {d, x}}, M = {{P, ups}, {d, y}};
      vector<Prod> atom;
      if (CASE == 1) {
        atom.push_back(general(C, P, 0, L, M, n));
      } else {                      // R = P (x) rho lies in B' and F: dropped
        atom.push_back(general(C, P, 0, L, M, n));          // t1
        atom.push_back(general(C, 0, P, L, M, n << 3));     // t2
        atom.push_back(general(C, P, P, L, M, n | n << 3)); // t3
      }
      int base = CASE == 1 ? n : (n | n << 3);
      // enumerate signature spaces containing the atom signatures
      vector<int> inner = CASE == 1 ? vector<int>{0, n} : vector<int>{0, n, n << 3, n | n << 3};
      set<int> done;
      for (int g = 1; g < 64; g++) {
        int mn = 64; bool in = false;
        for (int e : inner) { mn = min(mn, g ^ e); if (g == e) in = true; }
        if (in || mn != g) continue;
        K.trials++;
        vector<int> sp; for (int e : inner) { sp.push_back(e); sp.push_back(e ^ g); }
        auto inSp = [&](int s) { for (int e : sp) if (e == s) return true; return false; };
        vector<const Prod *> rows;
        for (auto &w : atom) rows.push_back(&w);
        vector<const Prod *> cand;
        for (auto &w : bank) if (w.sig && inSp(w.sig)) cand.push_back(&w);
        for (auto *w : cand) rows.push_back(w);
        if (rankRows(rows) < target) continue;
        K.rank++;
        // linear path assignment: reference r outside the atom span
        bool ok = false;
        for (auto *r : cand) {
          bool inAtom = false; for (int e : inner) if (r->sig == e) inAtom = true;
          if (inAtom) continue;
          // map signature -> expected path (channels) over the whole space
          map<int, array<u64,3>> Lmap;
          vector<pair<int, array<u64,3>>> gen;
          if (CASE == 1) gen.push_back({atom[0].sig, {atom[0].path[0], atom[0].path[1], atom[0].path[2]}});
          else { gen.push_back({atom[0].sig, {atom[0].path[0], atom[0].path[1], atom[0].path[2]}});
                 gen.push_back({atom[1].sig, {atom[1].path[0], atom[1].path[1], atom[1].path[2]}}); }
          gen.push_back({r->sig, {r->path[0], r->path[1], r->path[2]}});
          int ng = gen.size();
          for (int mask = 0; mask < (1 << ng); mask++) {
            int s = 0; array<u64,3> p = {0, 0, 0};
            for (int i = 0; i < ng; i++) if (mask >> i & 1) { s ^= gen[i].first; for (int c = 0; c < 3; c++) p[c] ^= gen[i].second[c]; }
            for (int c = 0; c < 3; c++) p[c] = C.Bp.reduce(p[c]);
            Lmap[s] = p;
          }
          // atoms themselves must be compatible (t3 in case 2)
          bool atomsOk = true;
          for (auto &w : atom) { auto &e = Lmap[w.sig]; for (int c = 0; c < 3; c++) if (e[c] != w.path[c]) atomsOk = false; }
          if (!atomsOk) continue;
          vector<const Prod *> rr;
          for (auto &w : atom) rr.push_back(&w);
          for (auto *w : cand) { auto &e = Lmap[w->sig]; if (e[0] == w->path[0] && e[1] == w->path[1] && e[2] == w->path[2]) rr.push_back(w); }
          if (rankRows(rr) >= target) { ok = true; break; }
        }
        if (!ok) continue;
        K.compatible++;
        char buf[256];
        if (CASE == 1) snprintf(buf, sizeof buf, "space %s h %d x %d y %d left %d sig %d", label.c_str(), S.h, S.mat[x], S.mat[y], P, n);
        else snprintf(buf, sizeof buf, "space %s h %d x %d y %d left %d delta %d", label.c_str(), S.h, S.mat[x], S.mat[y], P, d);
        survivorLines[buf]++;
        if (VERBOSE) {
          string s = "  plane";
          for (int e : sp) s += " " + to_string(e);
          printf("%s%s\n", buf, s.c_str());
        }
      }
    }
  }
}

int main(int argc, char **argv) {
  initTransv();
  if (argc < 2) { fprintf(stderr, "usage: see header\n"); return 1; }
  string mode = argv[1];
  vector<int> explicitBasis;
  for (int i = 2; i < argc; i++) {
    string o = argv[i];
    if (o == "nosurj") NOSURJ = true;
    else if (o == "bothd") BOTHD = true;
    else if (o == "verbose") VERBOSE = true;
    else if (o == "nospan") NOSPAN = true;
    else if (o == "nobudget") NOBUDGET = true;
    else if (o == "hone") HONE = true;
    else if (o == "space" && i + 1 < argc) {
      string s = argv[++i]; stringstream ss(s); string t;
      while (getline(ss, t, ',')) explicitBasis.push_back(stoi(t));
    }
  }
  if (mode == "orbits") {
    auto O = computeOrbits(5);
    for (int h = 1; h <= 5; h++) {
      long tot = 0; for (long s : O[h].sizes) tot += s;
      printf("h %d orbits %zu subspaces %ld\n", h, O[h].reps.size(), tot);
    }
    return 0;
  }
  CASE = stoi(mode);
  Counters K;
  if (!explicitBasis.empty()) {
    Space S = makeSpace(explicitBasis);
    PointInfo I = pointInfo(S);
    printf("explicit space h %d sumLam %d spanPD %d (need >= %d) contraction rank %d\n",
           S.h, I.sumLam, I.spanPD, 3 * S.h - 4, I.contrRank);
    string lab; for (size_t i = 0; i < explicitBasis.size(); i++) lab += (i ? "," : "") + to_string(explicitBasis[i]);
    testSpace(S, K, lab);
  } else {
    auto O = computeOrbits(5);
    for (int h = 1; h <= 5; h++) {
      long tot = 0; for (long s : O[h].sizes) tot += s;
      printf("h %d orbits %zu subspaces %ld\n", h, O[h].reps.size(), tot);
    }
    for (int h = HONE ? 1 : 2; h <= 5; h++) for (auto &rep : O[h].reps) {
      Space S = makeSpace(rep);
      string lab; for (size_t i = 0; i < rep.size(); i++) lab += (i ? "," : "") + to_string(rep[i]);
      testSpace(S, K, lab);
    }
  }
  printf("case %d spaces %ld regular %ld atoms %ld trials %ld rank %ld compatible %ld\n",
         CASE, K.spaces, K.regular, K.atoms, K.trials, K.rank, K.compatible);
  for (auto &kv : survivorLines) printf("survivor %s  (planes %ld)\n", kv.first.c_str(), kv.second);
  return 0;
}
