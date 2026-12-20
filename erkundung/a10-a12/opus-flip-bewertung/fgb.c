// Außerhalb der Stufen, ungeprüft, kein Status.
//
// fgb.c: copy of ../../flipgraph/flipgraph.c with one addition, a scored flip
// choice (options -K, -B, -S below). With -K 1 (default) the program behaves
// exactly like flipgraph.c (same random stream, same moves).
//
// Scored flip: draw K candidate flips the same way as the random walk, compute
// for each the change dPhi of a pair score Phi (see pairscore()), pick one with
// probability proportional to exp(B * dPhi) (B large = greedy), apply it with
// the usual reductions.  -S selects the score:
//   -S 1  near-reduction score: for every pair of summands that share at least
//         one factor up to a scalar, 2^-(d-1) where d is the smallest Hamming
//         distance between the pair's other factors up to a scalar
//         (d = 0 would mean: the pair shares two factors, i.e. is reducible);
//         a pair sharing two factors gets BIG.
//   -S 2  collision score: number of pairs sharing a factor (one count per
//         shared slot); a pair sharing two factors gets BIG.
//   -S 3  reduction lookahead only: BIG for a pair sharing two factors (its
//         two-term Brent residual has rank one), else 0.
//   B may be negative (prefer flips that lower Phi).
//   --dump PATH  write the scheme after the control moves and the initial
//         sweep to PATH and stop (used to make fixed inflated start points).
//
// Flip graph random walk for rank-one decompositions of the matrix
// multiplication tensor <3,2,m> over GF(P), P = 2 or 3 (compile with -DP=2
// or -DP=3).
//
// Convention (same as ../katalog-export): A (3x2) * B (2xm) =
//   sum_t <u_t, A> <v_t, B> w_t,  u_t 3x2, v_t 2xm, w_t 3xm (position in C).
// Brent equations: sum_t u[i][j] v[j'][l] w[i'][l'] = [i=i'][j=j'][l=l'].
//
// Moves (Kauers-Moosbauer flip graph, Arai-Ichikawa-Hukushima plus):
//   flip:  two summands share one factor up to a scalar,
//          X_j = c X_i:  Y_i += a c Y_j,  Z_j -= a Z_i   (a in GF(P)*),
//          (Y,Z) = the other two factors in random order.
//   plus:  two summands with no common factor become three summands.
//   reduction: for every class of summands that share one factor up to a
//          scalar, the sum of the other two factors is a matrix M; if the
//          summands' Y-vectors or Z-vectors are linearly dependent, M has
//          rank below the class size and the class is replaced by a rank
//          decomposition of M (row echelon form). This contains the usual
//          pairwise reduction (two summands sharing two factors) and the
//          removal of zero summands.
//
// Usage:
//   flipgraph START.txt OUTPREFIX [options]
//     -s SEED        random seed
//     -t SECONDS     wall clock limit (default 60)
//     -L STEPS       plateau length: flip attempts without reduction before a
//                    plus move is made (default 200000; 0 = never plus)
//     -E EXCESS      plus moves only while rank < best + EXCESS (default 3)
//     -R STEPS       restart from the pool of best schemes after this many
//                    flip attempts without a new best (default 20000000)
//     -T TARGET      stop when rank <= TARGET (default: start rank - 1)
//     --split K      control: split K summands into two (rank + K) ...
//     --addplus K    control: apply K plus moves (rank + K) ...
//     --scramble N   ... and apply N random flips without reductions first
//     --naive        ignore START summands and start from the standard
//                    algorithm (6m summands) for the m given in START
// Output: OUTPREFIX-r<rank>.txt for every new best rank below the start
// (same text format as the input), progress lines on stdout.
// Every written scheme is first checked against all Brent equations.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>

#ifndef P
#define P 3
#endif

#define MAXR 512
#define MAXLEN 128

typedef struct { uint64_t a[2], b[2]; } vec;   // a: entries equal to 1, b: entries equal to 2

static int M_;                 // m
static int LEN[3];             // 6, 2m, 3m

// ---- GF(P) vectors ------------------------------------------------------------

