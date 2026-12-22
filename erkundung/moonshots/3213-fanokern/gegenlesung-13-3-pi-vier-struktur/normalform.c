/*
 * Independent exhaustive check of the 18-bit normal form (K13 par. 4, F5 par. 6).
 *
 * Coordinates (own choice):
 *   A = F_2^3, U = 4 (bit 2), B = A/<U> read on bits 0,1, pi(P) = P & 3.
 *   Z = A (x) F_2^3  (+)  B, an element z = (a_0, a_1, a_2, b) packed as
 *       a_i in bits 3i..3i+2, b in bits 9..10 (11 bits).
 *   A (x) Z packed as 33 bits: x (x) z puts z at offset 11k for every k with x_k = 1.
 *   A right value R(P,h), h = (alpha in F_2^3, d in F_2):
 *       a_i = alpha_i * P, b = d * pi(P).
 *   eta(z) = sum_i F_i(a_i) + T(b), F_i : A -> B, T : B -> B.
 *   Normalisation: entry (out 0, in 0) of every F_i and of T is zero;
 *   free bits: F_i entries (0,1),(0,2),(1,0),(1,1),(1,2) and T entries (0,1),(1,0),(1,1).
 *
 * For every form the program computes, directly from tensors (no rank formula):
 *   pure  = rank of span{ P (x) R(P,h) : eta(R(P,h)) in <pi(P)> (= 0 at U) }
 *   strict  = rank of pure hull + { q (x) R(p,h) : condition at p, q, p+q }      (K13)
 *   relaxed = rank of pure hull + cross vectors where, if U lies on the line,
 *             the psi-values are b*d0, b*d1, b*(d0+d1) with free d0, d1 and the
 *             eta-condition is only "in <b>"                                    (F5)
 * It also evaluates the rank formula (5) and counts disagreements with the direct rank.
 *
 * Usage: normalform            full run, histograms on stdout
 *        normalform sample N   per-form triples for forms with index % N == 0
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define U 4
static int F[3][8];   /* F_i(a) for a in A */
static int T[4];      /* T(b) */

static int pi_(int P) { return P & 3; }

static int apply_mat(int m /* 2x3 or 2x2 matrix, row-major bits: row o, col k at bit 3*o+k */, int x, int ncols) {
    int out = 0;
    for (int o = 0; o < 2; o++) {
        int acc = 0;
        for (int k = 0; k < ncols; k++)
            if (((m >> (3 * o + k)) & 1) && ((x >> k) & 1)) acc ^= 1;
        out |= acc << o;
    }
    return out;
}

static void decode(uint32_t f) {
    /* bits 0..14: F_0..F_2 (5 bits each), bits 15..17: T */
    static const int fpos[5] = {1, 2, 3, 4, 5};   /* positions 3*o+k: (0,1)=1,(0,2)=2,(1,0)=3,(1,1)=4,(1,2)=5 */
    static const int tpos[3] = {1, 3, 4};         /* (0,1)=1,(1,0)=3,(1,1)=4 in the same packing with 3 columns */
    for (int i = 0; i < 3; i++) {
        int m = 0;
        for (int j = 0; j < 5; j++)
            if ((f >> (5 * i + j)) & 1) m |= 1 << fpos[j];
        for (int a = 0; a < 8; a++) F[i][a] = apply_mat(m, a, 3);
    }
    int m = 0;
    for (int j = 0; j < 3; j++)
        if ((f >> (15 + j)) & 1) m |= 1 << tpos[j];
    for (int b = 0; b < 4; b++) T[b] = apply_mat(m, b, 2);
}

static int zpack(int a0, int a1, int a2, int b) { return a0 | (a1 << 3) | (a2 << 6) | (b << 9); }

static int eta(int z) {
    return F[0][z & 7] ^ F[1][(z >> 3) & 7] ^ F[2][(z >> 6) & 7] ^ T[(z >> 9) & 3];
}

