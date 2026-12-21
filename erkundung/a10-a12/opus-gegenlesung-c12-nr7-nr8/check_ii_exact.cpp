// Modified copy of erkundung/a10-a12/antigravity-c12-nr7-unterfaelle/check_ii.cpp (opus-gegenlesung-c12-nr7-nr8).
// Change 1: support frames use the exact kappa = 1+z condition r4(A) == (c_t, d_t) per T5 solution
//           instead of the filter r4(A) in {s+t} (colour 1) / {0, s+t} (colour 2).
// Change 2 (only with a command-line argument, PROJ=1): in IIb every leaf needs a support frame with
//           E'(A) = t, and E'(A) = s is dropped (projection of the tensor on (E', k0), k0 binary).
// Change 3 (check_ii_single6 only): all six SINGLE equations fs|ft|fs+ft = 0|u with matching channel.
// Build: g++ -O2 -std=c++17 -o X X.cpp ; run: ./X  and  ./X proj
// Exact joint-lift verifier for C12 remainder Nr. 7 (rank 3), Subcase II
// (j0 in H0*P1, alpha . Q1 = 1) after reduction to E' = Y1 + Y2 (E cap E' = Q2).
//
// The three rigid 11-dimensional binary quotient models W0 = W / <w0> are:
//   - IIa-1: r4 = Y2,       p = (E', 0, 0),          s = (0, Y0, Y1)
//   - IIa-2: r4 = Y0 + Y2,  p = (E', 0, 0),          s = (0, Y0, Y1)
//   - IIb:   r4 = E',       p = (Y0+Y2, Y2, E'),     s = (Y0+Y2, Y2, 0) (T5 shifted by T3)
//
// Checks exact necessary conditions in W0 (dim 11) + W = W0 + <w0> (dim 12):
//   - Exact antisymmetric T5-path signature Sigma_5 (vanishes on all good pairs):
//       SINGLE: surviving (ell_t0, kappa_f) pairs (fs+ft=u for IIa-1, fs+ft=0 for IIa-2, fs=0 for IIb).
//       TRIPLE: 3-dim quotient S/B with ch0/ch1/ch2 constraints on T0 and same-channel pairs.
//   - Exact 7-point Sym2(A) decomposition uniqueness (verified by assert found <= 1).
//   - Exact channel-wise point-directness bounds:
//       sum_c dim(Lambda'_{P,c}) <= dim(D_P^bin) + 1  for every P in PG(2, F2),
//       sum_P sum_c dim(Lambda'_{P,c}) <= 21 (SINGLE) or 20 (TRIPLE).
//   - Exact INACT (n, h) frame invariance and |I cap E'| <= 2 (G_sigma directness).
//   - Exact Brent output rank in (A x W0)/(Bmax + def) == 12 (33 - 21 = 12).
//   - Exact Z4 rank == 12 over GF(2)[z]/(x^31 + x^3 + 1), which equals F2(z)-rank
//     for 12x12 matrices with deg <= 1 entries (det deg <= 12 < 31).
//   - Product count |A| + |I| <= 16 and supp(U) has C1>=1, C2>=1, >=2 distinct normals.
//
// Note: For IIb TRIPLE, we stop after finding the first witness (find_first=true)
//       to keep runtime under a few seconds.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>

using namespace std;
static int PROJ = 0;

using Vec3 = array<int, 3>;
using Poly = array<int, 2>;   // (coeff of s, coeff of t)
using Poly2 = array<int, 3>;  // (s^2, s*t, t^2)
using Mat3 = array<array<int, 3>, 3>;

