// fgdump: copy of erkundung/steigung-fuenf/pappus/f2-flipgraph/fg.c (project code, same repo) with one
// addition: every arrival at the best length (after a reduction) is appended to the file named by
// the environment variable FGDUMP, so that the visited product spans can be collected.
// Flip-graph random walk for the <3,2,m> matrix multiplication tensor over GF(2).
// Own code after the idea of Kauers-Moosbauer (flips, reductions) and Arai et al. (plus transitions).
// Convention (same as repo JSON): term = u (3x2) (x) v (2xm) (x) w (3xm);
// bit index: u[i][j] -> i*2+j, v[j][l] -> j*m+l, w[i][l] -> i*m+l.
// Tensor: sum_{i,j,l} e_u(i,j) (x) e_v(j,l) (x) e_w(i,l).
// Usage: fg m infile outfile goal seed seconds plateau slack [hashevery]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
typedef unsigned __int128 u128;
#define MAXR 512
typedef struct { u128 v[3]; } term;
static term T[MAXR], B[MAXR];
static int R, RB, M;
static uint64_t s0, s1;
static inline uint64_t rnd(void) { uint64_t a = s0, b = s1; s0 = b; a ^= a << 23; s1 = a ^ b ^ (a >> 17) ^ (b >> 26); return s1 + b; }
static inline uint32_t rndn(uint32_t n) { return (uint32_t)(((rnd() >> 32) * (uint64_t)n) >> 32); }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static int len[3];

