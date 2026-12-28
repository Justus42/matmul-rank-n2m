// slot.cpp -- Brent test modulo X_in (Satz Q of report opus-14-3-h6-gleichheit) for j = 14 - d,
// with an orbit enumeration that is fast enough for d = 4 (j = 10).
//
// Setting and conditions as in ../opus-14-3-h6-gleichheit/src/quot.cpp:
//   slot spaces S[c][P] in Qbar = F_2^d, phi(B_c) = sum_P P (x) S[c][P], dim phi(B) = sB = 25 - f_j,
//   sum dim S <= sB + extra, at most `extra` dependencies, sum of all S = Qbar,
//   (LS) for phi(B) and for phi(V) = phi(B) + <Y1, Y2>, [Y1], [Y2] independent modulo phi(B),
//   (BR) the images ebar of all solutions of (L) span (A (x) Qbar) / phi_E(B^E).
// New here:
//   * enumeration in GL(Qbar)-normal form: walking the 21 groups in a fixed order, every slot that
//     enlarges the current span C = <e_0..e_{k-1}> is (S cap C) + <e_k, .., e_{k+t-1}>;
//   * a canonical form under GL(A) x GL(Qbar) (minimum over GL(A) and all adapted bases);
//   * option disj (Lemma A): no nonzero vector of Qbar lies in two slot groups;
//   * the test (test_config) tabulates, for each Y shape, an upper bound for dim S(u) over all u,
//     and computes S(u), pair independence and (LS) only where the bound reaches the target.
//
// usage: slot d extra [options]
//   d, extra       as in quot.cpp (extra = 1: Fall I and Fall II)
//   disj           Lemma A
//   enum           only enumerate the orbit representatives; out=FILE writes them (member masks)
//   in=FILE        read the representatives from FILE instead of enumerating
//   part=i/n       test only representatives with number = i mod n (numbers in canonical order)
//   list=N         print up to N passing configurations (SURV lines, format of quot.cpp)
//   slack=k        falsified condition: accept a span of dimension tdim - k in (BR)
//   nobr           control: do not test (BR)
//   allu           best span over all u (also where the halves fail), exact everywhere (slow)
//   quottest       use the verbatim test of quot.cpp instead (slow)
//   noswap         do not use the symmetry Y1 <-> Y2
//   canoncheck=K   check canonical forms with K random images per representative, then stop
//   checku         compare the solution spaces U_kappa with a full elimination of all columns
//   showbest       print shape and u whenever the best span grows
//   maxsec=T       stop the enumeration after T seconds of CPU time (only for size estimates)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <array>
#include <set>
#include <algorithm>
using namespace std;
typedef uint64_t u64;

static int D, NQ, J, SB, SMAX, EXTRA;
static int FJ[15], FD[6];
static bool DISJ = false, NOBR = false, ENUMONLY = false;
static int SLACK = 0, PART_I = 0, PART_N = 1, LISTN = 5;

struct Basis {
    u64 v[64]; int n = 0; u64 piv = 0;
    Basis() { memset(v, 0, sizeof v); }
    u64 reduce(u64 x) const { u64 m = piv & x;
        while (m) { int b = 63 - __builtin_clzll(m); x ^= v[b]; m = piv & x & ((1ULL << b) - 1); }
        return x; }
    bool add(u64 x) {
        while (x) { int b = 63 - __builtin_clzll(x); if (!v[b]) { v[b] = x; piv |= 1ULL << b; ++n; return true; } x ^= v[b]; }
        return false; }
};
static int rankof(const vector<u64>& w) { Basis b; for (u64 x : w) b.add(x); return b.n; }

// ---------- subspaces of Qbar ----------
static vector<uint32_t> SMASK; static vector<int> SDIM; static vector<vector<int>> SBAS;
static vector<int> MASK2IDX;          // member mask -> index
static vector<vector<int>> PJ;        // PJ[s][x]: coordinates of x in Qbar / S_s
static void make_subspaces() {
    vector<uint32_t> found{1u};
    for (size_t i = 0; i < found.size(); ++i)
        for (int x = 1; x < NQ; ++x) {
            if (found[i] >> x & 1) continue;
            uint32_t m = found[i];
            for (int y = 0; y < NQ; ++y) if (found[i] >> y & 1) m |= 1u << (y ^ x);
            if (find(found.begin(), found.end(), m) == found.end()) found.push_back(m);
        }
    sort(found.begin(), found.end(), [](uint32_t a, uint32_t b) {
        int da = __builtin_popcount(a), db = __builtin_popcount(b); return da != db ? da < db : a < b; });
    SMASK = found;
    MASK2IDX.assign(1u << NQ, -1);
    for (size_t i = 0; i < SMASK.size(); ++i) MASK2IDX[SMASK[i]] = (int)i;
    for (uint32_t m : SMASK) {
        int dd = 0; while ((1 << dd) < __builtin_popcount(m)) ++dd;
        SDIM.push_back(dd);
        vector<int> bas; uint32_t span = 1;
        for (int x = 1; x < NQ; ++x) if ((m >> x & 1) && !(span >> x & 1)) {
            bas.push_back(x); uint32_t s2 = span; for (int y = 0; y < NQ; ++y) if (span >> y & 1) s2 |= 1u << (y ^ x); span = s2; }
        SBAS.push_back(bas);
        vector<int> lam;
        for (int l = 1; l < NQ; ++l) {
            bool ok = true; for (int x : bas) if (__builtin_popcount(l & x) & 1) { ok = false; break; }
            if (!ok) continue;
            vector<u64> t(lam.begin(), lam.end()); t.push_back(l);
            if (rankof(t) == (int)t.size()) lam.push_back(l);
        }
        vector<int> pj(NQ);
        for (int x = 0; x < NQ; ++x) { int o = 0; for (size_t i = 0; i < lam.size(); ++i) if (__builtin_popcount(lam[i] & x) & 1) o |= 1 << i; pj[x] = o; }
        PJ.push_back(pj);
    }
}
static inline u64 ten(int P, int x) { u64 r = 0; for (int i = 0; i < 3; ++i) if (P >> i & 1) r |= (u64)x << (i * D); return r; }
static inline u64 col(int c, u64 t) { return t << (c * 3 * D); }
static inline u64 projV(u64 v, int qi) {
    int dq = D - SDIM[qi]; u64 o = 0; const vector<int>& pj = PJ[qi];
    for (int b = 0; b < 9; ++b) o |= (u64)pj[(v >> (b * D)) & (NQ - 1)] << (b * dq);
    return o;
}
// proper nonzero subspaces Q'
static vector<int> QS;
static bool lemma_s(const vector<u64>& w, int dimw) {
    if (dimw > FD[D]) return false;
    for (int qi : QS) {
        Basis b; for (u64 x : w) b.add(projV(x, qi));
        if (dimw - b.n > FD[SDIM[qi]]) return false;
    }
    return true;
}

