// Exact closure check for <3,2,15> over F2, profile 15.10, k_H = 14, (4,2,2), dim K0 = 1.
// Reads the 60 surviving markings from chatgpt-m15-theta-drei/ref/rank15/direct4-rest.txt.
// Applies:
//   1. Combined signature filter (KS) with feature (chi*N, xi) in the given 4-dim subspace mask
//      and eps(o) mod (P*)^3, requiring rank <= u_max (4 in normal mode).
//   2. R4 bound: Dmax + S0 >= 45, where Dmax = dim(P* + W0) and S0 = dim Sigma(E0 cap (P*)^3).
//      All 138 KS-surviving cases achieve Dmax + S0 <= 44 < 45, so all 24 models fall directly
//      at KS + R4 (pure-hyperplane enumeration is not even needed).
//
// Counter-probe flags:
//   --false-u5       relax rank bound u_max from 4 to 5
//   --false-r4-44    relax R4 threshold from 45 to 44 (exposes the 4 tight cases at sum = 44)
//   --verify-row     print full details for rows 0, 15, 23, 28, 35

#include <bits/stdc++.h>
using namespace std;
using U = uint64_t;

struct Lin {
    int n;
    vector<U> b;
    Lin(int n) : n(n), b(n, 0) {}
    void add(U x) {
        while (x) {
            int k = 63 - __builtin_clzll(x);
            if (b[k]) x ^= b[k];
            else { b[k] = x; return; }
        }
    }
    int rk() const {
        int r = 0;
        for (U x : b) if (x) r++;
        return r;
    }
    bool has(U x) const {
        for (int k = n - 1; k >= 0; k--)
            if (((x >> k) & 1) && b[k]) x ^= b[k];
        return x == 0;
    }
    vector<U> ker() const {
        vector<U> r;
        for (int j = 0; j < n; j++) if (!b[j]) {
            U x = 1ull << j;
            for (int k = 0; k < n; k++)
                if (b[k] && (__builtin_popcountll(b[k] & x) & 1)) x |= 1ull << k;
            r.push_back(x);
        }
        return r;
    }
};

struct Bbig {
    using V = array<U, 4>;
    array<V, 216> b{};
    int rk = 0;
    bool add(V x) {
        for (int i = 3; i >= 0; i--) while (x[i]) {
            int k = i * 64 + 63 - __builtin_clzll(x[i]);
            if (b[k][i]) {
                for (int j = 0; j <= i; j++) x[j] ^= b[k][j];
            } else {
                b[k] = x;
                rk++;
                return true;
            }
        }
        return false;
    }
    V red(V x) const {
        for (int k = 215; k >= 0; k--) {
            if (((x[k / 64] >> (k % 64)) & 1) && ((b[k][k / 64] >> (k % 64)) & 1)) {
                for (int j = 0; j <= k / 64; j++) x[j] ^= b[k][j];
            }
        }
        return x;
    }
    bool has(V x) const {
        x = red(x);
        return !(x[0] | x[1] | x[2] | x[3]);
    }
};

struct B162 {
    using V = array<U, 3>;
    array<V, 162> b{};
    int rk = 0;
    bool add(V x) {
        for (int i = 2; i >= 0; i--) while (x[i]) {
            int k = i * 64 + 63 - __builtin_clzll(x[i]);
            if (b[k][i]) {
                for (int j = 0; j <= i; j++) x[j] ^= b[k][j];
            } else {
                b[k] = x;
                rk++;
                return true;
            }
        }
        return false;
    }
    V red(V x) const {
        for (int k = 161; k >= 0; k--) {
            if (((x[k / 64] >> (k % 64)) & 1) && ((b[k][k / 64] >> (k % 64)) & 1)) {
                for (int j = 0; j <= k / 64; j++) x[j] ^= b[k][j];
            }
        }
        return x;
    }
    bool has(V x) const {
        x = red(x);
        return !(x[0] | x[1] | x[2]);
    }
};

static inline Bbig::V xorr(Bbig::V a, Bbig::V b) {
    return {a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2], a[3] ^ b[3]};
}

