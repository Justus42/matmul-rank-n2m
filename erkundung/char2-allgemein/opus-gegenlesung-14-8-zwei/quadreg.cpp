// quadreg.cpp -- own rebuild of the quadratic six-space register (UZ par. 6, DE par. 7).
// t = number of moving labels (t = 3: c = 3; t = 2: c = 4), c = 6 - t constant labels.
// Own steps: all four-dimensional Q in F2^(3t) (moving part of the four relation rows), point
// price filter, own orbits under GL3 x GL_t, for each orbit representative a depth-first search
// over the constant column spaces modulo Q_col (bound sum_p rk T(p) <= 18), ranks >= 2, B* >= 24.
// For every table and every admissible basis (p_j) of the moving quadratic forms: own F4 test
// (unique H(w)-row relation of rank three) and own universal product-space test with Y pure and a
// common chi per Omega product:  G_g c0 = l_g a0 + chi (b a0 + a a1),  G_g c1 = l_g a1 + chi c' a0
// for a moving label with p = a z0^2 + b z0 z1 + c' z1^2  (M(p) = [[b,c'],[a,0]], UZ par. 6.2),
// chi-terms absent for constant labels.
// Layout as in model.h: table row bit 3*g+i; labels 0..c-1 constant, c..5 moving (label c+j <-> p_j).
// Q element bit 3*j+i.  Form p: bit 0 = coefficient of z0^2, bit 1 = z0 z1, bit 2 = z1^2.
// Usage: quadreg t [swap]   (swap = 1 exchanges the roles of z0^2 and z1^2 in M(p), as a control)
#include "model.h"

static vector<int> rref(vector<int> v) {
  vector<int> b;
  for (int x : v) {
    for (int y : b) if (x >> (31 - __builtin_clz(y)) & 1) x ^= y;
    if (!x) continue;
    int tp = 31 - __builtin_clz(x);
    for (int& y : b) if (y >> tp & 1) y ^= x;
    b.push_back(x);
  }
  sort(b.begin(), b.end()); return b;
}
static u64 packkey(const vector<int>& b) { u64 k = 0; for (size_t i = 0; i < b.size(); i++) k |= (u64)b[i] << (12 * i); return k; }
static void gen_sub(int nb, int dim, vector<int>& cur, int last, vector<vector<int>>& out) {
  if ((int)cur.size() == dim) { out.push_back(cur); return; }
  for (int h = last + 1; h < nb; h++) {
    vector<int> fr; for (int b = 0; b < h; b++) { bool lead = false; for (int y : cur) if (31 - __builtin_clz(y) == b) lead = true; if (!lead) fr.push_back(b); }
    for (int m = 0; m < (1 << fr.size()); m++) {
      int v = 1 << h; for (size_t i = 0; i < fr.size(); i++) if (m >> i & 1) v |= 1 << fr[i];
      cur.push_back(v); gen_sub(nb, dim, cur, h, out); cur.pop_back();
    }
  }
}
int T_, C_;
static inline int Qb(int q, int i, int j) { return q >> (3 * j + i) & 1; }
static int evalQ(int q, int p) { int r = 0; for (int j = 0; j < T_; j++) { int s = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) s ^= Qb(q, i, j); r |= s << j; } return r; }
static inline int pi_p(int col, int p) { int r = 0; for (int k = 0; k < 4; k++) { int s = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) s ^= col >> (3 * k + i) & 1; r |= s << k; } return r; }
static int movcol(const vector<int>& q, int j) { int c = 0; for (int k = 0; k < 4; k++) for (int i = 0; i < 3; i++) if (Qb(q[k], i, j)) c |= 1 << (3 * k + i); return c; }
static array<int,4> rows_of(const vector<int>& q, const vector<int>& cc) {
  array<int,4> t{};
  for (int k = 0; k < 4; k++) {
    int r = 0;
    for (int g = 0; g < C_; g++) { int c = g < (int)cc.size() ? cc[g] : 0; for (int i = 0; i < 3; i++) if (c >> (3 * k + i) & 1) r |= 1 << (3 * g + i); }
    for (int j = 0; j < T_; j++) for (int i = 0; i < 3; i++) if (Qb(q[k], i, j)) r |= 1 << (3 * (C_ + j) + i);
    t[k] = r;
  }
  return t;
}
static int pw(int p) { return ((p & 1) ? 1 : 0) ^ ((p & 2) ? 2 : 0) ^ ((p & 4) ? 3 : 0); }  // p(1,w)

