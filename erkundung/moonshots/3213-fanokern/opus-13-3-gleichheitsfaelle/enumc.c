/* Außerhalb der Stufen, ungeprüft, kein Status.
 *
 * Exhaustive filter for the colour-2 data of the equality colour (beta_2 = 8, What_2 = F_2^8),
 * same logic as filt.py / run7.py / enum6.py, written in C for speed.
 *
 * usage: enumc W P1 P2 SLISTFILE
 *   [NPART PART]: only layouts with index = PART mod NPART (w = 6)
 *   W = 6 or 7.  SLISTFILE: one line per colour-0 configuration: S1..S5 m1..m7
 * Points are 3-bit masks 1..7; the tensor P (x) v (v in F_2^8) is the 24-bit word with v in byte a
 * for every bit a of P.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int u32;
static int W, PP[2], CASEA;
static int NS;
static int SL[200][5], SM[200][8];
static long long st_items, st_n1, st_b2, st_indep, st_card, st_pre, st_final;

static int par(u32 x) { return __builtin_popcount(x) & 1; }

typedef struct { int n; u32 v[32]; int p[32]; } Basis;

static u32 red(const Basis *b, u32 x) {
    for (int i = 0; i < b->n; i++) if (x >> b->p[i] & 1) x ^= b->v[i];
    return x;
}
static int add(Basis *b, u32 x) {
    x = red(b, x);
    if (!x) return 0;
    int p = 31 - __builtin_clz(x);
    for (int i = 0; i < b->n; i++) if (b->v[i] >> p & 1) b->v[i] ^= x;
    b->v[b->n] = x; b->p[b->n] = p; b->n++;
    return 1;
}
static u32 tens(int P, u32 v) {
    u32 o = 0;
    for (int a = 0; a < 3; a++) if (P >> a & 1) o |= v << (8 * a);
    return o;
}
static void quot(int P, int *f1, int *f2) {
    int k = 0;
    for (int f = 1; f < 8; f++) if (par(f & P) == 0) { if (k == 0) *f1 = f; else if (k == 1) *f2 = f; k++; }
}
/* N_P: list of nonzero r in F_2^w with (A/P) (x) r in the image of B_2; returns count */
static int NP(int P, const int *R, const u32 *V, u32 *out) {
    int f1 = 0, f2 = 0; quot(P, &f1, &f2);
    Basis b; b.n = 0;
    for (int j = 0; j < 8; j++) {
        u32 g = (par(f1 & R[j]) ? V[j] : 0) | (par(f2 & R[j]) ? (V[j] << 8) : 0);
        if (g) add(&b, g);
    }
    int n = 0;
    for (u32 r = 1; r < (1u << W); r++)
        if (red(&b, r) == 0 && red(&b, r << 8) == 0) out[n++] = r;
    return n;
}

static int cardok(const int *R, const int *m) {
    int cnt[8] = {0};
    for (int j = 0; j < 8; j++) cnt[R[j]]++;
    for (int P = 1; P < 8; P++) if (m[P] + cnt[P] > 8) return 0;
    for (int f = 1; f < 8; f++) {
        int s = 0;
        for (int P = 1; P < 8; P++) if (par(f & P) == 0) s += m[P] + cnt[P];
        if (s > 16) return 0;
    }
    return 1;
}

/* Rado data for given r-pair; returns 0 if images dependent (case A) */
static int rado_data(const Basis *B2, const u32 *r, int *t, int *f) {
    Basis U = *B2;
    for (int i = 0; i < 2; i++) {
        t[i] = 0;
        for (int a = 1; a <= 4; a <<= 1) t[i] += add(&U, tens(a, r[i]));
    }
    if (CASEA) {
        Basis U2 = *B2; int k2 = 0;
        for (int a = 1; a <= 4; a <<= 1) k2 += add(&U2, tens(a, r[1]));
        if (k2 != t[1]) return 0;
    }
    static Basis SB[128];
    SB[0] = U;
    f[0] = 0;
    for (int T = 1; T < 128; T++) {
        int hi = 31 - __builtin_clz((u32)T);
        SB[T] = SB[T & ~(1 << hi)];
        int P = hi + 1;
        for (int x = 0; x < 8; x++) add(&SB[T], tens(P, 1u << x));
        f[T] = SB[T].n - U.n;
    }
    return 1;
}

static int radook(const int *t, const int *f, const int *m) {
    int mm[8];
    for (int P = 0; P < 8; P++) mm[P] = m[P];
    if (CASEA) { mm[PP[0]] -= t[0]; mm[PP[1]] -= t[1]; }
    else mm[PP[0]] -= t[0] + t[1];
    for (int P = 1; P < 8; P++) if (mm[P] < 0) return 0;
    for (int T = 1; T < 128; T++) {
        int s = 0;
        for (int P = 1; P < 8; P++) if (T >> (P - 1) & 1) s += mm[P];
        if (f[T] < s) return 0;
    }
    return 1;
}