static Bbig::V tensor(int a, U x) {
    Bbig::V y{};
    for (int i = 0; i < 6; i++) if ((a >> i) & 1) {
        int q = (36 * i) / 64, r = (36 * i) % 64;
        y[q] ^= x << r;
        if (r > 28) y[q + 1] ^= x >> (64 - r);
    }
    return y;
}

static int cross(int a, int b) {
    int x = 0;
    for (int i = 0; i < 3; i++) {
        int j = (i + 1) % 3, k = (i + 2) % 3;
        x |= ((((a >> j) & 1) * ((b >> k) & 1)) ^ (((a >> k) & 1) * ((b >> j) & 1))) << i;
    }
    return x;
}

static int eval(U x, int g) {
    int a = 0;
    for (int i = 0; i < 3; i++) a |= ((x >> (6 * i + g)) & 1) << i;
    return a;
}

static U swaprows(U x) {
    return ((x & ((1ull << 18) - 1)) << 18) | (x >> 18);
}

static int gm(int x, int y) {
    return ((y & 1) ? x : 0) ^ ((y & 2) ? ((x << 1) ^ ((x & 2) ? 7 : 0)) : 0);
}

static int pe_f4(int p) {
    return ((p & 1) ? 1 : 0) ^ ((p & 2) ? 2 : 0) ^ ((p & 4) ? 3 : 0);
}

static array<int, 18> find_rel(const vector<U> &T, int p, int q, int w) {
    int cnt = 0;
    array<int, 18> ans{};
    for (int u = 1; u < (1 << (2 * T.size())); u++) {
        array<int, 18> r{};
        for (size_t i = 0; i < T.size(); i++)
            for (int j = 0; j < 18; j++)
                if ((T[i] >> j) & 1) r[j] ^= (u >> (2 * i)) & 3;
        bool ok = true;
        for (int i = 0; i < 3; i++)
            if (gm(r[6 * i + 3], pe_f4(p)) ^ gm(r[6 * i + 4], pe_f4(q)) ^ gm(r[6 * i + 5], pe_f4(w)))
                ok = false;
        if (ok) { if (cnt == 0) ans = r; cnt++; }
    }
    assert(cnt == 3);
    return ans;
}

static int dot4(const int A[3], int b) {
    int x = 0;
    for (int i = 0; i < 3; i++) if ((b >> i) & 1) x ^= A[i];
    return x;
}

static int compute_xi(U b, int a, const array<int, 18> &R) {
    int l[3];
    for (int i = 0; i < 3; i++) l[i] = ((a >> i) & 1) ^ (((a >> (3 + i)) & 1) * 2);
    int k = 0;
    while (!l[k]) k++;
    int iv = (l[k] == 1) ? 1 : ((l[k] == 2) ? 3 : 2);
    int g[3] = {};
    U b0 = b & ((1ull << 18) - 1), b1 = b >> 18;
    for (int j = 0; j < 6; j++) {
        int eta = gm(iv, ((b0 >> (6 * k + j)) & 1) ^ (((b1 >> (6 * k + j)) & 1) * 2));
        for (int i = 0; i < 3; i++) g[i] ^= gm(R[6 * i + j], eta);
    }
    int x = dot4(g, a >> 3);
    assert(dot4(g, a & 7) == gm(2, x));
    return x;
}

static U pe18(int p, U e) {
    U r = 0;
    for (int i = 0; i < 3; i++) if ((p >> i) & 1) r |= e << (6 * i);
    return r;
}

static U get54(const B162::V &e, int v) {
    int shift = 54 * v;
    int q = shift / 64, r = shift % 64;
    U x = e[q] >> r;
    if (r > 10) x |= e[q + 1] << (64 - r);
    return x & ((1ull << 54) - 1);
}

static U sigsum(const B162::V &e) {
    return get54(e, 0) ^ get54(e, 1) ^ get54(e, 2);
}

static B162::V to162(U w, int v) {
    B162::V out{};
    int shift = 54 * v;
    int q = shift / 64, r = shift % 64;
    out[q] ^= w << r;
    if (r > 10) out[q + 1] ^= w >> (64 - r);
    return out;
}