int main(int argc, char** argv) {
  T_ = atoi(argv[1]); C_ = 6 - T_; int SWAP = argc > 2 ? atoi(argv[2]) : 0;
  const int nb = 3 * T_;
  vector<vector<int>> all; { vector<int> cur; gen_sub(nb, 4, cur, -1, all); }
  // point price: sum_p max(2, rk Q(p)) <= 18
  unordered_set<u64> elig; vector<int> eligidx;
  for (int x = 0; x < (int)all.size(); x++) {
    int price = 0; for (int p = 1; p < 8; p++) { vector<u64> v; for (int q : all[x]) v.push_back(evalQ(q, p)); price += max(2, rank64(v)); }
    if (price <= 18) { elig.insert(packkey(rref(all[x]))); eligidx.push_back(x); }
  }
  printf("t %d: Q spaces %zu, point price <= 18: %zu\n", T_, all.size(), elig.size());
  // group GL3 x GL_t
  vector<array<int,3>> g3; for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c = 1; c < 8; c++) if (rank64({(u64)a, (u64)b, (u64)c}) == 3) g3.push_back({a, b, c});
  vector<vector<int>> gt; { int n = 1 << T_; for (int m = 0; m < (1 << (T_ * T_)); m++) { vector<int> h; vector<u64> hv; for (int j = 0; j < T_; j++) { int r = (m >> (T_ * j)) & (n - 1); h.push_back(r); hv.push_back(r); } if (rank64(hv) == T_) gt.push_back(h); } }
  auto trans = [&](int q, const array<int,3>& g, const vector<int>& h) {
    // N[j][i] = sum_i2 g[i] bit i2 * q[j][i2];  P[j'][i] = sum_j h[j'] bit j * N[j][i]
    int N[3][3] = {};
    for (int j = 0; j < T_; j++) for (int i = 0; i < 3; i++) for (int i2 = 0; i2 < 3; i2++) N[j][i] ^= (g[i] >> i2 & 1) & Qb(q, i2, j);
    int r = 0;
    for (int j2 = 0; j2 < T_; j2++) for (int i = 0; i < 3; i++) { int s = 0; for (int j = 0; j < T_; j++) s ^= (h[j2] >> j & 1) & N[j][i]; if (s) r |= 1 << (3 * j2 + i); }
    return r;
  };
  unordered_map<u64, int> orbitof; vector<vector<int>> reps; vector<long> osize;
  for (int x : eligidx) {
    u64 k0 = packkey(rref(all[x])); if (orbitof.count(k0)) continue;
    int id = reps.size(); reps.push_back(rref(all[x])); long n = 0;
    for (auto& g : g3) for (auto& h : gt) {
      vector<int> im; for (int q : all[x]) im.push_back(trans(q, g, h));
      auto b = rref(im); assert(b.size() == 4); u64 k = packkey(b);
      assert(elig.count(k));
      if (!orbitof.count(k)) { orbitof[k] = id; n++; }
      else assert(orbitof[k] == id);
    }
    osize.push_back(n);
  }
  long cov = 0; for (long s : osize) cov += s;
  printf("orbits %zu, covered %ld\n", reps.size(), cov);
  assert(cov == (long)elig.size());

  // admissible bases of moving forms
  vector<vector<int>> ps;
  if (T_ == 2) { for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) if (a != b) {
      bool common = false; for (int e : {1, 4, 7}) if (!par(a & e) && !par(b & e)) common = true;  // common binary root: p(1,0)=bit0, p(0,1)=bit2, p(1,1)=sum
      if (!common) ps.push_back({a, b}); } }
  else { for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int d = 1; d < 8; d++) if (rank64({(u64)a, (u64)b, (u64)d}) == 3) ps.push_back({a, b, d}); }
  printf("bases of moving forms: %zu\n", ps.size());

  // Dot representatives (bit 3j+i, as in the report folders)
  vector<vector<int>> dotreps;
  if (T_ == 2) dotreps = {{1,2,4,8},{1,2,8,16},{1,2,8,20},{1,2,8,32},{1,2,12,32},{1,8,20,38},{1,10,20,32}};
  else {
    ifstream f(argc > 3 ? argv[3] : "q3reps.txt"); string line;
    while (getline(f, line)) { istringstream is(line); vector<int> b(4); if (is >> b[0] >> b[1] >> b[2] >> b[3]) dotreps.push_back(b); }
  }
  map<int,int> dotorb; for (auto& b : dotreps) { u64 k = packkey(rref(b)); if (orbitof.count(k)) dotorb[orbitof[k]]++; }
  printf("Dot representatives read: %zu, in %zu own orbits\n", dotreps.size(), dotorb.size());

  long ntab = 0, ntabF = 0, ncase = 0, ncaseF = 0, nact = 0, nactF = 0, brentAll = 0, brentF = 0;
  map<pair<int,int>, long> histDot;  // (active, targets) over F4 cases, orbits of Dot representatives
  map<int, long> btab;
  for (int id = 0; id < (int)reps.size(); id++) {
    auto& q = reps[id];
    vector<int> qc; for (int j = 0; j < T_; j++) qc.push_back(movcol(q, j));
    qc = rref(qc); const int dq = qc.size();  // dim Q_col (may be < t for t = 3)
    vector<int> lead; for (int y : qc) lead.push_back(31 - __builtin_clz(y));
    vector<int> fre; for (int b = 0; b < 12; b++) if (find(lead.begin(), lead.end(), b) == lead.end()) fre.push_back(b);
    array<vector<u64>,8> base; for (int p = 1; p < 8; p++) for (int j = 0; j < T_; j++) base[p].push_back(pi_p(movcol(q, j), p));
    vector<array<int,4>> tabs;
    function<void(vector<int>&, int)> rec = [&](vector<int>& sig, int lastpos) {
      int sum = 0, mn = 9;
      for (int p = 1; p < 8; p++) { vector<u64> v = base[p]; for (int x : sig) v.push_back(pi_p(x, p)); int r = rank64(v); sum += r; mn = min(mn, r); }
      if (sum > 18) return;
      if (mn >= 2 && 36 - sum + dq + (int)sig.size() >= 24) tabs.push_back(rows_of(q, sig));
      if ((int)sig.size() == C_) return;
      for (int hi = lastpos + 1; hi < (int)fre.size(); hi++) {
        int h = fre[hi];
        vector<int> lo; for (int b2 = 0; b2 < hi; b2++) { int b = fre[b2]; bool ld = false; for (int y : sig) if (31 - __builtin_clz(y) == b) ld = true; if (!ld) lo.push_back(b); }
        for (int m = 0; m < (1 << lo.size()); m++) { int v = 1 << h; for (size_t i = 0; i < lo.size(); i++) if (m >> i & 1) v |= 1 << lo[i]; sig.push_back(v); rec(sig, hi); sig.pop_back(); }
      }
    };
    vector<int> sig; rec(sig, -1);
    long tabF_here = 0;
    for (auto& t : tabs) {
      Model M = make_model(t);
      int bd = bstar_direct(M); assert(bd >= 24); btab[bd]++;
      ntab++;
      // coordinates in the X basis: a bit that occurs in exactly one basis vector
      int cbit[14]; for (int s = 0; s < 14; s++) { cbit[s] = -1; for (int b = 0; b < 18 && cbit[s] < 0; b++) if (M.X[s] >> b & 1) { bool only = true; for (int s2 = 0; s2 < 14; s2++) if (s2 != s && (M.X[s2] >> b & 1)) only = false; if (only) cbit[s] = b; } assert(cbit[s] >= 0); }
      auto coords = [&](int x) { u64 c = 0; int y = 0; for (int s = 0; s < 14; s++) if (x >> cbit[s] & 1) { c |= 1ull << s; y ^= M.X[s]; } assert(y == x); return c; };
      // Y_pure
      Ech<3> Yp;
      for (int a = 1; a < 64; a++) {
        int a0 = a & 7, a1 = a >> 3; if (crs(a0, a1)) continue; int p = a0 ? a0 : a1;
        vector<u64> eqs;
        for (int j = 0; j < 2; j++) for (int g = 0; g < 6; g++) for (int o = 0; o < 3; o++) { u64 e = 0; for (int s = 0; s < 14; s++) if (crs(p, M.GX[s][g]) >> o & 1) e ^= 1ull << (j * 14 + s); eqs.push_back(e); }
        for (u64 c : nullspace64(eqs, 28)) Yp.add(prod(a0, a1, c));
      }
      bool anyF = false;
      for (auto& pp : ps) {
        // F4: contraction of the moving part with p_j(w); unique relation; rank three
        vector<vector<int>> mat(4, vector<int>(3, 0));
        for (int k = 0; k < 4; k++) for (int i = 0; i < 3; i++) for (int j = 0; j < T_; j++) if (t[k] >> (3 * (C_ + j) + i) & 1) mat[k][i] ^= pw(pp[j]);
        vector<vector<int>> matT(3, vector<int>(4)); for (int i = 0; i < 3; i++) for (int k = 0; k < 4; k++) matT[i][k] = mat[k][i];
        auto kr = ker4(matT, 4);
        bool f4 = false;
        if (kr.size() == 1) {
          vector<vector<int>> R(3, vector<int>(6, 0));
          for (int i = 0; i < 3; i++) for (int g = 0; g < 6; g++) for (int k = 0; k < 4; k++) if (t[k] >> (3 * g + i) & 1) R[i][g] ^= kr[0][k];
          f4 = rank4(R) == 3;
        }
        ncase++; if (f4) { ncaseF++; anyF = true; }
        // product space
        Ech<3> S = Yp; bool active = false;
        for (int a = 1; a < 64; a++) {
          int a0 = a & 7, a1 = a >> 3; if (!crs(a0, a1)) continue;
          int B0[7], B1[7];
          for (int g = 0; g < 6; g++) { B0[g] = a0 << (3 * g); B1[g] = a1 << (3 * g); }
          B0[6] = B1[6] = 0;
          for (int j = 0; j < T_; j++) {
            int p = pp[j]; int al = p & 1, be = p >> 1 & 1, ga = p >> 2 & 1; if (SWAP) swap(al, ga);
            int x = (be ? a0 : 0) ^ (al ? a1 : 0), y = ga ? a0 : 0;
            B0[6] ^= x << (3 * (C_ + j)); B1[6] ^= y << (3 * (C_ + j));
          }
          vector<u64> eqs;
          for (int k = 0; k < 4; k++) { u64 e0 = 0, e1 = 0; for (int v = 0; v < 7; v++) { if (par(B0[v] & t[k])) e0 |= 1ull << v; if (par(B1[v] & t[k])) e1 |= 1ull << v; } eqs.push_back(e0); eqs.push_back(e1); }
          for (u64 sol : nullspace64(eqs, 7)) {
            int b0 = 0, b1 = 0; for (int v = 0; v < 7; v++) if (sol >> v & 1) { b0 ^= B0[v]; b1 ^= B1[v]; }
            if (sol >> 6 & 1) active = true;
            u64 c = coords(b0) | coords(b1) << 14;
            S.add(prod(a0, a1, c));
          }
        }
        // nt = dim (S cap target space), basis independent; 42 means every target lies in S
        Ech<3> ST = S; for (int i = 0; i < 3; i++) for (int s = 0; s < 14; s++) ST.add(target(i, s));
        int nt = 42 + S.rk - ST.rk;
        if (active) { nact++; if (f4) nactF++; }
        if (active && nt == 42) { brentAll++; if (f4) brentF++; }
        if (f4 && dotorb.count(id)) histDot[{active, nt}] += dotorb[id];
      }
      if (anyF) tabF_here++;
    }
    ntabF += tabF_here;
    if (dotorb.count(id) || tabF_here) printf("  orbit %d rep (%d,%d,%d,%d) size %ld: tables %zu, with F4 basis %ld%s\n", id, q[0], q[1], q[2], q[3], osize[id], tabs.size(), tabF_here, dotorb.count(id) ? "  [Dot representative]" : "");
  }
  printf("tables (ranks >= 2, B* >= 24) on own representatives: %ld, B*:", ntab); for (auto [b, n] : btab) printf(" %d:%ld", b, n); printf("\n");
  printf("tables with at least one F4-admissible basis: %ld\n", ntabF);
  printf("cases (table, basis): %ld, F4 cases %ld, active %ld (F4 and active %ld)\n", ncase, ncaseF, nact, nactF);
  printf("universal product-space test (active and 42 targets): all cases %ld, F4 cases %ld\n", brentAll, brentF);
  printf("histogram over F4 cases, orbits of Dot representatives (active, dim of S cap targets : count):\n");
  for (auto [k, v] : histDot) printf("  %d %d : %ld\n", k.first, k.second, v);
}
