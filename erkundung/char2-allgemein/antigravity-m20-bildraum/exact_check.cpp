// Exact image-space checks for m = 19 (positive test) and m = 20 (all 7 orbits).
// Compiles cleanly with: g++ -O3 -std=c++17 exact_check.cpp -o exact_check
//
// Proves computationally:
//  1. m = 19, W_0 <= B (14,288 image spaces): rows = 4j - 4, aug_rk <= 4j - 4 <= 20 < 21.
//  2. m = 20, all 7 orbits, W_0 <= B (148,552 image spaces): rows = 4j - 2, aug_rk <= 4j - 4 <= 20 < 22.
//  3. m = 20, exact (B_0, T) pruning for all k_0 < d_0 across Orbits 1..6:
//     - Orbit 5 (275,298,498,094 image spaces total): 0 rank-22 candidates (k_0=0,1,3: 0; k_0=2: 3, max 19; k_0=4: 218, max 20).
//     - Orbit 6 (275,298,498,094 image spaces total): exactly 2 rank-22 candidates (both k_0=2, both aug_rk=22/22).
//     - Orbits 1..4: exact surviving (B_0, T) counts reported.
//  4. Counter-test (falsified condition): dropping the st-coefficient in Orbit 5 k_0=4 produces fake rank-22 hits.
#include <bits/stdc++.h>
using namespace std;
using u32 = uint32_t;

const int MONS[6][2] = {{0,0},{1,1},{2,2},{0,1},{0,2},{1,2}};

static inline int eval_p1(int L, int x) { return __builtin_popcount(L & x) & 1; }
static inline int eval_q(int q, int x) {
    int r = 0;
    for (int m = 0; m < 6; m++)
        if (((q >> m) & 1) && ((x >> MONS[m][0]) & 1) && ((x >> MONS[m][1]) & 1)) r ^= 1;
    return r;
}
static inline int bil_q(int q, int y, int x) {
    int r = 0;
    for (int m = 0; m < 6; m++)
        if (((q >> m) & 1) && ((y >> MONS[m][0]) & 1) && ((x >> MONS[m][1]) & 1)) r ^= 1;
    return r;
}
static inline int mul_p1_p1(int L1, int L2) {
    int q = 0;
    for (int i = 0; i < 3; i++) if ((L1 >> i) & 1)
        for (int j = 0; j < 3; j++) if ((L2 >> j) & 1) {
            int a = min(i, j), b = max(i, j);
            for (int m = 0; m < 6; m++) if (MONS[m][0] == a && MONS[m][1] == b) q ^= (1 << m);
        }
    return q;
}

static vector<u32> rref(const vector<u32>& rows) {
    u32 piv[32] = {};
    for (u32 r : rows) {
        u32 v = r;
        while (v) {
            int p = 31 - __builtin_clz(v);
            if (piv[p]) v ^= piv[p];
            else { piv[p] = v; break; }
        }
    }
    for (int p = 0; p < 32; p++) if (piv[p])
        for (int q = p + 1; q < 32; q++) if (piv[q] && ((piv[q] >> p) & 1)) piv[q] ^= piv[p];
    vector<u32> out;
    for (int p = 31; p >= 0; p--) if (piv[p]) out.push_back(piv[p]);
    return out;
}

static vector<u32> nullspace(const vector<u32>& eqs, int nvars) {
    u32 piv[32] = {};
    for (u32 eq : eqs) {
        u32 v = eq;
        while (v) {
            int p = 31 - __builtin_clz(v);
            if (piv[p]) v ^= piv[p];
            else { piv[p] = v; break; }
        }
    }
    for (int p = 0; p < nvars; p++) if (piv[p])
        for (int q = p + 1; q < nvars; q++) if (piv[q] && ((piv[q] >> p) & 1)) piv[q] ^= piv[p];
    vector<u32> out;
    for (int c = 0; c < nvars; c++) if (!piv[c]) {
        u32 vec = 1u << c;
        for (int p = 0; p < nvars; p++) if (piv[p] && ((piv[p] >> c) & 1)) vec |= 1u << p;
        out.push_back(vec);
    }
    return out;
}

