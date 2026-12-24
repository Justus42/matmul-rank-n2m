/* Search for the space B (report, sections 4 to 6), C implementation.
 *
 * Reads the output of tlisten.py on stdin.  For every T-list it enumerates all normalised
 * assignments of membership functionals to the T-places and then, by depth-first search over
 * multisets of frames, all sets S_1 of further places with nonzero functional (0, P), P the point of
 * the defect colour.  Conditions (braum.py, report Lemma B):
 *   (B1) every box of the colours c', c'' is free of coloops,
 *   (B2) the rank sum of the boxes of colour c' (c'') is at most delta_c' (delta_c''),
 *   (B3) the defect value is nonzero at six or seven points of the defect colour,
 *   (B4) caps in the defect colour: 2 + ex_c places at a point outside T, 4 + ex_c at a T-point,
 *        total excess at most ex_c,
 *   |S_1| <= s = m + 1 - |T|.
 * Pruning: rank sums only grow; every box with a coloop needs a further place; every point still
 * missing for (B3) needs a further place.
 *
 * Usage: python3 tlisten.py M | ./bsuche [MUTATION]
 * Mutations (argv[1]): "none", "coloop-off" (B1 not tested), "budget+1" (delta raised by one in
 * both colours, B2), "w5" (five points suffice in B3), "excess+1" (ex_c raised by one, B4).
 *
 * Output: counts per type and in total (search nodes; nodes that pass (B1) at the end, nodes that pass
 * (B3); survivors), and the first twenty surviving (T-list, assignment, S_1).  The mutation is reported on
 * stderr only, so that a comparison with the reference output sees the counts and nothing else.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int FR[42][3];
static int M, DELTA[2], EXC[3];
static int MUT_COLOOP = 0, MUT_BUDGET = 0, MUT_W5 = 0, MUT_EXCESS = 0;

static void init_frames(void) {
    int i = 0;
    for (int a = 1; a <= 7; a++)
        for (int b = 1; b <= 7; b++)
            if (b != a) { FR[i][0] = a; FR[i][1] = b; FR[i][2] = a ^ b; i++; }
}

/* span of a set of 4-bit vectors, as a 16-bit membership mask */
static inline uint32_t span_with(uint32_t sp, int v) {
    if ((sp >> v) & 1) return sp;
    uint32_t add = 0;
    for (int x = 0; x < 16; x++) if ((sp >> x) & 1) add |= 1u << (x ^ v);
    return sp | add;
}

static inline int popc(uint32_t x) { return __builtin_popcount(x); }

static inline int rank_of_span(uint32_t sp) {
    int c = popc(sp), r = 0;
    while ((1 << r) < c) r++;
    return r;
}

#define MAXBOX 24
typedef struct { int n; int v[MAXBOX]; } Box;

/* rank and coloop-freeness of the nonzero vectors in a box */
static void box_eval(const Box *b, int *rk, int *ok) {
    uint32_t sp = 1;
    for (int i = 0; i < b->n; i++) if (b->v[i]) sp = span_with(sp, b->v[i]);
    *rk = rank_of_span(sp);
    if (MUT_COLOOP) { *ok = 1; return; }
    for (int i = 0; i < b->n; i++) {
        if (!b->v[i]) continue;
        uint32_t s2 = 1;
        for (int j = 0; j < b->n; j++) if (j != i && b->v[j]) s2 = span_with(s2, b->v[j]);
        if (!((s2 >> b->v[i]) & 1)) { *ok = 0; return; }
    }
    *ok = 1;
}

/* global search state */
static int CD, C1, C2, NT, S;
static int TF[32];                 /* frame indices of the T-places */
static int TPT[8];                 /* 1 if the point is a T-point of the defect colour */
static int CAPBASE[8];
static Box BX[2][8];
static int RK[2][8], OK[2][8];
static int CNTC[8];
static int CHOSEN[32], NCH;
static int BPTS[8];
static int WCNT[8], NWPT, WNEED;     /* places with nonzero defect value per point; points with w != 0 */
static int FV[32];
static long long NODES, FOUND, ASSIGN_PASS, ASSIGN_ALL, PASS_B3, PASS_B1;
static const char *TNAME;

static int sum_rank(int i) { int s = 0; for (int q = 1; q <= 7; q++) s += RK[i][q]; return s; }
static int n_bad(int i) { int s = 0; for (int q = 1; q <= 7; q++) s += !OK[i][q]; return s; }

