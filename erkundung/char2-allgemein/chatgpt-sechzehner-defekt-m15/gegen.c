/* Independent recount of typen.py and paare.py (report, section 5).
 *
 * Usage: gegen E        types as in typen.py; pair search WITHOUT the ordering of the relations:
 *                       F_1 runs over all type representatives, F_2 over all admissible frame sets.
 *        gegen relaxed  types only with (G), (L), 10 <= groups <= 18, 9 <= frames <= 14 (the bound
 *                       frames >= groups - 1 is dropped); pair search with the ordering.
 * Types are found by a depth-first search over the 42 frames (not over point sets), group rank and
 * universal space by separate elimination code.  Merged places: at most 16.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned long long u64;
typedef unsigned __int128 u128;

static int FR[42][3], LINE[42], PERM[1008][42];
static int relaxed;
static int MAXG, LIMIT;           /* max groups, max frames of collected sets */

/* ---------- frame sets ---------- */
static int popc(u64 x) { return __builtin_popcountll(x); }

static void groups_of(u64 F, int cnt[21])
{
    memset(cnt, 0, 21 * sizeof(int));
    for (int i = 0; i < 42; i++)
        if (F >> i & 1)
            for (int c = 0; c < 3; c++) cnt[c * 7 + FR[i][c] - 1]++;
}

static int gamma_of(u64 F)
{
    int cnt[21], g = 0;
    groups_of(F, cnt);
    for (int j = 0; j < 21; j++) g += cnt[j] > 0;
    return g;
}

static int admissible(u64 F)
{
    int cnt[21], g = 0, n = popc(F);
    unsigned lines = 0;
    groups_of(F, cnt);
    for (int j = 0; j < 21; j++) {
        if (cnt[j] == 1) return 0;
        g += cnt[j] > 0;
    }
    for (int i = 0; i < 42; i++) if (F >> i & 1) lines |= 1u << LINE[i];
    if (popc(lines) < 6 || g < 10 || g > MAXG || n < 9 || n > 14) return 0;
    if (!relaxed && n < g - 1) return 0;
    return 1;
}

static u64 apply(int k, u64 F)
{
    u64 o = 0;
    for (int i = 0; i < 42; i++) if (F >> i & 1) o |= 1ULL << PERM[k][i];
    return o;
}

/* ---------- hash map u64 -> int ---------- */
static u64 *hkey; static int *hval; static u64 hmask;
static void hinit(u64 n) { u64 c = 1; while (c < 2 * n) c <<= 1; hkey = calloc(c, 8); hval = calloc(c, 4); hmask = c - 1; }
static int *hslot(u64 k, int create)
{
    u64 h = (k * 0x9E3779B97F4A7C15ULL) & hmask;
    while (hkey[h] && hkey[h] != k) h = (h + 1) & hmask;
    if (!hkey[h]) { if (!create) return NULL; hkey[h] = k; hval[h] = -1; }
    return &hval[h];
}

/* ---------- depth-first enumeration of frame sets ---------- */
static u64 *sets; static long nsets, capsets;
static int cntg[21], closeat[42][21], nclose[42];
static void dfs(int pos, u64 F, int size, int ng)
{
    if (pos > 0)
        for (int j = 0; j < nclose[pos - 1]; j++) if (cntg[closeat[pos - 1][j]] == 1) return;
    if (ng > MAXG) return;
    if (pos == 42) {
        if (admissible(F)) {
            if (nsets == capsets) { capsets = capsets ? 2 * capsets : 1 << 20; sets = realloc(sets, capsets * 8); }
            sets[nsets++] = F;
        }
        return;
    }
    dfs(pos + 1, F, size, ng);
    if (size < LIMIT) {
        int add = 0;
        for (int c = 0; c < 3; c++) if (cntg[c * 7 + FR[pos][c] - 1]++ == 0) add++;
        dfs(pos + 1, F | 1ULL << pos, size + 1, ng + add);
        for (int c = 0; c < 3; c++) cntg[c * 7 + FR[pos][c] - 1]--;
    }
}