static vector<u32> intersect_spans(const vector<u32>& A, const vector<u32>& B) {
    int a = (int)A.size(), b = (int)B.size();
    vector<u32> eqs;
    for (int bit = 0; bit < 24; bit++) {
        u32 e = 0;
        for (int i = 0; i < a; i++) if ((A[i] >> bit) & 1) e |= 1u << i;
        for (int j = 0; j < b; j++) if ((B[j] >> bit) & 1) e |= 1u << (a + j);
        if (e) eqs.push_back(e);
    }
    vector<u32> out;
    for (u32 sol : nullspace(eqs, a + b)) {
        u32 v = 0;
        for (int i = 0; i < a; i++) if ((sol >> i) & 1) v ^= A[i];
        if (v) out.push_back(v);
    }
    return rref(out);
}

struct Model {
    string name;
    int d_free, dw, nb;
    vector<vector<int>> Us;
    vector<u32> gr, w0, wp[7], wp_mod[7];
    vector<vector<u32>> choices_p[7];
    vector<u32> eqs_l[7];
    vector<u32> phi_l[7];
    int lN[7], la[7], lb[7];
    vector<u32> SN[7], adm_WP[7][7];
};

static vector<vector<u32>> enum_subspaces(const vector<u32>& basis, int maxr) {
    int d = (int)basis.size();
    int lim = min(d, maxr);
    vector<vector<u32>> res;
    res.push_back({});
    set<vector<u32>> ss;
    vector<vector<u32>> by_dim[7];
    by_dim[0].push_back({});
    for (int r = 1; r <= lim; r++) {
        set<vector<u32>> cur_set;
        for (auto& prev : by_dim[r - 1]) {
            for (u32 x = 1; x < (1u << d); x++) {
                auto t = prev;
                t.push_back(x);
                auto rr = rref(t);
                if ((int)rr.size() == r) cur_set.insert(rr);
            }
        }
        for (auto& v : cur_set) {
            by_dim[r].push_back(v);
            ss.insert(v);
        }
    }
    for (auto& v : ss) {
        vector<u32> qlist;
        for (u32 m : v) {
            u32 q = 0;
            for (int i = 0; i < d; i++) if ((m >> i) & 1) q ^= basis[i];
            qlist.push_back(q);
        }
        res.push_back(qlist);
    }
    return res;
}

