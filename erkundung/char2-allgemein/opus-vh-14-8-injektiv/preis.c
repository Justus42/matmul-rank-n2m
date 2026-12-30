/* Exhaustive price scan for the injective case j = 1 (types lin and full).
 * A configuration is given by maps A -> V (V = F_2^4 = R^*), one per block:
 * lin: h1, h2, y_1..y_r ; full: h1, h2, h3, y_1..y_r.  A map is a 12-bit int,
 * bits 4i..4i+3 = image of e_i.  Affine functions A\0 -> V are 16-bit ints
 * (linear part 12 bits, constant 4 bits << 12).
 * price(lin)  = dim Aff - dim((V1 + F) cap (V2 + F))
 * price(full) = dim Aff - dim F
 * Input (stdin): lines "typ q b_0 .. b_{nu-1} c_0 .. c_{q-1}" where b are the
 * moving maps and c a basis of a complement of span(b) in Hom(A,V).
 * Output: per line counts of prices by r, and every configuration with price <= PMAX.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define PMAX 1

static int ev(int f, int a) {
    int r = 0;
    if (a & 1) r ^= f & 15;
    if (a & 2) r ^= (f >> 4) & 15;
    if (a & 4) r ^= (f >> 8) & 15;
    return r;
}
static int evaff(int g, int a) { return ev(g & 0xfff, a) ^ (g >> 12); }
static int par(unsigned x) { return __builtin_parity(x); }

/* rank of a list of vectors (any width <= 32) */
static int rankv(const unsigned *v, int n) {
    unsigned piv[32]; int np = 0;
    unsigned tmp[64];
    memcpy(tmp, v, n * sizeof(unsigned));
    for (int i = 0; i < n; i++) {
        unsigned x = tmp[i];
        for (int j = 0; j < np; j++) if ((x ^ piv[j]) < x) x ^= piv[j];
        if (x) {
            /* keep piv sorted by leading bit descending for the min-trick */
            int k = np++;
            while (k > 0 && piv[k - 1] < x) { piv[k] = piv[k - 1]; k--; }
            piv[k] = x;
        }
    }
    return np;
}
/* echelon basis into out, returns count; reduction uses the min trick */
static int basisv(const unsigned *v, int n, unsigned *out) {
    int np = 0;
    for (int i = 0; i < n; i++) {
        unsigned x = v[i];
        for (int j = 0; j < np; j++) if ((x ^ out[j]) < x) x ^= out[j];
        if (x) {
            int k = np++;
            while (k > 0 && out[k - 1] < x) { out[k] = out[k - 1]; k--; }
            out[k] = x;
        }
    }
    return np;
}
static unsigned reducev(unsigned x, const unsigned *piv, int np) {
    for (int j = 0; j < np; j++) if ((x ^ piv[j]) < x) x ^= piv[j];
    return x;
}
/* kernel of the linear map given by columns col[0..n-1] (each a vector of
 * width <= 32 bits); returns basis of kernel as n-bit masks */
static int kernel_cols(const unsigned *col, int n, unsigned *ker) {
    /* augment: (col | e_j << 32) using 64-bit */
    uint64_t rows[40]; int nr = 0;
    uint64_t piv[40]; int np = 0;
    for (int j = 0; j < n; j++) rows[nr++] = ((uint64_t)1 << (32 + j)) | col[j];
    int nk = 0;
    for (int i = 0; i < nr; i++) {
        uint64_t x = rows[i];
        for (int k = 0; k < np; k++) {
            uint64_t lo = x & 0xffffffffu, plo = piv[k] & 0xffffffffu;
            int hb = 31 - __builtin_clz((unsigned)plo);
            if (lo >> hb & 1) x ^= piv[k];
        }
        if ((x & 0xffffffffu) == 0) ker[nk++] = (unsigned)(x >> 32);
        else piv[np++] = x;
    }
    return nk;
}

static int Fa_perp[8][4], nFa_perp[8];

