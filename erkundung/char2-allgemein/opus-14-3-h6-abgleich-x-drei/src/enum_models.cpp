// Complete enumeration of the inactive models of Fall I, k = 0, relation colour 0
// (order opus-14-3-h6-abgleich-x-drei, part B).  Same model and same checks as
// ../../opus-14-3-h6-fall-zwei/src/kzero.py (which samples) and
// ../../opus-14-3-h6-r-alpha/src/ralpha.py (function evaluate), but exhaustive:
//   - multisets of NIN oriented line types (42 types (p,q), colour-0 point p, colour-1 point q,
//     colour-2 point p+q), one representative per GL3(F2)-orbit (orderly generation, the
//     representative is the lexicographically smallest sorted image; prefixes of representatives
//     are representatives, so the search prunes non-canonical prefixes);
//   - all local codes L_{c,P} (subspaces of F2^{group}, no weight-1 word, 2 dim <= |group|
//     (ORR Lemma G (4))), sum_c dim L_c = TOT = 2 NIN - J - R, dim L_0 <= CAP = 16 - J - R;
//   - all sets S_P (one representative per coset of F2^{(0,P)} modulo L_{0,P}, the empty set included);
//   - checks in the order of kzero.py: kerT (dim K_loc = TOT), rdim (dim K/K_loc = R),
//     dimX (dim X_in = J), wpts (w_P != 0 at >= WMIN = 6 points), then evaluate:
//     zero, locrel, relc, relcolour, nondirect, K4, f1.
// Prefix pruning (both GL3-invariant and implied by the checks, switched off with NOPRUNE=1):
//   the colour-0 points of the NIN lines must cover >= WMIN points (wpts).
// Flag pruning (switched off with NOFLAG=1; implied by K4, report section 4.2, Lemma Fl):
//   rank of the flags n_i (x) p_i (i in S) >= 8 - dim L_0; on prefixes: rank + remaining >= 8 - CAP.
// Environment: NIN, R, J, WMIN (default 6), NOK4=1 (falsified: K4 not checked), NOPRUNE=1,
//   ALPHA0=1 (R = 2: early test of r_alpha0 in K_loc; exact, but slower in this form), COUNTONLY=1 (only count the representatives), SAMPLE=k (process every k-th representative only),
//   TYPES="t1 ... tNIN" (one given multiset, prints its number of models), OUT=1 (print MODEL lines in the format of kzero.py), PARTS/PART (round robin over the canonical
//   prefixes of length SPLITK (default 5) that survive the prefix pruning).
// Output on stderr: statistics; on stdout (OUT=1): MODEL lines.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int NIN, R, J, TOT, CAP, WMIN = 6, W;
bool NOK4 = false, NOPRUNE = false, OUTM = false;
int PARTS = 1, PART = 0;
int TP[42], TQ[42];               // type -> (p, q)
int GLM[168][3];                  // images of basis vectors 1, 2, 4
int GLT[168][42];                 // action on types
int FLAG[42];                     // n (x) p as a 9-bit matrix, n the form with kernel the line
bool FLAGPRUNE = true, NOALPHA0 = false;
static inline int mapv(const int *M, int v) { int r = 0; for (int j = 0; j < 3; j++) if (v >> j & 1) r ^= M[j]; return r; }
static inline int cpt(int t, int c) { return c == 0 ? TP[t] : c == 1 ? TQ[t] : (TP[t] ^ TQ[t]); }
// ---------------- GF(2) basis, fully reduced ----------------
struct Basis {
  u64 piv[64]; int r = 0; u64 mask = 0;   // mask: set of pivot bits
  Basis() { memset(piv, 0, sizeof piv); }
  u64 red(u64 v) const { u64 m = v & mask; while (m) { int b = 63 - __builtin_clzll(m); v ^= piv[b]; m = v & mask; } return v; }
  bool add(u64 v) {
    v = red(v); if (!v) return false;
    int b = 63 - __builtin_clzll(v);
    for (u64 m = mask; m; m &= m - 1) { int bb = __builtin_ctzll(m); if (piv[bb] >> b & 1) piv[bb] ^= v; }
    piv[b] = v; mask |= 1ULL << b; r++; return true;
  }
};
struct FB {                      // basis of 9-bit flag matrices
  unsigned short piv[9]; int r = 0;
  FB() { memset(piv, 0, sizeof piv); }
  void add(unsigned v) { for (int b = 8; b >= 0 && v; b--) if (v >> b & 1) { if (!piv[b]) { piv[b] = v; r++; return; } v ^= piv[b]; } }
};
static inline u64 cval(int i, int c) { return c == 0 ? (1ULL << (2 * i)) : c == 1 ? (1ULL << (2 * i + 1)) : (3ULL << (2 * i)); }
static inline u64 ten(int p, u64 v) { u64 t = 0; for (int j = 0; j < 3; j++) if (p >> j & 1) t |= v << (W * j); return t; }
static inline int rankv(const vector<u64> &v) { Basis B; for (u64 x : v) B.add(x); return B.r; }
// ---------------- codes in a group ----------------
// all subspaces (RREF bases over n local bits) of dimension d with no weight-1 word
map<pair<int,int>, vector<vector<u64>>> codecache;
const vector<vector<u64>> &codes(int n, int d) {
  auto key = make_pair(n, d);
  auto it = codecache.find(key); if (it != codecache.end()) return it->second;
  vector<vector<u64>> out;
  if (2 * d <= n) {
    // choose pivot positions (descending leading bits), fill free bits
    vector<int> pivs;
    function<void(int,int)> choose = [&](int start, int left) {
      if (left == 0) {
        // rows: row k has leading bit pivs[k]; free bits: non-pivot bits below the leading bit
        int dd = pivs.size(); vector<vector<int>> freeb(dd);
        set<int> ps(pivs.begin(), pivs.end());
        for (int k = 0; k < dd; k++) for (int b = 0; b < pivs[k]; b++) if (!ps.count(b)) freeb[k].push_back(b);
        int tot = 0; for (auto &f : freeb) tot += f.size();
        for (u64 a = 0; a < (1ULL << tot); a++) {
          vector<u64> rows(dd); int s = 0;
          for (int k = 0; k < dd; k++) { u64 rw = 1ULL << pivs[k]; for (int b : freeb[k]) { if (a >> s & 1) rw |= 1ULL << b; s++; } rows[k] = rw; }
          bool ok = true;
          for (u64 g = 1; g < (1ULL << dd) && ok; g++) { u64 w = 0; for (int k = 0; k < dd; k++) if (g >> k & 1) w ^= rows[k]; if (__builtin_popcountll(w) == 1) ok = false; }
          if (ok) out.push_back(rows);
        }
        return;
      }
      for (int b = start; b < n; b++) { pivs.push_back(b); choose(b + 1, left - 1); pivs.pop_back(); }
    };
    if (d == 0) out.push_back({}); else choose(0, d);
  }
  return codecache[key] = out;
}
// ---------------- statistics ----------------
map<string, long long> st;
long long nmodels = 0, nmultisets = 0, nmswithmodel = 0;
long long orbitsum = 0;           // sum over representatives of 168/|stab|, labelled by multiset
// ---------------- per multiset ----------------
int T[16];
int gsz[3][8]; int gmem[3][8][16];
string evaluate(const int Tp[][3], const Basis &K) {
  Basis Rt; int per[3] = {0, 0, 0}; int bprime = 0;
  vector<vector<u64>> gbs;
  for (int cc = 0; cc < 3; cc++) {
    Basis Rc; int nb = 0;
    for (int p = 1; p < 8; p++) {
      if (!gsz[cc][p]) continue;
      vector<u64> vals;
      for (int k = 0; k < gsz[cc][p]; k++) { u64 v = K.red(cval(gmem[cc][p][k], cc)); if (!v) return "zero"; vals.push_back(v); }
      Basis B; vector<u64> b; for (u64 v : vals) if (B.add(v)) b.push_back(v);
      gbs.push_back(b); nb += b.size();
      for (u64 v : b) { Rc.add(ten(p, v)); Rt.add(ten(p, v)); }
    }
    per[cc] = nb - Rc.r; bprime += nb;
  }
  if (bprime != 3 * NIN - TOT) return "locrel";
  if (per[0] + per[1] + per[2] != 1) return "relc" + to_string(per[0] + per[1] + per[2]);
  if (per[0] != 1) return "relcolour";
  if (Rt.r != bprime - 1) return "nondirect";
  int cr = 0;
  for (int i = 0; i < NIN; i++) if (Rt.add(ten(Tp[i][1], K.red(cval(i, 0))))) cr++;
  if (cr != NIN && !NOK4) return "K4";
  for (size_t a = 0; a < gbs.size(); a++) for (size_t b = a + 1; b < gbs.size(); b++) {
    vector<u64> u = gbs[a]; u.insert(u.end(), gbs[b].begin(), gbs[b].end());
    if (rankv(u) != (int)(gbs[a].size() + gbs[b].size())) return "f1";
  }
  return "ok";
}
void process_multiset() {
  int Tp[16][3];
  for (int i = 0; i < NIN; i++) for (int c = 0; c < 3; c++) Tp[i][c] = cpt(T[i], c);
  memset(gsz, 0, sizeof gsz);
  for (int i = 0; i < NIN; i++) for (int c = 0; c < 3; c++) { int p = Tp[i][c]; gmem[c][p][gsz[c][p]++] = i; }
  int ng0 = 0; for (int p = 1; p < 8; p++) if (gsz[0][p]) ng0++;
  if (ng0 < WMIN) { st["points"]++; return; }
  nmultisets++;
  // groups list
  vector<pair<int,int>> grp;
  for (int c = 0; c < 3; c++) for (int p = 1; p < 8; p++) if (gsz[c][p]) grp.push_back({c, p});
  // recursive choice of codes: L[c] as list of global masks; per group the RREF code
  vector<u64> L[3]; vector<int> gd(grp.size(), 0); vector<vector<u64>> gcode(grp.size());
  bool any = false;
  function<void(size_t,int)> rec = [&](size_t gi, int left) {
    if (gi == grp.size()) {
      if (left) return;
      if ((int)L[0].size() > CAP) { st["cap"]++; return; }
      // K_loc
      Basis Kl;
      for (int c = 0; c < 3; c++) for (u64 w : L[c]) { u64 v = 0; for (int i = 0; i < NIN; i++) if (w >> i & 1) v ^= cval(i, c); Kl.add(v); }
      st["codes"]++;
      if (Kl.r != TOT) { st["kerT"]++; return; }
      // colour-0 groups and coset representatives of S_P modulo L_{0,P}
      vector<int> pts; vector<vector<pair<u64,u64>>> opts;   // (S as mask, reduced colour-0 vector)
      for (int p = 1; p < 8; p++) {
        if (!gsz[0][p]) continue;
        pts.push_back(p);
        int n = gsz[0][p];
        vector<u64> code;  // local masks
        for (size_t g = 0; g < grp.size(); g++) if (grp[g].first == 0 && grp[g].second == p) code = gcode[g];
        // representatives: local vectors with zero on the pivot (leading) bits of the RREF code
        u64 pm = 0; for (u64 rw : code) pm |= 1ULL << (63 - __builtin_clzll(rw));
        vector<pair<u64,u64>> o;
        for (u64 a = 0; a < (1ULL << n); a++) {
          if (a & pm) continue;
          u64 s = 0, v = 0;
          for (int k = 0; k < n; k++) if (a >> k & 1) { int i = gmem[0][p][k]; s |= 1ULL << i; v ^= cval(i, 0); }
          o.push_back({s, Kl.red(v)});
        }
        opts.push_back(o);
      }
      // depth-first search over the groups with pruning by wpts (nonzero S_P modulo K_loc) and,
      // if FLAGPRUNE, by the flag rank of the members chosen so far plus the members still possible
      int G = opts.size();
      int need = 8 - (int)L[0].size();
      vector<size_t> idx(G, 0);
      vector<int> ord(G), restord(G + 1, 0); int a0 = 0, nfirst = 0;
      function<void(int,int,FB)> dfs = [&](int g, int nz, FB F) {
        if (nz + (G - g) < WMIN) { st["wpts_dfs"]++; return; }
        if (FLAGPRUNE && F.r + restord[g] < need) { st["flag_dfs"]++; return; }
        if (a0 && g == nfirst) {          // R = 2: r_alpha0 must lie in K_loc (the reduced vectors are linear)
          u64 v = 0; for (int h = 0; h < nfirst; h++) v ^= opts[ord[h]][idx[ord[h]]].second;
          if (v) { st["alpha0"]++; return; }
        }
        if (g < G) {
          int gg = ord[g];
          for (size_t o = 0; o < opts[gg].size(); o++) {
            idx[gg] = o; FB F2 = F;
            if (FLAGPRUNE) { u64 sm = opts[gg][o].first; while (sm) { int i = __builtin_ctzll(sm); sm &= sm - 1; F2.add(FLAG[T[i]]); } }
            dfs(g + 1, nz + (opts[gg][o].second ? 1 : 0), F2);
          }
          return;
        }
        st["choices"]++;
        u64 rav[3] = {0, 0, 0};
        for (int t = 0; t < 3; t++) for (int h = 0; h < G; h++) if (pts[h] >> t & 1) rav[t] ^= opts[h][idx[h]].second;
        { vector<u64> rv(rav, rav + 3); if (rankv(rv) != R) { st["rdim"]++; return; } }
        Basis K = Kl; for (int t = 0; t < 3; t++) K.add(rav[t]);
        if (2 * NIN - K.r != J) { st["dimX"]++; return; }
        { int wn = 0; for (int h = 0; h < G; h++) if (K.red(opts[h][idx[h]].second)) wn++;
          if (wn < WMIN) { st["wpts"]++; return; } }
        string res = evaluate(Tp, K); st[res]++;
        if (res == "ok") {
          nmodels++; any = true;
          if (OUTM) {
            printf("MODEL [");
            for (int i = 0; i < NIN; i++) printf("%s(%d, %d)", i ? ", " : "", TP[T[i]], TQ[T[i]]);
            printf("] [");
            for (int c = 0; c < 3; c++) { printf("%s[", c ? ", " : ""); for (size_t k = 0; k < L[c].size(); k++) printf("%s%llu", k ? ", " : "", L[c][k]); printf("]"); }
            printf("] [");
            for (int h = 0; h < G; h++) printf("%s%llu", h ? ", " : "", opts[h][idx[h]].first);
            printf("]\n");
          }
        }
      };
      auto setorder = [&]() { restord[G] = 0; for (int g = G - 1; g >= 0; g--) restord[g] = restord[g + 1] + gsz[0][pts[ord[g]]]; };
      if (R == 2 && !NOALPHA0) {
        // dim K/K_loc = 2 needs alpha0 != 0 with r_alpha0 in K_loc; the alpha0 is unique (rank exactly 2),
        // so no model is counted twice.  Groups with alpha0(P) = 1 first, then the check.
        for (a0 = 1; a0 < 8; a0++) {
          int k = 0; for (int h = 0; h < G; h++) if (__builtin_parity(a0 & pts[h])) ord[k++] = h;
          nfirst = k; for (int h = 0; h < G; h++) if (!__builtin_parity(a0 & pts[h])) ord[k++] = h;
          setorder(); dfs(0, 0, FB());
        }
        a0 = 0;
      } else {
        for (int h = 0; h < G; h++) ord[h] = h;
        setorder(); dfs(0, 0, FB());
      }
      return;
    }
    // group gi: dimension 0 ... left
    rec(gi + 1, left);
    int c = grp[gi].first, p = grp[gi].second, n = gsz[c][p];
    for (int d = 1; d <= left; d++) {
      if (c == 0 && (int)L[0].size() + d > CAP) break;
      for (auto &cd : codes(n, d)) {
        size_t before = L[c].size();
        for (u64 rw : cd) { u64 w = 0; for (int k = 0; k < n; k++) if (rw >> k & 1) w |= 1ULL << gmem[c][p][k]; L[c].push_back(w); }
        gcode[gi] = cd;
        rec(gi + 1, left - d);
        L[c].resize(before); gcode[gi].clear();
      }
    }
  };
  rec(0, TOT);
  if (any) nmswithmodel++;
}
// ---------------- orderly generation of GL3 representatives ----------------
bool canonical(int k, int &stab) {
  // T[0..k-1] sorted; canonical iff no image sorts lexicographically smaller
  stab = 0; int img[16];
  for (int g = 0; g < 168; g++) {
    int mn = 99;
    for (int i = 0; i < k; i++) { img[i] = GLT[g][T[i]]; if (img[i] < mn) mn = img[i]; }
    if (mn < T[0]) return false;          // the sorted image starts below T[0]
    if (mn > T[0]) continue;              // the sorted image is larger
    sort(img, img + k);
    int cmp = 0; for (int i = 0; i < k; i++) if (img[i] != T[i]) { cmp = img[i] < T[i] ? -1 : 1; break; }
    if (cmp < 0) return false;
    if (cmp == 0) stab++;
  }
  return true;
}
long long multinom_orbit_check = 0;
int SPLITK = 5;
long long split_counter = 0, leaves = 0, SAMPLE = 1; bool COUNTONLY = false;
void gen(int k, int start, int ptsmask) {
  if (k == SPLITK && PARTS > 1) { if (split_counter++ % PARTS != PART) return; }   // round robin over canonical SPLITK-prefixes
  if (!NOPRUNE) { if (__builtin_popcount(ptsmask) + (NIN - k) < WMIN) return; }
  if (FLAGPRUNE) { Basis F; for (int i = 0; i < k; i++) F.add(FLAG[T[i]]); if (F.r + (NIN - k) < 8 - CAP) { st["flagprefix"]++; return; } }
  if (k == NIN) {
    int stab; if (!canonical(k, stab)) return;
    orbitsum += 168 / stab;
    leaves++;
    if (SAMPLE > 1 && leaves % SAMPLE != 1) return;          // every SAMPLE-th representative only (estimates)
    if (COUNTONLY) { nmultisets++; return; }
    process_multiset();
    return;
  }
  for (int t = start; t < 42; t++) {
    T[k] = t;
    if (!NOPRUNE && __builtin_popcount(ptsmask | (1 << TP[t])) + (NIN - k - 1) < WMIN) continue;
    int stab; if (!canonical(k + 1, stab)) continue;
    gen(k + 1, t, ptsmask | (1 << TP[t]));
  }
}
int main() {
  NIN = atoi(getenv("NIN")); R = atoi(getenv("R")); J = atoi(getenv("J"));
  TOT = 2 * NIN - J - R; CAP = 16 - J - R; W = 2 * NIN;
  if (getenv("WMIN")) WMIN = atoi(getenv("WMIN"));
  NOK4 = getenv("NOK4") && string(getenv("NOK4")) == "1";
  NOPRUNE = getenv("NOPRUNE") && string(getenv("NOPRUNE")) == "1";
  OUTM = getenv("OUT") && string(getenv("OUT")) == "1";
  NOALPHA0 = !(getenv("ALPHA0") && string(getenv("ALPHA0")) == "1");
  if (getenv("SPLITK")) SPLITK = atoi(getenv("SPLITK"));
  if (getenv("SAMPLE")) SAMPLE = atoll(getenv("SAMPLE"));
  COUNTONLY = getenv("COUNTONLY") && string(getenv("COUNTONLY")) == "1";
  if (getenv("PARTS")) PARTS = atoi(getenv("PARTS"));
  if (getenv("PART")) PART = atoi(getenv("PART"));
  int n = 0;
  for (int p = 1; p < 8; p++) for (int q = 1; q < 8; q++) if (p != q) { TP[n] = p; TQ[n] = q; n++; }
  int g = 0;
  for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) { if (b == a) continue; for (int c = 1; c < 8; c++) { if (c == a || c == b || c == (a ^ b)) continue; GLM[g][0] = a; GLM[g][1] = b; GLM[g][2] = c; g++; } }
  for (g = 0; g < 168; g++) for (int t = 0; t < 42; t++) {
    int p = mapv(GLM[g], TP[t]), q = mapv(GLM[g], TQ[t]);
    int idx = 0; for (int pp = 1; pp < 8; pp++) for (int qq = 1; qq < 8; qq++) if (pp != qq) { if (pp == p && qq == q) GLT[g][t] = idx; idx++; }
  }
  for (int t = 0; t < 42; t++) {
    int p = TP[t], q = TQ[t], nv = 0;
    for (int v = 1; v < 8; v++) if (!__builtin_parity(v & p) && !__builtin_parity(v & q)) nv = v;
    int f = 0; for (int j = 0; j < 3; j++) for (int k = 0; k < 3; k++) if ((nv >> j & 1) && (p >> k & 1)) f |= 1 << (3 * j + k);
    FLAG[t] = f;
  }
  if (getenv("TYPES")) {   // one given multiset (type indices 0..41, any order), no canonical test
    FLAGPRUNE = !(getenv("NOFLAG") && string(getenv("NOFLAG")) == "1") && !NOK4;
    for (int t = 0; t < 42; t++) {
      int p = TP[t], q = TQ[t], nv = 0;
      for (int v = 1; v < 8; v++) if (!__builtin_parity(v & p) && !__builtin_parity(v & q)) nv = v;
      int f = 0; for (int j = 0; j < 3; j++) for (int k = 0; k < 3; k++) if ((nv >> j & 1) && (p >> k & 1)) f |= 1 << (3 * j + k);
      FLAG[t] = f;
    }
    istringstream is(getenv("TYPES")); for (int i = 0; i < NIN; i++) is >> T[i];
    process_multiset();
    printf("TYPES %s models %lld\n", getenv("TYPES"), nmodels);
    return 0;
  }
  if ((getenv("NOFLAG") && string(getenv("NOFLAG")) == "1") || NOK4) FLAGPRUNE = false;   // implied by K4 only
  gen(0, 0, 0);
  fprintf(stderr, "NIN=%d R=%d J=%d TOT=%d CAP=%d WMIN=%d NOK4=%d NOPRUNE=%d PARTS=%d PART=%d SAMPLE=%lld leaves=%lld multisets=%lld orbitsum=%lld with_model=%lld models=%lld",
          NIN, R, J, TOT, CAP, WMIN, (int)NOK4, (int)NOPRUNE, PARTS, PART, SAMPLE, leaves, nmultisets, orbitsum, nmswithmodel, nmodels);
  for (auto &kv : st) fprintf(stderr, " %s=%lld", kv.first.c_str(), kv.second);
  fprintf(stderr, "\n");
  return 0;
}