static inline int vzero(const vec *x) { return !(x->a[0] | x->a[1] | x->b[0] | x->b[1]); }
static inline int veq(const vec *x, const vec *y) {
    return x->a[0] == y->a[0] && x->a[1] == y->a[1] && x->b[0] == y->b[0] && x->b[1] == y->b[1];
}
static inline vec vadd(vec x, vec y) {
    vec z;
#if P == 2
    z.a[0] = x.a[0] ^ y.a[0]; z.a[1] = x.a[1] ^ y.a[1]; z.b[0] = z.b[1] = 0;
#else
    for (int w = 0; w < 2; w++) {
        uint64_t x1 = x.a[w], x2 = x.b[w], y1 = y.a[w], y2 = y.b[w];
        uint64_t nx = ~(x1 | x2), ny = ~(y1 | y2);
        z.a[w] = (x1 & ny) | (nx & y1) | (x2 & y2);
        z.b[w] = (x2 & ny) | (nx & y2) | (x1 & y1);
    }
#endif
    return z;
}
static inline vec vneg(vec x) {
#if P == 2
    return x;
#else
    vec z; z.a[0] = x.b[0]; z.a[1] = x.b[1]; z.b[0] = x.a[0]; z.b[1] = x.a[1]; return z;
#endif
}
static inline vec vscale(vec x, int c) {
    c %= P;
    if (c == 1) return x;
    if (c == 0) { vec z = {{0, 0}, {0, 0}}; return z; }
    return vneg(x);           // c == 2, P == 3
}
static inline int vget(const vec *x, int i) {
    int w = i >> 6, s = i & 63;
    if ((x->a[w] >> s) & 1) return 1;
    if ((x->b[w] >> s) & 1) return 2;
    return 0;
}
static inline void vset(vec *x, int i, int c) {
    int w = i >> 6, s = i & 63;
    uint64_t bit = (uint64_t)1 << s;
    x->a[w] &= ~bit; x->b[w] &= ~bit;
    c %= P;
    if (c == 1) x->a[w] |= bit;
    else if (c == 2) x->b[w] |= bit;
}
static inline int vlow(const vec *x) {   // lowest nonzero position, -1 if zero
    uint64_t o0 = x->a[0] | x->b[0], o1 = x->a[1] | x->b[1];
    if (o0) return __builtin_ctzll(o0);
    if (o1) return 64 + __builtin_ctzll(o1);
    return -1;
}
// normalize: first nonzero entry becomes 1; returns s with x = s * norm
static inline int vnorm(const vec *x, vec *n) {
    int l = vlow(x);
    if (l < 0 || vget(x, l) == 1) { *n = *x; return 1; }
    *n = vneg(*x); return 2;
}
static inline uint64_t mix(uint64_t h) {
    h ^= h >> 33; h *= 0xff51afd7ed558ccdULL; h ^= h >> 33; h *= 0xc4ceb9fe1a85ec53ULL; h ^= h >> 33;
    return h;
}
static inline uint64_t vhash(const vec *n) {
    return mix(n->a[0] ^ mix(n->a[1] ^ mix(n->b[0] ^ mix(n->b[1] + 0x9e3779b97f4a7c15ULL))));
}

// ---- random numbers -------------------------------------------------------------

static uint64_t rs[2];
static inline uint64_t rnd(void) {
    uint64_t s1 = rs[0]; const uint64_t s0 = rs[1];
    rs[0] = s0; s1 ^= s1 << 23; rs[1] = s1 ^ s0 ^ (s1 >> 17) ^ (s0 >> 26);
    return rs[1] + s0;
}
static inline int rndint(int n) { return (int)((rnd() >> 11) % (uint64_t)n); }

// ---- scheme ---------------------------------------------------------------------

typedef struct {
    int r;
    vec C[3][MAXR];      // factors
    vec N[3][MAXR];      // normalized factors
    uint8_t S[3][MAXR];  // C = S * N
    uint64_t H[3][MAXR]; // hash of N
} scheme;

static scheme cur;