static inline int ev(Vec3 f, Vec3 v) { return (f[0]&v[0])^(f[1]&v[1])^(f[2]&v[2]); }
static inline Vec3 add3(Vec3 a, Vec3 b) { return {a[0]^b[0], a[1]^b[1], a[2]^b[2]}; }
static inline Vec3 cross3(Vec3 a, Vec3 b) {
    return {(a[1]&b[2])^(a[2]&b[1]), (a[2]&b[0])^(a[0]&b[2]), (a[0]&b[1])^(a[1]&b[0])};
}
static inline Vec3 vec3i(int x) { return {x&1, (x>>1)&1, (x>>2)&1}; }
static inline int p2i(Vec3 p) { return (p[0]|(p[1]<<1)|(p[2]<<2)) - 1; }
static inline Poly lf(Vec3 f, Vec3 a, Vec3 b) { return {ev(f, a), ev(f, b)}; }
static inline Poly padd(Poly p, Poly q) { return {p[0]^q[0], p[1]^q[1]}; }
static inline Poly2 pmul(Poly p, Poly q) {
    return {p[0]&q[0], (p[0]&q[1])^(p[1]&q[0]), p[1]&q[1]};
}

// Irreducible polynomial x^31 + x^3 + 1 over F2 (verified in verify_reductions.py).
static const uint32_t IRR = (1u << 31) | (1u << 3) | 1u;
static inline uint32_t gf_mul(uint32_t a, uint32_t b) {
    uint32_t r = 0;
    while (b) {
        if (b & 1) r ^= a;
        uint32_t hi = a & (1u << 30);
        a <<= 1;
        if (hi) a ^= IRR;
        b >>= 1;
    }
    return r;
}

static inline uint64_t poly_mul_u(uint64_t a, uint64_t b) {
    uint64_t r = 0;
    while (b) {
        int s = __builtin_ctzll(b);
        r ^= a << s;
        b &= b - 1;
    }
    return r;
}

// Independent exact F2[z] fraction-free rank (for cross-checking witnesses).
static int rank_f2z_exact(vector<array<uint64_t, 12>> mat) {
    int m = (int)mat.size();
    if (!m) return 0;
    int rk = 0;
    for (int col = 0; col < 12; col++) {
        int piv = -1;
        for (int i = rk; i < m; i++) if (mat[i][col]) { piv = i; break; }
        if (piv == -1) continue;
        swap(mat[rk], mat[piv]);
        uint64_t pv = mat[rk][col];
        for (int i = rk + 1; i < m; i++) {
            if (mat[i][col]) {
                uint64_t f = mat[i][col];
                for (int j = col; j < 12; j++)
                    mat[i][j] = poly_mul_u(pv, mat[i][j]) ^ poly_mul_u(f, mat[rk][j]);
            }
        }
        rk++;
        if (rk == m) break;
    }
    return rk;
}

struct BasisZ4 {
    uint32_t b[12][12];
    int piv[12];
    uint32_t pval[12];
    int sz = 0;
    bool add(const array<uint32_t, 12>& row_in) {
        if (sz == 12) return false;
        uint32_t r[12];
        for (int j = 0; j < 12; j++) r[j] = row_in[j];
        for (int i = 0; i < sz; i++) {
            int pc = piv[i];
            if (r[pc]) {
                uint32_t f = r[pc], pv = pval[i];
                for (int j = 0; j < 12; j++) r[j] = gf_mul(pv, r[j]) ^ gf_mul(f, b[i][j]);
            }
        }
        int pc = -1;
        for (int j = 0; j < 12; j++) if (r[j]) { pc = j; break; }
        if (pc == -1) return false;
        for (int j = 0; j < 12; j++) b[sz][j] = r[j];
        piv[sz] = pc; pval[sz] = r[pc]; sz++;
        return true;
    }
};

struct Basis4 {
    int b[4] = {0, 0, 0, 0};
    int sz = 0;
    int reduce(int x) const {
        for (int i = 0; i < sz; i++) if ((x ^ b[i]) < x) x ^= b[i];
        return x;
    }
    void add(int x) {
        x = reduce(x);
        if (!x) return;
        int pos = sz++;
        while (pos > 0 && b[pos-1] < x) { b[pos] = b[pos-1]; pos--; }
        b[pos] = x;
    }
};

struct Basis64 {
    uint64_t b[36];
    int sz = 0;
    uint64_t reduce(uint64_t x) const {
        for (int i = 0; i < sz; i++) if ((x ^ b[i]) < x) x ^= b[i];
        return x;
    }
    bool add(uint64_t x) {
        x = reduce(x);
        if (!x) return false;
        int pos = sz++;
        while (pos > 0 && b[pos-1] < x) { b[pos] = b[pos-1]; pos--; }
        b[pos] = x;
        return true;
    }
};

