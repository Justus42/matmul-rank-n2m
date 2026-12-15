/* Ausserhalb der Stufen, ungeprueft, kein Status.
 *
 * Simulated annealing over kernels (in the sense of fable-kernsatz.md, Satz B) whose terms lie on the
 * lines of a fixed configuration (geometry file written by hesse_lib.export_geometry).
 * A term = (line, ordered triple of special points of that line = corners of colour A, B, C, weight in F_q^E).
 * Stars = geometric coloured points. For a kernel the program computes
 *     D = sum of local weight ranks, rk R, rk Psi, x = 3 rk R - D - rk Psi   (Satz B: x >= 0)
 * and minimises an energy (option energy=, see the comment at the function energy).
 * A kernel with x = 0 gives a method for <3,2,m> with m = 2l - rk R and r = 6m - l products (Satz B (iii)).
 * Hits are printed as lines starting with FOUND and must be re-checked exactly (verify.py).
 *
 * Build: gcc -O2 -o hsearch hsearch.c -lm
 * Usage: hsearch GEOM E L SIGMA SEED RESTARTS ITERS [key=value ...]
 *   keys: t0=1.5 t1=0.15 flexonly=0 nlines=12 (use only the first nlines lines) init=FILE drop=K quiet=0
 *         maxfound=20 seconds=0 (wall-clock limit, 0 = none) dump=0 (1: print the random start kernels, tag RAND;
 *         2: also the final kernel of every restart, tag FINAL) energy=0|1|2 wv= wu= wd= wl= (weights of the energy)
 *         sym=FILE free=F (cyclic symmetry written by symmetry.py; F terms outside the orbits)
 *         kick=K (replace K terms of the init kernel by random terms)
 *         nbhd=1|2|3 part=i/n (exhaustive neighbourhood of the init kernel, see the function neighbourhood;
 *         L, SEED, RESTARTS, ITERS are then ignored)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>

#define MAXQ 16
#define MAXP 64
#define MAXL 32
#define MAXS 8
#define MAXT 64
#define MAXE 8
#define MAXN (2 * MAXT)
typedef uint8_t fe;

static int q;
static fe ADD[MAXQ][MAXQ], MUL[MAXQ][MAXQ], NEG[MAXQ], INV[MAXQ];
static int npts, nlines, nlines_used;
static fe PT[MAXP][3], NRM[MAXL][3];
static int nsp[MAXL], SP[MAXL][MAXS];
static fe ETA[MAXL][MAXS][MAXS][MAXS][3];

typedef struct { int line; int si[3]; fe a[MAXE]; } Term;
typedef struct { int D, rkR, rkPsi, x, erank, deficit; } Res;

static uint64_t rs;
static inline uint64_t rnd(void) { rs ^= rs >> 12; rs ^= rs << 25; rs ^= rs >> 27; return rs * 2685821657736338717ULL; }
static inline int rint_(int n) { return (int)(rnd() % (uint64_t)n); }
static inline double rdbl(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static void die(const char *s) { fprintf(stderr, "%s\n", s); exit(2); }

static void read_geom(const char *path) {
    FILE *f = fopen(path, "r"); if (!f) die("cannot open geometry");
    int v;
    if (fscanf(f, "%d", &q) != 1 || q > MAXQ) die("bad q");
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { if (fscanf(f, "%d", &v) != 1) die("add"); ADD[a][b] = (fe)v; }
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { if (fscanf(f, "%d", &v) != 1) die("mul"); MUL[a][b] = (fe)v; }
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { if (ADD[a][b] == 0) NEG[a] = (fe)b; if (MUL[a][b] == 1) INV[a] = (fe)b; }
    if (fscanf(f, "%d", &npts) != 1 || npts > MAXP) die("npts");
    for (int i = 0; i < npts; i++) for (int c = 0; c < 3; c++) { if (fscanf(f, "%d", &v) != 1) die("pt"); PT[i][c] = (fe)v; }
    if (fscanf(f, "%d", &nlines) != 1 || nlines > MAXL) die("nlines");
    for (int i = 0; i < nlines; i++) {
        for (int c = 0; c < 3; c++) { if (fscanf(f, "%d", &v) != 1) die("nrm"); NRM[i][c] = (fe)v; }
        if (fscanf(f, "%d", &nsp[i]) != 1 || nsp[i] > MAXS) die("nsp");
        for (int s = 0; s < nsp[i]; s++) if (fscanf(f, "%d", &SP[i][s]) != 1) die("sp");
    }
    fclose(f);
    /* frames: g = l1 * PA, h = l2 * PB with g + h = PC, eta = g x h */
    for (int L = 0; L < nlines; L++)
        for (int i = 0; i < nsp[L]; i++) for (int j = 0; j < nsp[L]; j++) for (int k = 0; k < nsp[L]; k++) {
            if (i == j || i == k || j == k) continue;
            fe *A = PT[SP[L][i]], *B = PT[SP[L][j]], *C = PT[SP[L][k]];
            int ok = 0;
            for (int l1 = 1; l1 < q && !ok; l1++) for (int l2 = 1; l2 < q && !ok; l2++) {
                int good = 1;
                for (int c = 0; c < 3; c++) if (ADD[MUL[l1][A[c]]][MUL[l2][B[c]]] != C[c]) good = 0;
                if (good) {
                    fe g[3], h[3];
                    for (int c = 0; c < 3; c++) { g[c] = MUL[l1][A[c]]; h[c] = MUL[l2][B[c]]; }
                    ETA[L][i][j][k][0] = ADD[MUL[g[1]][h[2]]][NEG[MUL[g[2]][h[1]]]];
                    ETA[L][i][j][k][1] = ADD[MUL[g[2]][h[0]]][NEG[MUL[g[0]][h[2]]]];
                    ETA[L][i][j][k][2] = ADD[MUL[g[0]][h[1]]][NEG[MUL[g[1]][h[0]]]];
                    ok = 1;
                }
            }
            if (!ok) die("frame not found (points not collinear?)");
        }
}

