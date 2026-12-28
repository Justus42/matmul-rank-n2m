// quot.cpp -- Brent test modulo X_in for the cases with equality in Lemma S
// (report opus-14-3-h6-gleichheit, section 3).
//
// Setting (u = 0, rho' = 1, profile 14.3): A = F_2^3, X = F_2^14, X_in of dimension j with
// V cap (A (x) X_in)^3 = B_in (equality in Lemma S).  Qbar = X / X_in has dimension d = 14 - j.
// phi: V -> (A (x) Qbar)^3 is the quotient map, phi_E: E -> A (x) Qbar.
//
// Unknowns:
//   slot spaces S[c][P] (subspaces of Qbar) with phi(B_c) = sum_P P (x) S[c][P],
//     dim phi(B) = sB = 25 - f_j, sum of dim S <= smax (sB in Fall I, sB + 1 if Fall II allowed),
//     sum of all S = Qbar (pure width);
//   two Y references (point P_k, null colour n_k, rights a_k, b_k in Qbar);
//   actives with key (p, q, t), rights x, y in Qbar, satisfying (L) modulo X_in.
// Conditions:
//   (LS)  for every subspace Q' of Qbar: dim(phi(V) cap (A (x) Q')^3) <= f_{j + dim Q'} - f_j,
//         phi(V) = phi(B) + <phi(Y_1), phi(Y_2)>; dim phi(V) = sB + 2.
//   (BR)  relaxation of Satz 1 of opus-14-3-h6-saettigt: the images ebar = q (x) (x + y) + sum_k t_k psi(Y_k)
//         of all solutions of (L), over all keys, span (A (x) Qbar) / phi_E(B^E).
// A slot configuration survives if some Y shape and some Y rights satisfy (LS) and (BR).
//
// usage: quot d smax_extra [nols] [nobr] [noqsym] [list=N] [part=i/n]
//   d           dimension of Qbar (1..4), j = 14 - d
//   smax_extra  0: Fall I only (sum dim S = sB), 1: also Fall II (sum dim S <= sB + 1)
//   nols        drop (LS) on the Y part (falsified condition)
//   nobr        do not test (BR), count configurations with an admissible Y (control)
//   noqsym      do not use GL(Qbar) in the orbit reduction (control)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
typedef uint64_t u64;

static int D, NQ, J, SB, SMAX;
static int FJ[15];
static int FD[6];             // FD[k] = f_{j+k} - f_j
static bool NOLS = false, NOBR = false, NOQSYM = false, ENUMONLY = false;
static int LISTN = 5, PART_I = 0, PART_N = 1;

// ---------- small linear algebra over F2 ----------
struct Basis {               // xor basis keyed by highest bit
    u64 v[64]; int n = 0; u64 piv = 0;
    Basis() { memset(v, 0, sizeof v); }
    u64 reduce(u64 x) const {   // reduces every pivot bit (result independent of insertion order)
        u64 m = piv;
        while (m) { int b = 63 - __builtin_clzll(m); m &= ~(1ULL << b); if (x >> b & 1) x ^= v[b]; }
        return x; }
    bool add(u64 x) {
        while (x) { int b = 63 - __builtin_clzll(x); if (!v[b]) { v[b] = x; piv |= 1ULL << b; ++n; return true; } x ^= v[b]; }
        return false; }
};
static int rankof(const vector<u64>& w) { Basis b; for (u64 x : w) b.add(x); return b.n; }

