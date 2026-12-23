/* Independent rebuild of the image-space test of Dot's section 3.1 (c=1, B0=<X0,X1>).
 *
 * Own conventions (deliberately different from partial_image.py):
 *  - a pair of binary quadrics Q=(Q0,Q1) is normalised modulo the gauge (X0*l, X1*l)
 *    by deleting the three X1-divisible monomials of Q1 (Dot deletes X0-divisible ones of Q0);
 *  - admissibility on a line is tested pointwise: there is a linear t on the line with
 *    Q(p) = (p0,p1) * t(p) at all three points p of the line (a binary quadratic form on F2^2
 *    is determined by its values at the three nonzero vectors);
 *  - the lift coordinate uses the transposed half-bilinear form
 *    bil'(XjXk)(x,y) = x_k y_j (j<=k); it differs from Dot's by sum_{j<k} c_jk N_l,
 *    a linear function of the N(x)eta block, so ranks agree;
 *  - images are enumerated as ALL subspaces of the 9-dim quotient (Schubert cells),
 *    with and without the point-kernel condition, instead of local choices.
 * Output: histograms (rank includes the 3(n-j) padding of zero coordinates) and the list of
 * all images reaching the required rank 3n+2, with their point-condition and mixed flags.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int MON[6][2] = {{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}};
/* slot -> (component, monomial); Q0 all six monomials, Q1 only X0^2, X2^2, X0X2 */
static int SC[9], SM[9];

static int bit(int x, int i) { return (x >> i) & 1; }

static int mon_eval(int mo, int x) { return bit(x, MON[mo][0]) & bit(x, MON[mo][1]); }
/* transposed half-bilinear: x_k y_j for monomial XjXk, j<=k */
static int mon_bilT(int mo, int x, int y) { return bit(x, MON[mo][1]) & bit(y, MON[mo][0]); }

/* value of Q at point x as 2-bit vector (bit c = component c) */
static int qval(int q, int x) {
  int r = 0;
  for (int s = 0; s < 9; s++) if (bit(q, s) && mon_eval(SM[s], x)) r ^= 1 << SC[s];
  return r;
}
static int qbilT(int q, int x, int y) {
  int r = 0;
  for (int s = 0; s < 9; s++) if (bit(q, s) && mon_bilT(SM[s], x, y)) r ^= 1 << SC[s];
  return r;
}
static int Xof(int p) { return p & 3; } /* (X0(p), X1(p)) */

static int dot3(int a, int b) { return __builtin_popcount(a & b) & 1; }

/* lines: normal N, points */
static int LA[8], LB[8];
/* typ[N][q]: -1 if inadmissible, else (ta | tb<<1 | lift<<2) */
static int typ[8][512];
static int Wmask[512]; /* bitmask of violated points (bit p) */
static int mixed[512];

static int rank_rows(unsigned *v, int n) {
  unsigned basis[32] = {0};
  int r = 0;
  for (int i = 0; i < n; i++) {
    unsigned x = v[i];
    while (x) {
      int h = 31 - __builtin_clz(x);
      if (!basis[h]) { basis[h] = x; r++; break; }
      x ^= basis[h];
    }
  }
  return r;
}

/* augmented rank for a tuple of quadrics Q[0..n-1] (zeros allowed), n<=4 */
static int aug_rank(const int *Q, int n) {
  unsigned rows[8 * 16]; int nr = 0;
  for (int N = 1; N < 8; N++)
    for (int h = 1; h < (1 << n); h++) {
      int q = 0;
      for (int j = 0; j < n; j++) if (bit(h, j)) q ^= Q[j];
      int t = typ[N][q];
      if (t < 0) continue;
      unsigned row = 0;
      for (int j = 0; j < n; j++) if (bit(h, j)) row |= (unsigned)N << (3 * j);
      row |= (unsigned)(t >> 2) << (3 * n);
      rows[nr++] = row;
    }
  return rank_rows(rows, nr);
}

/* point condition: subspace spanned by its elements lying in some W_P (P=0..7) */
static int span_dim(const int *v, int n) {
  unsigned rows[512]; for (int i = 0; i < n; i++) rows[i] = v[i];
  return rank_rows(rows, n);
}

static long long hist[5][2][2][16]; /* dim, pointcond, mixed, rank */
static FILE *out;

static void process(const int *B, int j, int nmodel) {
  /* elements of the span */
  int el[16]; int ne = 1 << j;
  for (int h = 0; h < ne; h++) { int q = 0; for (int i = 0; i < j; i++) if (bit(h, i)) q ^= B[i]; el[h] = q; }
  int good[16], ng = 0;
  for (int h = 1; h < ne; h++) if (__builtin_popcount(Wmask[el[h]]) <= 1) good[ng++] = el[h];
  int pc = (span_dim(good, ng) == j);
  int mx = 0; for (int i = 0; i < j; i++) mx |= mixed[B[i]];
  int Q[4] = {0, 0, 0, 0}; for (int i = 0; i < j; i++) Q[i] = B[i];
  int r = aug_rank(Q, nmodel); /* computed for every image, also without mixed coefficient */
  hist[j][pc][mx][r]++;
  if (r == 3 * nmodel + 2) {
    fprintf(out, "n=%d dim=%d pointcond=%d mixed=%d basis", nmodel, j, pc, mx);
    for (int i = 0; i < j; i++) fprintf(out, " %d", B[i]);
    fprintf(out, "\n");
  }
}

