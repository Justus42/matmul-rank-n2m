// linreg.cpp -- own rebuild of the linear six-space register (UZ par. 2, DE par. 3).
// Own enumeration: all 651 four-dimensional Q in F2^(3x2), no orbit reduction; for each Q a
// depth-first search over the constant column spaces modulo Q_col with the monotone bound
// sum_p rk T(p) <= 42 - bound.  Then: F4 relation of rank three at (1,w), direct B*, own
// universal Brent test, own Y target-kernel test, orbits under GL3 x GL2 with own key.
// Own layout: a relation row is 18 bits, bit 3*g+i (label g = 0..5, outer i = 0..2);
// labels 0..3 constant, 4 = G0, 5 = G1, G(v) = v0 G0 + v1 G1.
// Product tensors in X-coordinates: bit ((k*3+i)*2+j)*14+s  (column k of A, outer i,
// rho slot j (coefficient of v_j), X basis vector s).  168 bits.
// Usage: linreg BOUND [dotfile...]   (BOUND = 24 or 23)
// A negative BOUND (-23, -24) restricts the search to the seven representative Q of the report
// folders and skips the orbit step (the restricted sets are not closed under the group).
#include "gf2.h"

int BOUND; bool REPS_ONLY = false;
vector<array<int,4>> Qs;            // canonical RREF bases (top-bit leading)
map<vector<int>, int> Qindex;        // sorted element list -> index

static vector<int> span_elems(const vector<int>& b) {
  vector<int> s{0}; for (int x : b) { int n = s.size(); for (int i = 0; i < n; i++) s.push_back(s[i] ^ x); }
  sort(s.begin(), s.end()); return s;
}
// canonical fully reduced echelon (top-bit leading) of a set of small vectors
static vector<int> rref(vector<int> v) {
  vector<int> b;
  for (int x : v) {
    for (int y : b) if (x >> (31 - __builtin_clz(y)) & 1) x ^= y;
    if (!x) continue;
    int t = 31 - __builtin_clz(x);
    for (int& y : b) if (y >> t & 1) y ^= x;
    b.push_back(x);
  }
  sort(b.begin(), b.end()); return b;
}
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
static inline int Qk(int q, int i, int j) { return q >> (3 * j + i) & 1; }
static inline int pi_p(int col, int p) {  // column (bit 3k+i) evaluated at point p -> 4 bits over k
  int r = 0; for (int k = 0; k < 4; k++) { int s = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) s ^= col >> (3 * k + i) & 1; r |= s << k; }
  return r;
}
struct Table { int qi; vector<int> sig; array<int,4> t; };

// build rows from Q basis and constant columns
static array<int,4> rows_of(const array<int,4>& q, const vector<int>& constcols) {
  array<int,4> t{};
  for (int k = 0; k < 4; k++) {
    int r = 0;
    for (int g = 0; g < 4; g++) { int c = g < (int)constcols.size() ? constcols[g] : 0; for (int i = 0; i < 3; i++) if (c >> (3 * k + i) & 1) r |= 1 << (3 * g + i); }
    for (int j = 0; j < 2; j++) for (int i = 0; i < 3; i++) if (Qk(q[k], i, j)) r |= 1 << (3 * (4 + j) + i);
    t[k] = r;
  }
  return t;
}
static int movcol(const array<int,4>& q, int j) { int c = 0; for (int k = 0; k < 4; k++) for (int i = 0; i < 3; i++) if (Qk(q[k], i, j)) c |= 1 << (3 * k + i); return c; }

// key of an arbitrary table (4 rows, own layout)
static bool key_of(const array<int,4>& t, int& qi, vector<int>& sig) {
  vector<int> m; for (int k = 0; k < 4; k++) m.push_back((t[k] >> 12) & 63);
  vector<int> b = rref(m); if (b.size() != 4) return false;
  auto it = Qindex.find(span_elems(b)); if (it == Qindex.end()) return false;
  qi = it->second; const auto& q = Qs[qi];
  array<int,4> u{};
  for (int l = 0; l < 4; l++) {
    bool found = false;
    for (int c = 1; c < 16 && !found; c++) { int s = 0, r = 0; for (int k = 0; k < 4; k++) if (c >> k & 1) { s ^= m[k]; r ^= t[k]; } if (s == q[l]) { u[l] = r; found = true; } }
    if (!found) return false;
  }
  vector<int> qc = rref({movcol(q, 0), movcol(q, 1)});
  vector<int> cc;
  for (int g = 0; g < 4; g++) {
    int c = 0; for (int l = 0; l < 4; l++) for (int i = 0; i < 3; i++) if (u[l] >> (3 * g + i) & 1) c |= 1 << (3 * l + i);
    for (int y : qc) if (c >> (31 - __builtin_clz(y)) & 1) c ^= y;
    cc.push_back(c);
  }
  sig = rref(cc); return true;
}

