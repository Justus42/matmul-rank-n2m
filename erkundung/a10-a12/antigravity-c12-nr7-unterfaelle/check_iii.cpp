// Exact joint-lift verifier for C12 remainder Nr. 7 (rank 3), Subcase III
// (j0 not in H0*P1, (alpha . Q1, c_g) != (0, 0)) after reduction to:
//   - E cap E' = Q2, WLOG E' = Y1 + Y2, R1=(1,0,0), R2=(1,1,1), X1=(1,1,0), X2=(1,0,1).
//   - Two binary relations in W*: E' . T5 = c_lam * j0, beta . T5 = s' . T + j0,
//     with c_lam in {0, 1}, beta in {Y0, Y1, Y0 + Y1}, R' = ((c_lam+z)*s', (c_lam+z)*beta + E').
//   - Elimination of j0 embeds W0 = W / <w0> (dim 11) in A x F2^4 via
//     c_lam * s' . T + (E' + c_lam * beta) . T5 = 0.
//   - On supp(U): E'(A_t) = t on C1, E'(A_t) = c_lam*s + t on C2 (no binary-k assumption!).
//   - From f . L' = E' and f . R' = 0: f4 = c_lam + z, so s'(X1) != 0 and s'(X2) != 0.
//   - From defect atom at P0: s'(P0) != 0.
//
// Tests:
//   1. All 9 surviving SINGLE models (after Sigma_5 + Z4 prefilter in verify_reductions.py).
//   2. All 20 surviving TRIPLE models (stopping at first witness per model to bound runtime).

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

using Vec3 = array<int, 3>;
using Poly = array<int, 2>;
using Poly2 = array<int, 3>;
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

static const Vec3 Y0={1,0,0}, Y1={0,1,0}, Y2={0,0,1}, P0={0,1,0}, Q1={0,0,1}, Ep={0,1,1};
static const Vec3 R1={1,0,0}, R2={1,1,1}, X1={1,1,0}, X2={1,0,1};
static const Poly PS={1,0}, PT={0,1};

static array<Vec3, 3> mat_from_cols(const array<Vec3, 3>& bp, const array<Vec3, 3>& vals) {
    int M[3][6];
    for (int i=0;i<3;i++) {
        for (int j=0;j<3;j++) M[i][j] = bp[i][j];
        for (int j=0;j<3;j++) M[i][3+j] = (i==j);
    }
    for (int col=0; col<3; col++) {
        int piv = -1;
        for (int i=col;i<3;i++) if (M[i][col]) { piv=i; break; }
        assert(piv >= 0);
        if (piv != col) for (int k=0;k<6;k++) swap(M[col][k], M[piv][k]);
        for (int i=0;i<3;i++) if (i!=col && M[i][col]) for (int k=0;k<6;k++) M[i][k]^=M[col][k];
    }
    array<Vec3, 3> ps{};
    for (int j=0;j<3;j++) for (int r=0;r<3;r++) {
        int v=0; for (int k=0;k<3;k++) v ^= (M[r][3+k] & vals[k][j]);
        ps[j][r] = v;
    }
    return ps;
}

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
            uint32_t x=num, y=den;
            while (x && y) {
                int dx=31-__builtin_clz(x), dy=31-__builtin_clz(y);
                if (dx<dy){swap(x,y); swap(dx,dy);}
                x ^= y << (dx-dy);
            }
            uint32_t g = x ? x : y;
            int dg=31-__builtin_clz(g);
            uint32_t qn=0,qd=0,tx=num,ty=den;
            while(tx && 31-__builtin_clz(tx)>=dg){int sh=31-__builtin_clz(tx)-dg; qn^=1u<<sh; tx^=g<<sh;}
            while(ty && 31-__builtin_clz(ty)>=dg){int sh=31-__builtin_clz(ty)-dg; qd^=1u<<sh; ty^=g<<sh;}
            assert(tx == 0 && ty == 0);
            return {qn, qd};
        }
    }
    assert(false); return {0,1};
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
    int typ;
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

