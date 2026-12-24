// Simultaneous Omega selection for the h=7 D2 Y-tables (opus-14-8-d2).
// The universal span, the output lift, the normal residue, xi and the
// one-normal filter are those of lift.cpp of opus-14-8-siebener, copied
// unchanged.  The per-point price (stage 5) is the single-point search of
// search.hpp without limit; minimum_dimension of lift.cpp is kept for the
// counter-check -pointcheck.  For every block set and every key space that
// passes the per-point price, this program asks for ONE Omega selection S
// used at all seven points at once (stage 6):
//   (i)   v_t = (s_t, key index) over S spans F2^N, N = r_tau + k;
//   (ii)  d_p = dim W_p(S), W_p(S) = span of the local rows (path mod O_p,
//         key index) of S; d_p <= cap_p, Sum_p max(0, d_p - u) <= 27-u,
//         Sum_p max(0, max(0, d_p - u) - |W_p*| - b_p) <= padding.
// (ii) is monotone decreasing in S, (i) increasing; S may be replaced by
// cl(S) = { t : row_p(t) in W_p(S) for all p }.  The search runs over closed
// sets: pick phi vanishing on the v-span of the closed set; every completion
// contains a candidate t with phi(v_t)=1.  Bounds: the per-point price of
// stage 5 is a lower bound for every d_p; a candidate is usable only if
// adding it alone keeps (ii); a point with little room can only gain the sum
// of its best residue classes.  Exact, with a visited set, no search limit.
// The product condition (19+u independent Omega products) is NOT used in the
// search (relaxation); it is only reported for witnesses.
// Stage 6a runs the same search with the closure and cost restricted to two
// points (the other points enter with their stage-5 price); a failure there
// is already a failure of stage 6.  Stage 6b is the full search.
// Usage: simul models.txt model passlist [-part=r/K] [-nopair] [-pointcheck]
//        [-fault=..]
//   passlist: lines "M u2pass u1pass" (tables that passed the lift of the
//   Siebener report); ytables-<model>.txt in the working directory.
// Counter-checks (-fault=): simbudget (budget 27-u+1), simrank (N-1),
//   simclosure (closure ignores point 7), simcap (caps and padding off):
//   these weaken stage 6 and may produce witnesses, which are re-checked
//   from the raw rows under the same weakening;
//   simlb (stage-5 lower bounds off), simphi (first annihilator only),
//   nobound2 (room bound off), noforbid (no forbidden siblings): these must
//   give the same answers.
#include "common.hpp"

static int gmul_(int a, int b) { int x = 0; while (b) { if (b & 1) x ^= a; b >>= 1; a <<= 1; if (a & 128) a ^= 0x83; } return x; }
static unsigned char GM[128][128], GI[128];
static void ginit() { for (int a = 0; a < 128; a++) for (int b = 0; b < 128; b++) { GM[a][b] = gmul_(a, b); if (GM[a][b] == 1) GI[a] = b; } }
static const int ZS = 2;
static int gpow(int e) { int r = 1; while (e--) r = GM[r][ZS]; return r; }
static int evq(int q) { int r = 0; for (int l = 0; l < 8; l++) if (q >> l & 1) r ^= gpow(l); return r; }

string FAULT; static unordered_map<string, int> CACHE; static long HITS = 0; static bool NOSIM = false;