static long long SCNT[200]; static int SEX[200][8]; static u32 SEXV[200][8], SEXR[200][2];
/* N1list at PP[0] may be precomputed (class level) */
static void process(const int *R, const u32 *V, const u32 *N1, int n1) {
    st_items++;
    u32 N2[256]; int n2 = 0;
    static u32 rp[70000][2]; int nr = 0;
    if (CASEA) {
        if (n1 == 0) return;
        n2 = NP(PP[1], R, V, N2);
        if (n2 == 0) return;
        for (int a = 0; a < n1; a++) for (int b = 0; b < n2; b++)
            if (N1[a] != N2[b]) { rp[nr][0] = N1[a]; rp[nr][1] = N2[b]; nr++; }
    } else {
        for (int a = 0; a < n1; a++) for (int b = a + 1; b < n1; b++) {
            u32 x = N1[a], y = N1[b];
            if (x < y && y < (x ^ y)) { rp[nr][0] = x; rp[nr][1] = y; nr++; }
        }
    }
    if (nr == 0) return;
    st_n1++;
    Basis B2; B2.n = 0;
    for (int j = 0; j < 8; j++) if (!add(&B2, tens(R[j], V[j]))) return;
    st_b2++;
    int anyind = 0;
    int cardmask[200]; int anycard = 0;
    for (int s = 0; s < NS; s++) { cardmask[s] = cardok(R, SM[s]); anycard |= cardmask[s]; }
    if (!anycard) return;
    st_card++;
    /* prefilter independent of r: f0[T] = dim(sum_{P in T} V_P + B_2) - 8 >= f[T],
       and sum_T m'_P >= sum_T m_P - 3 * #(package points in T, counted with multiplicity) */
    static Basis SB0[128];
    int f0[128];
    SB0[0] = B2; f0[0] = 0;
    for (int T = 1; T < 128; T++) {
        int hi = 31 - __builtin_clz((u32)T);
        SB0[T] = SB0[T & ~(1 << hi)];
        for (int x = 0; x < 8; x++) add(&SB0[T], tens(hi + 1, 1u << x));
        f0[T] = SB0[T].n - B2.n;
    }
    int alive = 0;
    for (int s = 0; s < NS; s++) {
        if (!cardmask[s]) continue;
        int ok = 1;
        for (int T = 1; T < 128 && ok; T++) {
            int need = 0;
            for (int P = 1; P < 8; P++) if (T >> (P - 1) & 1) need += SM[s][P];
            for (int i = 0; i < 2; i++) if (T >> (PP[i] - 1) & 1) need -= 3;
            if (f0[T] < need) ok = 0;
        }
        cardmask[s] = ok; alive |= ok;
    }
    if (!alive) return;
    st_pre++;
    int done[200]; memset(done, 0, sizeof(done));
    for (int k = 0; k < nr; k++) {
        int t[2], f[128];
        if (!rado_data(&B2, rp[k], t, f)) continue;
        anyind = 1;
        for (int s = 0; s < NS; s++) {
            if (!cardmask[s] || done[s]) continue;
            if (radook(t, f, SM[s])) {
                done[s] = 1; st_final++;
                if (SCNT[s]++ == 0) {
                    for (int j = 0; j < 8; j++) { SEX[s][j] = R[j]; SEXV[s][j] = V[j]; }
                    SEXR[s][0] = rp[k][0]; SEXR[s][1] = rp[k][1];
                }
            }
        }
        int all = 1;
        for (int s = 0; s < NS; s++) if (cardmask[s] && !done[s]) all = 0;
        if (all) break;
    }
    if (anyind) st_indep++;
}

/* ---- enumeration w = 7 (as run7.py) ---- */
static int RR[8];
static void rec7(int pos, int s, int lo) {
    if (pos == 7) {
        u32 V[8]; for (int j = 0; j < 7; j++) V[j] = 1u << j; V[7] = (1u << s) - 1;
        for (int R7 = 1; R7 < 8; R7++) {
            RR[7] = R7;
            u32 N1[256]; int n1 = NP(PP[0], RR, V, N1);
            if (!CASEA && n1 < 3) { st_items++; continue; }
            process(RR, V, N1, n1);
        }
        return;
    }
    if (pos == s) lo = 1;
    for (int P = lo; P < 8; P++) { RR[pos] = P; rec7(pos + 1, s, P); }
}