static inline void upd(scheme *s, int k, int t) {
    s->S[k][t] = (uint8_t)vnorm(&s->C[k][t], &s->N[k][t]);
    s->H[k][t] = vhash(&s->N[k][t]);
}
static void set_term(scheme *s, int t, vec x, vec y, vec z) {
    s->C[0][t] = x; s->C[1][t] = y; s->C[2][t] = z;
    for (int k = 0; k < 3; k++) upd(s, k, t);
}
static int add_term(scheme *s, vec x, vec y, vec z) {
    if (s->r >= MAXR) { fprintf(stderr, "MAXR exceeded\n"); exit(2); }
    set_term(s, s->r, x, y, z);
    return s->r++;
}
static void remove_term(scheme *s, int t) {
    int last = --s->r;
    if (t != last)
        for (int k = 0; k < 3; k++) {
            s->C[k][t] = s->C[k][last]; s->N[k][t] = s->N[k][last];
            s->S[k][t] = s->S[k][last]; s->H[k][t] = s->H[k][last];
        }
}
static inline int same(const scheme *s, int k, int i, int j) {
    return s->H[k][i] == s->H[k][j] && veq(&s->N[k][i], &s->N[k][j]);
}

// ---- verification -------------------------------------------------------------

static int verify(const scheme *s) {
    static uint8_t T[6][60][90];
    int m = M_;
    memset(T, 0, sizeof(T));
    for (int t = 0; t < s->r; t++)
        for (int x = 0; x < 6; x++) {
            int cu = vget(&s->C[0][t], x);
            if (!cu) continue;
            for (int y = 0; y < 2 * m; y++) {
                int cv = vget(&s->C[1][t], y);
                if (!cv) continue;
                int cuv = cu * cv % P;
                for (int z = 0; z < 3 * m; z++) {
                    int cw = vget(&s->C[2][t], z);
                    if (cw) T[x][y][z] = (uint8_t)((T[x][y][z] + cuv * cw) % P);
                }
            }
        }
    int bad = 0;
    for (int x = 0; x < 6; x++)
        for (int y = 0; y < 2 * m; y++)
            for (int z = 0; z < 3 * m; z++) {
                int i = x / 2, j = x % 2, j2 = y / m, l = y % m, i2 = z / m, l2 = z % m;
                int want = (i == i2 && j == j2 && l == l2);
                if (T[x][y][z] != want) bad++;
            }
    return bad;
}

// ---- I/O -------------------------------------------------------------------------

static void read_scheme(const char *path, scheme *s) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    int m, p, r;
    if (fscanf(f, "%d %d %d", &m, &p, &r) != 3 || p != P || m < 1 || m > 30 || r > MAXR) {
        fprintf(stderr, "bad header in %s (P=%d)\n", path, P); exit(1);
    }
    M_ = m; LEN[0] = 6; LEN[1] = 2 * m; LEN[2] = 3 * m;
    s->r = 0;
    static char buf[3][MAXLEN + 2];
    for (int t = 0; t < r; t++) {
        if (fscanf(f, "%130s %130s %130s", buf[0], buf[1], buf[2]) != 3) { fprintf(stderr, "short file\n"); exit(1); }
        vec x[3];
        for (int k = 0; k < 3; k++) {
            if ((int)strlen(buf[k]) != LEN[k]) { fprintf(stderr, "bad length\n"); exit(1); }
            memset(&x[k], 0, sizeof(vec));
            for (int i = 0; i < LEN[k]; i++) vset(&x[k], i, buf[k][i] - '0');
        }
        add_term(s, x[0], x[1], x[2]);
    }
    fclose(f);
}
static void write_scheme(const char *path, const scheme *s) {
    FILE *f = fopen(path, "w");
    if (!f) { perror(path); return; }
    fprintf(f, "%d %d %d\n", M_, P, s->r);
    for (int t = 0; t < s->r; t++) {
        for (int k = 0; k < 3; k++) {
            for (int i = 0; i < LEN[k]; i++) fputc('0' + vget(&s->C[k][t], i), f);
            fputc(k < 2 ? ' ' : '\n', f);
        }
    }
    fclose(f);
}
static void naive_scheme(scheme *s) {
    int m = M_;
    s->r = 0;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 2; j++)
            for (int l = 0; l < m; l++) {
                vec x = {{0, 0}, {0, 0}}, y = x, z = x;
                vset(&x, i * 2 + j, 1); vset(&y, j * m + l, 1); vset(&z, i * m + l, 1);
                add_term(s, x, y, z);
            }
}