// ---------- Qbar subspaces ----------
static vector<uint32_t> SMASK;    // set of vectors of each subspace (bit x set iff x in subspace)
static vector<int> SDIM;
static vector<vector<int>> SBAS;
static vector<vector<int>> PJ;    // for subspace Q': PJ[idx][x] = coordinates of x in Qbar/Q'
static int idx_of_mask(uint32_t m) { for (size_t i = 0; i < SMASK.size(); ++i) if (SMASK[i] == m) return (int)i; return -1; }
static void make_subspaces() {
    // enumerate subspaces by closing spans of subsets of vectors
    vector<uint32_t> found;
    found.push_back(1u);  // {0}
    for (size_t i = 0; i < found.size(); ++i) {
        for (int x = 1; x < NQ; ++x) {
            if (found[i] >> x & 1) continue;
            uint32_t m = found[i];
            for (int y = 0; y < NQ; ++y) if (found[i] >> y & 1) m |= 1u << (y ^ x);
            if (find(found.begin(), found.end(), m) == found.end()) found.push_back(m);
        }
    }
    sort(found.begin(), found.end(), [](uint32_t a, uint32_t b) {
        int da = __builtin_popcount(a), db = __builtin_popcount(b);
        return da != db ? da < db : a < b; });
    SMASK = found;
    for (uint32_t m : SMASK) {
        int dd = 0; while ((1 << dd) < __builtin_popcount(m)) ++dd;
        SDIM.push_back(dd);
        vector<int> bas; uint32_t span = 1;
        for (int x = 1; x < NQ; ++x) if ((m >> x & 1) && !(span >> x & 1)) {
            bas.push_back(x); uint32_t s2 = span; for (int y = 0; y < NQ; ++y) if (span >> y & 1) s2 |= 1u << (y ^ x); span = s2; }
        SBAS.push_back(bas);
        // annihilator functionals
        vector<int> lam;
        for (int l = 1; l < NQ; ++l) {
            bool ok = true; for (int x : bas) if (__builtin_popcount(l & x) & 1) { ok = false; break; }
            if (!ok) continue;
            // independent of lam so far?
            vector<u64> t; for (int z : lam) t.push_back(z); t.push_back(l);
            if (rankof(t) == (int)t.size()) lam.push_back(l);
        }
        vector<int> pj(NQ);
        for (int x = 0; x < NQ; ++x) { int o = 0; for (size_t i = 0; i < lam.size(); ++i) if (__builtin_popcount(lam[i] & x) & 1) o |= 1 << i; pj[x] = o; }
        PJ.push_back(pj);
    }
}

// ---------- tensors ----------
// A (x) Qbar: 3d bits, coordinate i of A in block i.  V level: colour c in block c of 3d bits.
static inline u64 ten(int P, int x) { u64 r = 0; for (int i = 0; i < 3; ++i) if (P >> i & 1) r |= (u64)x << (i * D); return r; }
static inline u64 col(int c, u64 t) { return t << (c * 3 * D); }
// projection of a V-level vector to (A (x) Qbar/Q')^3
static inline u64 projV(u64 v, int qi) {
    int dq = D - SDIM[qi]; u64 o = 0; const vector<int>& pj = PJ[qi];
    for (int b = 0; b < 9; ++b) { int x = (int)(v >> (b * D)) & (NQ - 1); o |= (u64)pj[x] << (b * dq); }
    return o;
}
// (LS): for all proper nonzero Q', dim(W cap (A (x) Q')^3) <= FD[dim Q']; also dim W <= FD[D]
static bool lemma_s(const vector<u64>& w, int dimw, int line1 = 0) {
    if (dimw > FD[D]) return false;
    for (size_t qi = 1; qi + 1 < SMASK.size(); ++qi) {
        vector<u64> p; p.reserve(w.size());
        for (u64 x : w) p.push_back(projV(x, (int)qi));
        int lim = FD[SDIM[qi]];
        if (line1 && SDIM[qi] == 1) lim = 1;
        if (dimw - rankof(p) > lim) return false;
    }
    return true;
}

// ---------- GL actions ----------
static vector<vector<int>> GLA;   // permutations of points 1..7 (index 0 unused, maps 0->0)
static vector<vector<int>> GLQ;   // permutations of subspace indices
static void make_groups() {
    for (int m = 0; m < (1 << 9); ++m) {
        int c[3] = { m & 7, (m >> 3) & 7, (m >> 6) & 7 };  // images of e0,e1,e2
        vector<int> img(8, 0); bool ok = true; int seen = 1;
        for (int P = 1; P < 8; ++P) { int r = 0; for (int i = 0; i < 3; ++i) if (P >> i & 1) r ^= c[i]; img[P] = r; if (!r || (seen >> r & 1)) ok = false; seen |= 1 << r; }
        if (ok) GLA.push_back(img);
    }
    if (NOQSYM || D > 3) { vector<int> id(SMASK.size()); for (size_t i = 0; i < id.size(); ++i) id[i] = (int)i; GLQ.push_back(id); return; }
    int tot = 1 << (D * D);
    for (int m = 0; m < tot; ++m) {
        vector<int> cimg(D); for (int i = 0; i < D; ++i) cimg[i] = (m >> (i * D)) & (NQ - 1);
        vector<int> img(NQ, 0); bool ok = true; uint32_t seen = 1;
        for (int x = 1; x < NQ; ++x) { int r = 0; for (int i = 0; i < D; ++i) if (x >> i & 1) r ^= cimg[i]; img[x] = r; if (!r || (seen >> r & 1)) ok = false; seen |= 1u << r; }
        if (!ok) continue;
        vector<int> sp(SMASK.size());
        for (size_t s = 0; s < SMASK.size(); ++s) { uint32_t mm = 0; for (int x = 0; x < NQ; ++x) if (SMASK[s] >> x & 1) mm |= 1u << img[x]; sp[s] = idx_of_mask(mm); }
        GLQ.push_back(sp);
    }
}
static bool is_rep(const int* cfg) {
    int img[21];
    for (const auto& q : GLQ) for (const auto& a : GLA) {
        for (int c = 0; c < 3; ++c) for (int P = 1; P < 8; ++P) img[c * 7 + a[P] - 1] = q[cfg[c * 7 + P - 1]];
        for (int g = 0; g < 21; ++g) { if (img[g] < cfg[g]) return false; if (img[g] > cfg[g]) break; }
    }
    return true;
}