static uint64_t encode_axw(Vec3 a, const array<Vec3, 4>& tv) {
    uint64_t val = 0;
    for (int ai = 0; ai < 3; ai++) {
        if (!a[ai]) continue;
        for (int j = 0; j < 4; j++)
            for (int bi = 0; bi < 3; bi++)
                if (tv[j][bi]) val |= 1ULL << (ai*12 + j*3 + bi);
    }
    return val;
}

static Mat3 mat_xor(const Mat3& A, const Mat3& B) {
    Mat3 R{};
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) R[i][j] = A[i][j] ^ B[i][j];
    return R;
}

static Mat3 outer_h(Vec3 a, Vec3 b, int h_int) {
    Mat3 R{};
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) R[i][j] = (a[i]&b[j]) ? h_int : 0;
    return R;
}

static array<int, 7> sym_to_7pts(const Mat3& M) {
    for (int i = 0; i < 3; i++) for (int j = i+1; j < 3; j++) assert(M[i][j] == M[j][i]);
    array<int, 7> r{};
    int m00=M[0][0], m11=M[1][1], m22=M[2][2], m01=M[0][1], m02=M[0][2], m12=M[1][2];
    r[p2i({1,1,0})] = m01; r[p2i({1,0,1})] = m02; r[p2i({0,1,1})] = m12; r[p2i({1,1,1})] = 0;
    r[p2i({1,0,0})] = m00^m01^m02; r[p2i({0,1,0})] = m11^m01^m12; r[p2i({0,0,1})] = m22^m02^m12;
    return r;
}

static const Vec3 Y0={1,0,0}, Y1={0,1,0}, Y2={0,0,1}, P0={0,1,0}, Ep={0,1,1}, P1={1,0,1};
static const Poly PS={1,0}, PT={0,1}, PST={1,1};

static vector<array<Poly, 3>> t5_sols(Vec3 a, Vec3 b, Poly gp) {
    Poly y0p = lf(Y0,a,b), y1p = lf(Y1,a,b);
    array<Poly2, 3> v0 = {pmul(y1p,gp), pmul(y0p,gp), Poly2{0,0,0}};
    for (int c = 0; c < 3; c++) if (v0[c][2]) return {};
    array<Poly2, 3> rhs;
    for (int c = 0; c < 3; c++) rhs[c] = {0, v0[c][0], v0[c][1]};
    array<Poly, 3> ap = {lf(Y0,a,b), lf(Y1,a,b), lf(Y2,a,b)};
    vector<array<Poly, 3>> out;
    for (int x = 0; x < 8; x++) {
        Vec3 m0 = vec3i(x);
        for (int y = 0; y < 8; y++) {
            Vec3 m1 = vec3i(y);
            array<Poly, 3> tp = {Poly{m0[0],m1[0]}, Poly{m0[1],m1[1]}, Poly{m0[2],m1[2]}};
            array<Poly2, 3> cr;
            for (int c = 0; c < 3; c++) {
                int i1=(c+1)%3, i2=(c+2)%3;
                Poly2 p1=pmul(ap[i1],tp[i2]), p2=pmul(ap[i2],tp[i1]);
                cr[c]={p1[0]^p2[0], p1[1]^p2[1], p1[2]^p2[2]};
            }
            if (cr == rhs) out.push_back(tp);
        }
    }
    return out;
}