#include "model.h"
struct Res { int brent; int ykern; int yall; };
static Res run_tests(const Model& M) {
  Ech<3> S, Y; Ech<2> YP;
  for (int a = 1; a < 64; a++) {
    int a0 = a & 7, a1 = a >> 3;
    auto sol = allowed(M, a0, a1);
    bool rank1 = crs(a0, a1) == 0;
    for (u64 c : sol) { P168 v = prod(a0, a1, c); S.add(v); if (rank1) { if (Y.add(v)) {} YP.add(path(v)); } }
  }
  int cnt = 0;
  for (int i = 0; i < 3; i++) for (int s = 0; s < 14; s++) { P168 t = target(i, s); assert(path(t).zero()); cnt += S.in(t); }
  return {cnt, Y.rk - YP.rk, Y.rk};
}

int main(int argc, char** argv) {
  BOUND = atoi(argv[1]); if (BOUND < 0) { BOUND = -BOUND; REPS_ONLY = true; }
  // all four-dimensional subspaces of F2^6
  { vector<vector<int>> out; vector<int> cur; gen_sub(6, 4, cur, -1, out);
    for (auto& b : out) { array<int,4> q; for (int k = 0; k < 4; k++) q[k] = b[k]; Qindex[span_elems(b)] = Qs.size(); Qs.push_back(q); } }
  printf("Q spaces %zu\n", Qs.size());
  // representatives listed in UZ/DE ref.txt (bases in the same bit meaning 3j+i)
  vector<vector<int>> dotreps = {{1,2,4,8},{1,2,8,16},{1,2,8,20},{1,2,8,32},{1,2,12,32},{1,8,20,38},{1,10,20,32}};
  set<int> repidx; for (auto& b : dotreps) repidx.insert(Qindex.at(span_elems(rref(b))));

  int f4ok = 0; long nodes = 0; vector<Table> cand;
  map<int, array<long,3>> perrep;  // Q index -> counts
  for (int qi = 0; qi < (int)Qs.size(); qi++) {
    if (REPS_ONLY && !repidx.count(qi)) continue;
    const auto& q = Qs[qi];
    vector<vector<int>> F(3, vector<int>(4));
    for (int i = 0; i < 3; i++) for (int k = 0; k < 4; k++) F[i][k] = Qk(q[k], i, 1) ^ (Qk(q[k], i, 0) ? 2 : 0);
    auto kr = ker4(F, 4);
    if (kr.size() != 1) continue;
    f4ok++; auto r = kr[0];
    int c0 = movcol(q, 0), c1 = movcol(q, 1);
    vector<int> qc = rref({c0, c1}); assert(qc.size() == 2);
    vector<int> qlead; for (int y : qc) qlead.push_back(31 - __builtin_clz(y));
    vector<int> fre; for (int b = 0; b < 12; b++) if (find(qlead.begin(), qlead.end(), b) == qlead.end()) fre.push_back(b);
    // per point images of Q_col
    array<vector<int>,8> base; for (int p = 1; p < 8; p++) base[p] = {pi_p(c0, p), pi_p(c1, p)};
    function<void(vector<int>&, int)> rec = [&](vector<int>& sig, int lastpos) {
      nodes++;
      array<int,8> rk{}; int sum = 0;
      for (int p = 1; p < 8; p++) { vector<u64> v(base[p].begin(), base[p].end()); for (int x : sig) v.push_back(pi_p(x, p)); rk[p] = rank64(v); sum += rk[p]; }
      if (sum > 42 - BOUND) return;
      int bs = 36 - sum + 2 + (int)sig.size();
      bool ok = bs >= BOUND; for (int p = 1; p < 8; p++) if (rk[p] < 2) ok = false;
      if (ok) {
        auto t = rows_of(q, sig);
        vector<vector<int>> R(3, vector<int>(6));
        for (int i = 0; i < 3; i++) for (int g = 0; g < 6; g++) for (int k = 0; k < 4; k++) if (t[k] >> (3 * g + i) & 1) R[i][g] ^= r[k];
        if (rank4(R) == 3) cand.push_back({qi, sig, t});
      }
      if (sig.size() == 4) return;
      for (int hi = lastpos + 1; hi < (int)fre.size(); hi++) {
        int h = fre[hi];
        vector<int> lo; for (int b2 = 0; b2 < hi; b2++) { int b = fre[b2]; bool lead = false; for (int y : sig) if (31 - __builtin_clz(y) == b) lead = true; if (!lead) lo.push_back(b); }
        for (int m = 0; m < (1 << lo.size()); m++) {
          int v = 1 << h; for (size_t i = 0; i < lo.size(); i++) if (m >> i & 1) v |= 1 << lo[i];
          sig.push_back(v); rec(sig, hi); sig.pop_back();
        }
      }
    };
    vector<int> sig; rec(sig, -1);
  }
  printf("Q with unique F4 relation line: %d, search nodes %ld, tables after point price, B*>=%d, rank-3 relation: %zu\n", f4ok, nodes, BOUND, cand.size());

  // tests
  map<int,int> hB; long nbrent = 0, nfinal = 0; set<pair<int,vector<int>>> brentset, finalset;
  map<int, array<int,3>> rep;  // per representative Q: cand, brent, final
  map<int,int> histY;
  for (auto& T : cand) {
    Model M = make_model(T.t);
    int bd = bstar_direct(M);
    int bf = 36 + 2 + (int)T.sig.size(); { for (int p = 1; p < 8; p++) { vector<u64> v; for (int k = 0; k < 4; k++) { int x = 0; for (int g = 0; g < 6; g++) { int s = 0; for (int i = 0; i < 3; i++) if (p >> i & 1) s ^= T.t[k] >> (3 * g + i) & 1; x |= s << g; } v.push_back(x); } bf -= rank64(v); } }
    assert(bd == bf);
    hB[bd]++;
    if (repidx.count(T.qi)) rep[T.qi][0]++;
    Res R = run_tests(M);
    if (R.brent != 42) continue;
    nbrent++; brentset.insert({T.qi, T.sig}); if (repidx.count(T.qi)) rep[T.qi][1]++;
    histY[R.ykern]++;
    if (R.ykern < 24) continue;
    assert(R.ykern == 24 && bd == 24);
    nfinal++; finalset.insert({T.qi, T.sig}); if (repidx.count(T.qi)) rep[T.qi][2]++;
  }
  printf("B* distribution:"); for (auto [b, n] : hB) printf(" %d:%d", b, n); printf("\n");
  printf("universal Brent test passed (all Q): %ld\n", nbrent);
  printf("Y target kernel distribution after Brent:"); for (auto [b, n] : histY) printf(" %d:%d", b, n); printf("\n");
  printf("Y target kernel >= 24 (all Q): %ld\n", nfinal);
  int sc = 0, sb = 0, sf = 0;
  for (auto& b : dotreps) { int qi = Qindex.at(span_elems(rref(b))); auto c = rep[qi]; printf("  Dot representative Q (%d,%d,%d,%d): tables %d, Brent %d, Y kernel %d\n", b[0], b[1], b[2], b[3], c[0], c[1], c[2]); sc += c[0]; sb += c[1]; sf += c[2]; }
  printf("  sum over the seven representatives: tables %d, Brent %d, Y kernel %d\n", sc, sb, sf);

  // orbits under GL3 x GL2 (own key), for the Brent set and the final set
  vector<array<int,9>> g3; for (int m = 0; m < 512; m++) { array<int,9> g; for (int e = 0; e < 9; e++) g[e] = m >> e & 1; vector<u64> rows; for (int i = 0; i < 3; i++) rows.push_back(g[3*i] | g[3*i+1] << 1 | g[3*i+2] << 2); if (rank64(rows) == 3) g3.push_back(g); }
  vector<array<int,4>> g2; for (int m = 0; m < 16; m++) { array<int,4> h; for (int e = 0; e < 4; e++) h[e] = m >> e & 1; if ((h[0] & h[3]) ^ (h[1] & h[2])) g2.push_back(h); }
  auto transform = [&](const array<int,4>& t, const array<int,9>& g, const array<int,4>& h) {
    array<int,4> o{};
    for (int k = 0; k < 4; k++) {
      int M[3][6]; for (int i = 0; i < 3; i++) for (int l = 0; l < 6; l++) M[i][l] = t[k] >> (3 * l + i) & 1;
      int N[3][6] = {}; for (int i = 0; i < 3; i++) for (int l = 0; l < 6; l++) for (int i2 = 0; i2 < 3; i2++) N[i][l] ^= g[3 * i + i2] & M[i2][l];
      int P[3][6]; for (int i = 0; i < 3; i++) { for (int l = 0; l < 4; l++) P[i][l] = N[i][l]; for (int j = 0; j < 2; j++) P[i][4 + j] = (h[2 * j] & N[i][4]) ^ (h[2 * j + 1] & N[i][5]); }
      int r = 0; for (int i = 0; i < 3; i++) for (int l = 0; l < 6; l++) if (P[i][l]) r |= 1 << (3 * l + i);
      o[k] = r;
    }
    return o;
  };
  auto orbits = [&](const set<pair<int,vector<int>>>& S, const char* name) {
    set<pair<int,vector<int>>> left = S; vector<int> sizes; bool closed = true;
    while (!left.empty()) {
      auto k0 = *left.begin(); auto t = rows_of(Qs[k0.first], k0.second);
      set<pair<int,vector<int>>> orb;
      for (auto& g : g3) for (auto& h : g2) { int qi; vector<int> sg; bool ok = key_of(transform(t, g, h), qi, sg); assert(ok); orb.insert({qi, sg}); }
      int inside = 0; for (auto& k : orb) { if (S.count(k)) inside++; else closed = false; left.erase(k); }
      sizes.push_back(orb.size());
      int inrep = 0; for (auto& k : orb) if (repidx.count(k.first) && S.count(k)) inrep++;
      printf("  %s orbit size %zu, in set %d, with Q among the seven representatives %d\n", name, orb.size(), inside, inrep);
    }
    printf("  %s: %zu keys, %zu orbits, closed under GL3 x GL2: %s\n", name, S.size(), sizes.size(), closed ? "yes" : "no");
  };
  { string nm = "lin-final-" + to_string(BOUND) + ".txt"; FILE* fo = fopen(nm.c_str(), "w");
    for (auto& k : finalset) { auto t = rows_of(Qs[k.first], k.second); fprintf(fo, "%d %d %d %d %d %d\n", k.first, (int)repidx.count(k.first), t[0], t[1], t[2], t[3]); }
    fclose(fo); }
  if (!REPS_ONLY) { orbits(brentset, "Brent"); orbits(finalset, "final"); }
  // comparison with Dot's lists (format: 4 ints, bit 6i+g)
  for (int a = 2; a < argc; a++) {
    ifstream f(argv[a]); string line; int n = 0, inB = 0, inF = 0, repq = 0; set<pair<int,vector<int>>> seen;
    while (getline(f, line)) {
      istringstream is(line); array<long,4> d; if (!(is >> d[0] >> d[1] >> d[2] >> d[3])) continue;
      array<int,4> t{}; for (int k = 0; k < 4; k++) for (int i = 0; i < 3; i++) for (int g = 0; g < 6; g++) if (d[k] >> (6 * i + g) & 1) t[k] |= 1 << (3 * g + i);
      int qi; vector<int> sg; bool ok = key_of(t, qi, sg); assert(ok); n++; seen.insert({qi, sg});
      inB += brentset.count({qi, sg}); inF += finalset.count({qi, sg}); repq += repidx.count(qi);
    }
    int myrep = 0; for (auto& k : (BOUND == 24 ? brentset : finalset)) if (repidx.count(k.first)) myrep++;
    printf("file %s: %d tables (%zu keys), Q among representatives %d, in own Brent set %d, in own final set %d; own %s set restricted to the representatives: %d\n",
           argv[a], n, seen.size(), repq, inB, inF, BOUND == 24 ? "Brent" : "final", myrep);
  }
}
