// Derived from Justus42/matmul-rank-n2m, ecd8f453e0fe3c0d22ad4b6adddc90cfa220a0ab, opus-14-3-h6-rho-eins-rest/src/csp.cpp; new scalar and loss tests below.
// Report opus-14-3-h6-rho-eins-rest: exhaustive search over span assignments of column
// configurations modulo a subspace W of A = F2^3 (Lemma Z, Lemma T', Lemma G of the report).
//
// Points of A are 1..7; a subspace is an 8-bit mask of its elements (bit 0 = zero vector),
// so the intersection of subspaces is the bitwise AND.  All spans contain W.
// Unknowns: U0[P] (colour 0, fixed per orbit), U1[Q] (colour 1), U2[R] (colour 2).
// For a point x put T0[x] = U0[x] + <x>.  For a line L = {X, a, b} through the group point X:
//   colour 1, group X:  V_L = U1[X] & U2[b] & T0[a]  +  U1[X] & U2[a] & T0[b]
//   colour 2, group X:  V_L = U2[X] & U1[b] & T0[a]  +  U2[X] & U1[a] & T0[b]
//   colour 0, group X:  V_L = U0[X] & (U1[a] & U2[b] + <X>)  +  U0[X] & (U1[b] & U2[a] + <X>)
// (DI) for every group with span U:  sum_L V_L + W = U  and
//      sum_L dim(V_L + W)/W - dim(cap_L (V_L + W))/W = 2 dim U/W          (Lemma T', line form).
// (R') |W - 0| + #{p not in W : some line {p, q, r} has U1[q] & U2[r] & T0[p] not inside W} >= relmin.
// (K)  sum_Q 2 dim U1[Q]/W <= N,  sum_R 2 dim U2[R]/W <= N,
//      sum_P 2 dim U0[P]/W + max(0, relmin - |W - 0| - #{special relation points}) <= N.
// Optional: budget  sum dim U1/W + sum dim U2/W <= B;  total  sum dim U0/W + sum dim U1/W + sum dim U2/W <= T.
// Output: summary line, the first K survivors ("S ..."), and a histogram "H total=t cap=c count=n" of all
// survivors by total cost t and largest capacity use c = max(2 c1, 2 c2, colour-0 count of (K)).
// The V_L only grow when spans grow, so a failure with upper bounds is final.  The search
// assigns U1 and U2 one group at a time (smallest domain first) and filters all domains
// after each step (forward checking).
// Usage: csp W N relmin [part=i/m] [budget=B] [total=T] [list=K] [orbit=idx]
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <functional>
using namespace std;

static int SUBS[16], NSUB = 0, DIMM[256], IDX[256], SUMT[256][256];
static int W, DW, FREE, N = 12, RELMIN = 6, BUDGET = 1000, TOTAL = 1000, LISTMAX = 20, NEED, D0STAR;
static int LINES[8][3][2];   // for point X: the three lines {X, a, b}
static int U0[8], T0[8];
static vector<array<int,3>> GL;
static long long st_nodes = 0, st_leaves = 0, st_surv = 0, st_orbits = 0, st_searched = 0;
static int maxrel = -1;
static long long HIST[64][64];   // survivors by total cost and largest capacity use

static int spanadd(int m, int v) {
    if (m >> v & 1) return m;
    int r = m;
    for (int x = 0; x < 8; x++) if (m >> x & 1) r |= 1 << (x ^ v);
    return r;
}
static inline int SUM(int a, int b) { return SUMT[a][b]; }
static inline int dq(int U) { return DIMM[U] - DW; }
static int applyM(const array<int,3>& M, int v) { int w = 0; for (int a = 0; a < 3; a++) if (v >> a & 1) w ^= M[a]; return w; }
static int applyS(const array<int,3>& M, int m) { int r = 0; for (int x = 0; x < 8; x++) if (m >> x & 1) r |= 1 << applyM(M, x); return r; }