/* ---------- GF(2) elimination ---------- */
static int rank64(u64 *rows, int n)
{
    u64 piv[64] = {0}; int r = 0;
    for (int i = 0; i < n; i++) {
        u64 v = rows[i];
        while (v) { int h = 63 - __builtin_clzll(v); if (piv[h]) v ^= piv[h]; else { piv[h] = v; r++; break; } }
    }
    return r;
}
static int top128(u128 v) { u64 hi = (u64)(v >> 64); return hi ? 127 - __builtin_clzll(hi) : 63 - __builtin_clzll((u64)v); }
static int rank128(u128 *rows, int n)
{
    static u128 piv[128]; int r = 0;
    memset(piv, 0, sizeof piv);
    for (int i = 0; i < n; i++) {
        u128 v = rows[i];
        while (v) { int h = top128(v); if (piv[h]) v ^= piv[h]; else { piv[h] = v; r++; break; } }
    }
    return r;
}

/* ---------- configurations ---------- */
#define MAXM 16
static int pf[MAXM], pp[MAXM], npl;        /* merged places: frame, pattern 0=A 1=B 2=C */
static const int IN[3][3] = {{1, 0, 1}, {0, 1, 1}, {1, 1, 0}};   /* pattern -> membership T1,T2,T3 */
static const int COEFF[3] = {1, 2, 3};

static int build_eqs(u64 *eq)
{
    int ne = 0;
    for (int w = 0; w < 3; w++)
        for (int c = 0; c < 3; c++)
            for (int P = 1; P < 8; P++) {
                u64 v = 0;
                for (int p = 0; p < npl; p++)
                    if (IN[pp[p]][w] && FR[pf[p]][c] == P) v ^= (u64)COEFF[c] << (2 * p);
                if (v) eq[ne++] = v;
            }
    return ne;
}

/* universal test: returns 1 if classes independent mod endpoints and all R injective */
static int universal_ok(u64 *eq, int ne, int *dimout)
{
    u64 piv[64] = {0};
    for (int i = 0; i < ne; i++) {
        u64 v = eq[i];
        while (v) { int h = 63 - __builtin_clzll(v); if (piv[h]) v ^= piv[h]; else { piv[h] = v; break; } }
    }
    for (int h = 0; h < 64; h++) if (piv[h])          /* reduced echelon form */
        for (int h2 = 0; h2 < 64; h2++) if (h2 != h && piv[h2] && (piv[h2] >> h & 1)) piv[h2] ^= piv[h];
    int idx[64], dim = 0;
    for (int j = 0; j < 2 * npl; j++) idx[j] = piv[j] ? -1 : dim++;
    u64 img[64];
    for (int j = 0; j < 2 * npl; j++) {
        if (!piv[j]) { img[j] = 1ULL << idx[j]; continue; }
        u64 v = piv[j] ^ (1ULL << j), o = 0;
        for (int b = 0; b < 2 * npl; b++) if (v >> b & 1) o ^= 1ULL << idx[b];
        img[j] = o;
    }
    u128 rows[4 * MAXM]; int nr = 0, inj = 1;
    for (int p = 0; p < npl; p++) {
        u64 val[3] = {img[2 * p], img[2 * p + 1], img[2 * p] ^ img[2 * p + 1]};
        if (!val[0] || !val[1] || !val[2]) inj = 0;
        for (int c = 0; c < 3; c++) {
            u128 t = 0;
            for (int a = 0; a < 3; a++) if (FR[pf[p]][c] >> a & 1) t |= (u128)val[c] << (a * dim);
            rows[nr++] = t;
        }
    }
    int r_end = rank128(rows, nr);
    for (int p = 0; p < npl; p++) {
        u128 t = 0; u64 v = img[2 * p + 1];
        for (int a = 0; a < 3; a++) if (FR[pf[p]][0] >> a & 1) t |= (u128)v << (a * dim);
        rows[nr++] = t;
    }
    int r_all = rank128(rows, nr);
    *dimout = dim;
    return inj && r_all - r_end == npl;
}

/* ---------- statistics ---------- */
static long by_rm[40][20], by_rm_ord[40][20];
static int kmin[4] = {99, 99, 99, 99}, kmax[4]; static long kcnt[4];
static long survivors, low, low_fail;
#define MAXTRIP 4096
static char trip_name[MAXTRIP][64]; static long trip_n[MAXTRIP]; static int trip_rmin[MAXTRIP], trip_rmax[MAXTRIP], ntrip;
static char (*names)[16];                /* names of type representatives (mode E) */
static u64 *reps; static int nreps;