struct Lifter {
  const Model& m; U M; int c;
  U E[64][7][3][3];
  Big Ypure;
  int syz[5][7] = {};
  int sv[5][7];
  int rv[5][3];
  bool xi_ok = false;
  Lifter(const Model& m, U M, int c) : m(m), M(M), c(c) {
    memset(E, 0, sizeof E);
    for (int a = 1; a < 64; a++) {
      int a0 = a & 7, a1 = a >> 3;
      for (int g = 0; g < 7; g++) for (int j = 0; j < 3; j++) for (int i = 0; i < 3; i++) {
        if (cross(a0, 1 << i) >> j & 1) { E[a][g][j][0] ^= m.G[g][i]; E[a][g][j][1] ^= m.G[g][i] << 14; }
        if (cross(a1, 1 << i) >> j & 1) { E[a][g][j][1] ^= m.G[g][i]; E[a][g][j][2] ^= m.G[g][i] << 14; }
      }
    }
    for (int p = 1; p < 8; p++)
      for (U x : wstar(p)) for (int a : {p, p << 3}) { Ypure.add(ten(a, x)); Ypure.add(ten(a, x << 14)); }
    auto q = [&](int r, int g) { return qent(M, r, g); };
    auto det = [&](int a, int b) { return pmul(q(0, a), q(1, b)) ^ pmul(q(1, a), q(0, b)); };
    int i0 = -1, i1 = -1;
    for (int a = 0; a < 7 && i0 < 0; a++) for (int b = a + 1; b < 7; b++) if (ev(det(a, b))) { i0 = a; i1 = b; break; }
    assert(i0 >= 0);
    vector<int> oth; for (int a = 0; a < 7; a++) if (a != i0 && a != i1) oth.push_back(a);
    for (int k = 0; k < 5; k++) { int a = oth[k]; syz[k][a] = det(i0, i1); syz[k][i0] = det(a, i1); syz[k][i1] = det(i0, a); }
    for (int k = 0; k < 5; k++) for (int g = 0; g < 7; g++) sv[k][g] = evq(syz[k][g]);
    vector<array<int, 14>> rows(15); vector<array<int, 15>> tags(15);
    for (int k = 0; k < 5; k++) for (int j = 0; j < 3; j++) {
      auto& r = rows[3 * k + j]; r.fill(0); tags[3 * k + j].fill(0); tags[3 * k + j][3 * k + j] = 1;
      for (int g = 0; g < 7; g++) if (sv[k][g]) for (int x = 0; x < 14; x++) if (m.G[g][j] >> x & 1) r[x] ^= sv[k][g];
    }
    int rk = 0;
    vector<int> used(15, 0);
    for (int col = 0; col < 14; col++) {
      int piv = -1; for (int i = 0; i < 15; i++) if (!used[i] && rows[i][col]) { piv = i; break; }
      if (piv < 0) continue;
      used[piv] = 1; rk++;
      int inv = GI[rows[piv][col]];
      for (int i = 0; i < 15; i++) if (i != piv && rows[i][col]) {
        int f = GM[rows[i][col]][inv];
        for (int x = 0; x < 14; x++) rows[i][x] ^= GM[f][rows[piv][x]];
        for (int x = 0; x < 15; x++) tags[i][x] ^= GM[f][tags[piv][x]];
      }
    }
    if (rk == 14) {
      for (int i = 0; i < 15; i++) if (!used[i]) { for (int k = 0; k < 5; k++) for (int j = 0; j < 3; j++) rv[k][j] = tags[i][3 * k + j]; xi_ok = true; }
    }
  }
  int L(int i, int r, int g) const { return M >> (r * 14 + i * 7 + g) & 1; }
  vector<U> wstar(int p) const {
    Lin Lw(14);
    for (int g = 0; g < 7; g++) for (int j = 0; j < 3; j++) {
      U w = 0; for (int i = 0; i < 3; i++) if (cross(p, 1 << i) >> j & 1) w ^= m.G[g][i];
      Lw.add(w);
    }
    return Lw.ker();
  }
  vector<U> blocks(int p) const {
    Lin Q(34);
    for (int g = 0; g < 7; g++) for (int k = 0; k < 2; k++) for (int cc = 0; cc < 3; cc++) {
      U f = 0; for (int i = 0; i < 3; i++) if (cross(p, 1 << i) >> cc & 1) f ^= m.G[g][i];
      U e = f << (14 * k);
      if (L(0, k, g)) e |= 1ull << (28 + cc);
      if (L(1, k, g)) e |= 1ull << (31 + cc);
      Q.add(e);
    }
    return Q.ker();
  }
  vector<U> omega(int a) const {
    Lin Q(40);
    for (int g = 0; g < 7; g++) for (int j = 0; j < 3; j++) for (int t = 0; t < 3; t++) {
      U e = E[a][g][j][t];
      for (int i = 0; i < 2; i++) for (int r = 0; r < 2; r++) { int s = t - r; if (s < 0 || s > 1) continue;
        if (L(i, r, g)) e ^= 1ull << (28 + 6 * i + 3 * s + j); }
      Q.add(e);
    }
    int a0 = a & 7, a1 = a >> 3;
    for (int i = 0; i < 2; i++) {
      int base = 28 + 6 * i;
      Q.add(U(a0) << base); Q.add(U(a1) << (base + 3)); Q.add((U(a0) << (base + 3)) ^ (U(a1) << base));
    }
    return Q.ker();
  }
  U etaxi(int a, U B) const {
    U x0 = B & 16383, x1 = B >> 14; int a0 = a & 7, a1 = a >> 3;
    int ell[3]; for (int i = 0; i < 3; i++) ell[i] = (a0 >> i & 1) ^ ((a1 >> i & 1) ? ZS : 0);
    int eta[5];
    for (int k = 0; k < 5; k++) {
      int w[3] = {0, 0, 0};
      for (int g = 0; g < 7; g++) if (sv[k][g]) {
        int y0 = m.Gx(g, x0), y1 = m.Gx(g, x1);
        for (int i = 0; i < 3; i++) w[i] ^= GM[sv[k][g]][(y0 >> i & 1) ^ ((y1 >> i & 1) ? ZS : 0)];
      }
      int i = ell[0] ? 0 : ell[1] ? 1 : 2;
      eta[k] = GM[w[i]][GI[ell[i]]];
      for (int j = 0; j < 3; j++) assert(GM[eta[k]][ell[j]] == w[j]);
    }
    int gg[3] = {0, 0, 0};
    for (int k = 0; k < 5; k++) for (int j = 0; j < 3; j++) gg[j] ^= GM[eta[k]][rv[k][j]];
    int xi = 0, chk = 0;
    for (int i = 0; i < 3; i++) { if (a1 >> i & 1) xi ^= gg[i]; if (a0 >> i & 1) chk ^= gg[i]; }
    if (xi_ok) assert(chk == GM[xi][ZS]);
    U out = 0; for (int k = 0; k < 5; k++) out |= U(eta[k]) << (7 * k);
    out |= U(xi) << 35;
    return out;
  }
};

