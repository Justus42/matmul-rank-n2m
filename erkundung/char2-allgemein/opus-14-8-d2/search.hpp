// Stage 6 of opus-14-8-d2: exact search for one Omega selection used at all
// seven points at once.  Shared by simul.cpp (h=7) and h6sim.cpp (h=6).
#pragma once
#include "common.hpp"
extern string FAULT;
using P2 = array<U, 2>;
// ---------------- stage 6: the simultaneous search ----------------
// Local rows are stored as coordinates in a basis of L_p (span of all rows of
// the instance at p).  A state is the tuple of spans W_p; every candidate keeps
// its residue modulo W_p, zero at all pivots, so a candidate lies in the
// closure iff all seven residues are zero.
using R8 = array<uint32_t, 8>;
struct Inst {
  int n = 0, N = 0, u = 0, padding = 0;
  int cap[8] = {}, base[8] = {}, lp[8] = {};
  vector<U> v; vector<R8> row; vector<int> a; vector<U> B;
  int D[8] = {};
};
// coordinates of rows in a basis of their span (exact, by elimination with tags)
inline vector<uint32_t> coords(const vector<P2>& rows, int& D) {
  array<P2, 128> b{}; array<uint32_t, 128> tg{}; D = 0;
  vector<uint32_t> out(rows.size());
  for (size_t r = 0; r < rows.size(); r++) {
    P2 x = rows[r]; uint32_t t = 0;
    for (int k = 127; k >= 0; k--) if (x[k / 64] >> (k % 64) & 1) {
      if (b[k][k / 64]) { x[0] ^= b[k][0]; x[1] ^= b[k][1]; t ^= tg[k]; }
      else { assert(D < 32); b[k] = x; tg[k] = t ^ (1u << D); D++; t = 0; x = P2{}; out[r] = 1u << (D - 1); break; }
    }
    if (!(x[0] | x[1]) && out[r] == 0) out[r] = t;
  }
  return out;
}
// Note: when a row is new, its coordinate is the new basis vector; tg[k]
// records the combination of basis rows that the stored echelon vector equals.
struct Search {
  const Inst& I; int mask; int mode; int pc;  // mode 0: decision, 1: minimise cost, 2: minimise d_pc only
  bool uselb, usecap; int limit;
  long nodes = 0, nodelimit = LONG_MAX; bool aborted = false; int best = INT_MAX; vector<int> bestS; int bestd[8] = {};
  unordered_set<string> seen;
  int prodneed, need; bool noforbid, nobound2, onephi; vector<int> cpts; int cpmask = 0;  // cpts: points of the closure
  Search(const Inst& I, int mask, int mode, int pc = 0) : I(I), mask(mask), mode(mode), pc(pc) {
    uselb = FAULT != "simlb" && mode != 2; usecap = FAULT != "simcap" && mode != 2;
    limit = 27 - I.u + (FAULT == "simbudget" ? 1 : 0);
    prodneed = 19 + I.u;
    noforbid = FAULT == "noforbid"; nobound2 = FAULT == "nobound2"; onephi = FAULT == "simphi";
    need = I.N - (FAULT == "simrank" ? 1 : 0);
    for (int p = 1; p < 8; p++) if (on(p) && !(FAULT == "simclosure" && p == 7)) { cpts.push_back(p); cpmask |= 1 << p; }
  }
  // candidate sets are bitsets of at most 512 candidates
  using BS = array<U, 8>;
  static bool bit(const BS& x, int i) { return x[i >> 6] >> (i & 63) & 1; }
  static void setb(BS& x, int i) { x[i >> 6] |= 1ull << (i & 63); }
  static void clrb(BS& x, int i) { x[i >> 6] &= ~(1ull << (i & 63)); }
  static bool meets(const BS& x, const BS& y) { for (int j = 0; j < 8; j++) if (x[j] & y[j]) return true; return false; }
  string key(const BS& x) const { return string(reinterpret_cast<const char*>(x.data()), 8 * ((I.n + 63) / 64)); }
  // a state: residues of all candidates modulo W_p (zero at the points that
  // are not in the mask), d_p = dim W_p, the closure C, and for every
  // candidate the number of closure points with nonzero residue
  struct State { vector<R8> res; int d[8] = {}; BS C{}; vector<uint8_t> pt; };  // pt: points with nonzero residue
  bool on(int p) const { return mask >> (p - 1) & 1; }
  int cost(const int* d, bool& feas) const {
    feas = true;
    if (mode == 2) return d[pc];
    int lt = 0, lpd = 0;
    for (int p = 1; p < 8; p++) {
      int e = d[p]; if (uselb) e = max(e, I.lp[p]);
      if (usecap && e > I.cap[p]) feas = false;
      int lo = max(0, e - I.u); lt += lo; lpd += max(0, lo - I.base[p]);
    }
    if (usecap && lpd > I.padding) feas = false;
    return lt;
  }
  bool within(int c) const { return c < best && (mode != 0 || c <= limit); }
  void closure(State& s) const {
    s.C = BS{}; s.pt.assign(I.n, 0);
    for (int i = 0; i < I.n; i++) {
      for (int p = 1; p < 8; p++) if (s.res[i][p]) s.pt[i] |= 1 << p;
      if (!(s.pt[i] & cpmask)) setb(s.C, i);
    }
  }
  State child(const State& s, int t) const {
    State c; c.res = s.res; c.pt = s.pt; c.C = s.C; memcpy(c.d, s.d, sizeof c.d);
    for (int p = 1; p < 8; p++) {
      uint32_t w = s.res[t][p]; if (!w) continue;
      int k = 31 - __builtin_clz(w);
      c.d[p]++;
      for (int i = 0; i < I.n; i++) {
        uint32_t& r = c.res[i][p];
        if (r >> k & 1) {
          r ^= w;
          if (!r) { c.pt[i] &= ~(1 << p); if (!(c.pt[i] & cpmask)) setb(c.C, i); }
        }
      }
    }
    return c;
  }
  // Condition (iii) of the report (room for 19+u independent Omega products
  // in the closure) is not used: dropping it is a relaxation, and a search
  // that stops at the first closed set of full v-rank could not test it
  // completely.  It is reported for witnesses only.
  struct FB {  // binary span in F2^N (N <= 24) with pivot table
    U b[24]; int rk = 0; U pm = 0;  // pm: pivot bits
    FB() { memset(b, 0, sizeof b); }
    bool add(U x) { while (x) { int i = 63 - __builtin_clzll(x); if (b[i]) x ^= b[i]; else { b[i] = x; pm |= 1ull << i; rk++; return true; } } return false; }
    // full reduction: the result has no pivot bit, so a nonzero combination
    // of reduced vectors never lies in the span
    U reduce(U x) const { U y = x & pm; while (y) { int i = 63 - __builtin_clzll(y); x ^= b[i]; y = x & pm & ((1ull << i) - 1); } return x; }
  };
  int pattern(const State& s, int i) const { return s.pt[i]; }
  // F: forbidden candidates.  dfs(C, F) explores every feasible closed set
  // containing C and disjoint from F.  After the child of candidate t has
  // been explored, t is forbidden for its later siblings: every solution
  // containing t lies in the subtree of t.
  BS F{};
  void dfs(const State& s, vector<int>& chosen) {
    if (aborted) return;
    if (++nodes > nodelimit) { aborted = true; return; }
    bool feas; int cst = cost(s.d, feas);
    if (!feas || !within(cst)) return;
    if (!seen.insert(noforbid ? key(s.C) : key(s.C) + key(F)).second) return;
    FB l; for (int i = 0; i < I.n; i++) if (bit(s.C, i)) l.add(I.v[i]);
    if (l.rk >= need) { best = cst; bestS = chosen; memcpy(bestd, s.d, sizeof bestd); return; }
    // cost of adding one candidate depends only on the set of points where
    // its residue is nonzero (computed on demand)
    int pc2[256]; signed char pf[256]; memset(pf, -1, sizeof pf);
    auto price = [&](int m) {
      if (pf[m] < 0) { int d2[8]; memcpy(d2, s.d, sizeof d2); for (int p = 1; p < 8; p++) if (m >> p & 1) d2[p]++; bool f; pc2[m] = cost(d2, f); pf[m] = f && within(pc2[m]); }
      return pf[m] > 0;
    };
    // bound 1: every later candidate must be affordable on its own from here
    vector<char> aff(I.n, 0); vector<int> pat(I.n, 0);
    FB la = l;
    for (int i = 0; i < I.n; i++) if (!bit(s.C, i) && !bit(F, i)) { pat[i] = pattern(s, i); if (price(pat[i])) { aff[i] = 1; la.add(I.v[i]); } }
    if (la.rk < need) return;
    // bound 2: at a point with room for r more dimensions, the residues of
    // all later candidates lie in an r-dimensional space V; by submodularity
    // of rank, rank <= rank(base) + sum of the 2^r-1 largest gains of single
    // residue values w (base: closure and affordable candidates with residue 0)
    if (!nobound2 && mode != 2) {
      int rem = (mode == 0 ? limit : best - 1) - cst;
      for (int p = 1; p < 8; p++) {
        if (!on(p)) continue;
        int e = max(s.d[p], uselb ? I.lp[p] : 0);
        int top = max(e, I.u) + rem;
        if (usecap) top = min(top, I.cap[p]);
        int room = top - s.d[p];
        if (room < 0 || room > 3) continue;
        FB base = l; for (int i = 0; i < I.n; i++) if (aff[i] && !s.res[i][p]) base.add(I.v[i]);
        if (base.rk >= need) continue;
        // gain of a residue value w = rank of its candidates modulo base
        vector<pair<uint32_t, U>> ws;
        for (int i = 0; i < I.n; i++) if (aff[i] && s.res[i][p]) { U r = base.reduce(I.v[i]); if (r) ws.push_back({s.res[i][p], r}); }
        sort(ws.begin(), ws.end());
        vector<int> gains;
        for (size_t j = 0; j < ws.size();) {
          FB L2; size_t k = j;
          while (k < ws.size() && ws[k].first == ws[j].first) { L2.add(ws[k].second); k++; }
          gains.push_back(L2.rk); j = k;
        }
        sort(gains.rbegin(), gains.rend());
        int ub = base.rk; for (int j = 0; j < (1 << room) - 1 && j < (int)gains.size(); j++) ub += gains[j];
        if (ub < need) return;
      }
    }
    // branching functional: an annihilator of span(v over C) with fewest hits
    vector<U> ann;
    { Lin l2(I.N); for (int i = 0; i < I.n; i++) if (bit(s.C, i)) l2.add(I.v[i]); ann = l2.ker(); }
    int bi = -1; long bc = LONG_MAX;
    size_t lim = onephi ? 1 : ann.size();
    for (size_t j = 0; j < lim; j++) {
      long cnt = 0;
      for (int i = 0; i < I.n; i++) if (aff[i] && par(I.v[i] & ann[j])) cnt++;
      if (cnt < bc) { bc = cnt; bi = j; }
    }
    if (bi < 0 || bc == 0) return;
    U phi = ann[bi];
    vector<pair<int, int>> order;
    for (int i = 0; i < I.n; i++) if (aff[i] && par(I.v[i] & phi)) order.push_back({pc2[pat[i]], i});
    sort(order.begin(), order.end());
    unordered_set<string> kids;
    vector<int> added;
    for (auto [c2, i] : order) {
      if (!within(c2)) break;
      if (bit(F, i)) continue;
      State c = child(s, i);
      if (meets(c.C, F)) continue;
      if (noforbid && !kids.insert(key(c.C)).second) continue;
      chosen.push_back(i);
      dfs(c, chosen);
      chosen.pop_back();
      if ((mode == 0 && best <= limit) || aborted) break;
      if (!noforbid) { setb(F, i); added.push_back(i); }
    }
    for (int i : added) clrb(F, i);
  }
  bool run() {
    State s; s.res = I.row;
    for (int i = 0; i < I.n; i++) for (int p = 1; p < 8; p++) if (!on(p)) s.res[i][p] = 0;
    assert(I.n <= 512 && I.N <= 24);
    closure(s);
    vector<int> ch; F = BS{};
    dfs(s, ch);
    return mode == 0 ? best <= limit : best < INT_MAX;
  }
};