// ---------- the test for one slot configuration ----------
struct Key { int p, q, t; };
static vector<Key> KEYS;
struct KeyData { vector<int> lead; vector<u64> upart, eimg; vector<u64> mimg; };

static long long N_CFG = 0, N_SURV = 0, N_LISTED = 0;

static long long DUMP = -1;
static int SLACK = 0;
static long long FULLPASS = 0, SHAPES = 0;
static int LINE1 = 0;   // line1: slot spaces meet every point of Qbar at most once (reduction to j + 1, section 4)   // shapes whose span over all keys and all u reaches tdim            // slack=k: accept span dimension tdim - k (falsified condition)
static long long HIST[16][16];   // HIST[tdim][best span dimension] over the tested configurations   // dump=K: count, for rep K, the (shape, u) passing each test
static bool test_config(const int* cfg) {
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
        vector<KeyData> kd; kd.reserve(KEYS.size());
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
            KeyData d;
            auto eof = [&](u64 z) { u64 e = 0; for (int b = 0; b < ZB; ++b) if (z >> b & 1) e ^= Ec[b]; return e; };
            for (int b = 63; b >= 0; --b) if (kb.v[b]) {
                u64 z = kb.v[b]; u64 e = eof(z);
                full.add(e);
                if (b >= 2 * D) { d.lead.push_back(b - 2 * D); d.upart.push_back(z >> (2 * D)); d.eimg.push_back(e); }
                else if (e) d.mimg.push_back(e);
            }
            kd.push_back(d);
        }
        ++SHAPES; if (full.n >= tdim) ++FULLPASS;
        if (!dump && !NOBR && full.n < tdim) continue;
        long long cbr = 0, cind = 0, call = 0;
        // loop over the Y rights u = (a1, b1, a2, b2)
        const int UB = 4 * D;
        for (u64 u = 0; u < (1ULL << UB); ++u) {
            int a1 = (int)(u & (NQ - 1)), b1 = (int)(u >> D & (NQ - 1)), a2 = (int)(u >> 2 * D & (NQ - 1)), b2 = (int)(u >> 3 * D & (NQ - 1));
            if (!NOBR) {
                Basis S;
                for (const KeyData& d : kd) {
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
            if (!NOLS && !lemma_s(w, SB + 2)) continue;
            if (dump) { ++call; continue; }
            // survivor
            if (N_LISTED < LISTN) {
                ++N_LISTED;
                printf("SURV rep=%lld cfg=", N_CFG - 1);
                for (int g = 0; g < 21; ++g) printf("%s%d", g ? "," : "", (int)SMASK[cfg[g]]);
                printf(" Y1=(P%d,n%d,a%d,b%d) Y2=(P%d,n%d,a%d,b%d) tdim=%d\n", P1, n1, a1, b1, P2, n2, a2, b2, tdim);
            }
            ++HIST[tdim][tdim];
            return true;
        }
        if (dump) printf("SHAPE %d %d %d %d br=%lld ind=%lld all=%lld\n", P1, n1, P2, n2, cbr, cind, call);
    }
    if (dump) exit(0);
    ++HIST[tdim][best];
    return false;
}