static fe pivR[MAXN][MAXN], pivP[MAXN][MAXN];
static uint8_t hasR[MAXN], hasP[MAXN];

static inline int insert_row(fe piv[][MAXN], uint8_t *has, fe *v, int n) {
    for (int c = 0; c < n; c++) {
        fe a = v[c]; if (!a) continue;
        if (has[c]) {
            const fe *mrow = MUL[NEG[a]]; const fe *p = piv[c];
            for (int k = c; k < n; k++) v[k] = ADD[v[k]][mrow[p[k]]];
        } else {
            const fe *mrow = MUL[INV[a]];
            for (int k = 0; k < c; k++) piv[c][k] = 0;
            for (int k = c; k < n; k++) piv[c][k] = mrow[v[k]];
            has[c] = 1; return 1;
        }
    }
    return 0;
}

static int starcnt[3 * MAXP]; static int starterm[3 * MAXP][MAXT];
static fe pivL[MAXT][MAXN]; static uint8_t hasL[MAXT];

static void eval(const Term *T, int ell, int E, Res *res) {
    int n = 2 * ell;
    memset(hasR, 0, n); memset(hasP, 0, n);
    memset(starcnt, 0, sizeof(int) * 3 * npts);
    for (int t = 0; t < ell; t++) for (int c = 0; c < 3; c++) {
        int s = c * npts + SP[T[t].line][T[t].si[c]];
        starterm[s][starcnt[s]++] = t;
    }
    int D = 0, rkR = 0, rkP = 0, deficit = 0;
    fe A[MAXE][MAXT], row[MAXN], prow[MAXN], lrow[MAXN];
    for (int s = 0; s < 3 * npts; s++) {
        int d = starcnt[s]; if (!d) continue;
        int col = s / npts;
        for (int i = 0; i < E; i++) for (int j = 0; j < d; j++) A[i][j] = T[starterm[s][j]].a[i];
        /* row echelon of A (E x d) */
        int rk = 0;
        for (int c = 0; c < d && rk < E; c++) {
            int pr = -1;
            for (int i = rk; i < E; i++) if (A[i][c]) { pr = i; break; }
            if (pr < 0) continue;
            if (pr != rk) for (int j = 0; j < d; j++) { fe tmp = A[rk][j]; A[rk][j] = A[pr][j]; A[pr][j] = tmp; }
            for (int i = rk + 1; i < E; i++) if (A[i][c]) {
                const fe *mrow = MUL[NEG[MUL[A[i][c]][INV[A[rk][c]]]]];
                for (int j = c; j < d; j++) A[i][j] = ADD[A[i][j]][mrow[A[rk][j]]];
            }
            rk++;
        }
        D += rk;
        /* local rank psi_s of the tensors a_t (x) eta_t, t in the star */
        int psi = 0; memset(hasL, 0, d);
        for (int b = 0; b < rk && psi < d; b++) for (int cc = 0; cc < 3; cc++) {
            for (int j = 0; j < d; j++) lrow[j] = MUL[A[b][j]][NRM[T[starterm[s][j]].line][cc]];
            psi += insert_row((fe (*)[MAXN])pivL, hasL, lrow, d);
        }
        deficit += 2 * rk - psi;
        for (int b = 0; b < rk; b++) {
            memset(row, 0, n);
            for (int j = 0; j < d; j++) {
                fe v = A[b][j]; if (!v) continue;
                int t = starterm[s][j];
                if (col == 0) row[2 * t + 1] = v;
                else if (col == 1) row[2 * t] = NEG[v];
                else { row[2 * t] = v; row[2 * t + 1] = NEG[v]; }
            }
            for (int cc = 0; cc < 3; cc++) {
                memset(prow, 0, n);
                for (int j = 0; j < d; j++) {
                    int t = starterm[s][j];
                    fe et = ETA[T[t].line][T[t].si[0]][T[t].si[1]][T[t].si[2]][cc];
                    prow[2 * t] = MUL[row[2 * t]][et]; prow[2 * t + 1] = MUL[row[2 * t + 1]][et];
                }
                rkP += insert_row(pivP, hasP, prow, n);
            }
            rkR += insert_row(pivR, hasR, row, n);
        }
    }
    /* rank of the weight matrix */
    fe W[MAXE][MAXT]; int er = 0;
    for (int i = 0; i < E; i++) for (int t = 0; t < ell; t++) W[i][t] = T[t].a[i];
    for (int c = 0; c < ell && er < E; c++) {
        int pr = -1;
        for (int i = er; i < E; i++) if (W[i][c]) { pr = i; break; }
        if (pr < 0) continue;
        if (pr != er) for (int j = 0; j < ell; j++) { fe tmp = W[er][j]; W[er][j] = W[pr][j]; W[pr][j] = tmp; }
        for (int i = er + 1; i < E; i++) if (W[i][c]) {
            const fe *mrow = MUL[NEG[MUL[W[i][c]][INV[W[er][c]]]]];
            for (int j = c; j < ell; j++) W[i][j] = ADD[W[i][j]][mrow[W[er][j]]];
        }
        er++;
    }
    res->D = D; res->rkR = rkR; res->rkPsi = rkP; res->x = 3 * rkR - D - rkP; res->erank = er; res->deficit = deficit;
}