static void setup_Fa(const int *maps, int nm) {
    for (int a = 1; a < 8; a++) {
        unsigned vals[8]; int n = 0;
        for (int i = 0; i < nm; i++) vals[n++] = ev(maps[i], a);
        unsigned b[4]; int nb = basisv(vals, n, b);
        /* annihilator in F_2^4 */
        int k = 0;
        for (int chi = 1; chi < 16; chi++) {
            int ok = 1;
            for (int j = 0; j < nb; j++) if (par(chi & b[j])) { ok = 0; break; }
            if (ok) {
                /* keep independent ones only */
                unsigned tmp[5]; for (int j = 0; j < k; j++) tmp[j] = Fa_perp[a][j];
                tmp[k] = chi;
                if (rankv(tmp, k + 1) == k + 1) Fa_perp[a][k++] = chi;
            }
        }
        nFa_perp[a] = k;
    }
}
static int dim_aff(void) {
    unsigned rows[32]; int n = 0;
    for (int a = 1; a < 8; a++)
        for (int j = 0; j < nFa_perp[a]; j++) {
            unsigned chi = Fa_perp[a][j], row = chi << 12;
            for (int i = 0; i < 3; i++) if (a >> i & 1) row |= chi << (4 * i);
            rows[n++] = row;
        }
    return 16 - rankv(rows, n);
}
/* hA o phi for phi in End(A) given by images (3-bit) of e_i */
static int compose(int h, const int *phi) {
    int r = 0;
    for (int i = 0; i < 3; i++) r |= ev(h, phi[i]) << (4 * i);
    return r;
}
static int Vspace(int hA, int hB, const int *other, int no, unsigned *V) {
    unsigned op[8]; int nop = basisv((const unsigned *)other, no, op);
    int kerA[3], nk = 0;
    for (int c = 1; c < 8; c++) if (ev(hA, c) == 0) {
        unsigned tmp[4]; for (int j = 0; j < nk; j++) tmp[j] = kerA[j];
        tmp[nk] = c; if (rankv(tmp, nk + 1) == nk + 1) kerA[nk++] = c;
    }
    int n = 9 + nk;
    unsigned colB[12], col[12];
    for (int j = 0; j < 9; j++) {
        int phi[3] = {0, 0, 0}; phi[j / 3] = 1 << (j % 3);
        unsigned gA = compose(hA, phi);
        unsigned res = reducev(gA, op, nop); /* 12 bits */
        colB[j] = compose(hB, phi);          /* affine, const 0 */
        unsigned cons = 0; int nb = 0;
        for (int a = 1; a < 8; a++) {
            int val = evaff(colB[j], a);
            for (int t = 0; t < nFa_perp[a]; t++) cons |= (unsigned)par(Fa_perp[a][t] & val) << nb++;
        }
        col[j] = res | (cons << 12);
    }
    for (int j = 0; j < nk; j++) {
        colB[9 + j] = (unsigned)ev(hB, kerA[j]) << 12;
        unsigned cons = 0; int nb = 0;
        for (int a = 1; a < 8; a++) {
            int val = evaff(colB[9 + j], a);
            for (int t = 0; t < nFa_perp[a]; t++) cons |= (unsigned)par(Fa_perp[a][t] & val) << nb++;
        }
        col[9 + j] = cons << 12;
    }
    unsigned ker[16]; int nker = kernel_cols(col, n, ker);
    int nv = 0;
    for (int i = 0; i < nker; i++) {
        unsigned w = 0;
        for (int j = 0; j < n; j++) if (ker[i] >> j & 1) w ^= colB[j];
        V[nv++] = w;
    }
    return nv;
}
static int price(int full, const int *maps, int nm) {
    setup_Fa(maps, nm);
    int dA = dim_aff();
    unsigned mm[8] = {0}; for (int i = 0; i < nm; i++) mm[i] = maps[i];
    int dF = rankv(mm, nm);
    if (full) return dA - dF;
    int h1 = maps[0], h2 = maps[1];
    int oth1[8], oth2[8], no = 0;
    oth1[no] = h2; oth2[no] = h1; no++;
    for (int i = 2; i < nm; i++) { oth1[no] = maps[i]; oth2[no] = maps[i]; no++; }
    unsigned V1[24], V2[24];
    int n1 = Vspace(h1, h2, oth1, no, V1);
    int n2 = Vspace(h2, h1, oth2, no, V2);
    for (int i = 0; i < nm; i++) { V1[n1++] = maps[i]; V2[n2++] = maps[i]; }
    unsigned A1[16], A2[16], AA[32];
    int a1 = basisv(V1, n1, A1), a2 = basisv(V2, n2, A2);
    memcpy(AA, A1, a1 * 4); memcpy(AA + a1, A2, a2 * 4);
    int inter = a1 + a2 - rankv(AA, a1 + a2);
    return dA - inter;
}