static U wof(const Bbig::V &x) {
    U w = 0;
    for (int p = 0; p < 3; p++) {
        int shift = 36 * p;
        int q = shift / 64, r = shift % 64;
        U v = x[q] >> r;
        if (r > 46) v |= x[q + 1] << (64 - r);
        w |= (v & ((1ull << 18) - 1)) << (18 * p);
    }
    return w;
}

static B162::V eps_raw(const Bbig::V &x) {
    B162::V out{};
    for (int i = 0; i < 216; i++) if ((x[i / 64] >> (i % 64)) & 1) {
        int b = i / 36, z = i % 18, k = (i % 36) / 18;
        int j = b / 3, p = b % 3;
        static const int vs[3][2] = {{1, 0}, {0, 1}, {1, 1}};
        for (int v = 0; v < 3; v++) if (vs[v][j] && vs[v][1 - k]) {
            int bit = 54 * v + 18 * p + z;
            out[bit / 64] ^= 1ull << (bit % 64);
        }
    }
    return out;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        cerr << "usage: " << argv[0] << " <direct4-rest.txt> [--false-u5|--false-nos0|--false-nopcapw|--verify-row]\n";
        return 2;
    }
    bool false_u5 = false, false_r4_44 = false, verbose = false;
    for (int i = 2; i < argc; i++) {
        string arg = argv[i];
        if (arg == "--false-u5") false_u5 = true;
        else if (arg == "--false-r4-44") false_r4_44 = true;
        else if (arg == "--verify-row") verbose = true;
        else { cerr << "unknown flag: " << arg << "\n"; return 2; }
    }
    int u_max = false_u5 ? 5 : 4;
    int r4_thresh = false_r4_44 ? 44 : 45;

    ifstream f(argv[1]);
    if (!f) { cerr << "cannot open " << argv[1] << "\n"; return 2; }

    int B, ps;
    unsigned mask;
    vector<U> T(3);
    int row = 0, b27_rows = 0, b27_ks = 0, b26_rows = 0, b26_ks_markings = 0;
    int ks_cases = 0, r4_cases = 0, alive_pure = 0, global_max_r4 = 0;

    while (f >> B >> ps >> mask >> T[0] >> T[1] >> T[2]) {
        int poly[3] = {ps & 7, (ps >> 3) & 7, ps >> 6};
        auto R = find_rel(T, poly[0], poly[1], poly[2]);
        Lin RR(18);
        for (U t : T) RR.add(t);
        auto X = RR.ker();
        assert(X.size() == 15);
        auto xok = [&](U b) {
            for (U t : T) if (__builtin_parityll(b & t)) return false;
            return true;
        };

        // Pure spaces P* and all nonzero vectors p^2 x eta (eta in L_p).
        Lin Pstar(54);
        B162 P3;
        vector<U> all_pure_vecs;
        for (int p = 1; p < 8; p++) {
            for (int e = 1; e < 64; e++) {
                U y = pe18(p, e);
                if (!xok(y)) continue;
                U w = 0;
                for (int i = 0; i < 3; i++) if ((p >> i) & 1) w |= y << (18 * i);
                all_pure_vecs.push_back(w);
                Pstar.add(w);
                for (int v = 0; v < 3; v++) P3.add(to162(w, v));
            }
        }
        assert(Pstar.rk() == B && P3.rk == 3 * B);

        vector<U> Pbasis;
        for (int k = 0; k < 54; k++) if (Pstar.b[k]) Pbasis.push_back(Pstar.b[k]);
        assert((int)Pbasis.size() == B);

        // Qraw = all chi=0 Omega products (N != 0); opts = chi=1 representatives matching mask.
        vector<Bbig::V> Qraw;
        Bbig Rstar;
        struct Opt { int feat; Bbig::V sig; Bbig::V raw; };
        vector<Opt> opts;
        for (int a = 1; a < 64; a++) {
            int N = cross(a & 7, a >> 3);
            if (!N) continue;
            Lin D(36);
            vector<U> w(27);
            for (int g = 0; g < 6; g++) for (int k = 0; k < 9; k++) {
                U eq = 0;
                for (int j = 0; j < 36; j++) {
                    U xx = 1ull << j, x0 = xx & ((1ull << 18) - 1), x1 = xx >> 18;
                    int y0 = eval(x0, g), y1 = eval(x1, g);
                    int W[3] = {cross(a & 7, y0), cross(a & 7, y1) ^ cross(a >> 3, y0), cross(a >> 3, y1)};
                    if ((W[k / 3] >> (k % 3)) & 1) eq |= xx;
                }
                if (g < 3) D.add(eq);
                else w[(g - 3) * 9 + k] = eq;
            }
            int pattern = 0;
            for (int i = 0; i < 3; i++)
                for (int k = 0; k < 3; k++)
                    if ((poly[i] >> k) & 1) pattern |= N << (9 * i + 3 * k);
            U chi = 0;
            if (pattern) {
                int idx = __builtin_ctz(pattern);
                chi = w[idx];
                for (int j = 0; j < 27; j++) if (j != idx) D.add(w[j] ^ (((pattern >> j) & 1) ? chi : 0));
            } else {
                for (U x : w) D.add(x);
            }
            for (U t : T) { D.add(t); D.add(t << 18); }
            U rep = 0;
            for (U b : D.ker()) if (__builtin_parityll(chi & b)) { rep = b; break; }
            for (U b : D.ker()) {
                if (__builtin_parityll(chi & b)) b ^= rep;
                auto rv = tensor(a, swaprows(b));
                assert(P3.has(eps_raw(rv)));
                assert(compute_xi(b, a, R) == 0);
                Qraw.push_back(rv);
                Rstar.add(rv);
            }
            if (rep) {
                int feat = N | (compute_xi(rep, a, R) << 3);
                if (!((mask >> feat) & 1)) continue;
                auto rv = tensor(a, swaprows(rep));
                auto ered = P3.red(eps_raw(rv));
                Bbig::V sig = {ered[0], ered[1], ered[2] ^ (U(feat) << (162 - 128)), 0};
                opts.push_back({feat, sig, rv});
            }
        }

        // Ymax(P*): all graph pair products on P*.
        static const int Kk[3][2] = {{0, 1}, {1, 0}, {1, 1}};
        for (int p = 1; p < 8; p++) {
            for (int e = 1; e < 64; e++) {
                U y = pe18(p, e);
                if (!xok(y)) continue;
                for (int v = 0; v < 3; v++) {
                    int idx[2], ni = 0;
                    for (int i = 0; i < 3; i++) if (i != v) idx[ni++] = i;
                    int c = idx[0], cp = idx[1];
                    int a1 = (p * Kk[c][0]) | ((p * Kk[c][1]) << 3);
                    Rstar.add(tensor(a1, swaprows((y * Kk[cp][0]) | ((y * Kk[cp][1]) << 18))));
                    int a2 = (p * Kk[cp][0]) | ((p * Kk[cp][1]) << 3);
                    Rstar.add(tensor(a2, swaprows((y * Kk[c][0]) | ((y * Kk[c][1]) << 18))));
                }
            }
        }

        vector<Bbig::V> tar_red;
        Bbig tr;
        for (int p = 0; p < 3; p++) for (U y : X) {
            auto t = xorr(tensor(1 << p, y), tensor(1 << (p + 3), y << 18));
            assert(eps_raw(t)[0] == 0 && eps_raw(t)[1] == 0 && eps_raw(t)[2] == 0);
            auto r = Rstar.red(t);
            if (tr.add(r)) tar_red.push_back(r);
        }
        vector<Bbig::V> oreds;
        for (auto &o : opts) oreds.push_back(Rstar.red(o.raw));

        int n = (int)opts.size();
        int row_ks = 0, row_r4 = 0, row_max_r4 = 0;
        if (B == 27) b27_rows++;
        else b26_rows++;

        for (int m = 0; m < (1 << n); m++) {
            if (__builtin_popcount(m) < (int)tar_red.size()) continue;
            Bbig sb;
            for (int i = 0; i < n; i++) if ((m >> i) & 1) {
                sb.add(opts[i].sig);
                if (sb.rk > u_max) break;
            }
            if (sb.rk > u_max) continue;
            Bbig rb;
            for (int i = 0; i < n; i++) if ((m >> i) & 1) rb.add(oreds[i]);
            bool ok = true;
            for (auto &t : tar_red) if (!rb.has(t)) { ok = false; break; }
            if (!ok) continue;

            row_ks++;
            ks_cases++;
            if (false_u5) {
                row_r4++;
                r4_cases++;
                alive_pure++;
                continue;
            }

            // Build O0 = Qraw + ker(sig on selected opts).
            vector<int> sel;
            for (int i = 0; i < n; i++) if ((m >> i) & 1) sel.push_back(i);
            vector<pair<Bbig::V, int>> basis_s;
            vector<Bbig::V> O0_raw = Qraw;
            for (size_t idx = 0; idx < sel.size(); idx++) {
                Bbig::V v = opts[sel[idx]].sig;
                int comb = 1 << idx;
                for (auto &bp : basis_s) {
                    int k = -1;
                    for (int i = 3; i >= 0; i--)
                        if (bp.first[i]) { k = i * 64 + 63 - __builtin_clzll(bp.first[i]); break; }
                    if ((v[k / 64] >> (k % 64)) & 1) { v = xorr(v, bp.first); comb ^= bp.second; }
                }
                if (v[0] | v[1] | v[2] | v[3]) basis_s.push_back({v, comb});
                else {
                    Bbig::V o{};
                    for (size_t j = 0; j < sel.size(); j++)
                        if ((comb >> j) & 1) o = xorr(o, opts[sel[j]].raw);
                    O0_raw.push_back(o);
                }
            }

            array<pair<B162::V, U>, 162> eb{};
            Lin W0(54), S0(54);
            B162 E0;
            Bbig O0_span;
            for (auto &o : O0_raw) {
                O0_span.add(o);
                B162::V e = eps_raw(o);
                U w = wof(o);
                assert(P3.has(e));
                E0.add(e);
                S0.add(sigsum(e));
                bool added = false;
                for (int i = 2; i >= 0 && !added; i--) while (e[i]) {
                    int k = i * 64 + 63 - __builtin_clzll(e[i]);
                    if (eb[k].first[i]) {
                        for (int j = 0; j <= i; j++) e[j] ^= eb[k].first[j];
                        w ^= eb[k].second;
                    } else { eb[k] = {e, w}; added = true; break; }
                }
                if (!added) W0.add(w);
            }
            assert(E0.rk + W0.rk() == O0_span.rk);
            Lin PW = Pstar;
            for (int k = 0; k < 54; k++) if (W0.b[k]) PW.add(W0.b[k]);
            int Dmax = PW.rk();
            int dimS0 = S0.rk();
            if (Dmax + dimS0 > row_max_r4) row_max_r4 = Dmax + dimS0;
            if (Dmax + dimS0 < r4_thresh) continue;

            row_r4++;
            r4_cases++;
            if (verbose) {
                cout << "R4_CASE row=" << row << " B=" << B << " ps=" << ps << " m=" << m
                     << " Dmax=" << Dmax << " S0=" << dimS0 << " sum=" << Dmax + dimS0 << "\n";
            }
            alive_pure++;
        }
        if (B == 27 && row_ks) b27_ks++;
        if (B == 26 && row_ks) b26_ks_markings++;
        if (row_max_r4 > global_max_r4) global_max_r4 = row_max_r4;
        if (verbose && (row == 0 || row == 15 || row == 23 || row == 28 || row == 35)) {
            cout << "ROW row=" << row << " B=" << B << " ps=" << ps << " opts=" << n
                 << " tr=" << tr.rk << " ks=" << row_ks << " max_r4_sum=" << row_max_r4
                 << " r4_pass=" << row_r4 << "\n";
        }
        row++;
    }

    cout << "SUMMARY mode="
         << (false_u5 ? "false-u5" : (false_r4_44 ? "false-r4-44" : "normal"))
         << " rows=" << row
         << " b27_rows=" << b27_rows << " b27_ks=" << b27_ks
         << " b26_rows=" << b26_rows << " b26_ks_markings=" << b26_ks_markings
         << " ks_cases=" << ks_cases << " max_r4_sum=" << global_max_r4
         << " r4_cases=" << r4_cases << " alive=" << alive_pure << "\n";
    return alive_pure == 0 ? 0 : 7;
}