static int flexonly = 0;
static void rand_weight(fe *a, int E) {
    for (;;) {
        double u = rdbl();
        memset(a, 0, MAXE);
        if (u < 0.45) a[rint_(E)] = 1;
        else if (u < 0.75) { a[rint_(E)] = 1; a[rint_(E)] = (fe)(1 + rint_(q - 1)); }
        else for (int i = 0; i < E; i++) a[i] = (fe)rint_(q);
        for (int i = 0; i < E; i++) if (a[i]) return;
    }
}
static void rand_triple(Term *t) {
    int ns = flexonly ? 3 : nsp[t->line];
    do { t->si[0] = rint_(ns); t->si[1] = rint_(ns); t->si[2] = rint_(ns); }
    while (t->si[0] == t->si[1] || t->si[0] == t->si[2] || t->si[1] == t->si[2]);
}
static void rand_term(Term *t, int E) { t->line = rint_(nlines_used); rand_triple(t); rand_weight(t->a, E); }

static void print_kernel(const char *tag, const Term *T, int ell, int E, const Res *r, long it, int restart) {
    printf("%s q=%d E=%d l=%d D=%d rkR=%d rkPsi=%d x=%d e=%d m=%d r=%d restart=%d it=%ld |", tag, q, E, ell, r->D, r->rkR,
           r->rkPsi, r->x, r->erank, 2 * ell - r->rkR, 6 * (2 * ell - r->rkR) - ell, restart, it);
    for (int t = 0; t < ell; t++) {
        printf(" %d:%d,%d,%d:", T[t].line, SP[T[t].line][T[t].si[0]], SP[T[t].line][T[t].si[1]], SP[T[t].line][T[t].si[2]]);
        for (int i = 0; i < E; i++) printf("%x", T[t].a[i]);
    }
    printf("\n"); fflush(stdout);
}

