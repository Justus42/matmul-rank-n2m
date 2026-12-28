// Report opus-14-3-h6-rho-eins-rest: search over column configurations modulo a subspace W.
// Setting: u = 0, rho' = 1, point relation in colour 0, any kappa0 <= N, saturated or not.
// Columns live in A/W (A = F2^3).  W = 0: the relation lies in Im T (case r = 0);
// W = <v>: case r = 1;  W = plane: case r = 2 (see the report, Lemma Z).
// Points of A are 1..7, a subspace is an 8-bit mask of its elements (bit 0 = zero vector).
// Every span below is a subspace of A containing W ("tilde U"); its dimension over W is
// dim U - dim W.  A type is (p, q, c, c') with colour-0 point p, colour-1 point q,
// colour-2 point p^q, column c (a coset representative mod W) and colour-0 column
// c' = c + s*p mod W.  Its line form n has kernel <p, q>.
// Conditions (all derived in the report; none uses a budget or saturation):
//  (DI) every group of every colour: the tensors c (x) n of its members together with
//       W (x) Q^perp span (U~) (x) Q^perp, i.e. rank = 2 dim U~ (Lemma T');
//  (R') |W \ 0| + #{p not in W : some type at p has c != 0 mod W} >= relmin;
//  (K)  member capacity: sum_Q 2 dim_W U1_Q <= N, sum_R 2 dim_W U2_R <= N,
//       sum_p 2 dim_W U0_p + (relation points still needed outside the U0 != W points) <= N.
// For fixed spans the conditions are monotone in the type set (Lemma M), so the maximal
// type set is tested and only exact span assignments are kept.
// Usage: gensearch W N relmin [part=i/m] [budget=B] [total=T] [list=K] [orbit=idx]
// (total: sum dim U0/W + sum dim U1/W + sum dim U2/W <= T)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <array>
#include <algorithm>
#include <string>
#include <functional>
using namespace std;

static int SUBS[16], NSUB = 0, DIMM[256], IDX[256];
static int W, DW, REP[8], NF[8][8];
static int QB[8][2];            // basis of Q^perp
static vector<int> WT[8];       // W (x) Q^perp tensors
static vector<int> SUBW;        // subspaces containing W
static int N = 12, RELMIN = 6, BUDGET = 1000, TOTAL = 1000, D0STAR = 0, LISTMAX = 50;
static int FREE;                // |W \ 0|
static vector<array<int,3>> GL; // matrices as images of e0,e1,e2

static int dot(int a, int b) { return __builtin_popcount(a & b) & 1; }
static int spanadd(int m, int v) {
    if (m >> v & 1) return m;
    int r = m;
    for (int x = 0; x < 8; x++) if (m >> x & 1) r |= 1 << (x ^ v);
    return r;
}
static int tensor(int c, int n) { int t = 0; for (int a = 0; a < 3; a++) if (c >> a & 1) t |= n << (3 * a); return t; }
static int applyM(const array<int,3>& M, int v) { int w = 0; for (int a = 0; a < 3; a++) if (v >> a & 1) w ^= M[a]; return w; }
static int applyS(const array<int,3>& M, int m) { int r = 0; for (int x = 0; x < 8; x++) if (m >> x & 1) r |= 1 << applyM(M, x); return r; }

struct Rank {
    int piv[9]; int r;
    void init() { memset(piv, 0, sizeof piv); r = 0; }
    void add(int v) {
        for (int h = 8; h >= 0 && v; h--) if (v >> h & 1) { if (piv[h]) v ^= piv[h]; else { piv[h] = v; r++; return; } }
    }
};

// DI for a group with point Q, assigned span U (contains W), members (c, n)
static bool di_ok(int Q, int U, const int* cs, const int* ns, int m) {
    int sp = W;
    for (int i = 0; i < m; i++) if (REP[cs[i]]) sp = spanadd(sp, cs[i]);
    if (sp != U) return false;
    if (U == W) return true;
    Rank R; R.init();
    for (int t : WT[Q]) R.add(t);
    for (int i = 0; i < m; i++) if (REP[cs[i]]) R.add(tensor(cs[i], ns[i]));
    return R.r == 2 * DIMM[U];
}

// types at (p, q) given spans; output pairs (c, c')
static int types_at(int p, int q, int U1q, int U2r, int U0p, int* oc, int* ocp) {
    int k = 0;
    for (int c = 0; c < 8; c++) {
        if (REP[c] != c) continue;
        if (!(U1q >> c & 1) || !(U2r >> c & 1)) continue;
        int last = -1;
        for (int s = 0; s < 2; s++) {
            int cp = REP[c ^ (s ? p : 0)];
            if (cp == last) continue;
            last = cp;
            if (!(U0p >> cp & 1)) continue;
            if (c == 0 && cp == 0) continue;
            oc[k] = c; ocp[k] = cp; k++;
        }
    }
    return k;
}