// ---------- GL(A) ----------
static vector<array<int, 8>> GLA;
static void make_gla() {
    for (int m = 0; m < 512; ++m) {
        int c[3] = { m & 7, (m >> 3) & 7, (m >> 6) & 7 };
        array<int, 8> img{}; bool ok = true; int seen = 1;
        for (int P = 1; P < 8; ++P) { int r = 0; for (int i = 0; i < 3; ++i) if (P >> i & 1) r ^= c[i]; img[P] = r; if (!r || (seen >> r & 1)) ok = false; seen |= 1 << r; }
        if (ok) GLA.push_back(img);
    }
}

// ---------- canonical form under GL(A) x GL(Qbar) ----------
typedef array<uint8_t, 21> Cfg;
static Cfg BESTC; static bool HAVEBEST;
static int CB[4];   // chosen basis vectors (original coordinates)
static void finish_basis(const Cfg& c) {
    // coordinates: v = sum coef_i CB[i]  ->  coef
    int coord[16]; for (int m = 0; m < NQ; ++m) { int v = 0; for (int i = 0; i < D; ++i) if (m >> i & 1) v ^= CB[i]; coord[v] = m; }
    Cfg o;
    for (int g = 0; g < 21; ++g) {
        uint32_t m = SMASK[c[g]], nm = 0;
        for (int x = 0; x < NQ; ++x) if (m >> x & 1) nm |= 1u << coord[x];
        o[g] = (uint8_t)MASK2IDX[nm];
        if (HAVEBEST) { if (o[g] > BESTC[g]) return; if (o[g] < BESTC[g]) { HAVEBEST = false; } }
    }
    // reached here: o <= BESTC lexicographically (or no best yet)
    BESTC = o; HAVEBEST = true;
}
// span of chosen vectors as member mask
static uint32_t spanmask(int k) { uint32_t s = 1; for (int i = 0; i < k; ++i) { uint32_t t = s; for (int y = 0; y < NQ; ++y) if (s >> y & 1) t |= 1u << (y ^ CB[i]); s = t; } return s; }
static void adapt(const Cfg& c, int g, int k) {
    if (k == D) { finish_basis(c); return; }
    // find next group whose slot leaves the span
    uint32_t C = spanmask(k);
    while (g < 21 && (SMASK[c[g]] & ~C) == 0) ++g;
    if (g == 21) return;   // cannot happen when the slots span Qbar
    uint32_t S = SMASK[c[g]];
    // number of new dimensions t: dim(S + C) - dim C
    int t = 0; { Basis b; for (int i = 0; i < k; ++i) b.add(CB[i]); for (int x : SBAS[c[g]]) if (b.add(x)) ++t; }
    // choose ordered t-tuple in S independent modulo C
    // recursive choice of one vector at a time
    struct Rec { static void go(const Cfg& c, int g, int k, int left, uint32_t S) {
        if (left == 0) { adapt(c, g + 1, k); return; }
        uint32_t Cm = spanmask(k);
        for (int x = 1; x < NQ; ++x) if ((S >> x & 1) && !(Cm >> x & 1)) { CB[k] = x; go(c, g, k + 1, left - 1, S); }
    } };
    Rec::go(c, g, k, t, S);
}
static Cfg canon(const Cfg& c) {
    // The order of subspace indices refines the order by dimension, so the canonical form has the
    // lexicographically smallest dimension sequence; only GL(A) elements reaching it are expanded.
    HAVEBEST = false;
    array<uint8_t, 21> bestd; bool hb = false;
    static vector<Cfg> cand; cand.clear();
    Cfg pc;
    for (const auto& a : GLA) {
        for (int col_ = 0; col_ < 3; ++col_) for (int P = 1; P < 8; ++P) pc[col_ * 7 + a[P] - 1] = c[col_ * 7 + P - 1];
        array<uint8_t, 21> dd; for (int g = 0; g < 21; ++g) dd[g] = (uint8_t)SDIM[pc[g]];
        if (!hb || dd < bestd) { bestd = dd; hb = true; cand.clear(); cand.push_back(pc); }
        else if (dd == bestd) cand.push_back(pc);
    }
    for (const Cfg& x : cand) adapt(x, 0, 0);
    return BESTC;
}