static int read_init(const char *path, Term *T, int E) {
    /* lines of the form: line pA pB pC w0 w1 ... (point ids, weights decimal) */
    FILE *f = fopen(path, "r"); if (!f) die("cannot open init");
    int n = 0, L, p[3];
    while (fscanf(f, "%d %d %d %d", &L, &p[0], &p[1], &p[2]) == 4) {
        T[n].line = L;
        for (int c = 0; c < 3; c++) {
            int s = -1; for (int k = 0; k < nsp[L]; k++) if (SP[L][k] == p[c]) s = k;
            if (s < 0) die("init: point not on line");
            T[n].si[c] = s;
        }
        memset(T[n].a, 0, MAXE);
        for (int i = 0; i < E; i++) { int v; if (fscanf(f, "%d", &v) != 1) die("init weight"); T[n].a[i] = (fe)v; }
        n++;
    }
    fclose(f); return n;
}

/* Optional cyclic symmetry <g> of order symn: g acts on points (gP), lines (gL), colours (gC) and weights (gM).
 * The annealer then moves symk orbit representatives and symf free terms; the kernel is the union of the orbits. */
static int symn = 1, gP[MAXP], gL[MAXL], gC[3]; static fe gM[MAXE][MAXE];
static void read_sym(const char *path, int E) {
    FILE *f = fopen(path, "r"); if (!f) die("cannot open symmetry file");
    int e2, v;
    if (fscanf(f, "%d %d", &symn, &e2) != 2 || e2 != E) die("symmetry file: wrong weight dimension");
    for (int i = 0; i < npts; i++) if (fscanf(f, "%d", &gP[i]) != 1) die("bad symmetry file");
    for (int i = 0; i < nlines; i++) if (fscanf(f, "%d", &gL[i]) != 1) die("bad symmetry file");
    for (int i = 0; i < 3; i++) if (fscanf(f, "%d", &gC[i]) != 1) die("bad symmetry file");
    for (int i = 0; i < E; i++) for (int j = 0; j < E; j++) { if (fscanf(f, "%d", &v) != 1) die("bad symmetry file"); gM[i][j] = (fe)v; }
    fclose(f);
}
static void apply_g(const Term *in, Term *out, int E) {
    out->line = gL[in->line];
    for (int c = 0; c < 3; c++) {
        int p = gP[SP[in->line][in->si[c]]], slot = -1;
        for (int k = 0; k < nsp[out->line]; k++) if (SP[out->line][k] == p) slot = k;
        if (slot < 0) die("symmetry does not map the special points of a line to those of its image");
        out->si[gC[c]] = slot;
    }
    memset(out->a, 0, MAXE);
    for (int i = 0; i < E; i++) { fe v = 0; for (int j = 0; j < E; j++) v = ADD[v][MUL[gM[i][j]][in->a[j]]]; out->a[i] = v; }
}
static int expand(const Term *T, int symk, int symf, Term *X, int E) {
    int n = 0;
    for (int i = 0; i < symk; i++) { X[n] = T[i]; for (int j = 1; j < symn; j++) { apply_g(&X[n + j - 1], &X[n + j], E); } n += symn; }
    for (int i = 0; i < symf; i++) X[n++] = T[symk + i];
    return n;
}