// ---- reductions ------------------------------------------------------------------

static long n_reductions = 0;

// are the vectors v[0..n-1] linearly dependent?
static int dependent(vec *v, int n) {
    vec basis[MAXR]; int piv[MAXR]; int nb = 0;
    for (int q = 0; q < n; q++) {
        vec x = v[q];
        for (int b = 0; b < nb; b++) {
            int c = vget(&x, piv[b]);
            if (c) x = vadd(x, vscale(basis[b], P - c));
        }
        int l = vlow(&x);
        if (l < 0) return 1;
        int c = vget(&x, l);
        basis[nb] = vscale(x, c == 1 ? 1 : 2);   // inverse of c in GF(3) is c; in GF(2) c = 1
        piv[nb++] = l;
    }
    return 0;
}

// check the class of summand t in factor k; returns 1 if it was reduced
static int check_class(scheme *s, int k, int t) {
    if (vzero(&s->C[0][t]) || vzero(&s->C[1][t]) || vzero(&s->C[2][t])) {
        remove_term(s, t); n_reductions++; return 1;
    }
    int mem[MAXR], n = 0;
    for (int q = 0; q < s->r; q++)
        if (same(s, k, q, t)) mem[n++] = q;
    int k1 = (k == 0) ? 1 : 0, k2 = (k == 2) ? 1 : 2;
    if (n == 1) return 0;
    vec Y[MAXR], Z[MAXR];
    for (int q = 0; q < n; q++) {
        Y[q] = vscale(s->C[k1][mem[q]], s->S[k][mem[q]]);   // absorb the class scalar into Y
        Z[q] = s->C[k2][mem[q]];
    }
    vec Yc[MAXR], Zc[MAXR];
    memcpy(Yc, Y, sizeof(vec) * n); memcpy(Zc, Z, sizeof(vec) * n);
    if (!dependent(Yc, n) && !dependent(Zc, n)) return 0;
    // matrix M = sum_q Y_q Z_q^T, rows indexed by positions of factor k1
    int R1 = LEN[k1];
    vec Mrow[MAXLEN], E[MAXLEN];
    for (int a = 0; a < R1; a++) {
        vec acc = {{0, 0}, {0, 0}};
        for (int q = 0; q < n; q++) {
            int c = vget(&Y[q], a);
            if (c) acc = vadd(acc, vscale(Z[q], c));
        }
        Mrow[a] = acc; E[a] = acc;
    }
    // reduced row echelon form of E
    int piv[MAXLEN], rho = 0;
    vec Rr[MAXLEN];
    for (int a = 0; a < R1; a++) {
        vec x = E[a];
        for (int b = 0; b < rho; b++) {
            int c = vget(&x, piv[b]);
            if (c) x = vadd(x, vscale(Rr[b], P - c));
        }
        int l = vlow(&x);
        if (l < 0) continue;
        int c = vget(&x, l);
        x = vscale(x, c == 1 ? 1 : 2);
        for (int b = 0; b < rho; b++) {                 // keep previous rows reduced at the new pivot
            int cb = vget(&Rr[b], l);
            if (cb) Rr[b] = vadd(Rr[b], vscale(x, P - cb));
        }
        Rr[rho] = x; piv[rho++] = l;
    }
    if (rho >= n) { fprintf(stderr, "internal: rank %d >= class size %d\n", rho, n); exit(3); }
    vec base = s->N[k][t];
    // remove members (descending order keeps indices valid)
    for (int q = n - 1; q >= 0; q--) remove_term(s, mem[q]);
    for (int b = 0; b < rho; b++) {
        vec x = {{0, 0}, {0, 0}};
        for (int a = 0; a < R1; a++) vset(&x, a, vget(&Mrow[a], piv[b]));
        vec f[3]; f[k] = base; f[k1] = x; f[k2] = Rr[b];
        add_term(s, f[0], f[1], f[2]);
    }
    n_reductions += n - rho;
    return 1;
}