static pair<uint32_t, uint32_t> get_h4_poly(Vec3 a, Vec3 b, const array<Poly, 3>& tp, Poly gp) {
    array<Poly, 3> ap = {lf(Y0,a,b), lf(Y1,a,b), lf(Y2,a,b)};
    for (int i = 0; i < 3; i++) {
        uint32_t den = (uint32_t)ap[i][0] | ((uint32_t)ap[i][1] << 1);
        if (den) {
            uint32_t num = (uint32_t)tp[i][0] | ((uint32_t)tp[i][1] << 1);
            if (i == 2) num ^= ((uint32_t)gp[0] << 1) | ((uint32_t)gp[1] << 2);
            if (!num) return {0, 1};
            uint32_t x = num, y = den;
            while (x && y) {
                int dx = 31 - __builtin_clz(x), dy = 31 - __builtin_clz(y);
                if (dx < dy) { swap(x, y); swap(dx, dy); }
                x ^= y << (dx - dy);
            }
            uint32_t g = x ? x : y;
            int dg = 31 - __builtin_clz(g);
            uint32_t qn = 0, qd = 0, tx = num, ty = den;
            while (tx && 31 - __builtin_clz(tx) >= dg) {
                int sh = 31 - __builtin_clz(tx) - dg;
                qn ^= 1u << sh; tx ^= g << sh;
            }
            while (ty && 31 - __builtin_clz(ty) >= dg) {
                int sh = 31 - __builtin_clz(ty) - dg;
                qd ^= 1u << sh; ty ^= g << sh;
            }
            assert(tx == 0 && ty == 0);
            return {qn, qd};
        }
    }
    assert(false);
    return {0, 1};
}

static array<uint32_t, 12> make_z4_row(Vec3 n, Vec3 h, uint32_t h4n, uint32_t h4d) {
    array<uint32_t, 12> r{};
    for (int j = 0; j < 3; j++) {
        uint32_t sc = h[j] ? h4d : 0u;
        for (int i = 0; i < 3; i++) r[j*3 + i] = n[i] ? sc : 0u;
    }
    for (int i = 0; i < 3; i++) r[9 + i] = n[i] ? h4n : 0u;
    return r;
}

static array<uint64_t, 12> widen_z4(const array<uint32_t, 12>& r) {
    array<uint64_t, 12> w{};
    for (int i = 0; i < 12; i++) w[i] = r[i];
    return w;
}

struct ActRow {
    int typ;  // 1=SUPP, 2=T0
    Vec3 a, b, n;
    array<int, 3> sig;
    uint64_t v_bd;
    array<uint32_t, 12> z4;
    array<Mat3, 3> ms;
    Poly y0p;
};
struct InactFrame { int a, b, c; };
struct InactNH {
    Vec3 n;
    int h_int;
    uint64_t v_bd;
    array<uint32_t, 12> z4;
    vector<InactFrame> frames;
};
struct Forced { int p, c, v; };
struct State21 {
    Basis4 L[7][3];
    int psum[7] = {};
    int tot = 0;
    int capP[7];
    int capTot;
    bool add(int p, int c, int v) {
        if (!v) return true;
        int x = L[p][c].reduce(v);
        if (!x) return true;
        if (psum[p] + 1 > capP[p] || tot + 1 > capTot) return false;
        L[p][c].add(x); psum[p]++; tot++;
        return true;
    }
};