static void type_label(u64 F, char *out)
{
    if (!relaxed) { int *s = hslot(F, 0); strcpy(out, names[*s]); }
    else sprintf(out, "%d/%d", gamma_of(F), popc(F));
}

static int cmp_label(const void *a, const void *b)
{
    int x[3], y[3];
    if (sscanf(a, "%d.%d.%d", &x[0], &x[1], &x[2]) == 3 && sscanf(b, "%d.%d.%d", &y[0], &y[1], &y[2]) == 3) {
        for (int i = 0; i < 3; i++) if (x[i] != y[i]) return x[i] - y[i];
        return 0;
    }
    sscanf(a, "%d/%d", &x[0], &x[1]); sscanf(b, "%d/%d", &y[0], &y[1]);
    return x[0] != y[0] ? x[0] - y[0] : x[1] - y[1];
}

static void record(u64 F1, u64 F2, u64 F3, int ordered)
{
    u64 eq[64]; int ne = build_eqs(eq), rho = rank64(eq, ne);
    int nk = (gamma_of(F1) == 10) + (gamma_of(F2) == 10) + (gamma_of(F3) == 10);
    by_rm[rho][npl]++;
    if (ordered) by_rm_ord[rho][npl]++;
    kcnt[nk]++; if (rho < kmin[nk]) kmin[nk] = rho; if (rho > kmax[nk]) kmax[nk] = rho;
    char l[3][16], key[64];
    type_label(F1, l[0]); type_label(F2, l[1]); type_label(F3, l[2]);
    qsort(l, 3, 16, cmp_label);
    sprintf(key, "%s + %s + %s", l[0], l[1], l[2]);
    int t;
    for (t = 0; t < ntrip; t++) if (!strcmp(trip_name[t], key)) break;
    if (t == ntrip) { if (ntrip == MAXTRIP) { fprintf(stderr, "too many triples\n"); exit(2); } strcpy(trip_name[ntrip], key); trip_rmin[t] = 99; ntrip++; }
    trip_n[t]++; if (rho < trip_rmin[t]) trip_rmin[t] = rho; if (rho > trip_rmax[t]) trip_rmax[t] = rho;
    if (rho <= 17) {
        int dim; low++;
        if (universal_ok(eq, ne, &dim)) survivors++; else low_fail++;
    }
}

/* patterns on common frames: 0 = C, 1 = AB, 2 = AC, 3 = BC, 4 = ABC */
static const int PAT_N[5] = {1, 2, 2, 2, 3};
static const int PAT[5][3] = {{2}, {0, 1}, {0, 2}, {1, 2}, {0, 1, 2}};
static int cl[42], ncl, patv[42];
static u64 gF1, gF2; static int gordered_needed;

static int gneed;   /* frames of T_3 still needed outside the common frames: |F_3| >= 9 */
static void patterns(int j, int M, int nonc)
{
    if (M + (ncl - j) > MAXM || nonc + (ncl - j) < gneed) return;   /* every common frame adds a place */
    if (j == ncl) {
        u64 F3 = gF1 ^ gF2;
        for (int i = 0; i < ncl; i++) if (patv[i]) F3 |= 1ULL << cl[i];
        if (!admissible(F3)) return;
        int ordered = popc(gF1) <= 10 && popc(gF1) <= popc(gF2) && popc(gF2) <= 11 && popc(F3) >= popc(gF2);
        if (gordered_needed && !ordered) return;
        npl = 0;
        for (int i = 0; i < 42; i++) {
            if ((gF1 >> i & 1) && !(gF2 >> i & 1)) { pf[npl] = i; pp[npl++] = 0; }
            if ((gF2 >> i & 1) && !(gF1 >> i & 1)) { pf[npl] = i; pp[npl++] = 1; }
        }
        for (int i = 0; i < ncl; i++) for (int q = 0; q < PAT_N[patv[i]]; q++) { pf[npl] = cl[i]; pp[npl++] = PAT[patv[i]][q]; }
        record(gF1, gF2, F3, ordered);
        return;
    }
    for (int q = 0; q < 5; q++) { patv[j] = q; patterns(j + 1, M + PAT_N[q], nonc + (q > 0)); }
}