// repeat class checks over all summands until nothing changes
static void sweep(scheme *s) {
    int changed = 1;
    while (changed) {
        changed = 0;
        for (int t = 0; t < s->r && !changed; t++)
            for (int k = 0; k < 3 && !changed; k++)
                if (check_class(s, k, t)) changed = 1;
    }
}

// ---- moves -------------------------------------------------------------------------

static long n_flips = 0, n_plus = 0;

// one flip; returns 1 on success. If reduce, run class checks afterwards.
static int flip(scheme *s, int reduce) {
    int i = rndint(s->r), k = rndint(3);
    int part[MAXR], np = 0;
    uint64_t h = s->H[k][i];
    for (int q = 0; q < s->r; q++)
        if (q != i && s->H[k][q] == h && veq(&s->N[k][q], &s->N[k][i])) part[np++] = q;
    if (!np) return 0;
    int j = part[rndint(np)];
    int c = (s->S[k][i] * s->S[k][j]) % P;     // X_j = c X_i
    int A, B;
    if (k == 0) { A = 1; B = 2; } else if (k == 1) { A = 0; B = 2; } else { A = 0; B = 1; }
    if (rnd() & 1) { int tmp = A; A = B; B = tmp; }
    int a = (P == 2) ? 1 : 1 + rndint(P - 1);
    s->C[A][i] = vadd(s->C[A][i], vscale(s->C[A][j], a * c));
    s->C[B][j] = vadd(s->C[B][j], vscale(s->C[B][i], P - a));
    upd(s, A, i); upd(s, B, j);
    n_flips++;
    if (!reduce) return 1;
    int zi = vzero(&s->C[A][i]), zj = vzero(&s->C[B][j]);
    if (zi || zj) {
        if (zi && zj) { if (i > j) { remove_term(s, i); remove_term(s, j); } else { remove_term(s, j); remove_term(s, i); } }
        else remove_term(s, zi ? i : j);
        n_reductions++;
        sweep(s);
        return 1;
    }
    // classes whose sums changed: those of i and j in the two factors other than k
    if (check_class(s, A, i) || check_class(s, B, i) || check_class(s, A, j) || check_class(s, B, j))
        sweep(s);
    return 1;
}


// ---- scored flips (fgb addition) ---------------------------------------------------

static int K_ = 1, SCORE_ = 1;
static double BETA_ = 4.0;
#define BIG 64.0

typedef struct { vec C[3], N[3]; uint64_t H[3]; } term;

static inline void term_of(const scheme *s, int t, term *x) {
    for (int k = 0; k < 3; k++) { x->C[k] = s->C[k][t]; x->N[k] = s->N[k][t]; x->H[k] = s->H[k][t]; }
}
static inline void term_set(term *x, int k, vec v) {
    x->C[k] = v; vnorm(&v, &x->N[k]); x->H[k] = vhash(&x->N[k]);
}
static inline int wt(const vec *x) {
    return __builtin_popcountll(x->a[0] | x->b[0]) + __builtin_popcountll(x->a[1] | x->b[1]);
}
static inline int pdist(const vec *x, const vec *y) {   // min_c wt(x - c y), c != 0
    vec d = vadd(*x, vneg(*y)); int w = wt(&d);
#if P == 3
    vec e = vadd(*x, *y); int w2 = wt(&e); if (w2 < w) w = w2;
#endif
    return w;
}
static double pairscore(const term *x, const term *y) {
    int eq[3], ne = 0;
    for (int k = 0; k < 3; k++) { eq[k] = (x->H[k] == y->H[k] && veq(&x->N[k], &y->N[k])); ne += eq[k]; }
    if (ne >= 2) return BIG;
    if (ne == 0 || SCORE_ == 3) return 0.0;
    if (SCORE_ == 2) return 1.0;
    int d = 1 << 20;
    for (int k = 0; k < 3; k++) if (!eq[k]) { int w = pdist(&x->C[k], &y->C[k]); if (w < d) d = w; }
    return ldexp(1.0, 1 - d);
}
// sum of pairscore(x, l) over all summands l of s except e1, e2
static double contrib(const scheme *s, const term *x, int e1, int e2) {
    double acc = 0; term y;
    for (int l = 0; l < s->r; l++) {
        if (l == e1 || l == e2) continue;
        // quick reject: no shared factor hash
        if (s->H[0][l] != x->H[0] && s->H[1][l] != x->H[1] && s->H[2][l] != x->H[2]) continue;
        term_of(s, l, &y);
        acc += pairscore(x, &y);
    }
    return acc;
}