// ---------- enumeration of slot configurations ----------
static int CFG[21];
static long long RAW = 0;
static void dfs(int g, int sumdim, vector<u64>& vb, Basis cur) {
    if (sumdim > SMAX) return;
    if (cur.n > SB) return;
    if (sumdim - cur.n > SMAX - SB) return;
    if (g == 21) {
        if (cur.n != SB) return;
        uint32_t span = 0; for (int i = 0; i < 21; ++i) span |= SMASK[CFG[i]];
        // pure width: sum of slot spaces = Qbar
        vector<u64> sv; for (int x = 0; x < NQ; ++x) if (span >> x & 1) sv.push_back(x);
        if (rankof(sv) != D) return;
        ++RAW; if ((RAW & ((1 << 22) - 1)) == 0) { fprintf(stderr, "raw=%lld reps=%lld\n", RAW, N_CFG); }
        if (!is_rep(CFG)) return;
        ++N_CFG;
        if (ENUMONLY && LISTN >= 1000) { printf("REPCFG %lld ", N_CFG - 1); for (int g = 0; g < 21; ++g) printf("%s%d", g ? "," : "", (int)SMASK[CFG[g]]); printf("\n"); }
        if ((N_CFG - 1) % PART_N != PART_I || ENUMONLY) return;
        if (test_config(CFG)) ++N_SURV;
        return;
    }
    for (size_t s = 0; s < SMASK.size(); ++s) {
        if (sumdim + SDIM[s] > SMAX) continue;
        CFG[g] = (int)s;
        if (s == 0) { dfs(g + 1, sumdim, vb, cur); continue; }
        int c = g / 7, P = g % 7 + 1;
        Basis nb = cur; vector<u64> nv = vb;
        for (int x : SBAS[s]) { u64 v = col(c, ten(P, x)); nv.push_back(v); nb.add(v); }
        if (nb.n > SB) continue;
        // (LS) on phi(B) alone is monotone
        { Basis b2; vector<u64> red; for (u64 v : nv) if (b2.add(v)) red.push_back(v);
          if (!lemma_s(red, b2.n, LINE1)) continue; }
        dfs(g + 1, sumdim + SDIM[s], nv, nb);
    }
    CFG[g] = 0;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: quot d smax_extra [nols] [nobr] [noqsym] [list=N] [part=i/n]\n"); return 2; }
    D = atoi(argv[1]); int extra = atoi(argv[2]);
    for (int i = 3; i < argc; ++i) {
        string a = argv[i];
        if (a == "line1") LINE1 = 1; else if (a == "enum") ENUMONLY = true; else if (a == "nols") NOLS = true; else if (a == "nobr") NOBR = true; else if (a == "noqsym") NOQSYM = true;
        else if (a.rfind("dump=", 0) == 0) DUMP = atoll(a.c_str() + 5);
        else if (a.rfind("slack=", 0) == 0) SLACK = atoi(a.c_str() + 6);
        else if (a.rfind("list=", 0) == 0) LISTN = atoi(a.c_str() + 5);
        else if (a.rfind("part=", 0) == 0) sscanf(a.c_str() + 5, "%d/%d", &PART_I, &PART_N);
        else { fprintf(stderr, "bad argument %s\n", a.c_str()); return 2; }
    }
    if (D < 1 || D > 4) { fprintf(stderr, "d must be 1..4\n"); return 2; }
    for (int j = 1; j <= 11; ++j) FJ[j] = 2 * j - 1;
    FJ[12] = 22; FJ[13] = 24; FJ[14] = 27;
    J = 14 - D; SB = 25 - FJ[J]; SMAX = SB + extra;
    for (int k = 0; k <= D; ++k) FD[k] = FJ[J + k] - FJ[J];
    NQ = 1 << D;
    make_subspaces(); make_groups();
    for (int p = 1; p < 8; ++p) for (int q = 1; q < 8; ++q) if (p != q) for (int t = 1; t < 4; ++t) KEYS.push_back({ p, q, t });
    vector<u64> vb; Basis b0;
    dfs(0, 0, vb, b0);
    printf("line1=%d ", LINE1);
    printf("d=%d j=%d sB=%d smax=%d ls=%d br=%d qsym=%d part=%d/%d raw=%lld reps=%lld survivors=%lld\n",
           D, J, SB, SMAX, NOLS ? 0 : 1, NOBR ? 0 : 1, NOQSYM ? 0 : 1, PART_I, PART_N, RAW, N_CFG, N_SURV);
    printf("shapes=%lld fullspan_pass=%lld\n", SHAPES, FULLPASS);
    if (!NOBR && !ENUMONLY && SLACK == 0)
        for (int t = 0; t < 16; ++t) for (int b = 0; b < 16; ++b) if (HIST[t][b]) printf("H tdim=%d best=%d count=%lld\n", t, b, HIST[t][b]);
    return 0;
}