static long long ONLY = -1;
static long long st_live = 0, st_f1 = 0, st_f0 = 0, st_orbits = 0, st_U1 = 0, st_leaves = 0, st_di = 0, st_surv = 0;
static int maxrel = 0;
static int U0[8], U1[8], U2[8];
static vector<int> cand1[8];
static vector<int> cand2[8];
static map<long long, vector<int>> memo2;
static int MAX1[8], MAX2[8];
static vector<int> cand2opt[8];

static int dq(int U) { return DIMM[U] - DW; }

static void leaf() {
    st_leaves++;
    // full type list
    static int tp[400], tq[400], tc[400], tcp[400]; int nt = 0;
    int oc[16], ocp[16];
    for (int p = 1; p < 8; p++) for (int q = 1; q < 8; q++) if (q != p) {
        int k = types_at(p, q, U1[q], U2[p ^ q], U0[p], oc, ocp);
        for (int i = 0; i < k; i++) { tp[nt] = p; tq[nt] = q; tc[nt] = oc[i]; tcp[nt] = ocp[i]; nt++; }
    }
    int cs[400], ns[400], m;
    for (int Q = 1; Q < 8; Q++) {
        m = 0;
        for (int i = 0; i < nt; i++) if (tq[i] == Q) { cs[m] = tc[i]; ns[m] = NF[tp[i]][tq[i]]; m++; }
        if (!di_ok(Q, U1[Q], cs, ns, m)) { st_f1++; return; }
    }
    for (int P = 1; P < 8; P++) {
        m = 0;
        for (int i = 0; i < nt; i++) if (tp[i] == P) { cs[m] = tcp[i]; ns[m] = NF[tp[i]][tq[i]]; m++; }
        if (!di_ok(P, U0[P], cs, ns, m)) { st_f0++; return; }
    }
    st_di++;
    int relset = 0;
    for (int i = 0; i < nt; i++) if (tc[i] && !(W >> tp[i] & 1)) relset |= 1 << tp[i];
    int nrel = __builtin_popcount(relset);
    int need = RELMIN - FREE;
    int spec = 0, s0 = 0;
    for (int p = 1; p < 8; p++) { s0 += 2 * dq(U0[p]); if (U0[p] != W && (relset >> p & 1)) spec++; }
    int k0 = s0 + max(0, need - spec);
    if (k0 <= N) maxrel = max(maxrel, FREE + nrel);
    if (nrel < need || k0 > N) return;
    st_surv++;
    if (st_surv <= LISTMAX) {
        printf("S U0=");
        for (int p = 1; p < 8; p++) printf("%d%s", U0[p], p < 7 ? "," : "");
        printf(" U1=");
        for (int p = 1; p < 8; p++) printf("%d%s", U1[p], p < 7 ? "," : "");
        printf(" U2=");
        for (int p = 1; p < 8; p++) printf("%d%s", U2[p], p < 7 ? "," : "");
        printf(" T=");
        for (int i = 0; i < nt; i++) printf("%d.%d.%d.%d%s", tp[i], tq[i], tc[i], tcp[i], i + 1 < nt ? ";" : "");
        printf("\n");
    }
}

// Interleaved search: step K fixes U1[K] and then U2[K].  After each step every group whose
// own span is fixed is tested with the fixed spans of the other colour where known and the
// upper bounds MAX1/MAX2 elsewhere.  Types only get fewer when more spans are fixed and DI
// is monotone in the types for a fixed span, so a failure is final (Lemma M).
static bool group_ok(int colour, int Q, int K) {
    int oc[16], ocp[16], cs[64], ns[64], m = 0;
    for (int p = 1; p < 8; p++) if (p != Q) {
        int k;
        if (colour == 1) {
            int r = p ^ Q;
            k = types_at(p, Q, U1[Q], r <= K ? U2[r] : MAX2[r], U0[p], oc, ocp);
            for (int i = 0; i < k; i++) { cs[m] = oc[i]; ns[m] = NF[p][Q]; m++; }
        } else {
            int q = p ^ Q;
            k = types_at(p, q, q <= K ? U1[q] : MAX1[q], U2[Q], U0[p], oc, ocp);
            for (int i = 0; i < k; i++) { cs[m] = oc[i]; ns[m] = NF[p][q]; m++; }
        }
    }
    return di_ok(Q, colour == 1 ? U1[Q] : U2[Q], cs, ns, m);
}
static bool rel_ok(int K1, int K2) {
    // optimistic relation count; U1 fixed for q <= K1, U2 fixed for r <= K2
    int oc[16], ocp[16], relset = 0;
    for (int p = 1; p < 8; p++) if (!(W >> p & 1)) for (int q = 1; q < 8; q++) if (q != p) {
        int r = p ^ q;
        int k = types_at(p, q, q <= K1 ? U1[q] : MAX1[q], r <= K2 ? U2[r] : MAX2[r], U0[p], oc, ocp);
        for (int i = 0; i < k; i++) if (oc[i]) { relset |= 1 << p; break; }
        if (relset >> p & 1) break;
    }
    return __builtin_popcount(relset) >= RELMIN - FREE;
}