static int Rval(int P, int h) {
    int al = h & 7, d = (h >> 3) & 1;
    return zpack((al & 1) ? P : 0, (al & 2) ? P : 0, (al & 4) ? P : 0, d ? pi_(P) : 0);
}

static int in_line(int v, int b) { return v == 0 || v == b; }  /* v in <b>, b in B */

static int ok_pure(int P, int z) {
    int e = eta(z);
    if (pi_(P) == 0) return e == 0;
    return in_line(e, pi_(P));
}

static uint64_t tens(int x, int z) {
    uint64_t v = 0;
    for (int k = 0; k < 3; k++)
        if ((x >> k) & 1) v ^= ((uint64_t)z) << (11 * k);
    return v;
}

typedef struct { uint64_t row[33]; int r; } basis_t;

static int badd(basis_t *B, uint64_t v) {
    for (int k = 32; k >= 0; k--) {
        if (!((v >> k) & 1)) continue;
        if (B->row[k]) v ^= B->row[k];
        else { B->row[k] = v; B->r++; return 1; }
    }
    return 0;
}

static int rank_rows(int *rows, int n, int nbits) {
    int piv[8] = {0};
    int r = 0;
    for (int i = 0; i < n; i++) {
        int v = rows[i];
        for (int k = nbits - 1; k >= 0; k--) {
            if (!((v >> k) & 1)) continue;
            if (piv[k]) v ^= piv[k];
            else { piv[k] = v; r++; break; }
        }
    }
    return r;
}

/* rank formula (5): 23 - h - r + g */
static int formula5(void) {
    int rows[16], nrows = 0, h = 0;
    /* parameters: bits 0..2 alpha, bit 3 d */
    for (int P = 1; P < 8; P++) {
        if (P == U) continue;
        int pb = pi_(P);
        /* functional on B vanishing on pb */
        int row = 0;
        for (int k = 0; k < 4; k++) {
            int e = eta(Rval(P, 1 << k));
            /* lambda(e): B -> F_2 with kernel <pb>; B basis bits 0,1 */
            int lam;
            if (pb == 1) lam = (e >> 1) & 1;
            else if (pb == 2) lam = e & 1;
            else lam = (e & 1) ^ ((e >> 1) & 1);  /* pb == 3 */
            row |= lam << k;
        }
        if (row) h++;
        rows[nrows++] = row;
    }
    int urows[2] = {0, 0};
    for (int k = 0; k < 3; k++) {          /* d invisible at U */
        int e = eta(Rval(U, 1 << k));
        urows[0] |= (e & 1) << k;
        urows[1] |= ((e >> 1) & 1) << k;
    }
    int r = rank_rows(urows, 2, 4);
    rows[nrows++] = urows[0];
    rows[nrows++] = urows[1];
    int g = rank_rows(rows, nrows, 4);
    return 23 - h - r + g;
}

static void evaluate(uint32_t f, int *pure, int *strict, int *relaxed, int *form5) {
    decode(f);
    basis_t Bp; memset(&Bp, 0, sizeof Bp);
    for (int P = 1; P < 8; P++)
        for (int h = 0; h < 16; h++) {
            int z = Rval(P, h);
            if (ok_pure(P, z)) badd(&Bp, tens(P, z));
        }
    *pure = Bp.r;
    *form5 = formula5();
    basis_t Bs = Bp, Br = Bp;
    for (int p = 1; p < 8; p++)
        for (int q = 1; q < 8; q++) {
            if (p == q) continue;
            int r = p ^ q;
            /* strict: common h, every value of the form R(l,h) */
            for (int h = 0; h < 16; h++) {
                int zp = Rval(p, h), zq = Rval(q, h), zr = Rval(r, h);
                if (ok_pure(p, zp) && ok_pure(q, zq) && ok_pure(r, zr)) {
                    uint64_t v = tens(q, zp);
                    badd(&Bs, v);
                    badd(&Br, v);   /* strict set is contained in the relaxed set */
                }
            }
            if (p != U && q != U && r != U) continue;   /* relaxed = strict off U */
            int b = (p == U) ? pi_(q) : pi_(p);
            for (int al = 0; al < 8; al++)
                for (int d0 = 0; d0 < 2; d0++)
                    for (int d1 = 0; d1 < 2; d1++) {
                        int pts[3] = {p, q, r};
                        int bv[3] = {d0 ? b : 0, d1 ? b : 0, (d0 ^ d1) ? b : 0};
                        int z[3], good = 1;
                        for (int c = 0; c < 3; c++) {
                            int l = pts[c];
                            z[c] = zpack((al & 1) ? l : 0, (al & 2) ? l : 0, (al & 4) ? l : 0, bv[c]);
                            if (l != U && !in_line(eta(z[c]), b)) good = 0;
                        }
                        if (good) badd(&Br, tens(q, z[0]));
                    }
        }
    *strict = Bs.r;
    *relaxed = Br.r;
}