// ---------- the test ----------
struct Key { int p, q, t; };
static vector<Key> KEYS;
static long long HIST[16][16];
static long long NSHAPES = 0, NSHAPEFULL = 0, NBRPASS = 0;

// Second form of the test (default).  Same conditions, other order:
//   for each Y shape, the span S(u) is tabulated for all u whose two halves pass the single tests,
//   by running through every solution space U_kappa (projection of G_kappa to u);
//   only for u with dim S(u) >= tdim - slack are pair independence and (LS) for phi(V) checked.
// Option allu: the best span is also taken over u whose halves fail (as quot.cpp does).
static bool ALLU = false, QUOTTEST = false;
struct Span16 { uint16_t v[16]; int n; };
static vector<uint16_t> CNT; static vector<int> TOUCHED; static int CANONCHECK = 0; static bool SHOWBEST = false; static string INFILE, OUTFILE; static bool NOSWAP = false, CHECKU = false; static long long NBADU = 0; static vector<uint32_t> STAMP; static long long NCUT = 0, NEXACT = 0; static uint32_t CURSTAMP = 0;
static inline void sadd(Span16& s, uint16_t x) {
    while (x) { int b = 31 - __builtin_clz(x); if (!(s.v[b])) { s.v[b] = x; ++s.n; return; } x ^= s.v[b]; }
}
static bool test_config(const Cfg& cfg, long long rep, FILE* out) {
    Basis bc[3], be; vector<u64> vB;
    for (int c = 0; c < 3; ++c) for (int P = 1; P < 8; ++P) for (int x : SBAS[cfg[c * 7 + P - 1]]) {
        u64 t = ten(P, x); bc[c].add(t); be.add(t); vB.push_back(col(c, t)); }
    { Basis bb; vector<u64> red; for (u64 v : vB) if (bb.add(v)) red.push_back(v); vB = red; }
    int tdim = 3 * D - be.n;
    // target coordinates: reduced vectors modulo phi_E(B^E) have zeros on pivot bits; compress
    int tbits[64], nt = 0; for (int b = 0; b < 3 * D; ++b) if (!(be.piv >> b & 1)) tbits[nt++] = b;
    auto tcomp = [&](u64 e) -> uint16_t { uint16_t o = 0; for (int i = 0; i < nt; ++i) if (e >> tbits[i] & 1) o |= 1 << i; return o; };
    vector<Basis> PB(QS.size()); vector<int> PBN(QS.size());
    for (size_t i = 0; i < QS.size(); ++i) { for (u64 v : vB) PB[i].add(projV(v, QS[i])); PBN[i] = PB[i].n; }
    Basis VB; for (u64 v : vB) VB.add(v);
    int nB = (int)vB.size();
    auto ycol = [&](int P, int n, int c, int a, int b) -> u64 {
        if (c == n) return 0; if (c == 0) return ten(P, a); if (c == 1) return ten(P, b); return ten(P, a ^ b); };
    auto yvec = [&](int P, int n, int a, int b) { u64 y = 0; for (int c = 0; c < 3; ++c) y |= col(c, ycol(P, n, c, a, b)); return y; };
    const int H = 1 << (2 * D);
    static vector<uint8_t> adm[8][3];
    int nadm[8][3];
    for (int P = 1; P < 8; ++P) for (int n = 0; n < 3; ++n) {
        adm[P][n].assign(H, 0); nadm[P][n] = 0;
        for (int h = 0; h < H; ++h) {
            int a = h & (NQ - 1), b = h >> D;
            u64 y = yvec(P, n, a, b);
            if (!VB.reduce(y) || nB + 1 > FD[D]) continue;
            bool ok = true;
            for (size_t i = 0; i < QS.size() && ok; ++i) {
                int r = PBN[i] + (PB[i].reduce(projV(y, QS[i])) ? 1 : 0);
                if (nB + 1 - r > FD[SDIM[QS[i]]]) ok = false;
            }
            if (ok) { adm[P][n][h] = 1; ++nadm[P][n]; }
        }
    }
    const int UN = 1 << (4 * D);
    if ((int)CNT.size() < UN) { CNT.assign(UN, 0); STAMP.assign(UN, 0); }
    int best = 0;
    const int XB = 2 * D, UBITS = 4 * D;
    // per key: columns of (x, y) eliminated once; z bits x: 0..D-1, y: D..2D-1, u: 2D..6D-1
    struct Piv { int bit; u64 r; u64 z; uint16_t e; };
    struct KX { int np; Piv piv[64]; int nm; uint16_t mb[64]; u64 ycolR[3]; };
    static KX kx[126];
    Span16 mfull; memset(&mfull, 0, sizeof mfull);
    for (size_t ki = 0; ki < KEYS.size(); ++ki) {
        const Key& K = KEYS[ki];
        int l[3] = { K.p, K.q, K.p ^ K.q };
        KX& k = kx[ki]; k.np = 0; k.nm = 0;
        u64 pr[64], pz[64]; uint16_t pe[64]; u64 hm = 0;
        for (int bit = 0; bit < XB; ++bit) {
            int v = 1 << (bit % D); int x = bit < D ? v : 0, y = bit < D ? 0 : v;
            int vv[3] = { x, y, x ^ y };
            u64 r = 0; for (int c = 0; c < 3; ++c) r |= bc[c].reduce(ten(l[c], vv[c])) << (c * 3 * D);
            u64 z = 1ULL << bit; uint16_t e = tcomp(be.reduce(ten(K.q, x ^ y)));
            while (r) { int bb = 63 - __builtin_clzll(r); if (hm >> bb & 1) { r ^= pr[bb]; z ^= pz[bb]; e ^= pe[bb]; } else { hm |= 1ULL << bb; pr[bb] = r; pz[bb] = z; pe[bb] = e; break; } }
            if (!r && e) { k.mb[k.nm++] = e; sadd(mfull, e); }
        }
        for (int bb = 0; bb < 64; ++bb) if (hm >> bb & 1) k.piv[k.np++] = { bb, pr[bb], pz[bb], pe[bb] };
    }
    // Y columns: for (P, n) and bit i of (a, b): reduced R column and e column
    static u64 YR[8][3][16]; static uint16_t YE[8][3][16];
    for (int P = 1; P < 8; ++P) for (int n = 0; n < 3; ++n) for (int i = 0; i < 2 * D; ++i) {
        int v = 1 << (i % D); int a = i < D ? v : 0, bq = i < D ? 0 : v;
        u64 r = 0; for (int c = 0; c < 3; ++c) r |= bc[c].reduce(ycol(P, n, c, a, bq)) << (c * 3 * D);
        YR[P][n][i] = r; YE[P][n][i] = tcomp(be.reduce(n == 1 ? 0 : ten(P, a ^ bq)));
    }
    for (int P1 = 1; P1 < 8; ++P1) for (int n1 = 0; n1 < 3; ++n1)
    for (int P2 = 1; P2 < 8; ++P2) for (int n2 = 0; n2 < 3; ++n2) {
        if (!ALLU && (!nadm[P1][n1] || !nadm[P2][n2])) continue;
        // swapping Y1 and Y2 (with t1 <-> t2) maps the test to itself
        if (!NOSWAP && (P1 - 1) * 3 + n1 > (P2 - 1) * 3 + n2) continue;
        ++NSHAPES;
        struct KD { int m; int lead[64]; uint16_t ub[64]; uint16_t eb[64]; int nm; const uint16_t* mb; };
        static KD kd[126];
        Span16 full = mfull;
        for (size_t ki = 0; ki < KEYS.size(); ++ki) {
            const Key& K = KEYS[ki];
            int t1 = K.t & 1, t2 = K.t >> 1 & 1;
            const KX& k = kx[ki];
            u64 pr[64], pz[64]; uint16_t pe[64]; u64 hm = 0;
            for (int i = 0; i < k.np; ++i) { int bb = k.piv[i].bit; hm |= 1ULL << bb; pr[bb] = k.piv[i].r; pz[bb] = k.piv[i].z; pe[bb] = k.piv[i].e; }
            KD& d = kd[ki]; d.m = 0; d.nm = k.nm; d.mb = k.mb;
            for (int i = 0; i < UBITS; ++i) {
                int half = i / (2 * D), j = i % (2 * D);
                u64 r; uint16_t e;
                if (half == 0) { r = t1 ? YR[P1][n1][j] : 0; e = t1 ? YE[P1][n1][j] : 0; }
                else           { r = t2 ? YR[P2][n2][j] : 0; e = t2 ? YE[P2][n2][j] : 0; }
                u64 z = 1ULL << (XB + i);
                while (r) { int bb = 63 - __builtin_clzll(r); if (hm >> bb & 1) { r ^= pr[bb]; z ^= pz[bb]; e ^= pe[bb]; } else { hm |= 1ULL << bb; pr[bb] = r; pz[bb] = z; pe[bb] = e; break; } }
                if (!r) { d.lead[d.m] = i; d.ub[d.m] = (uint16_t)(z >> XB); d.eb[d.m] = e; ++d.m; sadd(full, e); }
            }
            if (CHECKU) {   // old elimination of all 6D columns for comparison
                const int ZB = 6 * D; int l[3] = { K.p, K.q, K.p ^ K.q };
                Basis kb; u64 qr[64], qz[64]; bool has[64] = { false };
                for (int bit = 0; bit < ZB; ++bit) {
                    int blk = bit / D, v = 1 << (bit % D);
                    int x = blk == 0 ? v : 0, y = blk == 1 ? v : 0;
                    int a1 = blk == 2 ? v : 0, b1 = blk == 3 ? v : 0, a2 = blk == 4 ? v : 0, b2 = blk == 5 ? v : 0;
                    int vv[3] = { x, y, x ^ y }; u64 r = 0;
                    for (int c = 0; c < 3; ++c) { u64 t = ten(l[c], vv[c]); if (t1) t ^= ycol(P1, n1, c, a1, b1); if (t2) t ^= ycol(P2, n2, c, a2, b2); r |= bc[c].reduce(t) << (c * 3 * D); }
                    u64 z = 1ULL << bit;
                    while (r) { int bb = 63 - __builtin_clzll(r); if (has[bb]) { r ^= qr[bb]; z ^= qz[bb]; } else { has[bb] = true; qr[bb] = r; qz[bb] = z; break; } }
                    if (!r) kb.add(z);
                }
                Basis u1, u2; int m1 = 0;
                for (int bb = 63; bb >= 2 * D; --bb) if (kb.v[bb]) { u1.add(kb.v[bb] >> (2 * D)); ++m1; }
                for (int i = 0; i < d.m; ++i) u2.add(d.ub[i]);
                Basis uu = u1; for (int i = 0; i < d.m; ++i) uu.add(d.ub[i]);
                if (m1 != d.m || uu.n != u1.n || u2.n != d.m) { ++NBADU; }
            }
        }
        if (!NOBR && full.n < tdim - SLACK) continue;
        ++NSHAPEFULL;
        // tabulate an upper bound for dim S(u): sum over the keys with u in U_kappa of [e != 0] + dim M_kappa
        ++CURSTAMP; TOUCHED.clear();
        const vector<uint8_t>& A1 = adm[P1][n1]; const vector<uint8_t>& A2 = adm[P2][n2];
        const uint16_t HM = (uint16_t)(H - 1);
        for (size_t ki = 0; ki < KEYS.size(); ++ki) {
            const KD& d = kd[ki];
            uint16_t u = 0, e = 0;
            long long cnt = 1LL << d.m;
            for (long long it = 0; it < cnt; ++it) {
                if (it) { int b = __builtin_ctzll(it); u ^= d.ub[b]; e ^= d.eb[b]; }
                if (!ALLU && !(A1[u & HM] && A2[u >> (2 * D)])) continue;
                if (STAMP[u] != CURSTAMP) { STAMP[u] = CURSTAMP; CNT[u] = 0; TOUCHED.push_back(u); }
                CNT[u] += (e ? 1 : 0) + d.nm;
            }
        }
        // exact S(u) where the bound reaches the target (or for the statistics with allu)
        auto exact = [&](int u) -> int {
            Span16 sp; memset(&sp, 0, sizeof sp);
            for (size_t ki = 0; ki < KEYS.size() && sp.n < tdim; ++ki) {
                const KD& d = kd[ki];
                uint16_t cur = (uint16_t)u, e = 0;
                for (int i = d.m - 1; i >= 0; --i) if (cur >> d.lead[i] & 1) { cur ^= d.ub[i]; e ^= d.eb[i]; }
                if (cur) continue;
                if (e) sadd(sp, e);
                for (int i = 0; i < d.nm; ++i) sadd(sp, d.mb[i]);
            }
            return sp.n;
        };
        // candidates
        for (int u : TOUCHED) {
            bool admu = A1[u & HM] && A2[u >> (2 * D)];
            if (!admu && !ALLU) continue;
            int sn;
            if (NOBR) sn = tdim;
            else if (CNT[u] < tdim - SLACK && !ALLU) { ++NCUT; continue; }
            else { ++NEXACT; sn = exact(u); }
            if (sn > best) { best = sn; if (SHOWBEST) printf("BEST %d P%d n%d P%d n%d u=%d a1=%d b1=%d a2=%d b2=%d\n", sn, P1, n1, P2, n2, u, u & (NQ - 1), (u >> D) & (NQ - 1), (u >> 2 * D) & (NQ - 1), (u >> 3 * D) & (NQ - 1)); }
            if (!admu) continue;
            if (sn < tdim - SLACK) continue;
            int a1 = u & (NQ - 1), b1 = (u >> D) & (NQ - 1), a2 = (u >> 2 * D) & (NQ - 1), b2 = (u >> 3 * D) & (NQ - 1);
            u64 y1 = yvec(P1, n1, a1, b1), y2 = yvec(P2, n2, a2, b2);
            if (VB.reduce(y1) == VB.reduce(y2)) continue;
            if (nB + 2 > FD[D]) continue;
            bool ok = true;
            for (size_t i = 0; i < QS.size() && ok; ++i) {
                Basis b = PB[i]; b.add(projV(y1, QS[i])); b.add(projV(y2, QS[i]));
                if (nB + 2 - b.n > FD[SDIM[QS[i]]]) ok = false;
            }
            if (!ok) continue;
            ++NBRPASS;
            if (out && LISTN > 0) {
                --LISTN;
                fprintf(out, "SURV rep=%lld cfg=", rep);
                for (int g = 0; g < 21; ++g) fprintf(out, "%s%d", g ? "," : "", (int)SMASK[cfg[g]]);
                fprintf(out, " Y1=(P%d,n%d,a%d,b%d) Y2=(P%d,n%d,a%d,b%d) tdim=%d\n", P1, n1, a1, b1, P2, n2, a2, b2, tdim);
            }
            ++HIST[tdim][tdim];
            return true;
        }
    }
    ++HIST[tdim][best];
    return false;
}