static int cmp_rep(const void *a, const void *b)
{
    u64 x = *(const u64 *)a, y = *(const u64 *)b;
    int gx = gamma_of(x), gy = gamma_of(y);
    if (gx != gy) return gx - gy;
    if (popc(x) != popc(y)) return popc(x) - popc(y);
    return x < y ? -1 : x > y;
}

int main(int argc, char **argv)
{
    relaxed = argc > 1 && !strcmp(argv[1], "relaxed");
    MAXG = relaxed ? 18 : 15;
    LIMIT = relaxed ? 11 : 14;
    int n = 0;
    for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) if (a != b) { FR[n][0] = a; FR[n][1] = b; FR[n][2] = a ^ b; n++; }
    int lm[7], nl = 0;
    for (int i = 0; i < 42; i++) {
        int m = 1 << FR[i][0] | 1 << FR[i][1] | 1 << FR[i][2], k;
        for (k = 0; k < nl; k++) if (lm[k] == m) break;
        if (k == nl) lm[nl++] = m;
        LINE[i] = k;
    }
    int perm3[6][3] = {{0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}}, ng = 0;
    for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c = 1; c < 8; c++) {
        if (b == a || c == a || c == b || c == (a ^ b)) continue;
        int g[3] = {a, b, c};
        for (int s = 0; s < 6; s++) {
            for (int i = 0; i < 42; i++) {
                int img[3];
                for (int col = 0; col < 3; col++) {
                    int P = FR[i][perm3[s][col]], o = 0;
                    for (int t = 0; t < 3; t++) if (P >> t & 1) o ^= g[t];
                    img[col] = o;
                }
                int j;
                for (j = 0; j < 42; j++) if (FR[j][0] == img[0] && FR[j][1] == img[1]) break;
                PERM[ng][i] = j;
            }
            ng++;
        }
    }
    int last[21];
    for (int p = 0; p < 42; p++) for (int c = 0; c < 3; c++) last[c * 7 + FR[p][c] - 1] = p;
    for (int g = 0; g < 21; g++) closeat[last[g]][nclose[last[g]]++] = g;
    dfs(0, 0, 0, 0);
    printf("mode %s: group order %d, admissible frame sets with at most %d frames: %ld\n",
           relaxed ? "relaxed" : "E", ng, LIMIT, nsets);
    /* orbits */
    hinit(relaxed ? 1008 * 20000 : nsets);
    reps = malloc(nsets * 8);
    for (long i = 0; i < nsets; i++) {
        if (relaxed && popc(sets[i]) > 10) continue;
        int *s = hslot(sets[i], 1);
        if (*s >= 0) continue;
        u64 best = ~0ULL;
        for (int k = 0; k < 1008; k++) { u64 x = apply(k, sets[i]); if (x < best) best = x; }
        for (int k = 0; k < 1008; k++) { int *t = hslot(apply(k, sets[i]), 1); *t = nreps; }
        reps[nreps++] = best;
    }
    qsort(reps, nreps, 8, cmp_rep);
    long tab[19][15] = {{0}}; long tabo[19][15] = {{0}};
    for (long i = 0; i < nsets; i++) tab[gamma_of(sets[i])][popc(sets[i])]++;
    for (int r = 0; r < nreps; r++) tabo[gamma_of(reps[r])][popc(reps[r])]++;
    for (int g = 0; g < 19; g++) for (int s = 0; s < 15; s++)
        if (tab[g][s]) {
            if (relaxed && s > 10) printf("   groups %2d, frames %2d: types not counted, %ld frame sets\n", g, s, tab[g][s]);
            else printf("   groups %2d, frames %2d: %ld types, %ld frame sets\n", g, s, tabo[g][s], tab[g][s]);
        }
    if (!relaxed) {
        /* orbit numbers are in order of discovery; rename them after sorting the representatives */
        names = malloc(nreps * 16);
        int *name_of_orbit = malloc(nreps * sizeof(int));
        int prevg = -1, prevs = -1, idx = 0;
        for (int r = 0; r < nreps; r++) {
            int g = gamma_of(reps[r]), s = popc(reps[r]);
            if (g != prevg || s != prevs) { idx = 0; prevg = g; prevs = s; }
            sprintf(names[r], "%d.%d.%d", g, s, ++idx);
            name_of_orbit[*hslot(reps[r], 0)] = r;
        }
        for (long i = 0; i < nsets; i++) { int *s = hslot(sets[i], 0); *s = name_of_orbit[*s]; }
    }
    /* pair search */
    long pairs = 0;
    gordered_needed = relaxed;
    for (int r = 0; r < nreps; r++) {
        gF1 = reps[r];
        if (relaxed && popc(gF1) > 10) continue;
        for (long i = 0; i < nsets; i++) {
            gF2 = sets[i];
            if (relaxed && (popc(gF2) < popc(gF1) || popc(gF2) > 11)) continue;
            if (popc(gF1 | gF2) > MAXM) continue;
            pairs++;
            ncl = 0;
            for (int f = 0; f < 42; f++) if ((gF1 & gF2) >> f & 1) cl[ncl++] = f;
            gneed = 9 - popc(gF1 ^ gF2);
            patterns(0, popc(gF1 ^ gF2), 0);
        }
    }
    printf("search %s: pairs (F_1, F_2) with at most %d frames together: %ld\n",
           relaxed ? "with ordering" : "without ordering", MAXM, pairs);
    long tot = 0;
    for (int r = 0; r < 40; r++) for (int m = 0; m < 20; m++) tot += by_rm[r][m];
    printf("configurations: %ld\n", tot);
    for (int r = 0; r < 40; r++) for (int m = 0; m < 20; m++)
        if (by_rm[r][m]) printf("   group rank %d, merged places %d: %ld\n", r, m, by_rm[r][m]);
    if (!relaxed) {
        printf("of them with the ordering of paare.py:\n");
        for (int r = 0; r < 40; r++) for (int m = 0; m < 20; m++)
            if (by_rm_ord[r][m]) printf("   group rank %d, merged places %d: %ld\n", r, m, by_rm_ord[r][m]);
    }
    for (int k = 0; k < 4; k++)
        if (kcnt[k]) printf("   relations of seed type %d: %ld configurations, group rank %d to %d\n", k, kcnt[k], kmin[k], kmax[k]);
    /* sort triples */
    int ord[MAXTRIP];
    for (int t = 0; t < ntrip; t++) ord[t] = t;
    for (int a = 0; a < ntrip; a++) for (int b = a + 1; b < ntrip; b++) {
        int x[9], y[9], na, nb;
        char *s = trip_name[ord[a]], *u = trip_name[ord[b]];
        if (relaxed) break;
        if (relaxed) { na = sscanf(s, "%d/%d + %d/%d + %d/%d", &x[0], &x[1], &x[2], &x[3], &x[4], &x[5]); nb = sscanf(u, "%d/%d + %d/%d + %d/%d", &y[0], &y[1], &y[2], &y[3], &y[4], &y[5]); }
        else { na = sscanf(s, "%d.%d.%d + %d.%d.%d + %d.%d.%d", &x[0], &x[1], &x[2], &x[3], &x[4], &x[5], &x[6], &x[7], &x[8]); nb = sscanf(u, "%d.%d.%d + %d.%d.%d + %d.%d.%d", &y[0], &y[1], &y[2], &y[3], &y[4], &y[5], &y[6], &y[7], &y[8]); }
        int d = 0;
        for (int i = 0; i < na && i < nb && !d; i++) d = x[i] - y[i];
        if (d > 0) { int tmp = ord[a]; ord[a] = ord[b]; ord[b] = tmp; }
    }
    printf("type triples that occur: %d\n", ntrip);
    for (int a = 0; a < ntrip && !relaxed; a++) {
        int t = ord[a];
        printf("   %-26s %6ld configurations, group rank %d to %d\n", trip_name[t], trip_n[t], trip_rmin[t], trip_rmax[t]);
    }
    printf("configurations with group rank <= 17: %ld, failing the universal test: %ld, surviving: %ld\n",
           low, low_fail, survivors);
    int ok = survivors == 0;
    for (int r = 0; r <= 16; r++) for (int m = 0; m <= 15; m++) if (by_rm[r][m]) ok = 0;
    printf(ok ? "no configuration for m = 14 and m = 15\n" : "SOME CONFIGURATION SURVIVES\n");
    return ok ? 0 : 1;
}