static void record(void) {
    int w = NWPT;
    int b1 = !n_bad(0) && !n_bad(1);
    PASS_B1 += b1;
    if (w < WNEED) return;
    PASS_B3++;
    if (!b1) return;
    FOUND++;
    if (FOUND <= 20) {
        printf("   survivor: %s cd=%d roles=%d,%d T=", TNAME, CD + 1, C1 + 1, C2 + 1);
        for (int t = 0; t < NT; t++) printf("%d%d%d/%x ", FR[TF[t]][0], FR[TF[t]][1], FR[TF[t]][2], FV[t]);
        printf(" S1=");
        for (int k = 0; k < NCH; k++) printf("%d%d%d ", FR[CHOSEN[k]][0], FR[CHOSEN[k]][1], FR[CHOSEN[k]][2]);
        printf("\n");
    }
}

static void dfs(int start, int excess) {
    NODES++;
    record();
    if (NCH == S) return;
    /* (B3) can still be reached only if the missing points fit into the remaining places */
    if (WNEED - NWPT > S - NCH) return;
    int left = S - NCH - 1;
    for (int fi = start; fi < 42; fi++) {
        int p = FR[fi][CD];
        int inc = (CNTC[p] + 1 > CAPBASE[p]) ? 1 : 0;
        if (excess + inc > EXC[0]) continue;
        int v = p << 1;
        int q1 = FR[fi][C1], q2 = FR[fi][C2];
        Box *b1 = &BX[0][q1], *b2 = &BX[1][q2];
        int r1o = RK[0][q1], o1o = OK[0][q1], r2o = RK[1][q2], o2o = OK[1][q2];
        b1->v[b1->n++] = v;
        b2->v[b2->n++] = v;
        box_eval(b1, &RK[0][q1], &OK[0][q1]);
        box_eval(b2, &RK[1][q2], &OK[1][q2]);
        if (sum_rank(0) <= DELTA[0] && sum_rank(1) <= DELTA[1] && n_bad(0) <= left && n_bad(1) <= left) {
            CNTC[p]++;
            if (WCNT[p]++ == 0) NWPT++;
            CHOSEN[NCH++] = fi;
            dfs(fi, excess + inc);
            NCH--;
            if (--WCNT[p] == 0) NWPT--;
            CNTC[p]--;
        }
        b1->n--; b2->n--;
        RK[0][q1] = r1o; OK[0][q1] = o1o; RK[1][q2] = r2o; OK[1][q2] = o2o;
    }
}

/* Depth-first enumeration of the b-values of the T-places.  The rank sums of the boxes only grow
 * when vectors are added, so a partial assignment that exceeds delta is cut; a complete assignment
 * gets the full T-only test (rank sums, coloops) and then the search for S_1. */
static int ETA[8], BV[32];
static uint32_t SPAN[2][8];
static int RSUM[2];

static void assign(int t, const int *isfirst, const int *cnt0, int excess0) {
    if (t == NT) {
        memset(BPTS, 0, sizeof BPTS);
        for (int i = 0; i < 2; i++) for (int q = 1; q <= 7; q++) BX[i][q].n = 0;
        for (int u = 0; u < NT; u++) {
            if (BV[u]) BPTS[FR[TF[u]][CD]] = 1;
            Box *x1 = &BX[0][FR[TF[u]][C1]], *x2 = &BX[1][FR[TF[u]][C2]];
            x1->v[x1->n++] = FV[u];
            x2->v[x2->n++] = FV[u];
        }
        for (int i = 0; i < 2; i++)
            for (int q = 1; q <= 7; q++) box_eval(&BX[i][q], &RK[i][q], &OK[i][q]);
        if (sum_rank(0) > DELTA[0] || sum_rank(1) > DELTA[1]) return;
        if (n_bad(0) > S || n_bad(1) > S) return;
        ASSIGN_PASS++;
        memcpy(CNTC, cnt0, sizeof CNTC);
        NWPT = 0;
        for (int p = 1; p <= 7; p++) { WCNT[p] = BPTS[p]; NWPT += BPTS[p]; }
        NCH = 0;
        dfs(0, excess0);
        return;
    }
    int p = FR[TF[t]][CD], q1 = FR[TF[t]][C1], q2 = FR[TF[t]][C2];
    for (int b = 0; b <= (isfirst[t] ? 0 : 1); b++) {
        BV[t] = b;
        FV[t] = 1 | ((ETA[p] ^ (b ? p : 0)) << 1);
        uint32_t o1 = SPAN[0][q1], o2 = SPAN[1][q2];
        int r1 = rank_of_span(o1), r2 = rank_of_span(o2);
        SPAN[0][q1] = span_with(o1, FV[t]);
        SPAN[1][q2] = span_with(o2, FV[t]);
        RSUM[0] += rank_of_span(SPAN[0][q1]) - r1;
        RSUM[1] += rank_of_span(SPAN[1][q2]) - r2;
        if (RSUM[0] <= DELTA[0] && RSUM[1] <= DELTA[1]) assign(t + 1, isfirst, cnt0, excess0);
        RSUM[0] -= rank_of_span(SPAN[0][q1]) - r1;
        RSUM[1] -= rank_of_span(SPAN[1][q2]) - r2;
        SPAN[0][q1] = o1;
        SPAN[1][q2] = o2;
    }
}