// DI test of a group with span U and the three line spaces V (already intersected with U)
static inline bool di_lines(int U, int v1, int v2, int v3) {
    v1 = SUM(v1, W); v2 = SUM(v2, W); v3 = SUM(v3, W);
    if (SUM(SUM(v1, v2), v3) != U) return false;
    return dq(v1) + dq(v2) + dq(v3) - dq(v1 & v2 & v3) == 2 * dq(U);
}
static inline bool di1(int X, int U, const int* u2) {
    int v[3];
    for (int l = 0; l < 3; l++) {
        int a = LINES[X][l][0], b = LINES[X][l][1];
        v[l] = SUM(U & u2[b] & T0[a], U & u2[a] & T0[b]);
    }
    return di_lines(U, v[0], v[1], v[2]);
}
static inline bool di2(int X, int U, const int* u1) {
    int v[3];
    for (int l = 0; l < 3; l++) {
        int a = LINES[X][l][0], b = LINES[X][l][1];
        v[l] = SUM(U & u1[b] & T0[a], U & u1[a] & T0[b]);
    }
    return di_lines(U, v[0], v[1], v[2]);
}
static inline bool di0(int X, const int* u1, const int* u2) {
    int U = U0[X], v[3], px = 1 | (1 << X);
    for (int l = 0; l < 3; l++) {
        int a = LINES[X][l][0], b = LINES[X][l][1];
        v[l] = SUM(U & SUM(u1[a] & u2[b], px), U & SUM(u1[b] & u2[a], px));
    }
    return di_lines(U, v[0], v[1], v[2]);
}
static int relset(const int* u1, const int* u2) {
    int rs = 0;
    for (int p = 1; p < 8; p++) {
        if (W >> p & 1) continue;
        for (int l = 0; l < 3; l++) {
            int q = LINES[p][l][0], r = LINES[p][l][1];
            if (((u1[q] & u2[r] & T0[p]) & ~W) || ((u1[r] & u2[q] & T0[p]) & ~W)) { rs |= 1 << p; break; }
        }
    }
    return rs;
}
static int k0count(int rs) {
    int s0 = 0, spec = 0;
    for (int p = 1; p < 8; p++) { s0 += 2 * dq(U0[p]); if (U0[p] != W && (rs >> p & 1)) spec++; }
    return s0 + max(0, NEED - spec);
}

// domains: dom[c][X] = 16-bit set of subspace indices (only subspaces containing W)
struct State { int dom[2][8]; };
static int ub_of(int d) { int m = W; for (int i = 0; i < 16; i++) if (d >> i & 1) m = SUM(m, SUBS[i]); return m; }
static int mind_of(int d) { int m = 9; for (int i = 0; i < 16; i++) if (d >> i & 1) m = min(m, dq(SUBS[i])); return m; }

static bool propagate(State& s) {
    for (;;) {
        int ub[2][8];
        for (int c = 0; c < 2; c++) for (int X = 1; X < 8; X++) { if (!s.dom[c][X]) return false; ub[c][X] = ub_of(s.dom[c][X]); }
        bool changed = false;
        for (int X = 1; X < 8; X++) {
            int nd = 0;
            for (int i = 0; i < 16; i++) if (s.dom[0][X] >> i & 1) if (di1(X, SUBS[i], ub[1])) nd |= 1 << i;
            if (nd != s.dom[0][X]) { s.dom[0][X] = nd; changed = true; if (!nd) return false; }
            nd = 0;
            for (int i = 0; i < 16; i++) if (s.dom[1][X] >> i & 1) if (di2(X, SUBS[i], ub[0])) nd |= 1 << i;
            if (nd != s.dom[1][X]) { s.dom[1][X] = nd; changed = true; if (!nd) return false; }
        }
        if (changed) continue;
        // global tests with upper bounds
        for (int X = 1; X < 8; X++) if (!di0(X, ub[0], ub[1])) return false;
        int rs = relset(ub[0], ub[1]);
        if (__builtin_popcount(rs) < NEED) return false;
        if (k0count(rs) > N) return false;
        int c1 = 0, c2 = 0;
        for (int X = 1; X < 8; X++) { c1 += mind_of(s.dom[0][X]); c2 += mind_of(s.dom[1][X]); }
        if (2 * c1 > N || 2 * c2 > N || c1 + c2 > BUDGET || D0STAR + c1 + c2 > TOTAL) return false;
        // cost filtering: a value whose dimension exceeds the remaining capacity goes
        for (int c = 0; c < 2; c++) {
            int tot = c ? c2 : c1;
            for (int X = 1; X < 8; X++) {
                int md = mind_of(s.dom[c][X]), nd = 0;
                for (int i = 0; i < 16; i++) if (s.dom[c][X] >> i & 1) {
                    int t = tot - md + dq(SUBS[i]);
                    if (2 * t <= N && t + (c ? c1 : c2) <= BUDGET && D0STAR + t + (c ? c1 : c2) <= TOTAL) nd |= 1 << i;
                }
                if (nd != s.dom[c][X]) { s.dom[c][X] = nd; changed = true; }
            }
        }
        if (!changed) return true;
    }
}