// ---------- verbatim port of the test of ../opus-14-3-h6-gleichheit/src/quot.cpp (option quottest) ----------
// Changes: name, argument type, no dump and no listing, own histogram QHIST.  Best span over all u.
struct QKeyData { vector<int> lead; vector<u64> upart, eimg; vector<u64> mimg; };
static long long QHIST[16][16];
static bool quot_test(const Cfg& cfg) {
    const long long N_CFG = 1, DUMP = -1; long long N_LISTED = 0; const int LISTN = 0; (void)N_LISTED;
    bool dump = (N_CFG - 1 == DUMP);
    if (dump) { printf("REP %lld cfg=", DUMP); for (int g = 0; g < 21; ++g) printf("%s%d", g ? "," : "", (int)SMASK[cfg[g]]); printf("\n"); }
    // colourwise bases of phi(B_c), phi_E(B^E), V-level basis of phi(B)
    Basis bc[3], be; vector<u64> vB;
    for (int c = 0; c < 3; ++c) for (int P = 1; P < 8; ++P) for (int x : SBAS[cfg[c * 7 + P - 1]]) {
        u64 t = ten(P, x); bc[c].add(t); be.add(t); vB.push_back(col(c, t)); }
    { Basis bb; vector<u64> red; for (u64 v : vB) if (bb.add(v)) red.push_back(v); vB = red; }
    int tdim = 3 * D - be.n;
    // full reduction helpers
    auto redc = [&](int c, u64 v) { return bc[c].reduce(v); };
    auto rede = [&](u64 v) { return be.reduce(v); };
    int best = 0;
    const int ZB = 6 * D;  // z = x | y<<D | a1<<2D | b1<<3D | a2<<4D | b2<<5D
    for (int P1 = 1; P1 < 8; ++P1) for (int n1 = 0; n1 < 3; ++n1)
    for (int P2 = 1; P2 < 8; ++P2) for (int n2 = 0; n2 < 3; ++n2) {
        int Ps[2] = { P1, P2 }, ns[2] = { n1, n2 };
        // linear maps on basis bits of z
        // Y colours and psi as functions of (a, b)
        auto ycol = [&](int k, int c, int a, int b) -> u64 {
            int n = ns[k], P = Ps[k];
            if (c == n) return 0;
            if (c == 0) return ten(P, a);
            if (c == 1) return ten(P, b);
            return ten(P, a ^ b); };
        auto ypsi = [&](int k, int a, int b) -> u64 { return ns[k] == 1 ? 0 : ten(Ps[k], a ^ b); };
        // per key: constraint matrix and e map
        vector<QKeyData> kd; kd.reserve(KEYS.size());
        Basis full;  // span of e(G_kappa) over all keys
        for (const Key& K : KEYS) {
            int l[3] = { K.p, K.q, K.p ^ K.q };
            int t1 = K.t & 1, t2 = K.t >> 1 & 1;
            vector<u64> Rc(ZB), Ec(ZB);
            for (int bit = 0; bit < ZB; ++bit) {
                int blk = bit / D, v = 1 << (bit % D);
                int x = blk == 0 ? v : 0, y = blk == 1 ? v : 0;
                int a1 = blk == 2 ? v : 0, b1 = blk == 3 ? v : 0, a2 = blk == 4 ? v : 0, b2 = blk == 5 ? v : 0;
                int vv[3] = { x, y, x ^ y };
                u64 r = 0;
                for (int c = 0; c < 3; ++c) {
                    u64 t = ten(l[c], vv[c]);
                    if (t1) t ^= ycol(0, c, a1, b1);
                    if (t2) t ^= ycol(1, c, a2, b2);
                    r |= redc(c, t) << (c * 3 * D);
                }
                Rc[bit] = r;
                u64 e = ten(K.q, x ^ y);
                if (t1) e ^= ypsi(0, a1, b1);
                if (t2) e ^= ypsi(1, a2, b2);
                Ec[bit] = rede(e);
            }
            // kernel of R: eliminate on augmented vectors (R | z)
            vector<pair<u64, u64>> rows;   // (R value, z)
            vector<u64> ker;
            {
                vector<pair<u64,u64>> piv(64, {0, 0}); vector<bool> has(64, false);
                for (int bit = 0; bit < ZB; ++bit) {
                    u64 r = Rc[bit], z = 1ULL << bit;
                    for (int b = 63; b >= 0; --b) if (r >> b & 1) { if (has[b]) { r ^= piv[b].first; z ^= piv[b].second; } else { has[b] = true; piv[b] = { r, z }; break; } }
                    if (!r) ker.push_back(z);
                }
            }
            // echelonize kernel by highest bit (u part is high)
            Basis kb; for (u64 z : ker) kb.add(z);
            // make fully reduced (not needed for correctness of membership test)
            QKeyData d;
            auto eof = [&](u64 z) { u64 e = 0; for (int b = 0; b < ZB; ++b) if (z >> b & 1) e ^= Ec[b]; return e; };
            for (int b = 63; b >= 0; --b) if (kb.v[b]) {
                u64 z = kb.v[b]; u64 e = eof(z);
                full.add(e);
                if (b >= 2 * D) { d.lead.push_back(b - 2 * D); d.upart.push_back(z >> (2 * D)); d.eimg.push_back(e); }
                else if (e) d.mimg.push_back(e);
            }
            kd.push_back(d);
        }
        
        if (!dump && !NOBR && full.n < tdim) continue;
        long long cbr = 0, cind = 0, call = 0;
        // loop over the Y rights u = (a1, b1, a2, b2)
        const int UB = 4 * D;
        for (u64 u = 0; u < (1ULL << UB); ++u) {
            int a1 = (int)(u & (NQ - 1)), b1 = (int)(u >> D & (NQ - 1)), a2 = (int)(u >> 2 * D & (NQ - 1)), b2 = (int)(u >> 3 * D & (NQ - 1));
            if (!NOBR) {
                Basis S;
                for (const QKeyData& d : kd) {
                    u64 cur = u, e = 0;
                    for (size_t i = 0; i < d.lead.size(); ++i) if (cur >> d.lead[i] & 1) { cur ^= d.upart[i]; e ^= d.eimg[i]; }
                    if (cur) continue;
                    if (e) S.add(e);
                    for (u64 m : d.mimg) S.add(m);
                    if (S.n == tdim) break;
                }
                if (S.n > best) best = S.n;
                if (S.n < tdim - SLACK) continue;
            }
            if (dump) ++cbr;
            // phi(V) and (LS)
            u64 y1 = 0, y2 = 0;
            for (int c = 0; c < 3; ++c) { y1 |= col(c, ycol(0, c, a1, b1)); y2 |= col(c, ycol(1, c, a2, b2)); }
            vector<u64> w = vB; w.push_back(y1); w.push_back(y2);
            if (rankof(w) != SB + 2) continue;      // [Y1], [Y2] independent modulo phi(B)
            if (dump) ++cind;
            if (!lemma_s(w, SB + 2)) continue;
            if (dump) { ++call; continue; }
            // survivor
            if (N_LISTED < LISTN) {
                ++N_LISTED;
                printf("SURV rep=%lld cfg=", N_CFG - 1);
                for (int g = 0; g < 21; ++g) printf("%s%d", g ? "," : "", (int)SMASK[cfg[g]]);
                printf(" Y1=(P%d,n%d,a%d,b%d) Y2=(P%d,n%d,a%d,b%d) tdim=%d\n", P1, n1, a1, b1, P2, n2, a2, b2, tdim);
            }
            ++QHIST[tdim][tdim];
            return true;
        }
        if (dump) printf("SHAPE %d %d %d %d br=%lld ind=%lld all=%lld\n", P1, n1, P2, n2, cbr, cind, call);
    }
    if (dump) exit(0);
    ++QHIST[tdim][best];
    return false;
}