/* enumerate subspaces of F2^9 of dimension j via reduced echelon forms */
static void enum_dim(int j, int nmodel) {
  for (int piv = 0; piv < (1 << 9); piv++) {
    if (__builtin_popcount(piv) != j) continue;
    int p[4], k = 0;
    for (int i = 0; i < 9; i++) if (bit(piv, i)) p[k++] = i;
    /* free positions for vector i: below p[i], not a pivot */
    int fm[4], nf[4], tot = 0;
    for (int i = 0; i < j; i++) {
      fm[i] = ((1 << p[i]) - 1) & ~piv; nf[i] = __builtin_popcount(fm[i]); tot += nf[i];
    }
    for (long long c = 0; c < (1LL << tot); c++) {
      int B[4]; long long cc = c;
      for (int i = 0; i < j; i++) {
        int v = 1 << p[i]; int m = fm[i];
        for (int b = 0; b < 9; b++) if (bit(m, b)) { if (cc & 1) v |= 1 << b; cc >>= 1; }
        B[i] = v;
      }
      process(B, j, nmodel);
    }
  }
}

int main(int argc, char **argv) {
  int nmax = argc > 1 ? atoi(argv[1]) : 3;
  out = stdout;
  int s = 0;
  for (int mo = 0; mo < 6; mo++) { SC[s] = 0; SM[s] = mo; s++; }
  int q1mons[3] = {0, 2, 4}; /* X0^2, X2^2, X0X2 : no X1 factor */
  for (int i = 0; i < 3; i++) { SC[s] = 1; SM[s] = q1mons[i]; s++; }
  /* lines */
  for (int N = 1; N < 8; N++) {
    int pts[3], k = 0;
    for (int p = 1; p < 8; p++) if (!dot3(N, p)) pts[k++] = p;
    LA[N] = pts[0]; LB[N] = pts[1];
  }
  /* point violations, mixed coefficient */
  int cntW[8] = {0};
  for (int q = 0; q < 512; q++) {
    int m = 0;
    for (int p = 1; p < 8; p++) { int v = qval(q, p); if (v != 0 && v != Xof(p)) m |= 1 << p; }
    Wmask[q] = m;
    /* coefficient of X0X1X2 in X1*Q0 + X0*Q1 : [X0X2]Q0 + [X1X2]Q1 */
    int c = 0;
    for (int t = 0; t < 9; t++) if (bit(q, t)) {
      if (SC[t] == 0 && SM[t] == 4) c ^= 1;
      if (SC[t] == 1 && SM[t] == 5) c ^= 1;
    }
    mixed[q] = c;
    if (m == 0) for (int P = 0; P < 8; P++) cntW[P]++;
    else if (__builtin_popcount(m) == 1) cntW[__builtin_ctz(m)]++;
  }
  printf("|W_P| for P=0 (no violation), 1..7:");
  for (int P = 0; P < 8; P++) printf(" %d", cntW[P]);
  printf("\n");
  /* line types */
  for (int N = 1; N < 8; N++) {
    int a = LA[N], b = LB[N], c = a ^ b;
    for (int q = 0; q < 512; q++) {
      int found = -1, nfound = 0;
      for (int ta = 0; ta < 2; ta++) for (int tb = 0; tb < 2; tb++) {
        int tc = ta ^ tb;
        if (qval(q, a) == (ta ? Xof(a) : 0) && qval(q, b) == (tb ? Xof(b) : 0) && qval(q, c) == (tc ? Xof(c) : 0)) {
          /* alternating form phi(x,y) = X(x) t(y) + bil'(Q)(x,y) on the line */
          int t[8] = {0}; t[a] = ta; t[b] = tb; t[c] = tc;
          int pts[3] = {a, b, c};
          for (int i = 0; i < 3; i++) for (int k2 = 0; k2 < 3; k2++) {
            int x = pts[i], y = pts[k2];
            int phixy = (t[y] ? Xof(x) : 0) ^ qbilT(q, x, y);
            int phiyx = (t[x] ? Xof(y) : 0) ^ qbilT(q, y, x);
            if (i == k2 && phixy) { fprintf(stderr, "not alternating\n"); exit(1); }
            if (phixy != phiyx) { fprintf(stderr, "not symmetric\n"); exit(1); }
          }
          int lift = (ta ? Xof(b) : 0) ^ qbilT(q, b, a);
          found = ta | tb << 1 | lift << 2; nfound++;
        }
      }
      if (nfound > 1) { fprintf(stderr, "non-unique t\n"); exit(1); }
      typ[N][q] = found;
    }
  }
  for (int nmodel = 3; nmodel <= nmax; nmodel++) {
    memset(hist, 0, sizeof hist);
    for (int j = 1; j <= nmodel; j++) enum_dim(j, nmodel);
    printf("model n=%d: histogram (dim, pointcond, mixed) -> rank:count\n", nmodel);
    for (int j = 1; j <= nmodel; j++) for (int pc = 0; pc < 2; pc++) for (int mx = 0; mx < 2; mx++) {
      long long tot = 0; for (int r = 0; r < 16; r++) tot += hist[j][pc][mx][r];
      if (!tot) continue;
      printf("  dim=%d pc=%d mixed=%d total=%lld:", j, pc, mx, tot);
      for (int r = 0; r < 16; r++) if (hist[j][pc][mx][r]) printf(" r%d:%lld", r, hist[j][pc][mx][r]);
      printf("\n");
    }
  }
  return 0;
}