static void print_state(const State& s) {
    printf("S U0=");
    for (int p = 1; p < 8; p++) printf("%d%s", U0[p], p < 7 ? "," : "");
    for (int c = 0; c < 2; c++) {
        printf(" U%d=", c + 1);
        for (int X = 1; X < 8; X++) printf("%d%s", SUBS[__builtin_ctz(s.dom[c][X])], X < 7 ? "," : "");
    }
    printf("\n");
}


// New condition: scalarize the common coefficient of the seven nonzero w_P.
// Each formal edge carries (v,s); local projected codes are U0,U1,U2.
// All omitted multiplicities only relax the condition. Target has odd s
// at every P outside W and zero local code syndrome.
using U128 = unsigned __int128;
static long long scalarpass=0;
static long long HIST2[64][64];
static int quo(int x) {
  int out=x;
  for(int w=0;w<8;w++)if(W>>w&1)out=min(out,x^w);
  return out;
}
static U128 syndrome(int p,int q,int v,int s) {
  int r=p^q;
  int vp=v^(s?quo(p):0);
  return (U128(vp)<<(3*(p-1))) |
         (U128(v)<<(21+3*(q-1))) |
         (U128(v)<<(42+3*(r-1))) |
         (U128(s)<<(63+p-1));
}
static bool scalar(const int* u1,const int* u2) {
  U128 B[70]={};
  for(int p=1;p<8;p++) for(int q=1;q<8;q++) if(p!=q) {
    for(int v=0;v<8;v++) if(quo(v)==v && (u1[q]>>v&1) && (u2[p^q]>>v&1)) {
      for(int s=0;s<1+int(quo(p)!=0);s++) if(U0[p]>>(v^(s?quo(p):0))&1) {
        auto z=syndrome(p,q,v,s);
        for(int j=69;j>=0;j--) if(z>>j&1) {
          if(B[j])z^=B[j];else{B[j]=z;break;}
        }
      }
    }
  }
  U128 t=0;
  for(int p=1;p<8;p++)if(quo(p))t|=U128(1)<<(63+p-1);
  for(int j=69;j>=0;j--)if(t>>j&1)t^=B[j];
  return !t;
}

