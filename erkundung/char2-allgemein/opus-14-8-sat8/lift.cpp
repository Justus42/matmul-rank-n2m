// Universal Brent span and joint output lift for the h=7 Y-tables
// (opus-14-8-siebener).  For every Y-table M of gen.cpp:
//  1. Omega candidates in the K_1 form W_G = L_1(G;z)T_1 + L_2(G;z)T_2,
//     l(z).T_i(z) = 0, solved exactly per rank-two left matrix;
//  2. universal span: pure hull + every compatible extra block + all Omega
//     candidates must contain the 42 targets;
//  3. joint lift for every admissible set of actual extra blocks:
//     key = (product complement mod Y'+targets, T mod E_Y,
//            normal row minus nmap(s), xi) evaluated at v*=(1,a), a^7+a+1=0;
//     dim key space <= u, rank(s,key)-rank(key) >= r_tau, xi visible,
//     no key coordinate supported on a single normal;
//  4. point price: at every point the smallest candidate-generated local path
//     space carrying the full rank, Sum max(0, price-u) <= 27-u.
// Usage: lift models.txt [model] [-part=r/K] [flags]; reads ytables-<model>.txt.
// Flags (for counter-checks): -noT -nonormal -noxi -nosingle -noprice -allblocks
//  -fault=<name> deliberately falsifies one stage.
#include "common.hpp"

// ---------- GF(128), modulus z^7+z+1
static int gmul_(int a, int b) { int x = 0; while (b) { if (b & 1) x ^= a; b >>= 1; a <<= 1; if (a & 128) a ^= 0x83; } return x; }
static unsigned char GM[128][128], GI[128];
static void ginit() { for (int a = 0; a < 128; a++) for (int b = 0; b < 128; b++) { GM[a][b] = gmul_(a, b); if (GM[a][b] == 1) GI[a] = b; } }
static const int ZS = 2;  // v* = (1, ZS)
static int gpow(int e) { int r = 1; while (e--) r = GM[r][ZS]; return r; }
static int evq(int q) { int r = 0; for (int l = 0; l < 8; l++) if (q >> l & 1) r ^= gpow(l); return r; }  // binary form at (1,ZS)

static set<string> FLAGS; static string FAULT;
static bool flag(const string& s) { return FLAGS.count(s); }