static vector<U> expand(const vector<U>& K) { vector<U> r{0}; for (U z : K) { size_t n = r.size(); for (size_t i = 0; i < n; i++) r.push_back(r[i] ^ z); } return r; }
using N2 = array<U, 2>;
static N2 nrow(int a, U eta) {
  int N = cross(a & 7, a >> 3); N2 n{};
  for (int i = 0; i < 3; i++) if (N >> i & 1) for (int k = 0; k < 5; k++) {
    U e = eta >> (7 * k) & 127; int pos = 7 * (5 * i + k);
    n[pos / 64] ^= e << (pos % 64); if (pos % 64 > 57) n[pos / 64 + 1] ^= e >> (64 - pos % 64);
  }
  return n;
}
using P2 = array<U, 2>;
static P2 pathof(int a, U B) {
  int a0 = a & 7, a1 = a >> 3; U x0 = B & 16383, x1 = B >> 14;
  int L[3] = {a0, a1, a0 ^ a1}; U R[3] = {x0, x1, x0 ^ x1};
  P2 r{};
  for (int c = 0; c < 3; c++) for (int i = 0; i < 3; i++) if (L[c] >> i & 1) {
    int pos = 42 * c + 14 * i; U v = R[c];
    r[pos / 64] ^= v << (pos % 64); if (pos % 64 > 50) r[pos / 64 + 1] ^= v >> (64 - pos % 64);
  }
  return r;
}
struct Big2 {
  array<P2, 128> b{}; int rk = 0;
  bool add(P2 x) { for (int k = 127; k >= 0; k--) if (x[k / 64] >> (k % 64) & 1) { if (b[k][k / 64]) { x[0] ^= b[k][0]; x[1] ^= b[k][1]; } else { b[k] = x; rk++; return true; } } return false; }
  P2 red(P2 x) const { for (int k = 127; k >= 0; k--) if ((x[k / 64] >> (k % 64) & 1) && b[k][k / 64]) { x[0] ^= b[k][0]; x[1] ^= b[k][1]; } return x; }
  bool has(P2 x) const { P2 r = red(x); return !(r[0] | r[1]); }
};
static const int CAP_GROUPS = 200, CAP_STATES = 5000;
static long CAPPED = 0;
static int minimum_dimension(const vector<P2>& distinct, const vector<vector<U>>& joined, int need, int cap, bool& capped) {
  int n = distinct.size();
  auto enough = [&](const vector<char>& mask) { Lin l(64); for (int i = 0; i < n; i++) if (mask[i]) for (U q : joined[i]) l.add(q); return l.rk >= need; };
  vector<char> full(n, 1);
  if (!enough(full)) return cap + 1;
  vector<int> forced;
  for (int i = 0; i < n; i++) { full[i] = 0; if (!enough(full)) forced.push_back(i); full[i] = 1; }
  auto closure = [&](const Big2& B) { vector<char> m(n); for (int i = 0; i < n; i++) { P2 r = B.red(distinct[i]); m[i] = !(r[0] | r[1]); } return m; };
  Big2 piv; for (int i : forced) piv.add(distinct[i]);
  int lower = piv.rk;
  if (lower > cap) return lower;
  set<vector<char>> level{closure(piv)};
  if (n > CAP_GROUPS && !enough(*level.begin())) { capped = true; return lower; }
  for (int dim = piv.rk; dim <= cap; dim++) {
    set<vector<char>> next;
    for (auto& mask : level) {
      if (enough(mask)) return dim;
      if (dim == cap) continue;
      Big2 B; for (int i = 0; i < n; i++) if (mask[i]) B.add(distinct[i]);
      for (int j = 0; j < n; j++) if (!mask[j]) { Big2 C = B; C.add(distinct[j]); next.insert(closure(C)); if (next.size() > (size_t)CAP_STATES) { capped = true; return max(lower, dim); } }
    }
    level.swap(next);
    if (level.empty()) break;
  }
  return cap + 1;
}