// ---------- enumeration in GL(Qbar)-normal form ----------
static vector<vector<int>> ALLOWED;   // ALLOWED[k]: slot choices when the span is <e_0..e_{k-1}>; with new dimension count
static vector<vector<int>> NEWDIM;
static set<Cfg> ORBITS;
static long long RAW = 0;
static Cfg CUR;
static long long NODES = 0; static double MAXSEC = 0; static bool STOP = false;
#include <ctime>
static void dfs(int g, int k, int sumdim, const Basis& cur, uint32_t used) {
    if (STOP) return;
    if ((++NODES & 0xffff) == 0 && MAXSEC > 0 && (double)clock() / CLOCKS_PER_SEC > MAXSEC) STOP = true;
    if (sumdim > SMAX || cur.n > SB || sumdim - cur.n > EXTRA) return;
    if (D - k > SMAX - sumdim) return;
    if (g == 21) {
        if (k != D || cur.n != SB) return;
        ++RAW;
        if ((RAW & ((1 << 20) - 1)) == 0) fprintf(stderr, "normalforms=%lld orbits=%zu\n", RAW, ORBITS.size());
        ORBITS.insert(canon(CUR));
        return;
    }
    for (size_t i = 0; i < ALLOWED[k].size(); ++i) {
        int s = ALLOWED[k][i], t = NEWDIM[k][i];
        if (sumdim + SDIM[s] > SMAX) continue;
        if (DISJ && (SMASK[s] & used & ~1u)) continue;
        CUR[g] = (uint8_t)s;
        if (s == 0) { dfs(g + 1, k, sumdim, cur, used); continue; }
        int c = g / 7, P = g % 7 + 1;
        Basis nb = cur; vector<u64> red;
        for (int x : SBAS[s]) nb.add(col(c, ten(P, x)));
        if (nb.n > SB) continue;
        for (int b = 63; b >= 0; --b) if (nb.v[b]) red.push_back(nb.v[b]);
        if (!lemma_s(red, nb.n)) continue;
        dfs(g + 1, k + t, sumdim + SDIM[s], nb, used | SMASK[s]);
    }
    CUR[g] = 0;
}
static void make_allowed() {
    ALLOWED.assign(D + 1, {}); NEWDIM.assign(D + 1, {});
    for (int k = 0; k <= D; ++k) {
        uint32_t C = 0; for (int x = 0; x < (1 << k); ++x) C |= 1u << x;   // <e_0..e_{k-1}> = vectors < 2^k
        for (size_t s = 0; s < SMASK.size(); ++s) {
            uint32_t m = SMASK[s];
            if ((m & ~C) == 0) { ALLOWED[k].push_back((int)s); NEWDIM[k].push_back(0); continue; }
            int inter = 0; for (int x = 0; x < NQ; ++x) if ((m >> x & 1) && (C >> x & 1)) ++inter;
            int di = 0; while ((1 << di) < inter) ++di;
            int t = SDIM[s] - di;
            if (k + t > D) continue;
            uint32_t top = 0; for (int x = 0; x < (1 << (k + t)); ++x) top |= 1u << x;
            if (m & ~top) continue;
            bool ok = true; for (int i = k; i < k + t; ++i) if (!(m >> (1 << i) & 1)) ok = false;
            if (!ok) continue;
            ALLOWED[k].push_back((int)s); NEWDIM[k].push_back(t);
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: slot d extra [disj] [nobr] [slack=k] [part=i/n] [list=N] [enum]\n"); return 2; }
    D = atoi(argv[1]); EXTRA = atoi(argv[2]);
    for (int i = 3; i < argc; ++i) {
        string a = argv[i];
        if (a == "disj") DISJ = true; else if (a == "allu") ALLU = true; else if (a == "showbest") SHOWBEST = true; else if (a == "noswap") NOSWAP = true; else if (a == "checku") CHECKU = true; else if (a == "quottest") QUOTTEST = true; else if (a == "nobr") NOBR = true; else if (a == "enum") ENUMONLY = true;
        else if (a.rfind("canoncheck=", 0) == 0) CANONCHECK = atoi(a.c_str() + 11);
        else if (a.rfind("in=", 0) == 0) INFILE = a.substr(3);
        else if (a.rfind("out=", 0) == 0) OUTFILE = a.substr(4);
        else if (a.rfind("maxsec=", 0) == 0) MAXSEC = atof(a.c_str() + 7);
        else if (a.rfind("slack=", 0) == 0) SLACK = atoi(a.c_str() + 6);
        else if (a.rfind("list=", 0) == 0) LISTN = atoi(a.c_str() + 5);
        else if (a.rfind("part=", 0) == 0) sscanf(a.c_str() + 5, "%d/%d", &PART_I, &PART_N);
        else { fprintf(stderr, "bad argument %s\n", a.c_str()); return 2; }
    }
    if (D < 1 || D > 4) { fprintf(stderr, "d must be 1..4\n"); return 2; }
    for (int j = 1; j <= 11; ++j) FJ[j] = 2 * j - 1;
    FJ[12] = 22; FJ[13] = 24; FJ[14] = 27;
    J = 14 - D; SB = 25 - FJ[J]; SMAX = SB + EXTRA;
    for (int k = 0; k <= D; ++k) FD[k] = FJ[J + k] - FJ[J];
    NQ = 1 << D;
    make_subspaces(); make_gla(); make_allowed();
    for (size_t s = 1; s + 1 < SMASK.size(); ++s) QS.push_back((int)s);
    for (int p = 1; p < 8; ++p) for (int q = 1; q < 8; ++q) if (p != q) for (int t = 1; t < 4; ++t) KEYS.push_back({ p, q, t });
    Basis b0; CUR.fill(0);
    if (!INFILE.empty()) {
        // read representatives (member masks of the 21 slot spaces, one configuration per line)
        FILE* f = fopen(INFILE.c_str(), "r"); if (!f) { fprintf(stderr, "cannot read %s\n", INFILE.c_str()); return 2; }
        char buf[512];
        while (fgets(buf, sizeof buf, f)) {
            Cfg c; char* q = buf; bool ok = true;
            for (int g = 0; g < 21; ++g) { long m = strtol(q, &q, 10); if (m < 0 || m >= (1L << NQ) || MASK2IDX[m] < 0) ok = false; else c[g] = (uint8_t)MASK2IDX[m]; if (*q == ',') ++q; }
            if (!ok) { fprintf(stderr, "bad line in %s\n", INFILE.c_str()); return 2; }
            ORBITS.insert(c);
        }
        fclose(f);
    } else dfs(0, 0, 0, b0, 1u);
    if (!OUTFILE.empty()) {
        FILE* f = fopen(OUTFILE.c_str(), "w");
        for (const Cfg& c : ORBITS) { for (int g = 0; g < 21; ++g) fprintf(f, "%s%u", g ? "," : "", SMASK[c[g]]); fprintf(f, "\n"); }
        fclose(f);
    }
    long long nrep = 0, nsurv = 0;
    if (CANONCHECK > 0) {
        // every representative is its own canonical form, and random images under GL(A) x GL(Qbar)
        // have the same canonical form (pseudo-random, fixed seed)
        u64 seed = 12345; auto rnd = [&]() { seed = seed * 6364136223846793005ULL + 1442695040888963407ULL; return (int)(seed >> 33); };
        long long bad = 0, tried = 0;
        for (const Cfg& c : ORBITS) {
            if (canon(c) != c) ++bad;
            for (int it = 0; it < CANONCHECK; ++it) {
                const auto& a = GLA[rnd() % GLA.size()];
                int M[4]; int img[16];
                for (;;) { for (int i = 0; i < D; ++i) M[i] = rnd() % NQ; Basis b; int r = 0; for (int i = 0; i < D; ++i) r += b.add(M[i]); if (r == D) break; }
                for (int x = 0; x < NQ; ++x) { int v = 0; for (int i = 0; i < D; ++i) if (x >> i & 1) v ^= M[i]; img[x] = v; }
                Cfg o;
                for (int col_ = 0; col_ < 3; ++col_) for (int P = 1; P < 8; ++P) {
                    uint32_t m = SMASK[c[col_ * 7 + P - 1]], nm = 0;
                    for (int x = 0; x < NQ; ++x) if (m >> x & 1) nm |= 1u << img[x];
                    o[col_ * 7 + a[P] - 1] = (uint8_t)MASK2IDX[nm];
                }
                ++tried; if (canon(o) != c) ++bad;
            }
        }
        printf("canoncheck reps=%zu images=%lld bad=%lld\n", ORBITS.size(), tried, bad);
        return 0;
    }
    for (const Cfg& c : ORBITS) {
        long long rep = nrep++;
        if (ENUMONLY) { if (LISTN > 0) { printf("REPCFG %lld ", rep); for (int g = 0; g < 21; ++g) printf("%s%d", g ? "," : "", (int)SMASK[c[g]]); printf("\n"); } continue; }
        if (rep % PART_N != PART_I) continue;
        if (QUOTTEST ? quot_test(c) : test_config(c, rep, stdout)) ++nsurv;
    }
    if (ENUMONLY) LISTN = 0;
    printf("d=%d j=%d sB=%d smax=%d disj=%d br=%d slack=%d part=%d/%d normalforms=%lld reps=%lld survivors=%lld\n",
           D, J, SB, SMAX, DISJ ? 1 : 0, NOBR ? 0 : 1, SLACK, PART_I, PART_N, RAW, nrep, nsurv);
    printf("nodes=%lld stopped=%d exact=%lld cut=%lld\n", NODES, STOP ? 1 : 0, NEXACT, NCUT);
    if (CHECKU) printf("checku bad=%lld\n", NBADU);
    printf("shapes=%lld shapes_fullspan=%lld brpass=%lld\n", NSHAPES, NSHAPEFULL, NBRPASS);
    if (QUOTTEST) for (int t = 0; t < 16; ++t) for (int b = 0; b < 16; ++b) if (QHIST[t][b]) printf("H tdim=%d best=%d count=%lld\n", t, b, QHIST[t][b]);
    if (!NOBR && !ENUMONLY && SLACK == 0 && !QUOTTEST)
        for (int t = 0; t < 16; ++t) for (int b = 0; b < 16; ++b) if (HIST[t][b]) printf("H tdim=%d best=%d count=%lld\n", t, b, HIST[t][b]);
    return 0;
}