typedef struct { int i, j, A, B, a, c; double d; } cand;

static int flip_scored(scheme *s) {
    cand cs[64]; int nc = 0;
    for (int q = 0; q < K_; q++) {
        int i = rndint(s->r), k = rndint(3);
        int part[MAXR], np = 0;
        uint64_t h = s->H[k][i];
        for (int t = 0; t < s->r; t++)
            if (t != i && s->H[k][t] == h && veq(&s->N[k][t], &s->N[k][i])) part[np++] = t;
        if (!np) continue;
        int j = part[rndint(np)];
        int c = (s->S[k][i] * s->S[k][j]) % P;
        int A, B;
        if (k == 0) { A = 1; B = 2; } else if (k == 1) { A = 0; B = 2; } else { A = 0; B = 1; }
        if (rnd() & 1) { int tmp = A; A = B; B = tmp; }
        int a = (P == 2) ? 1 : 1 + rndint(P - 1);
        term ti, tj, ni, nj;
        term_of(s, i, &ti); term_of(s, j, &tj); ni = ti; nj = tj;
        term_set(&ni, A, vadd(ti.C[A], vscale(tj.C[A], a * c)));
        term_set(&nj, B, vadd(tj.C[B], vscale(ti.C[B], P - a)));
        double d;
        if (vzero(&ni.C[A]) || vzero(&nj.C[B])) d = BIG;          // a summand vanishes
        else d = contrib(s, &ni, i, j) + contrib(s, &nj, i, j) + pairscore(&ni, &nj)
               - contrib(s, &ti, i, j) - contrib(s, &tj, i, j) - pairscore(&ti, &tj);
        cand x = {i, j, A, B, a, c, d}; cs[nc++] = x;
    }
    if (!nc) return 0;
    int pick = 0;
    if (nc > 1) {
        double mx = cs[0].d;
        for (int q = 1; q < nc; q++) if (cs[q].d > mx) mx = cs[q].d;
        double w[64], tot = 0;
        for (int q = 0; q < nc; q++) { w[q] = exp(BETA_ * (cs[q].d - mx)); tot += w[q]; }
        double u = (rnd() >> 11) * (1.0 / 9007199254740992.0) * tot;
        for (pick = 0; pick < nc - 1; pick++) { u -= w[pick]; if (u < 0) break; }
    }
    cand *x = &cs[pick];
    int i = x->i, j = x->j, A = x->A, B = x->B;
    s->C[A][i] = vadd(s->C[A][i], vscale(s->C[A][j], x->a * x->c));
    s->C[B][j] = vadd(s->C[B][j], vscale(s->C[B][i], P - x->a));
    upd(s, A, i); upd(s, B, j);
    n_flips++;
    int zi = vzero(&s->C[A][i]), zj = vzero(&s->C[B][j]);
    if (zi || zj) {
        if (zi && zj) { if (i > j) { remove_term(s, i); remove_term(s, j); } else { remove_term(s, j); remove_term(s, i); } }
        else remove_term(s, zi ? i : j);
        n_reductions++;
        sweep(s);
        return 1;
    }
    if (check_class(s, A, i) || check_class(s, B, i) || check_class(s, A, j) || check_class(s, B, j))
        sweep(s);
    return 1;
}

