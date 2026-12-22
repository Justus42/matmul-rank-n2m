/*
 * Exhaustive check of the normal price with a common direction alpha.
 *
 * A = F2^3, M = F2^4, alpha = e_3 in M (GL(M) moves any alpha != 0 there).
 * For every 7-tuple (N_P)_P of subspaces of M with alpha in N_P for all P
 * (equivalently: a subspace of M/alpha = F2^3 at each of the 7 points,
 * 16^7 tuples) compute directly
 *   U       = span{ P (x) P (x) eta : eta in N_P }   inside A (x) A (x) M,
 *   Normals = span{ f (x) eta : f(P) = 0, eta in N_P } inside A* (x) M,
 * and record dim U for the tuples with full normal span (dim 12).
 * Claim checked: min dim U = 11 (so dim U >= 11 whenever the normal span
 * is full and all seven P^2 (x) alpha lie in U).  Also cross-checks
 *   dim U = sum dim N_P - dim (cap N_P)
 * at every tuple.
 * Own code, C99, no libraries.
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

typedef struct { uint64_t row[32]; int n; } Ech;

static int ech_add(Ech *e, uint64_t v) {
    for (int i = 0; i < e->n; i++) {
        uint64_t r = e->row[i];
        uint64_t hb = (uint64_t)1 << (63 - __builtin_clzll(r));
        if (v & hb) v ^= r;
    }
    if (!v) return 0;
    /* keep rows with distinct leading bits: reduce existing rows by v */
    uint64_t hv = (uint64_t)1 << (63 - __builtin_clzll(v));
    for (int i = 0; i < e->n; i++)
        if (e->row[i] & hv) e->row[i] ^= v;
    e->row[e->n++] = v;
    return 1;
}

static int par(unsigned x) { return __builtin_parity(x); }

/* subspaces of F2^3: generator lists and membership masks (8-bit) */
static int nsub = 0;
static int sub_ngen[16], sub_gen[16][3], sub_dim[16];
static unsigned sub_mask[16];

static void make_subspaces(void) {
    unsigned seen[256] = {0};
    for (unsigned g = 0; g < 512; g++) {      /* up to 3 generators */
        int gens[3] = { g & 7, (g >> 3) & 7, (g >> 6) & 7 };
        unsigned mask = 1;                   /* contains 0 */
        for (int k = 0; k < 3; k++) {
            unsigned add = 0;
            for (int x = 0; x < 8; x++)
                if (mask >> x & 1) add |= 1u << (x ^ gens[k]);
            mask |= add;
        }
        if (seen[mask]) continue;
        seen[mask] = 1;
        int d = __builtin_popcount(mask);
        int dim = d == 1 ? 0 : d == 2 ? 1 : d == 4 ? 2 : 3;
        /* basis by greedy */
        Ech e; e.n = 0;
        int ng = 0;
        for (int x = 1; x < 8; x++)
            if ((mask >> x & 1) && ech_add(&e, x)) sub_gen[nsub][ng++] = x;
        if (ng != dim) { fprintf(stderr, "dim error\n"); exit(1); }
        sub_ngen[nsub] = ng; sub_dim[nsub] = dim; sub_mask[nsub] = mask;
        nsub++;
    }
    if (nsub != 16) { fprintf(stderr, "expected 16 subspaces\n"); exit(1); }
}

/* U vector: P(x)P(x)eta, bit ((i*3+j)*4 + b); normal: f(x)eta, bit i*4+b */
static uint64_t uvec(int P, int eta) {
    uint64_t v = 0;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++)
        if ((P >> i & 1) && (P >> j & 1))
            for (int b = 0; b < 4; b++)
                if (eta >> b & 1) v |= (uint64_t)1 << ((i * 3 + j) * 4 + b);
    return v;
}
static uint64_t nvec(int f, int eta) {
    uint64_t v = 0;
    for (int i = 0; i < 3; i++) if (f >> i & 1)
        for (int b = 0; b < 4; b++)
            if (eta >> b & 1) v |= (uint64_t)1 << (i * 4 + b);
    return v;
}

#define ALPHA 8
static long long hist_full[40], hist_all[40];
static long long leaves = 0, formula_bad = 0;
static int choice[8];
static long long min_examples = 0;
static int min_full = 99;

static void dfs(int P, Ech U, Ech Nn, int sumdim, unsigned capmask) {
    if (P == 8) {
        leaves++;
        int capdim = __builtin_popcount(capmask);
        capdim = capdim == 1 ? 0 : capdim == 2 ? 1 : capdim == 4 ? 2 : 3;
        /* N_P = <alpha> + lift: dim N_P = 1 + dim Nbar_P; cap has 1 + capdim */
        int formula = (sumdim + 7) - (capdim + 1);
        if (formula != U.n) formula_bad++;
        hist_all[U.n]++;
        if (Nn.n == 12) {
            hist_full[U.n]++;
            if (U.n < min_full) min_full = U.n;
            if (U.n == 11 && min_examples < 3) {
                min_examples++;
                printf("example dim U = %d:", U.n);
                for (int q = 1; q < 8; q++) {
                    printf(" P%d:{", q);
                    for (int x = 1; x < 8; x++)
                        if (sub_mask[choice[q]] >> x & 1) printf("%d,", x);
                    printf("}");
                }
                printf("  (subspaces of M/alpha, alpha common)\n");
            }
        }
        return;
    }
    for (int s = 0; s < nsub; s++) {
        Ech U2 = U, N2 = Nn;
        choice[P] = s;
        int etas[4], ne = 0;
        etas[ne++] = ALPHA;
        for (int k = 0; k < sub_ngen[s]; k++) etas[ne++] = sub_gen[s][k];
        for (int k = 0; k < ne; k++) {
            ech_add(&U2, uvec(P, etas[k]));
            for (int f = 1; f < 8; f++)
                if (!par(f & P)) ech_add(&N2, nvec(f, etas[k]));
        }
        dfs(P + 1, U2, N2, sumdim + sub_dim[s], capmask & sub_mask[s]);
    }
}

int main(void) {
    make_subspaces();
    /* sanity: the seven P(x)P span 6 dims with the single full relation */
    Ech s; s.n = 0;
    uint64_t tot = 0;
    for (int P = 1; P < 8; P++) { ech_add(&s, uvec(P, 1)); tot ^= uvec(P, 1); }
    if (s.n != 6 || tot != 0) { fprintf(stderr, "Fano relation fails\n"); return 1; }
    Ech U0, N0; U0.n = 0; N0.n = 0;
    dfs(1, U0, N0, 0, 0xFF);
    printf("tuples: %lld (expected %d)\n", leaves, 16*16*16*16*16*16*16);
    printf("formula dim U = sum dim N_P - dim cap N_P violated: %lld\n", formula_bad);
    printf("full normal span, histogram of dim U:\n");
    for (int d = 0; d < 40; d++)
        if (hist_full[d]) printf("  dim U = %2d : %lld\n", d, hist_full[d]);
    printf("minimum dim U with full normal span: %d\n", min_full);
    if (leaves != 268435456LL || formula_bad || min_full != 11) {
        printf("UNEXPECTED\n");
        return 1;
    }
    printf("OK: dim U >= 11, attained\n");
    return 0;
}