struct Lifter {
  const Model& m; U M; int c;
  U E[64][7][3][3];
  Big Ypure;
  int syz[5][7] = {};
  int sv[5][7];           // syz at v*
  int rv[5][3];           // row relation at v*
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
    // kernel generators of M(v) (Cramer), as in gen.cpp
    auto q = [&](int r, int g) { return qent(M, r, g); };
    auto det = [&](int a, int b) { return pmul(q(0, a), q(1, b)) ^ pmul(q(1, a), q(0, b)); };
    int i0 = -1, i1 = -1;
    for (int a = 0; a < 7 && i0 < 0; a++) for (int b = a + 1; b < 7; b++) if (ev(det(a, b))) { i0 = a; i1 = b; break; }
    assert(i0 >= 0);
    vector<int> oth; for (int a = 0; a < 7; a++) if (a != i0 && a != i1) oth.push_back(a);
    for (int k = 0; k < 5; k++) { int a = oth[k]; syz[k][a] = det(i0, i1); syz[k][i0] = det(a, i1); syz[k][i1] = det(i0, a); }
    for (int k = 0; k < 5; k++) for (int g = 0; g < 7; g++) sv[k][g] = evq(syz[k][g]);
    // unique row relation of the 15 row forms of H(v*) over GF(128)
    vector<array<int, 14>> rows(15); vector<array<int, 15>> tags(15);
    for (int k = 0; k < 5; k++) for (int j = 0; j < 3; j++) {
      auto& r = rows[3 * k + j]; r.fill(0); tags[3 * k + j].fill(0); tags[3 * k + j][3 * k + j] = 1;
      for (int g = 0; g < 7; g++) if (sv[k][g]) for (int x = 0; x < 14; x++) if (m.G[g][j] >> x & 1) r[x] ^= sv[k][g];
    }
    int rk = 0; vector<int> rel;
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
  vector<U> blocks(int p) const {  // kernel in (x0,x1,d1,d2)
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
  vector<U> omega(int a) const {  // kernel in (B 28, T1 6, T2 6)
    Lin Q(40);
    for (int g = 0; g < 7; g++) for (int j = 0; j < 3; j++) for (int t = 0; t < 3; t++) {
      if (FAULT == "omega" && g == 6 && j == 0 && t == 0) continue;  // counter-check: drop one W-equation
      U e = E[a][g][j][t];
      for (int i = 0; i < 2; i++) for (int r = 0; r < 2; r++) { int s = t - r; if (s < 0 || s > 1) continue;
        if (L(i, r, g)) e ^= 1ull << (28 + 6 * i + 3 * s + j); }
      Q.add(e);
    }
    int a0 = a & 7, a1 = a >> 3;
    for (int i = 0; i < 2; i++) {
      int base = 28 + 6 * i;
      if (FAULT == "lT" && i == 1) continue;  // counter-check: drop l.T_2 = 0
      Q.add(U(a0) << base); Q.add(U(a1) << (base + 3)); Q.add((U(a0) << (base + 3)) ^ (U(a1) << base));
    }
    return Q.ker();
  }
  // eta_k(v*) (5 x 7 bits) and xi(v*) (7 bits) of a candidate, packed eta | xi<<35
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
using N2 = array<U, 2>;  // 105-bit normal rows: entry (i,k) at bits 7*(5i+k)
static N2 nrow(int a, U eta) {
  int N = cross(a & 7, a >> 3); N2 n{};
  for (int i = 0; i < 3; i++) if (N >> i & 1) for (int k = 0; k < 5; k++) {
    U e = eta >> (7 * k) & 127; int pos = 7 * (5 * i + k);
    n[pos / 64] ^= e << (pos % 64); if (pos % 64 > 57) n[pos / 64 + 1] ^= e >> (64 - pos % 64);
  }
  return n;
}

// binary path map pi(P) for left a and right pair B: colours v=(1,0),(0,1),(1,1); 3 x 42 bits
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
struct Big2 {  // span in F2^128
  array<P2, 128> b{}; int rk = 0;
  bool add(P2 x) { for (int k = 127; k >= 0; k--) if (x[k / 64] >> (k % 64) & 1) { if (b[k][k / 64]) { x[0] ^= b[k][0]; x[1] ^= b[k][1]; } else { b[k] = x; rk++; return true; } } return false; }
  P2 red(P2 x) const { for (int k = 127; k >= 0; k--) if ((x[k / 64] >> (k % 64) & 1) && b[k][k / 64]) { x[0] ^= b[k][0]; x[1] ^= b[k][1]; } return x; }
};
static long CAPPED = 0;
// search limits of the point price: more local groups than CAP_GROUPS, or more
// than CAP_STATES closed subspaces on one level, stop the search; the lower
// bound reached so far is then used (counted as passing, conservative).
static const int CAP_GROUPS = 200, CAP_STATES = 5000;
// minimal dimension of a candidate-spanned local space W carrying full joint rank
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

int main(int argc, char** argv) {
  ginit();
  string only; int part = 0, parts = 1;
  for (int i = 2; i < argc; i++) {
    string a = argv[i];
    if (a.rfind("-fault=", 0) == 0) FAULT = a.substr(7);
    else if (a.rfind("-part=", 0) == 0) { part = stoi(a.substr(6)); parts = stoi(a.substr(a.find('/') + 1)); }
    else if (a[0] == '-') FLAGS.insert(a.substr(1));
    else only = a;
  }
  ifstream mf(argv[1]); auto ms = read_models(mf);
  for (auto& m : ms) {
    if (!only.empty() && m.name != only) continue;
    ifstream yf("ytables-" + m.name + ".txt");
    string line; long cnt[6] = {}, index = -1;
    while (getline(yf, line)) {
      if (++index % parts != part) continue;  // -part=r/K: every K-th table from r
      istringstream is(line); U M; int c; is >> M >> c; string info; getline(is, info);
      cnt[0]++;
      Lifter Lf(m, M, c);
      // ---- universal span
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
      long ncand = 0; for (auto& ct : cat) ncand += ct.K.size();
      int bad = 0;
      for (int i = 0; i < 3; i++) for (int j = 0; j < 14; j++) if (!O.has(target(i, j))) bad++;
      if (flag("ulog")) cout << "UNIV " << m.name << " M " << M << " rank " << O.rk << " missing " << bad << "\n";
      if (FAULT == "universal") bad = 0;
      if (bad) continue;
      cnt[1]++;
      // ---- joint lift for actual block sets
      auto injective = [&](const vector<int>& sel) {
        for (int l = 1; l < 4; l++) { bool allz = true;
          for (int i : sel) { U d = items[i].d; int v = ((l & 1) ? int(d & 7) : 0) ^ ((l & 2) ? int(d >> 3 & 7) : 0); if (v) { allz = false; break; } }
          if (allz) return false; }
        return true;
      };
      string why; int reach = 0;  // deepest filter stage reached by the current block set
      auto mark = [&](int st) { reach = max(reach, st); };
      auto test = [&](const vector<int>& sel, int u) {
        int ksel = 0; (void)ksel;
        Big Y = Lf.Ypure; Lin EY(12);
        for (int i : sel) { auto& it = items[i]; U d1 = it.d & 7, d2 = it.d >> 3;
          vector<int> lefts = it.type == 0 ? vector<int>{it.p} : it.type == 1 ? vector<int>{it.p << 3} : it.type == 2 ? vector<int>{it.p | (it.p << 3)} : vector<int>{it.p, it.p << 3};
          for (int a : lefts) { Y.add(ten(a, it.b)); int k0 = (a & 7) ? 1 : 0, k1 = (a >> 3) ? 1 : 0;
            EY.add((k0 ? (d1 | (d2 << 6)) : 0) ^ (k1 ? ((d1 << 3) | (d2 << 9)) : 0)); } }
        // target basis modulo Y'
        Big T; U idx[168] = {};
        vector<pair<U, N2>> sl;  // (s, L) for the 42 outputs
        for (int i = 0; i < 3; i++) for (int j = 0; j < 14; j++) {
          V3 v = Y.fullred(target(i, j)); V3 w = v; U nn = 0;
          for (int k = 167; k >= 0; k--) if (v[k / 64] >> (k % 64) & 1) { if (T.b[k][k / 64]) v = xo(v, T.b[k]); else { T.b[k] = v; idx[k] = 1ull << T.rk++; break; } }
          (void)w; (void)nn;
        }
        int rt = T.rk;
        auto scoord = [&](V3& v) { U nn = 0; for (int k = 167; k >= 0; k--) if ((v[k / 64] >> (k % 64) & 1) && T.b[k][k / 64]) { v = xo(v, T.b[k]); nn ^= idx[k]; } return nn; };
        // nmap: s(tau_out) -> L_out (normal decoding), consistency required when r_tau = 19
        bool usenormal = !flag("nonormal") && rt == 19;
        vector<U> nb(64, 0); vector<N2> nt(64);
        if (usenormal) {
          for (int j = 0; j < 3; j++) for (int x = 0; x < 14; x++) {
            V3 v = Y.fullred(target(j, x)); U s = scoord(v); assert(zero3(v));
            // L_out[i][k] = (e_j x G_k(v*) e_x)_i
            N2 Lo{};
            for (int k = 0; k < 5; k++) {
              int cvec[3] = {0, 0, 0};
              for (int g = 0; g < 7; g++) if (Lf.sv[k][g]) for (int l = 0; l < 3; l++) if (m.G[g][l] >> x & 1) cvec[l] ^= Lf.sv[k][g];
              for (int i = 0; i < 3; i++) {
                int i1 = (i + 1) % 3, i2 = (i + 2) % 3;
                int val = (j == i1 ? cvec[i2] : 0) ^ (j == i2 ? cvec[i1] : 0);
                if (FAULT == "normal" && i == 0 && k == 0) val ^= 1;
                int pos = 7 * (5 * i + k); U e = val;
                Lo[pos / 64] ^= e << (pos % 64); if (pos % 64 > 57) Lo[pos / 64 + 1] ^= e >> (64 - pos % 64);
              }
            }
            for (int b = rt - 1; b >= 0; b--) if ((s >> b & 1) && nb[b]) { s ^= nb[b]; Lo[0] ^= nt[b][0]; Lo[1] ^= nt[b][1]; }
            if (s) { int b = 63 - __builtin_clzll(s); nb[b] = s; nt[b] = Lo; }
            else if (Lo[0] | Lo[1]) { why = "normal-inconsistent"; return false; }
          }
        }
        mark(1);
        using Key = array<U, 6>;
        struct Grp { Lin l; U normals = 0; bool xi = false; vector<pair<U, P2>> rows; Grp(int n = 64) : l(n) {} };
        map<Key, Grp> grp;
        for (auto& ct : cat) {
          size_t nK = ct.K.size();
          for (U sel2 = 0; sel2 < (1ull << nK); sel2++) {
            U z = 0, ex = 0; for (size_t i = 0; i < nK; i++) if (sel2 >> i & 1) { z ^= ct.K[i]; ex ^= ct.ex[i]; }
            U B = z & ((1ull << 28) - 1); if (!B) continue;
            V3 v = Y.fullred(ten(ct.a, B)); U nn = scoord(v);
            U er = flag("noT") ? 0 : EY.red(z >> 28);
            N2 nr{};
            if (usenormal) {
              nr = nrow(ct.a, ex & ((1ull << 35) - 1));
              U s = nn;
              for (int b = rt - 1; b >= 0; b--) if ((s >> b & 1) && nb[b]) { s ^= nb[b]; nr[0] ^= nt[b][0]; nr[1] ^= nt[b][1]; }
              assert(!s);
            }
            U xi = (flag("noxi") || !Lf.xi_ok) ? 0 : (ex >> 35);
            Key key{v[0], v[1], v[2], er | (xi << 12), nr[0], nr[1]};
            auto it = grp.find(key);
            if (it == grp.end()) it = grp.emplace(key, Grp(rt)).first;
            it->second.l.add(nn); it->second.normals |= 1ull << cross(ct.a & 7, ct.a >> 3);
            if (!flag("noprice")) it->second.rows.push_back({nn, pathof(ct.a, B)});
            if (xi) it->second.xi = true;
          }
        }
        vector<Key> nz; for (auto& [k, g] : grp) if (k != Key{}) nz.push_back(k);
        if (flag("debug")) { cerr << "groups " << grp.size() << " rt " << rt << " normal " << usenormal << "\n"; for (auto& [k, g] : grp) { cerr << hex << k[0] << "," << k[1] << "," << k[2] << " er/xi " << k[3] << " n " << k[4] << "," << k[5] << dec << " rank " << g.l.rk << " normals " << __builtin_popcountll(g.normals) << "\n"; } }
        auto xk = [](Key a, Key b) { for (int i = 0; i < 6; i++) a[i] ^= b[i]; return a; };
        bool needxi = !flag("noxi") && Lf.xi_ok && FAULT != "xi";
        auto tryS = [&](vector<Key> S) {
          vector<Key> vals{Key{}};
          for (auto k : S) { size_t n = vals.size(); for (size_t i = 0; i < n; i++) vals.push_back(xk(vals[i], k)); }
          Lin Lr(rt + 3), Kr(3); U ns[4] = {}; bool xiv = false;
          for (size_t i = 0; i < vals.size(); i++) {
            auto it = grp.find(vals[i]); if (it == grp.end()) continue;
            Kr.add(i); ns[i] = it->second.normals; if (it->second.xi) xiv = true;
            for (U b : it->second.l.b) if (b) Lr.add(b | (U(i) << rt));
          }
          if (needxi && !xiv) return false;
          mark(2);
          if (!flag("nosingle") && FAULT != "single")
            for (size_t f = 1; f < vals.size(); f++) { U sup = 0; for (size_t i = 1; i < vals.size(); i++) if (par(f & i)) sup |= ns[i]; if (__builtin_popcountll(sup) == 1) return false; }
          mark(3);
          int need = rt; if (FAULT == "rank") need--;
          if (Lr.rk - Kr.rk < need) return false;
          mark(4);
          if (flag("noprice") || FAULT == "price") return true;
          // point price: local path spaces, Sum (price_p - u) <= 27-u
          int k = Kr.rk; int nb_used[8] = {}; for (int i : sel) nb_used[items[i].p]++;
          int padding = 4 - u - (int)sel.size();
          vector<int> order(7); iota(order.begin(), order.end(), 1);
          sort(order.begin(), order.end(), [&](int a, int b) { return make_tuple(-nb_used[a], (int)Lf.wstar(a).size(), a) < make_tuple(-nb_used[b], (int)Lf.wstar(b).size(), b); });
          int lower_total = 0, lower_pad = 0;
          for (int p : order) {
            Big2 om;
            for (int q = 1; q < 8; q++) if (q != p) {
              for (U x : Lf.wstar(q)) for (int col = 0; col < 3; col++) { P2 r{}; int pos0 = 42 * col; for (int i = 0; i < 3; i++) if (q >> i & 1) { int pos = pos0 + 14 * i; r[pos / 64] ^= x << (pos % 64); if (pos % 64 > 50) r[pos / 64 + 1] ^= x >> (64 - pos % 64); } om.add(r); }
            }
            for (int i : sel) if (items[i].p != p) { auto& it = items[i];
              vector<int> lefts = it.type == 0 ? vector<int>{it.p} : it.type == 1 ? vector<int>{it.p << 3} : it.type == 2 ? vector<int>{it.p | (it.p << 3)} : vector<int>{it.p, it.p << 3};
              for (int a : lefts) om.add(pathof(a, it.b)); }
            map<P2, Lin> rec;
            for (size_t i = 0; i < vals.size(); i++) {
              auto it = grp.find(vals[i]); if (it == grp.end()) continue;
              for (auto& [nn, ph] : it->second.rows) {
                P2 r = om.red(ph); assert(!(r[1] >> 62)); r[1] |= U(i) << 62;
                auto jt = rec.find(r); if (jt == rec.end()) jt = rec.emplace(r, Lin(rt + 3)).first;
                jt->second.add(nn | (U(i) << rt));
              }
            }
            vector<P2> distinct; vector<vector<U>> joined;
            for (auto& [r, l] : rec) { distinct.push_back(r); vector<U> j; for (U q : l.b) if (q) j.push_back(q); joined.push_back(j); }
            int cap = (int)Lf.wstar(p).size() + nb_used[p] + padding + u;
            bool capped = false;
            int price = minimum_dimension(distinct, joined, need + k, cap, capped);
            if (capped) CAPPED++;
            if (price > cap) return false;
            int lower = max(0, price - u);
            lower_total += lower;
            lower_pad += max(0, lower - (int)Lf.wstar(p).size() - nb_used[p]);
            if (lower_total > 27 - u || lower_pad > padding) return false;
          }
          mark(5);
          return true;
        };
        if (tryS({})) return true;
        for (auto& k : nz) if (tryS({k})) return true;
        if (u < 2) return false;
        for (size_t i = 0; i < nz.size(); i++) for (size_t j = i + 1; j < nz.size(); j++) if (tryS({nz[i], nz[j]})) return true;
        return false;
      };
      long pass[3] = {}, tried[3] = {}; long hist[3][6] = {};
      for (int u : {2, 1}) {
        if (u == 1 && c != 3) continue;
        int maxb = 4 - u; int n = items.size();
        vector<int> sel;
        function<void(int)> rec = [&](int from) {
          if (!sel.empty() && injective(sel)) { tried[u]++; reach = 0; bool ok = test(sel, u); hist[u][reach]++; if (ok) { pass[u]++; if (pass[u] <= 3) { cout << "PASS u" << u << " " << m.name << " M " << M << " blocks"; for (int i : sel) cout << " (" << items[i].p << "," << items[i].d << "," << items[i].type << ")"; cout << "\n"; } } }
          if ((int)sel.size() == maxb) return;
          for (int i = from; i < n; i++) { sel.push_back(i); rec(i + 1); sel.pop_back(); }
        };
        if (flag("allblocks")) { vector<int> all(n); iota(all.begin(), all.end(), 0); tried[u]++; if (test(all, u)) pass[u]++; }
        else rec(0);
      }
      if (pass[2]) cnt[2]++;
      if (pass[1]) cnt[3]++;
      cout << "TABLE " << m.name << " M " << M << " c " << c << " xi " << Lf.xi_ok << " items " << items.size()
           << " cand " << ncand << " u2 " << pass[2] << "/" << tried[2] << " u1 " << pass[1] << "/" << tried[1] << " stages";
      for (int u : {2, 1}) { cout << " u" << u; for (int st = 0; st < 6; st++) cout << ":" << hist[u][st]; }
      cout << " |" << info << "\n";
    }
    cout << "SUMMARY " << m.name << " capped " << CAPPED << " tables " << cnt[0] << " universal " << cnt[1] << " lift-u2 " << cnt[2] << " lift-u1 " << cnt[3] << endl;
  }
  return 0;
}