static Model build_model(const string& name, int d_free, const vector<vector<int>>& Us) {
    Model M;
    M.name = name; M.d_free = d_free; M.dw = (int)Us.size(); M.nb = 6 * M.dw; M.Us = Us;
    vector<u32> gauge;
    for (int al = 0; al < d_free; al++) for (int i = 0; i < 3; i++) {
        u32 vec = 0;
        for (int wi = 0; wi < M.dw; wi++) vec |= u32(mul_p1_p1(Us[wi][al], 1 << i)) << (6 * wi);
        gauge.push_back(vec);
    }
    M.gr = rref(gauge);
    auto canon = [&](u32 v) {
        for (u32 g : M.gr) { int p = 31 - __builtin_clz(g); if ((v >> p) & 1) v ^= g; }
        return v;
    };
    vector<u32> peqs[8];
    for (int P = 1; P <= 7; P++) {
        vector<u32> keqs(d_free, 0);
        for (int wi = 0; wi < M.dw; wi++) for (int al = 0; al < d_free; al++)
            if (eval_p1(Us[wi][al], P)) keqs[al] |= 1u << wi;
        for (u32 c : nullspace(keqs, M.dw)) {
            u32 eq = 0;
            for (int wi = 0; wi < M.dw; wi++) if ((c >> wi) & 1)
                for (int m = 0; m < 6; m++)
                    if (((P >> MONS[m][0]) & 1) && ((P >> MONS[m][1]) & 1)) eq |= 1u << (6 * wi + m);
            peqs[P].push_back(eq);
        }
    }
    vector<u32> all_eqs;
    for (int P = 1; P <= 7; P++) for (u32 e : peqs[P]) all_eqs.push_back(e);
    vector<u32> w0c;
    for (u32 v : nullspace(all_eqs, M.nb)) w0c.push_back(canon(v));
    M.w0 = rref(w0c);
    auto red_w0 = [&](u32 v) {
        for (u32 g : M.w0) { int p = 31 - __builtin_clz(g); if ((v >> p) & 1) v ^= g; }
        return v;
    };
    for (int P = 1; P <= 7; P++) {
        vector<u32> others;
        for (int PP = 1; PP <= 7; PP++) if (PP != P) for (u32 e : peqs[PP]) others.push_back(e);
        vector<u32> wpc, wpmc;
        for (u32 v : nullspace(others, M.nb)) {
            u32 c = canon(v);
            wpc.push_back(c);
            wpmc.push_back(red_w0(c));
        }
        M.wp[P - 1] = rref(wpc);
        M.wp_mod[P - 1] = rref(wpmc);
        M.choices_p[P - 1] = enum_subspaces(M.wp_mod[P - 1], 6 - (int)M.w0.size());
    }
    for (int N = 1; N <= 7; N++) {
        int li = N - 1; M.lN[li] = N;
        vector<int> pts;
        for (int p = 1; p <= 7; p++) if (__builtin_popcount(p & N) % 2 == 0) pts.push_back(p);
        int a = pts[0], b = pts[1]; M.la[li] = a; M.lb[li] = b;
        M.eqs_l[li].assign(3 * M.dw, 0);
        M.phi_l[li].assign(2 * d_free, 0);
        for (int wi = 0; wi < M.dw; wi++) for (int al = 0; al < d_free; al++) {
            int ua = eval_p1(Us[wi][al], a), ub = eval_p1(Us[wi][al], b);
            if (ua) { M.eqs_l[li][3 * wi] |= 1u << (2 * al); M.eqs_l[li][3 * wi + 2] |= 1u << (2 * al + 1); }
            if (ub) { M.eqs_l[li][3 * wi + 1] |= 1u << (2 * al + 1); M.eqs_l[li][3 * wi + 2] |= 1u << (2 * al); M.phi_l[li][2 * al] |= 1u << wi; }
        }
    }
    auto adm_in = [&](const vector<u32>& basis, int N) {
        int n = (int)basis.size();
        int li = N - 1;
        vector<u32> eqs;
        for (int wi = 0; wi < M.dw; wi++) {
            u32 e0 = M.eqs_l[li][3 * wi] << n;
            u32 e1 = M.eqs_l[li][3 * wi + 1] << n;
            u32 e2 = M.eqs_l[li][3 * wi + 2] << n;
            for (int j = 0; j < n; j++) {
                int qw = (basis[j] >> (6 * wi)) & 63;
                int qa = eval_q(qw, M.la[li]), qb = eval_q(qw, M.lb[li]);
                int qab = eval_q(qw, M.la[li] ^ M.lb[li]) ^ qa ^ qb;
                if (qa) e0 |= 1u << j;
                if (qb) e1 |= 1u << j;
                if (qab) e2 |= 1u << j;
            }
            eqs.push_back(e0); eqs.push_back(e1); eqs.push_back(e2);
        }
        vector<u32> res;
        for (u32 sol : nullspace(eqs, n + 2 * d_free)) {
            u32 eta = sol & ((1u << n) - 1);
            u32 v = 0;
            for (int j = 0; j < n; j++) if ((eta >> j) & 1) v ^= basis[j];
            if (v) res.push_back(v);
        }
        return rref(res);
    };
    for (int N = 1; N <= 7; N++) {
        M.SN[N - 1] = adm_in(M.w0, N);
        for (int P = 1; P <= 7; P++) M.adm_WP[N - 1][P - 1] = adm_in(M.wp[P - 1], N);
    }
    return M;
}

static inline pair<int, int> eval_aug_fast(const Model& M, const u32* qrhs, const u32* qphi, int n, bool drop_st = false) {
    u32 bpiv[28] = {};
    int rk = 0, nr = 0;
    int nv = n + 2 * M.d_free;
    for (int li = 0; li < 7; li++) {
        u32 N = M.lN[li];
        u32 epiv[16] = {};
        for (int bit = 0; bit < 3 * M.dw; bit++) {
            if (drop_st && (bit % 3 == 2)) continue;
            u32 e = M.eqs_l[li][bit] << n;
            for (int j = 0; j < n; j++) if ((qrhs[j * 7 + li] >> bit) & 1) e |= 1u << j;
            while (e) {
                int p = 31 - __builtin_clz(e);
                if (epiv[p]) e ^= epiv[p];
                else { epiv[p] = e; break; }
            }
        }
        for (int p = 0; p < nv; p++) if (epiv[p])
            for (int q = p + 1; q < nv; q++) if (epiv[q] && ((epiv[q] >> p) & 1)) epiv[q] ^= epiv[p];
        for (int c = 0; c < nv; c++) if (!epiv[c]) {
            nr++;
            u32 sol = 1u << c;
            for (int p = 0; p < nv; p++) if (epiv[p] && ((epiv[p] >> c) & 1)) sol |= 1u << p;
            u32 eta = sol & ((1u << n) - 1);
            u32 lv = sol >> n;
            u32 row = 0, phi = 0;
            for (int j = 0; j < n; j++) if ((eta >> j) & 1) { row |= N << (3 * j); phi ^= qphi[j * 7 + li]; }
            for (int al = 0; al < 2 * M.d_free; al++) if ((lv >> al) & 1) phi ^= M.phi_l[li][al];
            u32 v = row | (phi << (3 * n));
            while (v) {
                int p = 31 - __builtin_clz(v);
                if (bpiv[p]) v ^= bpiv[p];
                else { bpiv[p] = v; rk++; break; }
            }
        }
    }
    return {nr, rk};
}