static int verify(void) {
    int na = 6, nb = 2 * M, nc = 3 * M;
    uint8_t *X = calloc((size_t)na * nb * nc, 1);
    for (int t = 0; t < R; t++)
        for (int a = 0; a < na; a++) if ((T[t].v[0] >> a) & 1)
            for (int b = 0; b < nb; b++) if ((T[t].v[1] >> b) & 1)
                for (int c = 0; c < nc; c++) if ((T[t].v[2] >> c) & 1)
                    X[((size_t)a * nb + b) * nc + c] ^= 1;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 2; j++) for (int l = 0; l < M; l++)
        X[((size_t)(i * 2 + j) * nb + (j * M + l)) * nc + (i * M + l)] ^= 1;
    int ok = 1;
    for (size_t q = 0; q < (size_t)na * nb * nc; q++) if (X[q]) { ok = 0; break; }
    free(X);
    return ok;
}
static void removeterm(int k) { T[k] = T[--R]; }
// try one reduction involving the group of term x in slot s; return 1 if scheme changed
static int reduce_term(int x) {
    for (int s = 0; s < 3; s++) if (T[x].v[s] == 0) { removeterm(x); return 1; }
    for (int s = 0; s < 3; s++) {
        int G[64], g = 0;
        for (int k = 0; k < R && g < 64; k++) if (T[k].v[s] == T[x].v[s]) G[g++] = k;
        if (g < 2) continue;
        for (int dt = 1; dt <= 2; dt++) {
            int t = (s + dt) % 3, u = 3 - s - t;
            // gaussian elimination with combination masks
            u128 vec[64], piv[64]; uint64_t msk[64]; int nb = 0;
            for (int q = 0; q < g; q++) {
                u128 v = T[G[q]].v[t]; uint64_t mk = 1ULL << q;
                for (int p = 0; p < nb; p++) if (v & piv[p]) { v ^= vec[p]; mk ^= msk[p]; }
                if (v == 0) {
                    // dependency: sum over mk of v[t] = 0, with G[q] in it
                    int k0 = G[q];
                    for (int p = 0; p < g; p++) if (p != q && ((mk >> p) & 1)) T[G[p]].v[u] ^= T[k0].v[u];
                    removeterm(k0);
                    return 1;
                }
                // v has no pivot bits; its lowest bit becomes its pivot; clear it from the other basis vectors
                u128 low = v & (~v + 1);
                for (int p = 0; p < nb; p++) if (vec[p] & low) { vec[p] ^= v; msk[p] ^= mk; }
                piv[nb] = low;
                vec[nb] = v; msk[nb] = mk; nb++;
            }
        }
    }
    return 0;
}
static int full_reduce(void) {
    int red = 0, ch = 1;
    while (ch) { ch = 0; for (int x = 0; x < R; x++) if (reduce_term(x)) { ch = 1; red++; break; } }
    return red;
}
static int flip_step(int *red) {
    int i = rndn(R), s = rndn(3);
    int cand[MAXR], nc = 0;
    for (int k = 0; k < R; k++) if (k != i && T[k].v[s] == T[i].v[s]) cand[nc++] = k;
    if (!nc) return 0;
    int j = cand[rndn(nc)];
    int t = (s + 1 + rndn(2)) % 3, u = 3 - s - t;
    T[i].v[t] ^= T[j].v[t];
    T[j].v[u] ^= T[i].v[u];
    *red = 0;
    int r0 = R;
    if (reduce_term(i < j ? j : i) || reduce_term(i < j ? i : j) ) { full_reduce(); }
    // indices may have moved after a removal; full_reduce covers everything
    *red = r0 - R;
    return 1;
}
static int plus_step(void) {
    for (int tries = 0; tries < 1000; tries++) {
        int i = rndn(R), j = rndn(R);
        if (i == j) continue;
        if (T[i].v[0] == T[j].v[0] || T[i].v[1] == T[j].v[1] || T[i].v[2] == T[j].v[2]) continue;
        int s = rndn(3), t = (s + 1 + rndn(2)) % 3, u = 3 - s - t;
        term a = T[i], b = T[j];
        // a = (x,y,z), b = (x',y',z') in slots (s,t,u):
        // -> (x+x',y,z) + (x',y+y',z) + (x',y',z+z')
        term n1 = a, n2, n3 = b;
        n1.v[s] ^= b.v[s];
        n2.v[s] = b.v[s]; n2.v[t] = a.v[t] ^ b.v[t]; n2.v[u] = a.v[u];
        n3.v[u] ^= a.v[u];
        T[i] = n1; T[j] = n3; T[R++] = n2;
        return 1;
    }
    return 0;
}
static uint64_t mix(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static uint64_t scheme_hash(void) {
    uint64_t h = 0;
    for (int k = 0; k < R; k++) {
        uint64_t e = 0;
        for (int s = 0; s < 3; s++) e = mix(e ^ (uint64_t)T[k].v[s] ^ mix((uint64_t)(T[k].v[s] >> 64) + s));
        h += mix(e);
    }
    return h;
}
#define HS (1 << 22)
static uint64_t *hset; static long hcount;
static void hins(uint64_t h) {
    if (!h) h = 1;
    if (hcount > HS * 0.7) return;
    uint64_t p = h & (HS - 1);
    while (hset[p]) { if (hset[p] == h) return; p = (p + 1) & (HS - 1); }
    hset[p] = h; hcount++;
}
static void readbits(const char *s, u128 *v) { *v = 0; for (int q = 0; s[q] == '0' || s[q] == '1'; q++) if (s[q] == '1') *v |= (u128)1 << q; }
static void writefile(const char *fn, term *S, int r) {
    FILE *f = fopen(fn, "w"); fprintf(f, "%d %d\n", M, r);
    for (int k = 0; k < r; k++) { for (int s = 0; s < 3; s++) { for (int q = 0; q < len[s]; q++) fputc((int)((S[k].v[s] >> q) & 1) + '0', f); fputc(s < 2 ? ' ' : '\n', f); } }
    fclose(f);
}
int main(int argc, char **argv) {
    if (argc < 9) { fprintf(stderr, "usage: fg m infile outfile goal seed seconds plateau slack [hashevery]\n"); return 1; }
    M = atoi(argv[1]); const char *in = argv[2], *out = argv[3]; int goal = atoi(argv[4]);
    uint64_t seed = strtoull(argv[5], 0, 10); double secs = atof(argv[6]); long plateau = atol(argv[7]); int slack = atoi(argv[8]);
    long hevery = argc > 9 ? atol(argv[9]) : 1000;
    len[0] = 6; len[1] = 2 * M; len[2] = 3 * M;
    s0 = mix(seed + 1) | 1; s1 = mix(seed + 12345);
    FILE *f = fopen(in, "r"); int mm, r; if (fscanf(f, "%d %d", &mm, &r) != 2 || mm != M) { fprintf(stderr, "bad input\n"); return 1; }
    char buf[3][256];
    for (int k = 0; k < r; k++) { if (fscanf(f, "%255s %255s %255s", buf[0], buf[1], buf[2]) != 3) return 1; for (int s = 0; s < 3; s++) readbits(buf[s], &T[k].v[s]); }
    fclose(f); R = r;
    if (!verify()) { fprintf(stderr, "input does not verify\n"); return 1; }
    full_reduce();
    hset = calloc(HS, 8);
    RB = R; memcpy(B, T, sizeof(term) * R);
    printf("start rank %d (input %d) verified\n", R, r); fflush(stdout);
    double t0 = now(); long flips = 0, since = 0, plus = 0, restores = 0, arrivals = 0, reductions = 0, iter = 0;
    int hist[MAXR] = {0};
    while (1) {
        iter++;
        if ((iter & 0xffff) == 0) { double el = now() - t0; if (el > secs) break; }
        int red;
        if (flip_step(&red)) {
            flips++; since++;
            if (red) {
                reductions++; since = 0;
                if (R <= RB) { arrivals++; if (R == RB && getenv("FGDUMP")) { FILE *df = fopen(getenv("FGDUMP"), "a"); fprintf(df, "%d %d\n", M, R); for (int k = 0; k < R; k++) { for (int s = 0; s < 3; s++) { for (int q = 0; q < len[s]; q++) fputc((int)((T[k].v[s] >> q) & 1) + '0', df); fputc(s < 2 ? ' ' : '\n', df); } } fclose(df); } }
                if (R < RB) {
                    if (!verify()) { printf("VERIFY FAILED\n"); return 2; }
                    RB = R; memcpy(B, T, sizeof(term) * R); hcount = 0; memset(hset, 0, (size_t)HS * 8);
                    writefile(out, B, RB);
                    printf("new best %d at %.1fs flips %ld plus %ld\n", RB, now() - t0, flips, plus); fflush(stdout);
                    if (RB <= goal) break;
                }
            }
            if (R == RB && flips % hevery == 0) hins(scheme_hash());
            if (R < MAXR) hist[R]++;
        }
        if (since > plateau) {
            since = 0;
            if (R >= RB + slack) { R = RB; memcpy(T, B, sizeof(term) * R); restores++; }
            else if (plus_step()) { plus++; full_reduce(); }
        }
    }
    int ok = 1; R = RB; memcpy(T, B, sizeof(term) * R); ok = verify();
    printf("END best %d verified %d time %.1f flips %ld plus %ld restores %ld reductions %ld arrivals_at_best %ld distinct_sampled_at_best %ld\n",
           RB, ok, now() - t0, flips, plus, restores, reductions, arrivals, hcount);
    printf("flips per rank:"); for (int q = 0; q < MAXR; q++) if (hist[q]) printf(" %d:%d", q, hist[q]); printf("\n");
    return 0;
}