void run_iii(int c_lam, const string& bname, Vec3 beta, const array<Vec3, 3>& vals,
             bool is_triple, int ell_mode, bool find_first) {
    int ch0 = (ell_mode == 0) ? 0 : 2;
    auto sp = mat_from_cols({R1, R2, P0}, vals);
    auto good_cond = [&](Vec3 P, int hi) -> bool {
        int h[4] = {hi&1, (hi>>1)&1, (hi>>2)&1, (hi>>3)&1};
        int sdot = (ev(sp[0],P)&h[0]) ^ (ev(sp[1],P)&h[1]) ^ (ev(sp[2],P)&h[2]);
        int j0 = sdot ^ (ev(beta,P)&h[3]);
        int ept5 = ev(Ep,P)&h[3];
        if (ept5 != (c_lam ? j0 : 0)) return false;
        if (P != Q1 && j0 != 0) return false;
        return true;
    };
    int dimP[7];
    for (int pi = 0; pi < 7; pi++) {
        int cnt = 0;
        for (int hi = 0; hi < 16; hi++) if (good_cond(vec3i(pi+1), hi)) cnt++;
        dimP[pi] = __builtin_ctz(cnt);
    }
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
    int need_bd = 33 - bd.sz;

    auto solve_shifts = [&](const Mat3& M, vector<Forced>& out, int ch) -> int {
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
        return found;
    };

    vector<ActRow> act;
    map<pair<Vec3, int>, InactNH> inact_map;
    for (int ai = 1; ai < 8; ai++) for (int bi = 1; bi < 8; bi++) {
        if (ai == bi) continue;
        Vec3 a=vec3i(ai), b=vec3i(bi), n=cross3(a,b);
        Poly epp=lf(Ep,a,b), y0p=lf(Y0,a,b), y1p=lf(Y1,a,b);
        vector<Poly> gp_list = {Poly{0,0}};
        if (y0p == PS && epp == PT) gp_list.push_back(PT);
        if (y0p == PT && epp == Poly{c_lam, 1}) gp_list.push_back(PS);
        if (y0p == Poly{0,0}) { gp_list.push_back({1,0}); gp_list.push_back({0,1}); gp_list.push_back({1,1}); }
        for (Poly gp : gp_list) {
            Poly2 uf = pmul(y0p, gp);
            Poly2 zero2={0,0,0}, st2={0,1,0};
            if (uf != zero2 && uf != st2) continue;
            auto sols = t5_sols(a, b, gp);
            if (sols.empty()) continue;
            Poly2 fv = pmul(y1p, gp);
            int typ = (uf == st2) ? 1 : ((gp != Poly{0,0}) ? 2 : 0);
            array<int, 3> sig = {fv[0], fv[1], uf[1]};
            if (!is_triple && typ != 0) {
                if (ell_mode == 0 && sig[0] != 0) continue;
                if (ell_mode == 1 && (sig[0]^sig[1]) != 0) continue;
                if (ell_mode == 2 && (sig[0]^sig[1]) != sig[2]) continue;
            }
            for (auto& tp : sols) {
                if (padd(tp[1], tp[2]) != (c_lam ? gp : Poly{0,0})) continue;
                Poly bt5 = {0,0};
                for (int i=0;i<3;i++) if (beta[i]) bt5 = padd(bt5, tp[i]);
                Poly rhs_s = padd(bt5, gp);
                auto [h4n, h4d] = get_h4_poly(a, b, tp, gp);
                Vec3 q5={tp[0][0],tp[1][0],tp[2][0]}, p5={tp[0][1],tp[1][1],tp[2][1]};
                for (int h1=0;h1<2;h1++) for (int h2=0;h2<2;h2++) for (int h3=0;h3<2;h3++) {
                    Poly lhs = {0,0};
                    if (h1) lhs = padd(lhs, lf(sp[0],a,b));
                    if (h2) lhs = padd(lhs, lf(sp[1],a,b));
                    if (h3) lhs = padd(lhs, lf(sp[2],a,b));
                    if (lhs != rhs_s) continue;
                    array<Vec3, 4> tv_p = {h1?b:Vec3{0,0,0}, h2?b:Vec3{0,0,0}, h3?b:Vec3{0,0,0}, p5};
                    uint64_t v_bd = bd.reduce(encode_axw(a, tv_p));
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
                        Vec3 c=add3(a,b), qp5=add3(q5,p5);
                        array<Mat3, 3> ms;
                        ms[0] = mat_xor(outer_h(a,a,h3i), outer_h(a,q5,8));
                        ms[1] = mat_xor(outer_h(b,b,h3i), outer_h(b,p5,8));
                        ms[2] = mat_xor(outer_h(c,c,h3i), outer_h(c,qp5,8));
                        act.push_back(ActRow{typ, a, b, n, sig, v_bd, z4r, ms, y0p});
                    }
                }
            }
        }
    }
    int NA = (int)act.size();
    vector<InactNH> inh;
    for (auto& kv : inact_map) inh.push_back(kv.second);
    int NI = (int)inh.size();
    if (NI > 12 || NA > 30) {
        cout << "III " << (is_triple?"TRIPLE":"SINGLE") << " c=" << c_lam << " b=" << bname
             << " vals=(" << p2i(vals[0])+1 << "," << p2i(vals[1])+1 << "," << p2i(vals[2])+1
             << ") SKIPPED (NA=" << NA << ", NI=" << NI << ")" << endl;
        return;
    }

    bool all_unique = true;
    vector<vector<Forced>> t0f(NA);
    vector<uint32_t> compat_mask(NA, 0);
    vector<vector<vector<Forced>>> pairf(NA, vector<vector<Forced>>(NA));
    for (int i = 0; i < NA; i++) {
        if (act[i].typ != 2) continue;
        if (!is_triple) {
            int f = solve_shifts(act[i].ms[ch0], t0f[i], ch0);
            if (f != 1) { all_unique = false; t0f[i].clear(); }
        } else {
            auto [fs, ft, ut] = act[i].sig;
            if (fs == 0) { int f = solve_shifts(act[i].ms[0], t0f[i], 0); if (f != 1) { all_unique = false; } }
            if (ft == 0) { int f = solve_shifts(act[i].ms[1], t0f[i], 1); if (f != 1) { all_unique = false; } }
            if ((fs^ft) == 0) { int f = solve_shifts(act[i].ms[2], t0f[i], 2); if (f != 1) { all_unique = false; } }
            if (!all_unique) t0f[i].clear();
        }
    }
    for (int i = 0; i < NA; i++) for (int j = i+1; j < NA; j++) {
        bool ok = true;
        if (!is_triple) {
            if (act[i].sig == act[j].sig) {
                for (int ch = 0; ch < 3 && ok; ch++) {
                    int f = solve_shifts(mat_xor(act[i].ms[ch], act[j].ms[ch]), pairf[i][j], ch);
                    if (f == 0) ok = false;
                    else if (f > 1) { all_unique = false; pairf[i][j].clear(); }
                }
            } else if (act[i].sig[2] == act[j].sig[2]) {
                int f = solve_shifts(mat_xor(act[i].ms[ch0], act[j].ms[ch0]), pairf[i][j], ch0);
                if (f == 0) ok = false;
                else if (f > 1) { all_unique = false; pairf[i][j].clear(); }
            }
        } else if (act[i].sig[2] == act[j].sig[2]) {
            auto [fs1, ft1, u1] = act[i].sig;
            auto [fs2, ft2, u2] = act[j].sig;
            if (fs1 == fs2 && ok) { int f = solve_shifts(mat_xor(act[i].ms[0], act[j].ms[0]), pairf[i][j], 0); if (f == 0) ok = false; else if (f > 1) all_unique = false; }
            if (ft1 == ft2 && ok) { int f = solve_shifts(mat_xor(act[i].ms[1], act[j].ms[1]), pairf[i][j], 1); if (f == 0) ok = false; else if (f > 1) all_unique = false; }
            if ((fs1^ft1) == (fs2^ft2) && ok) { int f = solve_shifts(mat_xor(act[i].ms[2], act[j].ms[2]), pairf[i][j], 2); if (f == 0) ok = false; else if (f > 1) all_unique = false; }
            if (!all_unique) pairf[i][j].clear();
        }
        if (ok) { compat_mask[i] |= (1u<<j); compat_mask[j] |= (1u<<i); }
    }

    int ep_mask = 0;
    for (int k = 0; k < NI; k++) if (inh[k].n == Ep) ep_mask |= (1 << k);
    vector<array<int, 14>> valid_I;
    vector<Basis64> i_bd;
    for (int im = 0; im < (1 << NI); im++) {
        if (__builtin_popcount(im & ep_mask) > 2) continue;
        array<int, 14> arr{};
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
    auto can_assign_I = [&](const array<int, 14>& arr, const State21& base) -> int {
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

    long long leaves=0, surv_all=0;
    int min_dim=99;
    bool stop = false;
    vector<int> curA;
    string witness_str;
    auto dfs = [&](auto&& self, uint32_t avail, const State21& st, const Basis64& abd, uint32_t amask, int asz) -> void {
        if (stop) return;
        if (!((amask|avail)&c1_mask) || !((amask|avail)&c2_mask)) return;
        int need_i = need_bd - abd.sz;
        if (asz + need_i > 16) return;
        if (asz >= 16 || avail == 0) {
            if (!(amask&c1_mask) || !(amask&c2_mask)) return;
            int nmask=0; for (int i : curA) if (act[i].typ==1) nmask |= 1<<p2i(act[i].n);
            if (__builtin_popcount(nmask) < 2) return;
            Basis64 fbd = abd;
            for (int k=0;k<NI;k++) fbd.add(inh[k].v_bd);
            if (fbd.sz < need_bd) return;
            leaves++;
            for (int vi=0; vi<(int)valid_I.size() && !stop; vi++) {
                const auto& arr = valid_I[vi]; int ik = arr[0];
                if (ik < need_i || asz + ik > 16) continue;
                if (abd.sz + i_bd[vi].sz < need_bd) continue;
                Basis64 bb = abd;
                for (int j=1;j<=ik;j++) bb.add(inh[arr[j]].v_bd);
                if (bb.sz < need_bd) continue;
                int d = can_assign_I(arr, st);
                if (d < 0) continue;
                BasisZ4 bz;
                for (int i : curA) bz.add(act[i].z4);
                for (int j=1;j<=ik;j++) bz.add(inh[arr[j]].z4);
                if (bz.sz == 12) {
                    vector<array<uint64_t, 12>> mat;
                    for (int i : curA) mat.push_back(widen_z4(act[i].z4));
                    for (int j=1;j<=ik;j++) mat.push_back(widen_z4(inh[arr[j]].z4));
                    assert(rank_f2z_exact(mat) == 12);
                    surv_all++; if (d<min_dim) min_dim=d;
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
    st0.capTot = is_triple ? 20 : 21;
    Basis64 bd0;
    dfs(dfs, (1u<<NA)-1u, st0, bd0, 0, 0);
    string em = is_triple ? "triple" : ((ell_mode==0)?"t,0":((ell_mode==1)?"st,0":"st,u"));
    cout << "III " << (is_triple?"TRIPLE":"SINGLE") << " c=" << c_lam << " b=" << bname
         << " ell=" << em
         << " vals=(" << p2i(vals[0])+1 << "," << p2i(vals[1])+1 << "," << p2i(vals[2])+1 << ")"
         << " (NA=" << NA << ", NI=" << NI << ", dimBD=" << bd.sz << ", uniq=" << all_unique
         << "): leaves=" << leaves << ", surv_all=" << surv_all
         << (find_first && stop ? " (stopped at first witness)" : "")
         << ", min_dim=" << min_dim << endl;
    if (!witness_str.empty()) cout << "  " << witness_str;
}

int main() {
    array<Vec3, 3> e012 = {Vec3{1,0,0}, Vec3{0,1,0}, Vec3{0,0,1}};
    cout << "=== Subcase III SINGLE (all 9 surviving (c_lam, beta, ell_t0, kappa_f) cases) ===" << endl;
    run_iii(0, "Y0",    Y0,      e012, false, 1, false);
    run_iii(0, "Y0",    Y0,      e012, false, 2, false);
    run_iii(0, "Y1",    Y1,      e012, false, 1, false);
    run_iii(0, "Y1",    Y1,      e012, false, 2, false);
    run_iii(0, "Y0+Y1", {1,1,0}, e012, false, 1, false);
    run_iii(0, "Y0+Y1", {1,1,0}, e012, false, 2, false);
    run_iii(1, "Y0",    Y0,      e012, false, 0, false);
    run_iii(1, "Y1",    Y1,      e012, false, 0, false);
    run_iii(1, "Y0+Y1", {1,1,0}, e012, false, 0, false);

    cout << "\n=== Subcase III TRIPLE (all 6 rk(s')=3 models, stop at first witness) ===" << endl;
    // The other 14 orbits have rk(s') <= 2, which implies a nonzero u with u . s' = 0,
    // hence (u, 0) in F0 = <f>, hence E' = f . L' = 0 (contradiction).
    run_iii(0, "Y0",    Y0,      e012, true, -1, true);
    run_iii(0, "Y1",    Y1,      e012, true, -1, true);
    run_iii(0, "Y0+Y1", {1,1,0}, e012, true, -1, true);
    run_iii(1, "Y0",    Y0,      e012, true, -1, true);
    run_iii(1, "Y1",    Y1,      e012, true, -1, true);
    run_iii(1, "Y0+Y1", {1,1,0}, e012, true, -1, true);
    return 0;
}