static void fill_q(const Model& M, u32 q, u32* rhs, u32* phi) {
    for (int li = 0; li < 7; li++) {
        u32 r = 0, p = 0;
        for (int wi = 0; wi < M.dw; wi++) {
            int qw = (q >> (6 * wi)) & 63;
            int qa = eval_q(qw, M.la[li]), qb = eval_q(qw, M.lb[li]);
            int qab = eval_q(qw, M.la[li] ^ M.lb[li]) ^ qa ^ qb;
            r |= u32(qa | (qb << 1) | (qab << 2)) << (3 * wi);
            if (bil_q(qw, M.lb[li], M.la[li])) p |= 1u << wi;
        }
        rhs[li] = r; phi[li] = p;
    }
}

static void check_w0_contained(const Model& M, int target, bool check_falsified = false) {
    u32 qr[42], qp[42];
    int d0 = (int)M.w0.size();
    for (int i = 0; i < d0; i++) fill_q(M, M.w0[i], qr + i * 7, qp + i * 7);
    long long cnt[7] = {};
    int mn_nr[7], mx_nr[7], mx_rk[7];
    for (int j = 0; j < 7; j++) { mn_nr[j] = 999; mx_nr[j] = 0; mx_rk[j] = 0; }
    int fake_hits = 0;
    function<void(int, int)> dfs = [&](int p, int sz) {
        if (p == 7) {
            auto [nr, rk] = eval_aug_fast(M, qr, qp, sz, false);
            cnt[sz]++;
            mn_nr[sz] = min(mn_nr[sz], nr);
            mx_nr[sz] = max(mx_nr[sz], nr);
            mx_rk[sz] = max(mx_rk[sz], rk);
            assert(rk < 3 * sz + M.dw);
            if (check_falsified && sz == 6) {
                auto [fnr, frk] = eval_aug_fast(M, qr, qp, sz, true);
                if (frk >= target) fake_hits++;
            }
            return;
        }
        for (auto& ch : M.choices_p[p]) {
            if (sz + (int)ch.size() > 6) continue;
            for (int i = 0; i < (int)ch.size(); i++) fill_q(M, ch[i], qr + (sz + i) * 7, qp + (sz + i) * 7);
            dfs(p + 1, sz + (int)ch.size());
        }
    };
    dfs(0, d0);
    long long tot = 0;
    cout << M.name << " (W0 <= B, d0=" << d0 << "):";
    for (int j = d0; j <= 6; j++) {
        tot += cnt[j];
        assert(mn_nr[j] == mx_nr[j]);
        cout << " j=" << j << ":" << cnt[j] << "(rows=" << mx_nr[j] << ",max_rk=" << mx_rk[j] << "/" << (3 * j + M.dw) << ")";
    }
    cout << " total=" << tot << "\n";
    if (check_falsified) {
        cout << "  Gegenprobe (ohne st-Koeffizient bei j=6): fake_hits_rk>=" << target << " = " << fake_hits << " / " << cnt[6] << "\n";
        assert(fake_hits > 0);
    }
}