static int SELECTLOSS(int u1[8],int u2[8]) {
  const int* U[3]={U0,u1,u2};
  int D=0;uint64_t row[3][8][8]={};
  for(int c=0;c<3;c++)for(int p=1;p<8;p++) {
    // basis of quotient; express vectors in this basis.
    int seen=1; vector<int> gens;
    for(int v=1;v<8;v++)if(quo(v)==v && (U[c][p]>>v&1) && !(seen>>v&1)){
      gens.push_back(v);int z=seen;for(int a=0;a<8;a++)if(z>>a&1)seen|=1<<(a^v);
    }
    for(int w=0;w<(1<<gens.size());w++){int v=0;for(int j=0;j<(int)gens.size();j++)if(w>>j&1)v^=gens[j];row[c][p][v]=uint64_t(w)<<D;}
    D+=gens.size();
  }
  uint64_t B[8][64]={};int total=0;
  auto push=[&](int n,uint64_t z){for(int j=D-1;j>=0;j--)if(z>>j&1){if(B[n][j])z^=B[n][j];else{B[n][j]=z;total++;break;}}};
  for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){
    int n=1;while(__builtin_popcount(n&p)%2 || __builtin_popcount(n&q)%2)n++;
    for(int v=0;v<8;v++)if(quo(v)==v && (u1[q]>>v&1) && (u2[p^q]>>v&1)){
      for(int s=0;s<1+int(quo(p)!=0);s++){
        int vp=v^(s?quo(p):0);if(!(U0[p]>>vp&1))continue;
        push(n,row[0][p][vp]^row[2][p^q][v]);push(n,row[1][q][v]^row[2][p^q][v]);
      }
    }
  }
  return 3*D-total;
}
static long long loss_hist[64][64][64]={};
static void search(State s) {
    st_nodes++;
    if (!propagate(s)) return;
    int bc = -1, bx = 0, bs = 99;
    for (int c = 0; c < 2; c++) for (int X = 1; X < 8; X++) {
        int sz = __builtin_popcount(s.dom[c][X]);
        if (sz > 1 && sz < bs) { bs = sz; bc = c; bx = X; }
    }
    if (bc < 0) {
        st_leaves++;
        int u1[8], u2[8];
        for (int X = 1; X < 8; X++) { u1[X] = SUBS[__builtin_ctz(s.dom[0][X])]; u2[X] = SUBS[__builtin_ctz(s.dom[1][X])]; }
        // exact check (propagation with singleton domains already did it; repeated for safety)
        for (int X = 1; X < 8; X++) if (!di1(X, u1[X], u2) || !di2(X, u2[X], u1) || !di0(X, u1, u2)) return;
        int rs = relset(u1, u2);
        maxrel = max(maxrel, FREE + __builtin_popcount(rs));
        if (__builtin_popcount(rs) < NEED || k0count(rs) > N) return;
        st_surv++;
        {
            int c1 = 0, c2 = 0;
            for (int X = 1; X < 8; X++) { c1 += dq(u1[X]); c2 += dq(u2[X]); }
            int cap = max(max(2 * c1, 2 * c2), k0count(rs));
            HIST[D0STAR + c1 + c2][cap]++;
            if(scalar(u1,u2)){scalarpass++;HIST2[D0STAR+c1+c2][cap]++; loss_hist[D0STAR+c1+c2][cap][SELECTLOSS(u1,u2)]++; if(scalarpass<=LISTMAX){printf("SCALAR ");print_state(s);}}
        }
        if (st_surv <= LISTMAX) print_state(s);
        return;
    }
    int d = s.dom[bc][bx];
    for (int i = 0; i < 16; i++) if (d >> i & 1) {
        State t = s;
        t.dom[bc][bx] = 1 << i;
        search(t);
    }
}