#include "search.hpp"

int main(int argc, char** argv) {
  ginit();
  if (argc < 4) { cerr << "usage: simul models.txt model passlist [-part=r/K] [-nopair] [-pointcheck] [-opt] [-fault=..]\n"; return 2; }
  string only = argv[2], passfile = argv[3]; int part = 0, parts = 1;
  bool nopair = false, pointcheck = false, opt = false;
  for (int i = 4; i < argc; i++) {
    string a = argv[i];
    if (a.rfind("-fault=", 0) == 0) FAULT = a.substr(7);
    else if (a.rfind("-part=", 0) == 0) { part = stoi(a.substr(6)); parts = stoi(a.substr(a.find('/') + 1)); }
    else if (a == "-nopair") nopair = true;
    else if (a == "-pointcheck") pointcheck = true;
    else if (a == "-opt") opt = true;
    else if (a == "-nosim") NOSIM = true;
    else { cerr << "unknown flag " << a << "\n"; return 2; }
  }
  map<U, pair<long, long>> passing;
  { ifstream pf(passfile); U M; long x, y; while (pf >> M >> x >> y) passing[M] = {x, y}; }
  ifstream mf(argv[1]); auto ms = read_models(mf);
  long pcbad = 0, pcok = 0;
  for (auto& m : ms) {
    if (m.name != only) continue;
    ifstream yf("ytables-" + m.name + ".txt");
    string line; long index = -1;
    long tables = 0, tl[3] = {}, ts[3] = {}, tp[3] = {}; long totnodes = 0, ks[4] = {};
    while (getline(yf, line)) {
      istringstream is(line); U M; int c; is >> M >> c; string info; getline(is, info);
      auto pit = passing.find(M); if (pit == passing.end()) continue;
      if (++index % parts != part) continue;
      tables++;
      Lifter Lf(m, M, c);
      Big O = Lf.Ypure;
      struct Item { int p; U d; U b; int type; };
      vector<Item> items;
      for (int p = 1; p < 8; p++) {
        map<U, U> dv;
        for (U s : expand(Lf.blocks(p))) { U d = s >> 28; if (d) dv.emplace(d, s & ((1ull << 28) - 1)); }
        for (auto [d, b] : dv) { O.add(ten(p, b)); O.add(ten(p << 3, b)); for (int ty = 0; ty < 4; ty++) items.push_back({p, d, b, ty}); }
      }
      struct Cat { int a; vector<U> K; vector<U> ex; };
      vector<Cat> cat;
      for (int a = 1; a < 64; a++) if (cross(a & 7, a >> 3)) {
        Cat ct{a, Lf.omega(a), {}};
        for (U z : ct.K) { O.add(ten(a, z & ((1ull << 28) - 1))); ct.ex.push_back(Lf.etaxi(a, z & ((1ull << 28) - 1))); }
        cat.push_back(ct);
      }
      int bad = 0;
      for (int i = 0; i < 3; i++) for (int j = 0; j < 14; j++) if (!O.has(target(i, j))) bad++;
      if (bad) { cout << "TABLE " << m.name << " M " << M << " universal-fail\n"; continue; }
      auto injective = [&](const vector<int>& sel) {
        for (int l = 1; l < 4; l++) { bool allz = true;
          for (int i : sel) { U d = items[i].d; int v = ((l & 1) ? int(d & 7) : 0) ^ ((l & 2) ? int(d >> 3 & 7) : 0); if (v) { allz = false; break; } }
          if (allz) return false; }
        return true;
      };
      auto leftsof = [&](const Item& it) { return it.type == 0 ? vector<int>{it.p} : it.type == 1 ? vector<int>{it.p << 3} : it.type == 2 ? vector<int>{it.p | (it.p << 3)} : vector<int>{it.p, it.p << 3}; };
      long nodes = 0, kloc = 0, kpair = 0, kfull = 0;
      string wit, wcheck;
      // stages 1-6 for one block set; returns (local pass, simultaneous pass)
      auto test = [&](const vector<int>& sel, int u, bool& anyLocal, bool& anySim) {
        Big Y = Lf.Ypure; Lin EY(12);
        for (int i : sel) { auto& it = items[i]; U d1 = it.d & 7, d2 = it.d >> 3;
          for (int a : leftsof(it)) { Y.add(ten(a, it.b)); int k0 = (a & 7) ? 1 : 0, k1 = (a >> 3) ? 1 : 0;
            EY.add((k0 ? (d1 | (d2 << 6)) : 0) ^ (k1 ? ((d1 << 3) | (d2 << 9)) : 0)); } }
        Big T; U idx[168] = {};
        for (int i = 0; i < 3; i++) for (int j = 0; j < 14; j++) {
          V3 v = Y.fullred(target(i, j));
          for (int k = 167; k >= 0; k--) if (v[k / 64] >> (k % 64) & 1) { if (T.b[k][k / 64]) v = xo(v, T.b[k]); else { T.b[k] = v; idx[k] = 1ull << T.rk++; break; } }
        }
        int rt = T.rk;
        auto scoord = [&](V3& v) { U nn = 0; for (int k = 167; k >= 0; k--) if ((v[k / 64] >> (k % 64) & 1) && T.b[k][k / 64]) { v = xo(v, T.b[k]); nn ^= idx[k]; } return nn; };
        bool usenormal = rt == 19;
        vector<U> nb(64, 0); vector<N2> nt(64);
        if (usenormal) {
          for (int j = 0; j < 3; j++) for (int x = 0; x < 14; x++) {
            V3 v = Y.fullred(target(j, x)); U s = scoord(v); assert(zero3(v));
            N2 Lo{};
            for (int k = 0; k < 5; k++) {
              int cvec[3] = {0, 0, 0};
              for (int g = 0; g < 7; g++) if (Lf.sv[k][g]) for (int l = 0; l < 3; l++) if (m.G[g][l] >> x & 1) cvec[l] ^= Lf.sv[k][g];
              for (int i = 0; i < 3; i++) {
                int i1 = (i + 1) % 3, i2 = (i + 2) % 3;
                int val = (j == i1 ? cvec[i2] : 0) ^ (j == i2 ? cvec[i1] : 0);
                int pos = 7 * (5 * i + k); U e = val;
                Lo[pos / 64] ^= e << (pos % 64); if (pos % 64 > 57) Lo[pos / 64 + 1] ^= e >> (64 - pos % 64);
              }
            }
            for (int b = rt - 1; b >= 0; b--) if ((s >> b & 1) && nb[b]) { s ^= nb[b]; Lo[0] ^= nt[b][0]; Lo[1] ^= nt[b][1]; }
            if (s) { int b = 63 - __builtin_clzll(s); nb[b] = s; nt[b] = Lo; }
            else if (Lo[0] | Lo[1]) return;
          }
        }
        using Key = array<U, 6>;
        struct Row { U nn; P2 path; int a; U B; };
        struct Grp { Lin l; U normals = 0; bool xi = false; vector<Row> rows; Grp(int n = 64) : l(n) {} };
        map<Key, Grp> grp;
        for (auto& ct : cat) {
          size_t nK = ct.K.size();
          for (U sel2 = 0; sel2 < (1ull << nK); sel2++) {
            U z = 0, ex = 0; for (size_t i = 0; i < nK; i++) if (sel2 >> i & 1) { z ^= ct.K[i]; ex ^= ct.ex[i]; }
            U Bv = z & ((1ull << 28) - 1); if (!Bv) continue;
            V3 v = Y.fullred(ten(ct.a, Bv)); U nn = scoord(v);
            U er = EY.red(z >> 28);
            N2 nr{};
            if (usenormal) {
              nr = nrow(ct.a, ex & ((1ull << 35) - 1));
              U s = nn;
              for (int b = rt - 1; b >= 0; b--) if ((s >> b & 1) && nb[b]) { s ^= nb[b]; nr[0] ^= nt[b][0]; nr[1] ^= nt[b][1]; }
              assert(!s);
            }
            U xi = !Lf.xi_ok ? 0 : (ex >> 35);
            Key key{v[0], v[1], v[2], er | (xi << 12), nr[0], nr[1]};
            auto it = grp.find(key);
            if (it == grp.end()) it = grp.emplace(key, Grp(rt)).first;
            it->second.l.add(nn); it->second.normals |= 1ull << cross(ct.a & 7, ct.a >> 3);
            it->second.rows.push_back({nn, pathof(ct.a, Bv), ct.a, Bv});
            if (xi) it->second.xi = true;
          }
        }
        vector<Key> nz; for (auto& [k, g] : grp) if (k != Key{}) nz.push_back(k);
        auto xk = [](Key a, Key b) { for (int i = 0; i < 6; i++) a[i] ^= b[i]; return a; };
        bool needxi = Lf.xi_ok;
        int nb_used[8] = {}; for (int i : sel) nb_used[items[i].p]++;
        int padding = 4 - u - (int)sel.size();
        Big2 om[8];
        for (int p = 1; p < 8; p++) {
          for (int q = 1; q < 8; q++) if (q != p) {
            for (U x : Lf.wstar(q)) for (int col = 0; col < 3; col++) { P2 r{}; int pos0 = 42 * col; for (int i = 0; i < 3; i++) if (q >> i & 1) { int pos = pos0 + 14 * i; r[pos / 64] ^= x << (pos % 64); if (pos % 64 > 50) r[pos / 64 + 1] ^= x >> (64 - pos % 64); } om[p].add(r); }
          }
          for (int i : sel) if (items[i].p != p) for (int a : leftsof(items[i])) om[p].add(pathof(a, items[i].b));
        }
        auto tryS = [&](vector<Key> S) {
          vector<Key> vals{Key{}};
          for (auto k : S) { size_t n = vals.size(); for (size_t i = 0; i < n; i++) vals.push_back(xk(vals[i], k)); }
          Lin Lr(rt + 3), Kr(3); U ns[4] = {}; bool xiv = false;
          for (size_t i = 0; i < vals.size(); i++) {
            auto it = grp.find(vals[i]); if (it == grp.end()) continue;
            Kr.add(i); ns[i] = it->second.normals; if (it->second.xi) xiv = true;
            for (U b : it->second.l.b) if (b) Lr.add(b | (U(i) << rt));
          }
          if (needxi && !xiv) return;
          for (size_t f = 1; f < vals.size(); f++) { U sup = 0; for (size_t i = 1; i < vals.size(); i++) if (par(f & i)) sup |= ns[i]; if (__builtin_popcountll(sup) == 1) return; }
          int need = rt;
          if (Lr.rk - Kr.rk < need) return;
          int k = Kr.rk;
          assert(k == (int)S.size());
          // instance of stages 5 and 6: candidates of the key space with
          // v = (s | key index) and the seven local rows (path mod O_p | index)
          Inst I; I.u = u; I.padding = padding; I.N = need + k;
          set<vector<U>> dd; vector<array<P2, 8>> rraw;
          for (size_t i = 0; i < vals.size(); i++) {
            auto it = grp.find(vals[i]); if (it == grp.end()) continue;
            for (auto& rw : it->second.rows) {
              array<P2, 8> rr{}; vector<U> sig{rw.nn | (U(i) << rt), U(rw.a), rw.B};
              for (int p = 1; p < 8; p++) { P2 r = om[p].red(rw.path); assert(!(r[1] >> 62)); r[1] |= U(i) << 62; rr[p] = r; sig.push_back(r[0]); sig.push_back(r[1]); }
              if (!dd.insert(sig).second) continue;
              I.v.push_back(rw.nn | (U(i) << rt)); I.a.push_back(rw.a); I.B.push_back(rw.B); rraw.push_back(rr);
            }
          }
          I.n = I.v.size(); I.row.assign(I.n, R8{});
          for (int p = 1; p < 8; p++) {
            vector<P2> rows(I.n); for (int i = 0; i < I.n; i++) rows[i] = rraw[i][p];
            auto cc = coords(rows, I.D[p]);
            for (int i = 0; i < I.n; i++) I.row[i][p] = cc[i];
            I.base[p] = (int)Lf.wstar(p).size() + nb_used[p];
            I.cap[p] = I.base[p] + padding + u;
          }
          // stage 5: per-point price = smallest d_p of a selection at p alone
          // (single-point search; equals minimum_dimension of lift.cpp, see
          // -pointcheck), with the bookkeeping of lift.cpp
          int lower_total = 0, lower_pad = 0;
          for (int p = 1; p < 8; p++) {
            Search sp(I, 1 << (p - 1), 2, p); sp.run();
            int price = sp.best == INT_MAX ? I.cap[p] + 1 : sp.best;
            if (price > I.cap[p]) return;
            int lower = max(0, price - u);
            lower_total += lower;
            lower_pad += max(0, lower - I.base[p]);
            if (lower_total > 27 - u || lower_pad > padding) return;
            I.lp[p] = price;
          }
          anyLocal = true; kloc++;
          if (NOSIM) return;
          if (pointcheck) {
            // the stage-5 price of lift.cpp (minimum_dimension) must equal
            // the single-point search used above
            for (int p = 1; p < 8; p++) {
              map<P2, Lin> rec;
              for (size_t i = 0; i < vals.size(); i++) {
                auto it = grp.find(vals[i]); if (it == grp.end()) continue;
                for (auto& rw : it->second.rows) {
                  P2 r = om[p].red(rw.path); r[1] |= U(i) << 62;
                  auto jt = rec.find(r); if (jt == rec.end()) jt = rec.emplace(r, Lin(rt + 3)).first;
                  jt->second.add(rw.nn | (U(i) << rt));
                }
              }
              vector<P2> distinct; vector<vector<U>> joined;
              for (auto& [r, l] : rec) { distinct.push_back(r); vector<U> j; for (U q : l.b) if (q) j.push_back(q); joined.push_back(j); }
              bool capped = false;
              int price = minimum_dimension(distinct, joined, need + k, I.cap[p], capped);
              if (capped) CAPPED++;
              if (price == I.lp[p]) pcok++; else { pcbad++; cout << "POINTCHECK-MISMATCH M " << M << " p " << p << " search " << I.lp[p] << " price " << price << "\n"; }
            }
          }
          if (opt) {
            Search so(I, 127, 1); so.run(); nodes += so.nodes;
            cout << "OPT u" << u << " M " << M << " N " << I.N << " n " << I.n << " min " << (so.best == INT_MAX ? -1 : so.best) << " limit " << 27 - u << "\n";
          }
          // identical instances give identical answers; B enters only the
          // product test, which is checked separately below
          string key;
          { ostringstream os; os << I.N << " " << I.u << " " << I.padding;
            for (int p = 1; p < 8; p++) os << " " << I.cap[p] << "," << I.base[p] << "," << I.lp[p];
            vector<pair<U, R8>> rs; for (int i = 0; i < I.n; i++) rs.push_back({I.v[i], I.row[i]});
            sort(rs.begin(), rs.end());
            for (auto& [v, r] : rs) { os << ";" << v; for (int p = 1; p < 8; p++) os << "," << r[p]; }
            key = os.str(); }
          auto cit = CACHE.find(key);
          if (cit != CACHE.end()) { HITS++; if (cit->second == 1) { kpair++; return; } if (cit->second == 2) { kfull++; return; } }
          if (!nopair) {
            for (int p = 1; p < 8; p++) for (int q = p + 1; q < 8; q++) {
              Search sp(I, (1 << (p - 1)) | (1 << (q - 1)), 0); bool ok = sp.run(); nodes += sp.nodes;
              if (!ok) { kpair++; CACHE[key] = 1; return; }
            }
          }
          Search sf(I, 127, 0); bool ok = sf.run(); nodes += sf.nodes;
          if (!ok) { kfull++; CACHE[key] = 2; return; }
          anySim = true;
          // direct check of the witness on the raw rows (no coordinates, no
          // residues): closure, v-rank, local dimensions, bookkeeping
          bool vok = true; int vd[8] = {}; long ncl = 0;
          {
            Big2 W[8]; for (int i : sf.bestS) for (int p = 1; p < 8; p++) W[p].add(rraw[i][p]);
            Lin vl(64); Big pr;
            for (int i = 0; i < I.n; i++) {
              bool in = true; for (int p = 1; p < 8; p++) if (!(FAULT == "simclosure" && p == 7) && !W[p].has(rraw[i][p])) in = false;
              if (in) { ncl++; vl.add(I.v[i]); pr.add(ten(I.a[i], I.B[i])); }
            }
            bool caps = FAULT != "simcap";
            int lt = 0, lpd = 0;
            for (int p = 1; p < 8; p++) { vd[p] = W[p].rk; if (caps && vd[p] > I.cap[p]) vok = false; int lo = max(0, vd[p] - u); lt += lo; lpd += max(0, lo - I.base[p]); }
            if (lt > 27 - u + (FAULT == "simbudget" ? 1 : 0)) vok = false;
            if (caps && lpd > padding) vok = false;
            if (vl.rk < I.N - (FAULT == "simrank" ? 1 : 0)) vok = false;
            ostringstream vs; vs << " check " << (vok ? "ok" : "FAIL") << " vrank " << vl.rk << " closure " << ncl << " productrank " << pr.rk;
            wcheck = vs.str();
          }
          if (wit.empty()) {
            ostringstream os;
            os << "WITNESS u" << u << " " << m.name << " M " << M << " rt " << rt << " k " << k << " blocks";
            for (int i : sel) os << " (" << items[i].p << "," << items[i].d << "," << items[i].type << "," << items[i].b << ")";
            os << " dims"; for (int p = 1; p < 8; p++) os << " " << sf.bestd[p];
            os << " S"; for (int i : sf.bestS) os << " " << I.a[i] << ":" << I.B[i];
            os << wcheck;
            wit = os.str();
          }
        };
        tryS({});
        for (auto& k : nz) tryS({k});
        if (u < 2) return;
        for (size_t i = 0; i < nz.size(); i++) for (size_t j = i + 1; j < nz.size(); j++) tryS({nz[i], nz[j]});
      };
      long bl[3] = {}, bs[3] = {}, tried[3] = {};
      for (int u : {2, 1}) {
        if (u == 1 && c != 3) continue;
        if ((u == 2 ? pit->second.first : pit->second.second) == 0) continue;
        int maxb = 4 - u; int n = items.size();
        vector<int> sel;
        function<void(int)> rec = [&](int from) {
          if (!sel.empty() && injective(sel)) { tried[u]++; bool al = false, as = false; test(sel, u, al, as); if (al) bl[u]++; if (as) bs[u]++; }
          if ((int)sel.size() == maxb) return;
          for (int i = from; i < n; i++) { sel.push_back(i); rec(i + 1); sel.pop_back(); }
        };
        rec(0);
        if (bl[u]) tl[u]++;
        if (bs[u]) ts[u]++;
        if (bl[u]) tp[u]++;
      }
      totnodes += nodes; ks[0] += kloc; ks[1] += kpair; ks[2] += kfull;
      cout << "TABLE " << m.name << " M " << M << " c " << c << " u2 " << bl[2] << "/" << bs[2] << "/" << tried[2]
           << " u1 " << bl[1] << "/" << bs[1] << "/" << tried[1] << " keyspaces " << kloc << " pair " << kpair << " full " << kfull << "\n";
      if (!wit.empty()) cout << wit << "\n";
      cerr << "nodes " << M << " " << nodes << "\n";
    }
    cout << "SUMMARY " << m.name << " capped " << CAPPED << " tables " << tables << " local-u2 " << tl[2] << " simul-u2 " << ts[2]
         << " local-u1 " << tl[1] << " simul-u1 " << ts[1] << " keyspaces " << ks[0] << " pair " << ks[1] << " full " << ks[2];
    cerr << "cache " << CACHE.size() << " hits " << HITS << "\n";
    if (pointcheck) cout << " pointcheck " << pcok << "/" << pcbad;
    cout << endl;
    cerr << "totalnodes " << totnodes << "\n";
  }
  return 0;
}