static int plus(scheme *s, int reduce) {
    for (int tries = 0; tries < 1000; tries++) {
        int i = rndint(s->r), j = rndint(s->r);
        if (i == j) continue;
        if (same(s, 0, i, j) || same(s, 1, i, j) || same(s, 2, i, j)) continue;
        int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
        int *pr = perm[rndint(6)];
        int X = pr[0], Y = pr[1], Z = pr[2];
        vec Xi = s->C[X][i], Yi = s->C[Y][i], Zi = s->C[Z][i];
        vec Xj = s->C[X][j], Yj = s->C[Y][j], Zj = s->C[Z][j];
        if (P == 3 && (rnd() & 1)) { Xj = vneg(Xj); Yj = vneg(Yj); }
        // Xi (Yi+Yj) Zi + Xi Yj (Zj-Zi) + (Xj-Xi) Yj Zj
        vec f[3];
        f[X] = Xi; f[Y] = vadd(Yi, Yj); f[Z] = Zi;
        set_term(s, i, f[0], f[1], f[2]);
        f[X] = Xi; f[Y] = Yj; f[Z] = vadd(Zj, vneg(Zi));
        set_term(s, j, f[0], f[1], f[2]);
        f[X] = vadd(Xj, vneg(Xi)); f[Y] = Yj; f[Z] = Zj;
        add_term(s, f[0], f[1], f[2]);
        n_plus++;
        if (reduce) sweep(s);
        return 1;
    }
    return 0;
}

// ---- main ----------------------------------------------------------------------------