/* Exhaustive neighbourhoods of an init kernel (option nbhd=):
 *   nbhd=1: remove one term, add one arbitrary term (same l);  nbhd=2: remove two terms, add one (l - 1);
 *   nbhd=3: remove two terms, add two (same l).
 * The added term runs over all lines, all ordered triples of special points and all weights up to scaling. */
static int next_weight(fe *a, int E) {          /* next vector with first non-zero entry 1; returns 0 at the end */
    for (;;) {
        int i = E - 1;
        while (i >= 0 && a[i] == q - 1) a[i--] = 0;
        if (i < 0) return 0;
        a[i]++;
        int f = 0; while (f < E && !a[f]) f++;
        if (f < E && a[f] == 1) return 1;
    }
}
static int same_term(const Term *a, const Term *b, int E) {
    if (a->line != b->line || a->si[0] != b->si[0] || a->si[1] != b->si[1] || a->si[2] != b->si[2]) return 0;
    int f = 0; while (f < E && !a->a[f] && !b->a[f]) f++;
    if (f == E || !a->a[f] || !b->a[f]) return 0;
    fe c = MUL[b->a[f]][INV[a->a[f]]];
    for (int i = 0; i < E; i++) if (MUL[c][a->a[i]] != b->a[i]) return 0;
    return 1;
}
static void print_kernel(const char *tag, const Term *T, int ell, int E, const Res *r, long it, int restart);
static void neighbourhood2(const Term *I0, int n0, int E, int sig, int part, int parts) {
    /* all candidate terms */
    long cap = 1 << 16, nc = 0; Term *C = malloc(sizeof(Term) * cap), N;
    for (N.line = 0; N.line < nlines_used; N.line++) {
        int ns = flexonly ? 3 : nsp[N.line];
        for (N.si[0] = 0; N.si[0] < ns; N.si[0]++) for (N.si[1] = 0; N.si[1] < ns; N.si[1]++) for (N.si[2] = 0; N.si[2] < ns; N.si[2]++) {
            if (N.si[0] == N.si[1] || N.si[0] == N.si[2] || N.si[1] == N.si[2]) continue;
            memset(N.a, 0, MAXE);
            while (next_weight(N.a, E)) { if (nc == cap) { cap *= 2; C = realloc(C, sizeof(Term) * cap); } C[nc++] = N; }
        }
    }
    Term T[MAXT]; Res r; long hist[64]; memset(hist, 0, sizeof hist);
    long evals = 0, found = 0, trivial = 0; int job = 0;
    for (int i = 0; i < n0; i++) for (int j = i + 1; j < n0; j++, job++) {
        if (job % parts != part) continue;
        int n = 0;
        for (int t = 0; t < n0; t++) if (t != i && t != j) T[n++] = I0[t];
        for (long a = 0; a < nc; a++) { T[n] = C[a];
            for (long b = a + 1; b < nc; b++) { T[n + 1] = C[b];
                eval(T, n0, E, &r); evals++;
                if (r.x < 64) hist[r.x]++;
                if (r.x == 0 && r.rkR - n0 >= sig) {
                    if ((same_term(&C[a], &I0[i], E) && same_term(&C[b], &I0[j], E)) || (same_term(&C[a], &I0[j], E) && same_term(&C[b], &I0[i], E))) { trivial++; continue; }
                    found++; print_kernel("FOUND", T, n0, E, &r, job, i);
                }
            }
        }
    }
    printf("NBHD q=%d E=%d init-l=%d l=%d removed=2 added=2 candidates=%ld part=%d/%d evals=%ld found=%ld (not counting %ld returns of the removed terms) x histogram:",
           q, E, n0, n0, nc, part, parts, evals, found, trivial);
    for (int i = 0; i < 64; i++) if (hist[i]) printf(" x=%d:%ld", i, hist[i]);
    printf("\n"); free(C);
}
static void neighbourhood(const Term *I0, int n0, int E, int nb, int sig, int part, int parts) {
    if (nb == 3) { neighbourhood2(I0, n0, E, sig, part, parts); return; }
    Term T[MAXT]; Res r; long hist[64]; memset(hist, 0, sizeof hist);
    long evals = 0, found = 0, trivial = 0; int ell = n0 - nb + 1, job = 0;
    for (int i = 0; i < n0; i++) for (int j = (nb == 2 ? i + 1 : i); j < (nb == 2 ? n0 : i + 1); j++, job++) {
        if (job % parts != part) continue;
        int n = 0;
        for (int t = 0; t < n0; t++) if (t != i && t != j) T[n++] = I0[t];
        Term *N = &T[n];
        for (N->line = 0; N->line < nlines_used; N->line++) {
            int ns = flexonly ? 3 : nsp[N->line];
            for (N->si[0] = 0; N->si[0] < ns; N->si[0]++) for (N->si[1] = 0; N->si[1] < ns; N->si[1]++) for (N->si[2] = 0; N->si[2] < ns; N->si[2]++) {
                if (N->si[0] == N->si[1] || N->si[0] == N->si[2] || N->si[1] == N->si[2]) continue;
                memset(N->a, 0, MAXE);
                while (next_weight(N->a, E)) {
                    eval(T, ell, E, &r); evals++;
                    if (r.x < 64) hist[r.x]++;
                    if (r.x == 0 && r.rkR - ell >= sig) {
                        if (nb == 1 && same_term(N, &I0[i], E)) { trivial++; continue; }
                        found++; print_kernel("FOUND", T, ell, E, &r, job, i);
                    }
                }
            }
        }
    }
    printf("NBHD q=%d E=%d init-l=%d l=%d removed=%d added=1 part=%d/%d evals=%ld found=%ld (not counting %ld returns of the removed term) x histogram:",
           q, E, n0, ell, nb, part, parts, evals, found, trivial);
    for (int i = 0; i < 64; i++) if (hist[i]) printf(" x=%d:%ld", i, hist[i]);
    printf("\n");
}