void run_case(const string& name, int model, bool is_triple, int single_kf_mode, bool find_first) {
    Vec3 r4 = (model == 0) ? Vec3{0,0,1} : ((model == 1) ? Vec3{1,0,1} : Ep);
    array<Vec3, 3> s = {Vec3{0,0,0}, Y0, Y1};
    auto good_cond = [&](Vec3 P, int hi) -> bool {
        int h[4] = {hi&1, (hi>>1)&1, (hi>>2)&1, (hi>>3)&1};
        if (model < 2) {
            if (P == P0 && h[0]) return false;
            if (ev(Y0, P) && ev(Ep, P) && h[0]) return false;
            int lhs = (ev(s[0],P)&h[0]) ^ (ev(s[1],P)&h[1]) ^ (ev(s[2],P)&h[2]);
            return (lhs ^ (ev(r4,P)&h[3])) == 0;
        } else {
            if (P == P0 && h[2]) return false;
            if (ev(Y0, P) && ev(Ep, P) && h[2] != h[3]) return false;
            int lhs = (ev(P1,P)&h[0]) ^ (ev(Y2,P)&h[1]) ^ (ev(Ep,P)&h[3]);
            return lhs == 0;
        }
    };
    int dimP[7];
    for (int pi = 0; pi < 7; pi++) {
        int cnt = 0;
        for (int hi = 0; hi < 16; hi++) if (good_cond(vec3i(pi+1), hi)) cnt++;
        dimP[pi] = __builtin_ctz(cnt);
    }
    auto solve_shifts = [&](const Mat3& M, vector<Forced>& out, int ch) -> bool {
        auto pts = sym_to_7pts(M);
        int found = 0;
        for (int v = 0; v < 16; v++) {
            bool ok = true;
            for (int pi = 0; pi < 7; pi++) if (!good_cond(vec3i(pi+1), pts[pi]^v)) { ok=false; break; }
            if (ok) {
                found++;
                if (found == 1) for (int pi = 0; pi < 7; pi++) if (pts[pi]^v) out.push_back({pi, ch, pts[pi]^v});
            }
        }
        assert(found <= 1);
        return found == 1;
    };
    Basis64 bd;
    for (int pi = 0; pi < 7; pi++) {
        Vec3 P = vec3i(pi+1);
        for (int hi = 0; hi < 16; hi++) {
            if (!good_cond(P, hi)) continue;
            array<Vec3, 4> tv{};
            for (int j = 0; j < 4; j++) if ((hi>>j)&1) tv[j] = P;
            bd.add(encode_axw(P, tv));
        }
    }
    for (int hi = 0; hi < 16; hi++) {
        array<Vec3, 4> tv{};
        for (int j = 0; j < 4; j++) if ((hi>>j)&1) tv[j] = P0;
        bd.add(encode_axw(P0, tv));
    }
    bd.add(encode_axw(P0, {Vec3{0,0,0}, Vec3{0,0,0}, Vec3{0,0,0}, Vec3{0,0,1}}));
    assert(bd.sz == 21);

    vector<ActRow> act;
    map<pair<Vec3, int>, InactNH> inact_map;
    for (int ai = 1; ai < 8; ai++) for (int bi = 1; bi < 8; bi++) {
        if (ai == bi) continue;
        Vec3 a=vec3i(ai), b=vec3i(bi), n=cross3(a,b);
        Poly epp=lf(Ep,a,b), y0p=lf(Y0,a,b), y1p=lf(Y1,a,b), y2p=lf(Y2,a,b), p1p=lf(P1,a,b), r4p=lf(r4,a,b);
        for (int h1=0; h1<2; h1++) for (int h2=0; h2<2; h2++) for (int h3=0; h3<2; h3++) {
            Poly gp, lhs;
            if (model < 2) {
                gp = h1 ? epp : Poly{0,0};
                lhs = {(h2?y0p[0]:0)^(h3?y1p[0]:0), (h2?y0p[1]:0)^(h3?y1p[1]:0)};
            } else {
                lhs = {(h1?p1p[0]:0)^(h2?y2p[0]:0), (h1?p1p[1]:0)^(h2?y2p[1]:0)};
                gp = {lhs[0]^(h3?epp[0]:0), lhs[1]^(h3?epp[1]:0)};
            }
            Poly2 uf = pmul(y0p, gp);
            Poly2 zero2={0,0,0}, st2={0,1,0};
            if (uf != zero2 && uf != st2) continue;
            // exact kappa = 1+z condition: r4(A) == (c_t, d_t), checked per T5 solution below
            if (uf == st2 && model == 2 && epp == Poly{0,0}) continue; // U_F = E' k != 0
            auto sols = t5_sols(a, b, gp);
            if (sols.empty()) continue;
            Poly2 fv = pmul(y1p, gp);
            int typ = (uf == st2) ? 1 : ((gp != Poly{0,0}) ? 2 : 0);
            array<int, 3> sig = {fv[0], fv[1], uf[1]};
            if (!is_triple && typ != 0) {
                if (single_kf_mode == 0 && (sig[0]^sig[1]) != sig[2]) continue;
                if (single_kf_mode == 1 && (sig[0]^sig[1]) != 0) continue;
                if (single_kf_mode == 2 && sig[0] != 0) continue;
            }
            for (auto& tp_old : sols) {
                array<Poly, 3> tp;
                if (model < 2) {
                    tp = tp_old;
                    Poly r4t = {0,0};
                    for (int i=0;i<3;i++) if (r4[i]) r4t = padd(r4t, tp[i]);
                    if (r4t != lhs) continue;
                } else {
                    for (int i=0;i<3;i++) tp[i] = padd(tp_old[i], h3 ? lf(Vec3{i==0,i==1,i==2},a,b) : Poly{0,0});
                    if (padd(tp[1], tp[2]) != lhs) continue;
                }
                if (uf == st2) {
                    int ct = (lhs[0]&r4p[1])^(lhs[1]&r4p[0]);
                    int dt = (gp[0]&r4p[1])^(gp[1]&r4p[0]);
                    if (!(r4p == Poly{ct, dt})) continue;
                    if (model == 2 && PROJ && epp == PS) continue; // E'(A) k0(Q) = t(s+t)
                }
                Vec3 q5={tp[0][0],tp[1][0],tp[2][0]}, p5={tp[0][1],tp[1][1],tp[2][1]};
                array<Vec3, 4> tv_p = {h1?b:Vec3{0,0,0}, h2?b:Vec3{0,0,0}, h3?b:Vec3{0,0,0}, p5};
                uint64_t v_bd = bd.reduce(encode_axw(a, tv_p));
                auto [h4n, h4d] = get_h4_poly(a, b, tp_old, gp);
                auto z4r = make_z4_row(n, {h1,h2,h3}, h4n, h4d);
                if (typ == 0) {
                    int h5 = (p5 != Vec3{0,0,0}) ? 1 : 0;
                    int h_int = h1|(h2<<1)|(h3<<2)|(h5<<3);
                    if (!h_int) continue;
                    auto key = make_pair(n, h_int);
                    auto it = inact_map.find(key);
                    if (it == inact_map.end())
                        inact_map[key] = InactNH{n, h_int, v_bd, z4r, {{p2i(a), p2i(b), p2i(add3(a,b))}}};
                    else {
                        assert(it->second.v_bd == v_bd && it->second.z4 == z4r);
                        it->second.frames.push_back({p2i(a), p2i(b), p2i(add3(a,b))});
                    }
                } else {
                    int h3i = h1|(h2<<1)|(h3<<2);
                    Vec3 c = add3(a,b), qp5 = add3(q5,p5);
                    array<Mat3, 3> ms;
                    ms[0] = mat_xor(outer_h(a,a,h3i), outer_h(a,q5,8));
                    ms[1] = mat_xor(outer_h(b,b,h3i), outer_h(b,p5,8));
                    ms[2] = mat_xor(outer_h(c,c,h3i), outer_h(c,qp5,8));
                    act.push_back(ActRow{typ, a, b, n, sig, v_bd, z4r, ms, y0p});
                }
            }
        }
    }
    int NA = (int)act.size();
    vector<InactNH> inh;
    for (auto& kv : inact_map) inh.push_back(kv.second);
    int NI = (int)inh.size();
    assert(NI == 9);
    int capTot = is_triple ? 20 : 21;

    vector<vector<Forced>> t0f(NA);
    for (int i = 0; i < NA; i++) {
        if (act[i].typ != 2) continue;
        auto [fs, ft, ut] = act[i].sig;
        if (!is_triple) {
            int ch = (model < 2) ? 2 : 0;
            assert(solve_shifts(act[i].ms[ch], t0f[i], ch));
        } else {
            if (fs == 0) assert(solve_shifts(act[i].ms[0], t0f[i], 0));
            if (ft == 0) assert(solve_shifts(act[i].ms[1], t0f[i], 1));
            if ((fs^ft) == 0) assert(solve_shifts(act[i].ms[2], t0f[i], 2));
        }
    }
    vector<uint32_t> compat_mask(NA, 0);
    vector<vector<vector<Forced>>> pairf(NA, vector<vector<Forced>>(NA));
    for (int i = 0; i < NA; i++) for (int j = i+1; j < NA; j++) {
        auto [fs1, ft1, u1] = act[i].sig;
        auto [fs2, ft2, u2] = act[j].sig;
        bool ok = true;
        if (!is_triple) {
            int ch0 = (model < 2) ? 2 : 0;
            if (act[i].sig == act[j].sig) {
                for (int ch = 0; ch < 3 && ok; ch++)
                    ok = solve_shifts(mat_xor(act[i].ms[ch], act[j].ms[ch]), pairf[i][j], ch);
            } else if (u1 == u2) ok = solve_shifts(mat_xor(act[i].ms[ch0], act[j].ms[ch0]), pairf[i][j], ch0);
        } else if (u1 == u2) {
            if (fs1 == fs2 && ok) ok = solve_shifts(mat_xor(act[i].ms[0], act[j].ms[0]), pairf[i][j], 0);
            if (ft1 == ft2 && ok) ok = solve_shifts(mat_xor(act[i].ms[1], act[j].ms[1]), pairf[i][j], 1);
            if ((fs1^ft1) == (fs2^ft2) && ok) ok = solve_shifts(mat_xor(act[i].ms[2], act[j].ms[2]), pairf[i][j], 2);
        }
        if (ok) { compat_mask[i] |= (1u<<j); compat_mask[j] |= (1u<<i); }
    }

    int ep_mask = 0;
    for (int k = 0; k < NI; k++) if (inh[k].n == Ep) ep_mask |= (1 << k);
    vector<array<int, 10>> valid_I;
    vector<Basis64> i_bd;
    for (int im = 0; im < (1 << NI); im++) {
        if (__builtin_popcount(im & ep_mask) > 2) continue;
        array<int, 10> arr{};
        int cnt = 0; Basis64 bb;
        for (int k = 0; k < NI; k++) if ((im>>k)&1) { arr[++cnt] = k; bb.add(inh[k].v_bd); }
        arr[0] = cnt;
        valid_I.push_back(arr); i_bd.push_back(bb);
    }

    uint32_t c1_mask=0, c2_mask=0;
    for (int i=0;i<NA;i++) {
        if (act[i].typ==1 && act[i].y0p==PS) c1_mask |= 1u<<i;
        if (act[i].typ==1 && act[i].y0p==PT) c2_mask |= 1u<<i;
    }
    auto can_assign_I = [&](const array<int, 10>& arr, const State21& base) -> int {
        int cnt = arr[0];
        auto dfsI = [&](auto&& self, int pos, const State21& st) -> int {
            if (pos > cnt) return st.tot;
            const auto& item = inh[arr[pos]];
            for (const auto& fr : item.frames) {
                State21 nxt = st;
                if (nxt.add(fr.a,0,item.h_int) && nxt.add(fr.b,1,item.h_int) && nxt.add(fr.c,2,item.h_int)) {
                    int r = self(self, pos+1, nxt);
                    if (r >= 0) return r;
                }
            }
            return -1;
        };
        return dfsI(dfsI, 1, base);
    };

    long long leaves=0, surv_BD_I=0, surv_all=0;
    int min_dim=99;
    bool stop = false;
    vector<int> curA;
    string witness_str;
    auto dfs = [&](auto&& self, uint32_t avail, const State21& st, const Basis64& abd, uint32_t amask, int asz) -> void {
        if (stop) return;
        if (!((amask|avail)&c1_mask) || !((amask|avail)&c2_mask)) return;
        int need_i = 12 - abd.sz;
        if (asz + need_i > 16) return;
        if (asz >= 16 || avail == 0) {
            if (!(amask&c1_mask) || !(amask&c2_mask)) return;
            if (model == 2 && PROJ) { bool has_t=false; for (int i : curA) if (act[i].typ==1 && lf(Ep,act[i].a,act[i].b)==PT) has_t=true; if (!has_t) return; }
            int nmask=0; for (int i : curA) if (act[i].typ==1) nmask |= 1<<p2i(act[i].n);
            if (__builtin_popcount(nmask) < 2) return;
            Basis64 fbd = abd;
            for (int k=0;k<NI;k++) fbd.add(inh[k].v_bd);
            if (fbd.sz < 12) return;
            leaves++;
            for (int vi=0; vi<(int)valid_I.size() && !stop; vi++) {
                const auto& arr = valid_I[vi]; int ik = arr[0];
                if (ik < need_i || asz + ik > 16) continue;
                if (abd.sz + i_bd[vi].sz < 12) continue;
                Basis64 bb = abd;
                for (int j=1;j<=ik;j++) bb.add(inh[arr[j]].v_bd);
                if (bb.sz < 12) continue;
                int d = can_assign_I(arr, st);
                if (d < 0) continue;
                surv_BD_I++;
                BasisZ4 bz;
                for (int i : curA) bz.add(act[i].z4);
                for (int j=1;j<=ik;j++) bz.add(inh[arr[j]].z4);
                if (bz.sz == 12) {
                    // Cross-check with exact F2[z] fraction-free elimination.
                    vector<array<uint64_t, 12>> mat;
                    for (int i : curA) mat.push_back(widen_z4(act[i].z4));
                    for (int j=1;j<=ik;j++) mat.push_back(widen_z4(inh[arr[j]].z4));
                    assert(rank_f2z_exact(mat) == 12);
                    surv_all++;
                    if (d < min_dim) min_dim = d;
                    if (witness_str.empty()) {
                        witness_str = "witness |A|=" + to_string(asz) + " |I|=" + to_string(ik) + " dim=" + to_string(d) + "\n";
                        for (int i : curA) {
                            witness_str += "    A typ=" + to_string(act[i].typ) + " a=(" + to_string(act[i].a[0]) + "," + to_string(act[i].a[1]) + "," + to_string(act[i].a[2])
                                + ") b=(" + to_string(act[i].b[0]) + "," + to_string(act[i].b[1]) + "," + to_string(act[i].b[2])
                                + ") sig=(" + to_string(act[i].sig[0]) + "," + to_string(act[i].sig[1]) + "," + to_string(act[i].sig[2]) + ")\n";
                        }
                        for (int j=1;j<=ik;j++) {
                            const auto& it = inh[arr[j]];
                            witness_str += "    I n=(" + to_string(it.n[0]) + "," + to_string(it.n[1]) + "," + to_string(it.n[2])
                                + ") h=" + to_string(it.h_int) + "\n";
                        }
                    }
                    if (find_first) stop = true;
                }
            }
            return;
        }
        int i = __builtin_ctz(avail);
        uint32_t rest = avail ^ (1u<<i);
        self(self, rest, st, abd, amask, asz);
        if (stop || asz >= 16) return;
        State21 nxt = st; bool ok = true;
        for (const auto& f : t0f[i]) if (!nxt.add(f.p,f.c,f.v)) { ok=false; break; }
        if (ok) for (int prev : curA) {
            for (const auto& f : pairf[prev][i]) if (!nxt.add(f.p,f.c,f.v)) { ok=false; break; }
            if (!ok) break;
        }
        if (ok) {
            Basis64 nbd = abd; nbd.add(act[i].v_bd);
            curA.push_back(i);
            self(self, rest & compat_mask[i], nxt, nbd, amask|(1u<<i), asz+1);
            curA.pop_back();
        }
    };
    State21 st0;
    for (int p=0;p<7;p++) st0.capP[p] = dimP[p] + 1;
    st0.capTot = capTot;
    Basis64 bd0;
    dfs(dfs, (1u<<NA)-1u, st0, bd0, 0, 0);
    cout << name << ": #act=" << NA << ", leaves=" << leaves
         << ", surv_BD_I=" << surv_BD_I << ", surv_all=" << surv_all
         << (find_first && stop ? " (stopped at first witness)" : "")
         << ", min_dim=" << min_dim << endl;
    if (!witness_str.empty()) cout << "  " << witness_str;
}

int main(int argc, char** argv) {
    PROJ = (argc > 1);
    cout << "PROJ=" << PROJ << endl;
    run_case("IIa-1 SINGLE (fs+ft=u)", 0, false, 0, false);
    run_case("IIa-2 SINGLE (fs+ft=0)", 1, false, 1, false);
    run_case("IIb   SINGLE (fs=0)",    2, false, 2, false);
    run_case("IIa-1 TRIPLE",           0, true, -1, false);
    run_case("IIa-2 TRIPLE",           1, true, -1, false);
    run_case("IIb   TRIPLE",           2, true, -1, false);
    return 0;
}