static double now(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

#define POOL 16
static scheme pool[POOL];
static int npool = 0;

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s START OUTPREFIX [options]\n", argv[0]); return 1; }
    setvbuf(stdout, NULL, _IOLBF, 0);
    const char *start = argv[1], *outp = argv[2];
    uint64_t seed = 1; double tmax = 60; long L = 200000, R = 20000000; int E = 3, target = -1;
    int split = 0, addplus = 0; long scramble = 0; int naive = 0; const char *dump = NULL;
    for (int a = 3; a < argc; a++) {
        if (!strcmp(argv[a], "-s")) seed = strtoull(argv[++a], 0, 10);
        else if (!strcmp(argv[a], "-t")) tmax = atof(argv[++a]);
        else if (!strcmp(argv[a], "-L")) L = atol(argv[++a]);
        else if (!strcmp(argv[a], "-E")) E = atoi(argv[++a]);
        else if (!strcmp(argv[a], "-R")) R = atol(argv[++a]);
        else if (!strcmp(argv[a], "-T")) target = atoi(argv[++a]);
        else if (!strcmp(argv[a], "--split")) split = atoi(argv[++a]);
        else if (!strcmp(argv[a], "--addplus")) addplus = atoi(argv[++a]);
        else if (!strcmp(argv[a], "--scramble")) scramble = atol(argv[++a]);
        else if (!strcmp(argv[a], "--naive")) naive = 1;
        else if (!strcmp(argv[a], "-K")) { K_ = atoi(argv[++a]); if (K_ < 1 || K_ > 64) { fprintf(stderr, "K in 1..64\n"); return 1; } }
        else if (!strcmp(argv[a], "-B")) BETA_ = atof(argv[++a]);
        else if (!strcmp(argv[a], "-S")) SCORE_ = atoi(argv[++a]);
        else if (!strcmp(argv[a], "--dump")) dump = argv[++a];
        else { fprintf(stderr, "unknown option %s\n", argv[a]); return 1; }
    }
    rs[0] = mix(seed + 1); rs[1] = mix(seed * 7919 + 13);
    read_scheme(start, &cur);
    if (naive) naive_scheme(&cur);
    int bad = verify(&cur);
    int r_in = cur.r;
    printf("start %s m=%d P=%d r=%d violated=%d seed=%llu K=%d B=%g S=%d\n", start, M_, P, cur.r, bad, (unsigned long long)seed, K_, BETA_, SCORE_);
    if (bad) return 1;
    if (target < 0) target = r_in - 1;
    // control: split summands, then scramble without reductions
    for (int q = 0; q < split; q++) {
        int t = rndint(cur.r);
        vec x = {{0, 0}, {0, 0}};
        for (int i = 0; i < LEN[2]; i++) vset(&x, i, rndint(P));
        vec w1 = vadd(cur.C[2][t], vneg(x));
        vec u = cur.C[0][t], v = cur.C[1][t];
        set_term(&cur, t, u, v, w1);
        add_term(&cur, u, v, x);
    }
    for (int q = 0; q < addplus; q++) plus(&cur, 0);
    for (long q = 0; q < scramble; q++) flip(&cur, 0);
    // remove zero summands created by scrambling, but no other reduction
    for (int t = cur.r - 1; t >= 0; t--)
        if (vzero(&cur.C[0][t]) || vzero(&cur.C[1][t]) || vzero(&cur.C[2][t])) remove_term(&cur, t);
    bad = verify(&cur);
    if (split || addplus || scramble) printf("control start r=%d violated=%d\n", cur.r, bad);
    if (bad) return 1;
    sweep(&cur);
    int best = cur.r;
    printf("after initial sweep r=%d\n", cur.r);
    if (dump) { int b2 = verify(&cur); printf("dump %s r=%d violated=%d\n", dump, cur.r, b2); if (b2) return 1; write_scheme(dump, &cur); return 0; }
    if (best <= target) { printf("end: start=%d best=%d already after sweep\n", r_in, best); return 0; }
    pool[npool++] = cur;
    double t0 = now(), tlast = t0;
    long since_red = 0, since_best = 0;
    int last_r = cur.r;
    long restarts = 0;
    int minr_seen = cur.r;
    unsigned long attempts = 0;
    while (1) {
        attempts++;
        if ((attempts & 0xfffff) == 0) {
            double tn = now();
            if (tn - tlast > 60) {
                int b = verify(&cur);
                printf("[%.0fs] r=%d best=%d flips=%ld plus=%ld red=%ld restarts=%ld violated=%d\n",
                       tn - t0, cur.r, best, n_flips, n_plus, n_reductions, restarts, b);
                fflush(stdout);
                if (b) { fprintf(stderr, "internal: invalid scheme\n"); return 3; }
                tlast = tn;
            }
            if (tn - t0 > tmax) break;
        }
        since_red++; since_best++;          // count attempts, so that a vertex without flips still leads to a plus
        if (!(K_ > 1 ? flip_scored(&cur) : flip(&cur, 1))) {
            if (L > 0 && since_red > L && cur.r < best + E) { plus(&cur, 1); since_red = 0; last_r = cur.r; }
            if (since_best > R) { cur = pool[rndint(npool)]; since_best = 0; since_red = 0; last_r = cur.r; restarts++; }
            continue;
        }
        if (cur.r < last_r) since_red = 0;
        last_r = cur.r;
        if (cur.r < minr_seen) minr_seen = cur.r;
        if (cur.r < best) {
            int b = verify(&cur);
            printf("[%.1fs] new best r=%d (flips %ld, plus %ld) violated=%d\n", now() - t0, cur.r, n_flips, n_plus, b);
            fflush(stdout);
            if (b) { fprintf(stderr, "internal: invalid scheme\n"); return 3; }
            best = cur.r;
            since_best = 0;
            if (best < r_in) {
                char path[1024]; snprintf(path, sizeof path, "%s-r%d.txt", outp, best);
                write_scheme(path, &cur);
            }
            npool = 0;
            pool[npool++] = cur;
            if (best <= target) break;
        } else if (cur.r == best && npool < POOL && (rnd() % 1000000) == 0) {
            pool[npool++] = cur;
        }
        if (L > 0 && since_red > L && cur.r < best + E) { plus(&cur, 1); since_red = 0; last_r = cur.r; }
        if (since_best > R) { cur = pool[rndint(npool)]; since_best = 0; since_red = 0; last_r = cur.r; restarts++; }
    }
    double el = now() - t0;
    printf("end: start=%d best=%d flips=%ld plus=%ld reductions=%ld restarts=%ld time=%.1fs rate=%.0f/s\n",
           r_in, best, n_flips, n_plus, n_reductions, restarts, el, n_flips / (el > 0 ? el : 1));
    return 0;
}