/* energy 0: x plus a penalty for missing sigma.
 * energy 1: distance to the signature of the known blocks (class M):
 *   Psi injective (rkPsi = 2l), rkR = D - e, D = l + 3E/2, weights span K^E.
 *   Energy 0 in mode 1 implies x = 0 and sigma = E/2.
 * energy 2: the same signature through the star balance (see stars.py):
 *   deficit = sum (2 rho_s - psi_s) = 0, dim Sol_sc = D - rkR = E, dim Sol_vec = 2D - deficit - rkPsi = 3E,
 *   D = l + 3E/2.  Energy 0 in mode 2 implies x = 0 and sigma = E/2. */
static int emode = 0; static double WV = 1.0, WU = 2.0, WD = 1.0, WL = 1.0;
static double energy(const Res *r, int ell, int E, int sig) {
    if (emode == 0) { int d = sig - (r->rkR - ell); return r->x + 3.0 * (d > 0 ? d : 0); }
    int v = 2 * ell - r->rkPsi, u = r->D - r->erank - r->rkR, d = 2 * r->D - 2 * ell - 3 * E;
    if (d < 0) d = -d;
    if (emode == 1) return WV * v + WU * u + WD * d + 4.0 * (E - r->erank);
    int sv = 2 * r->D - r->deficit - r->rkPsi - 3 * E, su = r->D - r->rkR - E;
    if (sv < 0) sv = -sv;
    if (su < 0) su = -su;
    return WL * r->deficit + WV * sv + WU * su + WD * d + 4.0 * (E - r->erank);
}