int main(int argc, char **argv) {
    int rmax = argc > 1 ? atoi(argv[1]) : 4;
    char typ[16];
    int line = 0;
    while (scanf("%15s", typ) == 1) {
        int full = strcmp(typ, "full") == 0, test = strcmp(typ, "test") == 0;
        if (test) { /* test mode: "test full? nm m_0..": print price */
            int fl, nm, maps[8];
            if (scanf("%d %d", &fl, &nm) != 2 || nm < 1 || nm > 8) return 1;
            for (int i = 0; i < nm; i++) if (scanf("%d", &maps[i]) != 1) return 1;
            printf("%d\n", price(fl, maps, nm));
            continue;
        }
        int nu = full ? 3 : 2, q;
        if (scanf("%d", &q) != 1 || q < 0 || q > 12) return 1;
        int maps[8], comp[12];
        for (int i = 0; i < nu; i++) if (scanf("%d", &maps[i]) != 1) return 1;
        for (int i = 0; i < q; i++) if (scanf("%d", &comp[i]) != 1) return 1;
        long cnt[5][16]; memset(cnt, 0, sizeof cnt);
        /* enumerate subspaces of F_2^q of dim <= rmax via RREF: pivot sets */
        for (int k = 0; k <= rmax; k++) {
            int piv[6];
            for (int i = 0; i < k; i++) piv[i] = i;
            while (1) {
                /* free positions per pivot row: positions < piv[i] not pivots */
                int nfree[6], fp[6][12], tot = 0;
                for (int i = 0; i < k; i++) {
                    nfree[i] = 0;
                    for (int c = 0; c < piv[i]; c++) {
                        int isp = 0; for (int j = 0; j < k; j++) if (piv[j] == c) isp = 1;
                        if (!isp) fp[i][nfree[i]++] = c;
                    }
                    tot += nfree[i];
                }
                for (long ch = 0; ch < (1L << tot); ch++) {
                    long x = ch; int off = 0;
                    for (int i = 0; i < k; i++) {
                        int v = comp[piv[i]];
                        for (int t = 0; t < nfree[i]; t++) if (x >> (off + t) & 1) v ^= comp[fp[i][t]];
                        off += nfree[i];
                        maps[nu + i] = v;
                    }
                    int p = price(full, maps, nu + k);
                    cnt[k][p < 15 ? p : 15]++;
                    if (p <= PMAX) {
                        printf("S %d %s %d", line, typ, nu + k);
                        for (int i = 0; i < nu + k; i++) printf(" %d", maps[i]);
                        printf(" %d\n", p);
                    }
                }
                /* next combination */
                int i = k - 1;
                while (i >= 0 && piv[i] == q - k + i) i--;
                if (i < 0) break;
                piv[i]++;
                for (int j = i + 1; j < k; j++) piv[j] = piv[j - 1] + 1;
            }
        }
        for (int k = 0; k <= rmax; k++) {
            printf("C %d r=%d", line, k);
            for (int p = 0; p < 16; p++) printf(" %ld", cnt[k][p]);
            printf("\n");
        }
        fflush(stdout);
        line++;
    }
    return 0;
}