static void rec(int K, int cost1, int cost2) {
    if (K == 8) { leaf(); return; }
    for (int u1 : cand1[K]) {
        int c1 = cost1 + dq(u1);
        if (2 * c1 > N || c1 + cost2 > BUDGET || D0STAR + c1 + cost2 > TOTAL) continue;
        U1[K] = u1;
        // colour-1 group K with U2 fixed for r < K; colour-2 groups R < K see the new U1[K]
        bool ok = group_ok(1, K, K - 1);
        for (int R = 1; ok && R < K; R++) ok = group_ok(2, R, K);
        if (!ok || !rel_ok(K, K - 1)) continue;
        st_U1++;
        for (int u2 : cand2opt[K]) {
            int c2 = cost2 + dq(u2);
            if (2 * c2 > N || c1 + c2 > BUDGET || D0STAR + c1 + c2 > TOTAL) continue;
            U2[K] = u2;
            bool ok2 = group_ok(2, K, K);
            for (int Q = 1; ok2 && Q <= K; Q++) ok2 = group_ok(1, Q, K);
            if (!ok2 || !rel_ok(K, K)) continue;
            rec(K + 1, c1, c2);
        }
    }
}

static void run_orbit() {
    st_orbits++;
    D0STAR = 0;
    for (int x = 1; x < 8; x++) D0STAR += dq(U0[x]);
    if (D0STAR > TOTAL) return;
    memo2.clear();
    int oc[16], ocp[16];
    // arc consistency: upper bounds of the spans of both colours, shrunk until stable
    for (int x = 1; x < 8; x++) MAX1[x] = MAX2[x] = 255;
    for (int it = 0; ; it++) {
        bool changed = false;
        for (int Q = 1; Q < 8; Q++) {
            cand1[Q].clear();
            int mx = W;
            for (int u : SUBW) {
                if ((u & MAX1[Q]) != u) continue;
                int cs[64], ns[64], m = 0;
                for (int p = 1; p < 8; p++) if (p != Q) {
                    int k = types_at(p, Q, u, MAX2[p ^ Q], U0[p], oc, ocp);
                    for (int i = 0; i < k; i++) { cs[m] = oc[i]; ns[m] = NF[p][Q]; m++; }
                }
                if (di_ok(Q, u, cs, ns, m)) { cand1[Q].push_back(u); for (int x = 0; x < 8; x++) if (u >> x & 1) mx = spanadd(mx, x); }
            }
            if (mx != MAX1[Q]) { MAX1[Q] = mx; changed = true; }
        }
        for (int R = 1; R < 8; R++) {
            cand2opt[R].clear();
            int mx = W;
            for (int u : SUBW) {
                if ((u & MAX2[R]) != u) continue;
                int cs[64], ns[64], m = 0;
                for (int p = 1; p < 8; p++) if (p != R) {
                    int q = p ^ R;
                    int k = types_at(p, q, MAX1[q], u, U0[p], oc, ocp);
                    for (int i = 0; i < k; i++) { cs[m] = oc[i]; ns[m] = NF[p][q]; m++; }
                }
                if (di_ok(R, u, cs, ns, m)) { cand2opt[R].push_back(u); for (int x = 0; x < 8; x++) if (u >> x & 1) mx = spanadd(mx, x); }
            }
            if (mx != MAX2[R]) { MAX2[R] = mx; changed = true; }
        }
        if (!changed) break;
    }
    // relation points still reachable
    int relset = 0;
    for (int p = 1; p < 8; p++) if (!(W >> p & 1)) for (int q = 1; q < 8; q++) if (q != p) {
        int k = types_at(p, q, MAX1[q], MAX2[p ^ q], U0[p], oc, ocp);
        for (int i = 0; i < k; i++) if (oc[i]) relset |= 1 << p;
    }
    if (__builtin_popcount(relset) < RELMIN - FREE) return;
    st_live++;
    rec(1, 0, 0);
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: gensearch W N relmin [part=i/m] [budget=B] [total=T] [list=K] [orbit=idx]\n"); return 2; }
    W = atoi(argv[1]); N = atoi(argv[2]); RELMIN = atoi(argv[3]);
    int pi = 0, pm = 1;
    for (int a = 4; a < argc; a++) {
        if (!strncmp(argv[a], "part=", 5)) sscanf(argv[a] + 5, "%d/%d", &pi, &pm);
        else if (!strncmp(argv[a], "budget=", 7)) BUDGET = atoi(argv[a] + 7);
        else if (!strncmp(argv[a], "total=", 6)) TOTAL = atoi(argv[a] + 6);
        else if (!strncmp(argv[a], "orbit=", 6)) ONLY = atoll(argv[a] + 6);
        else if (!strncmp(argv[a], "list=", 5)) LISTMAX = atoi(argv[a] + 5);
        else { fprintf(stderr, "unknown option %s\n", argv[a]); return 2; }
    }
    for (int m = 0; m < 256; m++) {
        if (!(m & 1)) continue;
        bool ok = true;
        for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++) if ((m >> a & 1) && (m >> b & 1) && !(m >> (a ^ b) & 1)) ok = false;
        if (ok) { IDX[m] = NSUB; SUBS[NSUB++] = m; DIMM[m] = 31 - __builtin_clz(__builtin_popcount(m)); }
    }
    if (NSUB != 16) return 3;
    if (W < 0 || W > 255) { fprintf(stderr, "bad W\n"); return 2; }
    bool isSub = false; for (int i = 0; i < 16; i++) if (SUBS[i] == W) isSub = true;
    if (!isSub) { fprintf(stderr, "W is not a subspace\n"); return 2; }
    DW = DIMM[W]; FREE = __builtin_popcount(W) - 1;
    for (int c = 0; c < 8; c++) { int r = 8; for (int w = 0; w < 8; w++) if (W >> w & 1) r = min(r, c ^ w); REP[c] = r; }
    for (int p = 1; p < 8; p++) for (int q = 1; q < 8; q++) if (p != q)
        for (int n = 1; n < 8; n++) if (!dot(n, p) && !dot(n, q)) NF[p][q] = n;
    vector<int> wb; { int sp = 1; for (int w = 1; w < 8; w++) if ((W >> w & 1) && !(sp >> w & 1)) { wb.push_back(w); sp = spanadd(sp, w); } }
    for (int Q = 1; Q < 8; Q++) {
        int k = 0, sp = 1;
        for (int n = 1; n < 8 && k < 2; n++) if (!dot(n, Q) && !(sp >> n & 1)) { QB[Q][k++] = n; sp = spanadd(sp, n); }
        WT[Q].clear();
        for (int w : wb) for (int j = 0; j < 2; j++) WT[Q].push_back(tensor(w, QB[Q][j]));
    }
    for (int i = 0; i < 16; i++) if ((SUBS[i] & W) == W) SUBW.push_back(SUBS[i]);
    for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c = 1; c < 8; c++) {
        int sp = spanadd(spanadd(spanadd(1, a), b), c);
        if (sp != 255) continue;
        array<int,3> M = {a, b, c};
        if (applyS(M, W) == W) GL.push_back(M);
    }
    // enumerate U0 assignments up to Stab(W), with 2 * sum dim_W <= N
    vector<int> opts = SUBW;
    long long total = 0; long long kept = 0; long long idx = 0;
    std::vector<int> cur(8, W);
    std::function<void(int,int)> f = [&](int p, int d) {
        if (p == 8) {
            total++;
            // canonical check: code = sequence of indices of U0[1..7]
            unsigned long long code = 0;
            for (int x = 1; x < 8; x++) code = code * 16 + IDX[cur[x]];
            for (auto& M : GL) {
                int img[8];
                for (int x = 1; x < 8; x++) img[applyM(M, x)] = applyS(M, cur[x]);
                unsigned long long c2 = 0;
                for (int x = 1; x < 8; x++) c2 = c2 * 16 + IDX[img[x]];
                if (c2 < code) return;
            }
            kept++;
            long long me = idx++;
            if (ONLY >= 0 ? me != ONLY : me % pm != pi) return;
            for (int x = 1; x < 8; x++) U0[x] = cur[x];
            run_orbit();
            return;
        }
        for (int u : opts) {
            int d2 = d + DIMM[u] - DW;
            if (2 * d2 > N) continue;
            cur[p] = u;
            f(p + 1, d2);
        }
        cur[p] = W;
    };
    f(1, 0);
    fprintf(stderr, "live=%lld fail1=%lld fail0=%lld\n", st_live, st_f1, st_f0);
    printf("W=%d N=%d relmin=%d budget=%d total=%d part=%d/%d assignments=%lld orbits=%lld searched=%lld U1=%lld leaves=%lld di=%lld maxrel=%d survivors=%lld\n",
           W, N, RELMIN, BUDGET, TOTAL, pi, pm, total, kept, st_orbits, st_U1, st_leaves, st_di, maxrel, st_surv);
    return 0;
}