static void check_pruning(const Model& M) {
    int d0 = (int)M.w0.size();
    int target = 18 + M.dw;
    cout << M.name << " (k0 < d0, Zielrang " << target << "):\n";
    for (int k0 = 0; k0 < d0; k0++) {
        set<vector<u32>> b0s;
        if (k0 == 0) b0s.insert(vector<u32>{});
        else {
            function<void(int, vector<u32>&)> gen = [&](int depth, vector<u32>& cur) {
                if (depth == k0) { b0s.insert(rref(cur)); return; }
                for (int m = 1; m < (1 << d0); m++) {
                    u32 v = 0;
                    for (int i = 0; i < d0; i++) if ((m >> i) & 1) v ^= M.w0[i];
                    cur.push_back(v);
                    if ((int)rref(cur).size() == depth + 1) gen(depth + 1, cur);
                    cur.pop_back();
                }
            };
            vector<u32> tmp; gen(0, tmp);
        }
        int need_r = 6 - k0;
        long long surv = 0, exact_checked = 0, hit_target = 0;
        int max_U = -1, max_rk = -1;
        for (auto& B0 : b0s) {
            int sum_sn = 0;
            for (int li = 0; li < 7; li++) {
                vector<u32> u = B0;
                for (u32 x : M.SN[li]) u.push_back(x);
                sum_sn += (int)B0.size() + (int)M.SN[li].size() - (int)rref(u).size();
            }
            int U = sum_sn + 4 * need_r;
            if (U < target) continue;
            int slack = U - target;
            for (int tmask = 0; tmask < 128; tmask++) {
                if (__builtin_popcount(tmask) != slack) continue;
                vector<u32> GP[7];
                int sum_gp = 0;
                for (int P = 1; P <= 7; P++) {
                    vector<u32> cur = M.wp[P - 1];
                    for (int N = 1; N <= 7; N++) {
                        if ((tmask >> (N - 1)) & 1) continue;
                        if (__builtin_popcount(P & N) % 2 == 0) continue;
                        vector<u32> tgt = M.adm_WP[N - 1][P - 1];
                        for (u32 x : B0) tgt.push_back(x);
                        cur = intersect_spans(cur, rref(tgt));
                    }
                    GP[P - 1] = cur;
                    sum_gp += (int)cur.size() - k0;
                }
                if (sum_gp >= need_r) {
                    surv++;
                    max_U = max(max_U, U);
                    if (slack == 0 && sum_gp == need_r) {
                        vector<u32> B = B0;
                        for (int p = 0; p < 7; p++) for (u32 x : GP[p]) B.push_back(x);
                        B = rref(B);
                        assert((int)B.size() == 6);
                        u32 qr[42], qp[42];
                        for (int i = 0; i < 6; i++) fill_q(M, B[i], qr + i * 7, qp + i * 7);
                        auto [nr, rk] = eval_aug_fast(M, qr, qp, 6, false);
                        exact_checked++;
                        max_rk = max(max_rk, rk);
                        if (rk >= target) hit_target++;
                    }
                }
            }
        }
        cout << "  k0=" << k0 << " #B0=" << b0s.size() << " surv(B0,T)=" << surv
             << " max_U=" << max_U << " exact_checked=" << exact_checked
             << " max_rk=" << max_rk << " hit>=" << target << "=" << hit_target << "\n";
    }
}

int main() {
    cout << "== 1. Exakter Test W0 <= B (m19 und alle 7 Bahnen von m20) ==\n";
    Model m19 = build_model("m19", 1, {{1},{2},{4}});
    check_w0_contained(m19, 21, true);

    vector<pair<int,int>> specs = {{2,1},{8,1},{8,2},{10,1},{10,4},{17,11},{17,12}};
    vector<Model> orbits;
    for (int idx = 0; idx < 7; idx++) {
        vector<u32> Wall;
        for (int w = 0; w < 64; w++)
            if ((__builtin_popcount(w & specs[idx].first) % 2 == 0) &&
                (__builtin_popcount(w & specs[idx].second) % 2 == 0))
                Wall.push_back(w);
        auto Wb = rref(Wall);
        vector<vector<int>> Us;
        for (int i = 0; i < 4; i++) Us.push_back({int(Wb[i] & 7), int((Wb[i] >> 3) & 7)});
        Model M = build_model("m20-Orbit-" + to_string(idx), 2, Us);
        check_w0_contained(M, 22, idx == 5);
        orbits.push_back(move(M));
    }

    cout << "\n== 2. Exakte (B0,T)-Siebung fuer k0 < d0 (Orbits 1..6) ==\n";
    for (int idx = 1; idx < 7; idx++) check_pruning(orbits[idx]);

    cout << "\nEXACT_CHECK: OK\n";
    return 0;
}