static void run_orbit() {
    st_searched++;
    for (int x = 1; x < 8; x++) T0[x] = spanadd(U0[x], x);
    D0STAR = 0;
    for (int x = 1; x < 8; x++) D0STAR += dq(U0[x]);
    if (D0STAR > TOTAL) return;
    State s;
    int all = 0;
    for (int i = 0; i < 16; i++) if ((SUBS[i] & W) == W) all |= 1 << i;
    for (int c = 0; c < 2; c++) for (int X = 1; X < 8; X++) s.dom[c][X] = all;
    search(s);
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: csp W N relmin [part=i/m] [budget=B] [total=T] [list=K] [orbit=idx]\n"); return 2; }
    W = atoi(argv[1]); N = atoi(argv[2]); RELMIN = atoi(argv[3]);
    int pi = 0, pm = 1; long long only = -1;
    for (int a = 4; a < argc; a++) {
        if (!strncmp(argv[a], "part=", 5)) sscanf(argv[a] + 5, "%d/%d", &pi, &pm);
        else if (!strncmp(argv[a], "budget=", 7)) BUDGET = atoi(argv[a] + 7);
        else if (!strncmp(argv[a], "list=", 5)) LISTMAX = atoi(argv[a] + 5);
        else if (!strncmp(argv[a], "total=", 6)) TOTAL = atoi(argv[a] + 6);
        else if (!strncmp(argv[a], "orbit=", 6)) only = atoll(argv[a] + 6);
        else { fprintf(stderr, "unknown option %s\n", argv[a]); return 2; }
    }
    for (int m = 0; m < 256; m++) {
        if (!(m & 1)) continue;
        bool ok = true;
        for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++) if ((m >> a & 1) && (m >> b & 1) && !(m >> (a ^ b) & 1)) ok = false;
        if (ok) { IDX[m] = NSUB; SUBS[NSUB++] = m; DIMM[m] = 31 - __builtin_clz(__builtin_popcount(m)); }
    }
    if (NSUB != 16) return 3;
    bool isSub = false; for (int i = 0; i < 16; i++) if (SUBS[i] == W) isSub = true;
    if (!isSub) { fprintf(stderr, "W is not a subspace\n"); return 2; }
    for (int i = 0; i < 16; i++) for (int j = 0; j < 16; j++) {
        int m = SUBS[i];
        for (int x = 0; x < 8; x++) if (SUBS[j] >> x & 1) m = spanadd(m, x);
        SUMT[SUBS[i]][SUBS[j]] = m;
    }
    DW = DIMM[W]; FREE = __builtin_popcount(W) - 1; NEED = RELMIN - FREE;
    for (int X = 1; X < 8; X++) {
        int k = 0, seen = 0;
        for (int a = 1; a < 8; a++) if (a != X && !(seen >> a & 1)) {
            int b = a ^ X; seen |= (1 << a) | (1 << b);
            LINES[X][k][0] = a; LINES[X][k][1] = b; k++;
        }
    }
    for (int a = 1; a < 8; a++) for (int b = 1; b < 8; b++) for (int c = 1; c < 8; c++) {
        if (spanadd(spanadd(spanadd(1, a), b), c) != 255) continue;
        array<int,3> M = {a, b, c};
        if (applyS(M, W) == W) GL.push_back(M);
    }
    vector<int> opts;
    for (int i = 0; i < 16; i++) if ((SUBS[i] & W) == W) opts.push_back(SUBS[i]);
    long long total = 0, idx = 0;
    vector<int> cur(8, W);
    function<void(int,int)> f = [&](int p, int d) {
        if (p == 8) {
            total++;
            unsigned long long code = 0;
            for (int x = 1; x < 8; x++) code = code * 16 + IDX[cur[x]];
            for (auto& M : GL) {
                int img[8];
                for (int x = 1; x < 8; x++) img[applyM(M, x)] = applyS(M, cur[x]);
                unsigned long long c2 = 0;
                for (int x = 1; x < 8; x++) c2 = c2 * 16 + IDX[img[x]];
                if (c2 < code) return;
            }
            st_orbits++;
            long long me = idx++;
            if (only >= 0 ? me != only : me % pm != pi) return;
            for (int x = 1; x < 8; x++) U0[x] = cur[x];
            run_orbit();
            return;
        }
        for (int u : opts) {
            int d2 = d + DIMM[u] - DW;
            if (2 * d2 > N) continue;
            cur[p] = u;
            f(p + 1, d2);
        }
        cur[p] = W;
    };
    f(1, 0);
    printf("W=%d N=%d relmin=%d budget=%d total=%d part=%d/%d assignments=%lld orbits=%lld searched=%lld nodes=%lld leaves=%lld maxrel=%d survivors=%lld\n",
           W, N, RELMIN, BUDGET, TOTAL, pi, pm, total, st_orbits, st_searched, st_nodes, st_leaves, maxrel, st_surv);
    for (int t = 0; t < 64; t++) for (int c = 0; c < 64; c++)
        if (HIST[t][c]) printf("H total=%d cap=%d count=%lld\n", t, c, HIST[t][c]);
    printf("scalarpass=%lld\n",scalarpass);
    for(int t=0;t<64;t++)for(int c=0;c<64;c++)if(HIST2[t][c])printf("S total=%d cap=%d count=%lld\n",t,c,HIST2[t][c]);
    for(int t=0;t<64;t++)for(int c=0;c<64;c++)for(int d=0;d<64;d++)if(loss_hist[t][c][d])printf("L total=%d cap=%d loss=%d count=%lld\n",t,c,d,loss_hist[t][c][d]);
    return 0;
}