/* ---- enumeration w = 6 (as enum6.py) ---- */
static int CLS[4][2], CLSN[4];
static int grp[6];          /* group id per coordinate (coordinates sorted by type) */
static int CC[8];
static u32 VV[8];
static void refine(int j, const u32 *N1, int n1) {
    if (j == 8) { process(RR, VV, N1, n1); return; }
    for (int k = 0; k < CLSN[CC[j]]; k++) { RR[j] = CLS[CC[j]][k]; refine(j + 1, N1, n1); }
}
static void rec6(int pos) {
    if (pos == 8) {
        int Rrep[8];
        for (int j = 0; j < 8; j++) Rrep[j] = CLS[CC[j]][0];
        u32 N1[256]; int n1 = NP(PP[0], Rrep, VV, N1);
        int need = CASEA ? 1 : 3;
        if (n1 < need) return;
        refine(0, N1, n1);
        return;
    }
    int lo = 0;
    if (pos > 0 && pos < 6 && grp[pos] == grp[pos - 1]) lo = CC[pos - 1];
    for (int c = lo; c < 4; c++) { CC[pos] = c; rec6(pos + 1); }
}

int main(int argc, char **argv) {
    int NPART = argc > 5 ? atoi(argv[5]) : 1, PART = argc > 6 ? atoi(argv[6]) : 0, lay = 0;
    W = atoi(argv[1]); PP[0] = atoi(argv[2]); PP[1] = atoi(argv[3]);
    CASEA = PP[0] != PP[1];
    FILE *fp = fopen(argv[4], "r");
    NS = 0;
    while (fscanf(fp, "%d %d %d %d %d", &SL[NS][0], &SL[NS][1], &SL[NS][2], &SL[NS][3], &SL[NS][4]) == 5) {
        SM[NS][0] = 0;
        for (int P = 1; P < 8; P++) if (fscanf(fp, "%d", &SM[NS][P]) != 1) return 2;
        NS++;
    }
    fclose(fp);
    if (W == 7) {
        for (int s = 1; s <= 7; s++) rec7(0, s, 1);
    } else if (W == 6) {
        /* classes modulo P1: class 0 = {P1}, then the pairs {Q, Q+P1} */
        int P1 = PP[0], k = 1;
        CLS[0][0] = P1; CLSN[0] = 1;
        int used[8] = {0}; used[P1] = 1;
        for (int Q = 1; Q < 8; Q++) if (!used[Q]) {
            int Q2 = Q ^ P1; used[Q] = used[Q2] = 1;
            CLS[k][0] = Q < Q2 ? Q : Q2; CLS[k][1] = Q < Q2 ? Q2 : Q; CLSN[k] = 2; k++;
        }
        for (int n00 = 0; n00 <= 6; n00++) for (int n01 = 0; n00 + n01 <= 6; n01++)
        for (int n10 = 0; n00 + n01 + n10 <= 6; n10++) {
            int n11 = 6 - n00 - n01 - n10;
            u32 u = 0, v = 0; int j = 0;
            int ns[4] = {n00, n01, n10, n11};
            for (int ty = 0; ty < 4; ty++) for (int i = 0; i < ns[ty]; i++, j++) {
                grp[j] = ty;
                if (ty & 2) u |= 1u << j;   /* type (u_j, v_j): 00, 01, 10, 11 */
                if (ty & 1) v |= 1u << j;
            }
            if (!u || !v) continue;
            if (lay++ % NPART != PART) continue;
            for (int q = 0; q < 6; q++) VV[q] = 1u << q;
            VV[6] = u; VV[7] = v;
            rec6(0);
            fprintf(stderr, "layout %d %d %d %d items=%lld pre=%lld final=%lld\n", n00, n01, n10, n11, st_items, st_pre, st_final);
        }
    }
    for (int q = 0; q < NS; q++) if (SCNT[q]) {
        printf("S=(%d,%d,%d,%d,%d) surviving_items=%lld example R=", SL[q][0], SL[q][1], SL[q][2], SL[q][3], SL[q][4], SCNT[q]);
        for (int j = 0; j < 8; j++) printf("%d%c", SEX[q][j], j < 7 ? ',' : ' ');
        printf("V=");
        for (int j = 0; j < 8; j++) printf("%u%c", SEXV[q][j], j < 7 ? ',' : ' ');
        printf("r=%u,%u\n", SEXR[q][0], SEXR[q][1]);
    }
    printf("W=%d pp=(%d,%d) items=%lld N1=%lld B2=%lld card=%lld pre=%lld indep=%lld final=%lld\n",
           W, PP[0], PP[1], st_items, st_n1, st_b2, st_card, st_pre, st_indep, st_final);
    return 0;
}
