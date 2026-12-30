// Lemma S at j = 1, 2 for a subspace B of A (x) F_2^j (A = F_2^3):
// f_1 = max over 1-dim Y of dim(B cap A(x)Y), f_2 likewise over 2-dim Y.
// Enumerates all 2^n elements of B by Gray code.  Input from f2dump.py.
#include <cstdio>
#include <cstdint>
#include <unordered_map>
#include <vector>
#include <algorithm>
int main() {
    int j, n;
    if (scanf("%d %d", &j, &n) != 2) return 1;
    std::vector<uint32_t> g0(n), g1(n), g2(n);
    for (int i = 0; i < n; i++) scanf("%u %u %u", &g0[i], &g1[i], &g2[i]);
    std::unordered_map<uint32_t, uint64_t> c1;   // right x -> #rank-1 elements
    std::unordered_map<uint64_t, uint64_t> c2;   // plane -> #rank-2 elements
    uint32_t r0 = 0, r1 = 0, r2 = 0;
    uint64_t total = 1ULL << n;
    for (uint64_t k = 1; k < total; k++) {
        int b = __builtin_ctzll(k);
        r0 ^= g0[b]; r1 ^= g1[b]; r2 ^= g2[b];
        uint32_t v[7] = {r0, r1, r2, r0 ^ r1, r0 ^ r2, r1 ^ r2, r0 ^ r1 ^ r2};
        std::vector<uint32_t> nz;
        for (int t = 0; t < 7; t++) if (v[t]) nz.push_back(v[t]);
        std::sort(nz.begin(), nz.end());
        nz.erase(std::unique(nz.begin(), nz.end()), nz.end());
        if (nz.size() == 1) c1[nz[0]]++;
        else if (nz.size() == 3) c2[((uint64_t)nz[0] << 32) | nz[1]]++;
    }
    uint64_t best1 = 0;
    for (auto &e : c1) best1 = std::max(best1, e.second);
    uint64_t best2 = 0;   // number of nonzero elements in B cap A(x)Y
    for (auto &e : c2) {
        uint32_t a = e.first >> 32, b = (uint32_t)e.first, c = a ^ b;
        uint64_t s = e.second;
        auto f = [&](uint32_t x) { auto it = c1.find(x); return it == c1.end() ? 0ULL : it->second; };
        s += f(a) + f(b) + f(c);
        best2 = std::max(best2, s);
    }
    // for planes without rank-2 elements the intersection has only rank-1
    // elements; then dim <= 3 automatically (A(x)x or a(x)Y), reported apart.
    auto lg = [](uint64_t m) { int d = 0; while ((1ULL << d) < m + 1) d++; return d; };
    printf("j=%d n=%d f1=%d f2=%d planes_with_rank2=%zu\n", j, n, lg(best1), lg(best2), c2.size());
    return 0;
}