int main(int argc, char **argv) {
    if (argc < 8) die("usage: hsearch GEOM E L SIGMA SEED RESTARTS ITERS [key=value ...]");
    read_geom(argv[1]);
    int E = atoi(argv[2]), ell = atoi(argv[3]), sig = atoi(argv[4]);
    uint64_t seed = strtoull(argv[5], 0, 10); int restarts = atoi(argv[6]); long iters = atol(argv[7]);
    double t0 = 1.5, t1 = 0.15, seconds = 0; int quiet = 0, drop = 0, maxfound = 20, dump = 0, symf = 0, kick = 0, nbhd = 0, part = 0, parts = 1; const char *init = 0, *sym = 0;
    nlines_used = nlines;
    for (int i = 8; i < argc; i++) {
        if (!strncmp(argv[i], "t0=", 3)) t0 = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "t1=", 3)) t1 = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "flexonly=", 9)) flexonly = atoi(argv[i] + 9);
        else if (!strncmp(argv[i], "nlines=", 7)) nlines_used = atoi(argv[i] + 7);
        else if (!strncmp(argv[i], "init=", 5)) init = argv[i] + 5;
        else if (!strncmp(argv[i], "drop=", 5)) drop = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "quiet=", 6)) quiet = atoi(argv[i] + 6);
        else if (!strncmp(argv[i], "maxfound=", 9)) maxfound = atoi(argv[i] + 9);
        else if (!strncmp(argv[i], "seconds=", 8)) seconds = atof(argv[i] + 8);
        else if (!strncmp(argv[i], "dump=", 5)) dump = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "energy=", 7)) emode = atoi(argv[i] + 7);
        else if (!strncmp(argv[i], "wv=", 3)) WV = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "wu=", 3)) WU = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "wd=", 3)) WD = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "wl=", 3)) WL = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "sym=", 4)) sym = argv[i] + 4;
        else if (!strncmp(argv[i], "free=", 5)) symf = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "kick=", 5)) kick = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "nbhd=", 5)) nbhd = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "part=", 5)) { if (sscanf(argv[i] + 5, "%d/%d", &part, &parts) != 2) die("part=i/n"); }
        else die("unknown option");
    }
    if (ell > MAXT || E > MAXE) die("too large");
    rs = seed * 0x9E3779B97F4A7C15ULL + 0x1234567ULL; for (int i = 0; i < 10; i++) rnd();
    Term T[MAXT], S[MAXT], I0[MAXT], X[MAXT]; Res r, rn;
    int ns = ell, symk = 0;
    if (sym) {
        if (init) die("sym= and init= cannot be combined");
        read_sym(sym, E);
        if ((ell - symf) % symn || ell - symf <= 0) die("L minus free must be a positive multiple of the symmetry order");
        symk = (ell - symf) / symn; ns = symk + symf;
    }
    int n0 = init ? read_init(init, I0, E) : 0;
    if (init) {
        eval(I0, n0, E, &r);
        print_kernel("INIT", I0, n0, E, &r, 0, -1);
        if (nbhd) { neighbourhood(I0, n0, E, nbhd, sig, part, parts); return 0; }
        if (n0 - drop != ell) die("init size minus drop must equal L");
    }
    long hist[64]; memset(hist, 0, sizeof hist);
    long evals = 0; int found = 0; time_t start = time(0);
    for (int rst = 0; rst < restarts && found < maxfound; rst++) {
        if (seconds > 0 && difftime(time(0), start) > seconds) break;
        if (init) {
            memcpy(T, I0, sizeof(Term) * n0);
            int n = n0;
            for (int d = 0; d < drop; d++) { int k = rint_(n); T[k] = T[n - 1]; n--; }
            /* kick: replace `kick` different terms by random terms */
            for (int d = 0; d < kick && d < n; d++) { int k = d + rint_(n - d); Term tmp = T[d]; T[d] = T[k]; T[k] = tmp; rand_term(&T[d], E); }
        } else for (int t = 0; t < ns; t++) rand_term(&T[t], E);
        const Term *K = T;
        if (sym) { expand(T, symk, symf, X, E); K = X; }
        eval(K, ell, E, &r); evals++;
        if (dump) print_kernel("RAND", K, ell, E, &r, 0, rst);
        double en = energy(&r, ell, E, sig), beste = en;
        int bestx = 99;
        for (long it = 0; it < iters; it++) {
            double temp = t0 * pow(t1 / t0, (double)it / (double)iters);
            memcpy(S, T, sizeof(Term) * ns);
            int k = rint_(ns); double u = rdbl();
            if (u < 0.22) rand_weight(T[k].a, E);
            else if (u < 0.37) { int j = rint_(ns); memcpy(T[k].a, T[j].a, MAXE); }
            else if (u < 0.50) {
                int j = rint_(ns); fe c = (fe)(1 + rint_(q - 1)); int nz = 0;
                if (rdbl() < 0.5) T[k].a[rint_(E)] = ADD[T[k].a[rint_(E)]][c];
                else for (int i = 0; i < E; i++) T[k].a[i] = ADD[T[k].a[i]][MUL[c][T[j].a[i]]];
                for (int i = 0; i < E; i++) if (T[k].a[i]) nz = 1;
                if (!nz) rand_weight(T[k].a, E);
            }
            else if (u < 0.68) rand_triple(&T[k]);
            else if (u < 0.82) { T[k].line = rint_(nlines_used); rand_triple(&T[k]); }
            else if (u < 0.92) {
                int j = rint_(ns); T[k].line = T[j].line; memcpy(T[k].si, T[j].si, sizeof T[k].si);
                int c = rint_(3), ns = flexonly ? 3 : nsp[T[k].line], tries = 0;
                do { T[k].si[c] = rint_(ns); tries++; }
                while ((T[k].si[0] == T[k].si[1] || T[k].si[0] == T[k].si[2] || T[k].si[1] == T[k].si[2]) && tries < 50);
                if (T[k].si[0] == T[k].si[1] || T[k].si[0] == T[k].si[2] || T[k].si[1] == T[k].si[2]) rand_triple(&T[k]);
            }
            else { int j = rint_(ns); Term tmp = T[k]; T[k].line = T[j].line; memcpy(T[k].si, T[j].si, sizeof tmp.si);
                   T[j].line = tmp.line; memcpy(T[j].si, tmp.si, sizeof tmp.si); }
            if (sym) expand(T, symk, symf, X, E);
            eval(K, ell, E, &rn); evals++;
            double e2 = energy(&rn, ell, E, sig);
            if (e2 <= en || rdbl() < exp((en - e2) / temp)) {
                en = e2; r = rn; if (en < beste) beste = en;
                if (r.rkR - ell >= sig && r.x < bestx) bestx = r.x;
                if (r.x == 0 && r.rkR - ell >= sig) {
                    print_kernel("FOUND", K, ell, E, &r, it, rst); found++;
                    break;
                }
            } else memcpy(T, S, sizeof(Term) * ns);
        }
        if (bestx < 64) hist[bestx]++;
        if (!quiet) { printf("restart %d: best x = %d (sigma >= %d) best energy %.1f; final D=%d rkR=%d rkPsi=%d x=%d e=%d\n", rst, bestx, sig, beste, r.D, r.rkR, r.rkPsi, r.x, r.erank); fflush(stdout); }
        if (dump == 2) { if (sym) expand(T, symk, symf, X, E); print_kernel("FINAL", K, ell, E, &r, iters, rst); }
    }
    printf("SUMMARY q=%d E=%d l=%d sigma=%d seed=%llu flexonly=%d nlines=%d evals=%ld found=%d seconds=%.0f best-x histogram:",
           q, E, ell, sig, (unsigned long long)seed, flexonly, nlines_used, evals, found, difftime(time(0), start));
    for (int i = 0; i < 64; i++) if (hist[i]) printf(" x=%d:%ld", i, hist[i]);
    printf("\n");
    return 0;
}