static void run_tlist(void) {
    int pts[3], np = 0;
    memset(TPT, 0, sizeof TPT);
    for (int t = 0; t < NT; t++) TPT[FR[TF[t]][CD]] = 1;
    for (int p = 1; p <= 7; p++) if (TPT[p]) pts[np++] = p;
    if (np != 3) { fprintf(stderr, "T-list without three points\n"); exit(2); }
    int cnt0[8] = {0};
    for (int t = 0; t < NT; t++) cnt0[FR[TF[t]][CD]]++;
    int excess0 = 0;
    for (int p = 1; p <= 7; p++) {
        CAPBASE[p] = TPT[p] ? 4 : 2;
        if (cnt0[p] > CAPBASE[p]) excess0 += cnt0[p] - CAPBASE[p];
    }
    if (excess0 > EXC[0]) return;
    /* free b-variables: all T-places but the first at each T-point */
    int isfirst[32], seen[8] = {0}, nfree = 0;
    for (int t = 0; t < NT; t++) {
        int p = FR[TF[t]][CD];
        isfirst[t] = !seen[p];
        seen[p] = 1;
        if (!isfirst[t]) nfree++;
    }
    ASSIGN_ALL += 64LL << nfree;
    for (int e2 = 0; e2 < 8; e2++)
        for (int e3 = 0; e3 < 8; e3++) {
            ETA[pts[0]] = 0; ETA[pts[1]] = e2; ETA[pts[2]] = e3;
            for (int i = 0; i < 2; i++) for (int q = 1; q <= 7; q++) SPAN[i][q] = 1;
            RSUM[0] = RSUM[1] = 0;
            memset(BPTS, 0, sizeof BPTS);
            assign(0, isfirst, cnt0, excess0);
        }
}

int main(int argc, char **argv) {
    const char *mut = argc > 1 ? argv[1] : "none";
    if (!strcmp(mut, "coloop-off")) MUT_COLOOP = 1;
    else if (!strcmp(mut, "budget+1")) MUT_BUDGET = 1;
    else if (!strcmp(mut, "w5")) MUT_W5 = 1;
    else if (!strcmp(mut, "excess+1")) MUT_EXCESS = 1;
    else if (strcmp(mut, "none")) { fprintf(stderr, "unknown mutation\n"); return 2; }
    init_frames();
    if (scanf("%d %d %d %d %d %d", &M, &DELTA[0], &DELTA[1], &EXC[0], &EXC[1], &EXC[2]) != 6) return 2;
    printf("m = %d: delta = (%d, %d), excess = (%d, %d, %d)\n", M, DELTA[0], DELTA[1], EXC[0], EXC[1], EXC[2]);
    if (MUT_BUDGET) { DELTA[0]++; DELTA[1]++; }
    if (MUT_EXCESS) EXC[0]++;
    WNEED = MUT_W5 ? 5 : 6;
    fprintf(stderr, "mutation %s\n", mut);
    char name[64], last[64] = "";
    long long ntl = 0, tl_type = 0, found_type = 0, nodes_type = 0;
    long long found_before = 0, nodes_before = 0;
    while (scanf("%63s %d %d %d %d", name, &CD, &C1, &C2, &NT) == 5) {
        for (int t = 0; t < NT; t++) if (scanf("%d", &TF[t]) != 1) return 2;
        if (strcmp(name, last)) {
            if (last[0])
                printf("   type %-9s T-lists %6lld, search nodes %10lld, survivors %lld\n", last, tl_type,
                       nodes_type, found_type);
            strcpy(last, name);
            tl_type = 0; found_type = 0; nodes_type = 0;
        }
        static char namebuf[64];
        strcpy(namebuf, name);
        TNAME = namebuf;
        S = M + 1 - NT;
        found_before = FOUND; nodes_before = NODES;
        run_tlist();
        ntl++; tl_type++;
        found_type += FOUND - found_before;
        nodes_type += NODES - nodes_before;
    }
    if (last[0])
        printf("   type %-9s T-lists %6lld, search nodes %10lld, survivors %lld\n", last, tl_type, nodes_type,
               found_type);
    printf("   T-lists %lld, T-assignments %lld, after the T-only test %lld, search nodes %lld\n", ntl, ASSIGN_ALL,
           ASSIGN_PASS, NODES);
    printf("   nodes with (B1) %lld, nodes with (B3) %lld, survivors %lld\n", PASS_B1, PASS_B3, FOUND);
    printf(FOUND ? "SOME CONFIGURATION SURVIVES\n" : "no space B exists\n");
    return 0;
}