int main(int argc, char **argv) {
    int sample = 0;
    if (argc >= 3 && strcmp(argv[1], "sample") == 0) sample = atoi(argv[2]);
    int pure, st, rl, f5;
    if (sample) {
        for (uint32_t f = 0; f < (1u << 18); f++) {
            if (f % sample) continue;
            evaluate(f, &pure, &st, &rl, &f5);
            printf("%u %d %d %d\n", f, pure, st, rl);
        }
        return 0;
    }
    static long hist[34][34][34];
    long phist[34] = {0};
    long mismatch5 = 0;
    evaluate(0, &pure, &st, &rl, &f5);
    printf("control eta=0: pure %d strict %d relaxed %d formula5 %d\n", pure, st, rl, f5);
    long total = 0;
    for (uint32_t f = 1; f < (1u << 18); f++) {
        evaluate(f, &pure, &st, &rl, &f5);
        if (f5 != pure) mismatch5++;
        hist[pure][st][rl]++;
        phist[pure]++;
        total++;
    }
    printf("forms %ld\n", total);
    printf("formula (5) disagrees with direct rank: %ld\n", mismatch5);
    printf("pure rank histogram (direct):\n");
    for (int k = 0; k < 34; k++)
        if (phist[k]) printf("  pure %2d : %ld\n", k, phist[k]);
    printf("joint histogram pure / strict / relaxed (all forms):\n");
    long reach33s = 0, reach33r = 0, ge21_33s = 0, ge21_33r = 0;
    for (int a = 0; a < 34; a++)
        for (int b = 0; b < 34; b++)
            for (int c = 0; c < 34; c++)
                if (hist[a][b][c]) {
                    printf("  %2d %2d %2d : %ld\n", a, b, c, hist[a][b][c]);
                    if (b == 33) { reach33s += hist[a][b][c]; if (a >= 21) ge21_33s += hist[a][b][c]; }
                    if (c == 33) { reach33r += hist[a][b][c]; if (a >= 21) ge21_33r += hist[a][b][c]; }
                }
    printf("strict span 33: all forms %ld, with pure >= 21: %ld\n", reach33s, ge21_33s);
    printf("relaxed span 33: all forms %ld, with pure >= 21: %ld\n", reach33r, ge21_33r);
    printf("pure >= 21, strict histogram:\n");
    for (int a = 21; a < 34; a++)
        for (int b = 0; b < 34; b++) {
            long s = 0;
            for (int c = 0; c < 34; c++) s += hist[a][b][c];
            if (s) printf("  pure %d strict %d : %ld\n", a, b, s);
        }
    printf("pure >= 21, relaxed histogram:\n");
    for (int a = 21; a < 34; a++)
        for (int c = 0; c < 34; c++) {
            long s = 0;
            for (int b = 0; b < 34; b++) s += hist[a][b][c];
            if (s) printf("  pure %d relaxed %d : %ld\n", a, c, s);
        }
    return 0;
}
