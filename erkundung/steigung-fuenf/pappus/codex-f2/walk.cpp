// Simulated annealing over 21 arbitrary subspaces of F_2^4.
// Score = sum of dimensions plus a penalty for the missing gluing rank.
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>

using State = std::array<int, 21>;
constexpr int E = 65535;  // bit a means vector a belongs to the space
int dim[65536], hull[65536];
std::vector<int> up[65536], down[65536], basis[65536];

struct Triple { int x, y, z, normal; };
std::vector<Triple> triples;
uint64_t entry[21][8][16];

void init() {
    // All bases, spans and cover relations in the subspace lattice.
    for (int a = 0; a <= E; ++a) {
        int x = 1;
        for (int m = a; m; m &= m-1) {
            int v = __builtin_ctz(m);
            if ((x >> v) & 1) continue;
            basis[a].push_back(v);
            for (int f = x; f; f &= f-1)
                x |= 1 << (__builtin_ctz(f) ^ v);
        }
        hull[a] = x;
        dim[a] = basis[a].size();
        if (x != a) continue;
        for (int b = 1; b < a; ++b) {
            if (hull[b] == b && (a & b) == b && dim[b]+1 == dim[a]) {
                down[a].push_back(b);
                up[b].push_back(a);
            }
        }
    }
    for (int x = 1; x <= 7; ++x) {
        for (int y = 1; y <= 7; ++y) {
            if (x == y) continue;
            int n = 1;
            while (__builtin_parity(n & x) || __builtin_parity(n & y)) ++n;
            triples.push_back({3*x-3, 3*y-2, 3*(x^y)-1, n});
        }
    }
    // Encode the three incident normals by 1,2,3 in the local plane.
    // Each colored point uses one byte, corresponding to E tensor y^perp.
    for (int i = 0; i < 21; ++i) {
        int k = 0;
        for (int n = 1; n < 8; ++n) {
            if (__builtin_parity(n & (i/3+1))) continue;
            ++k;
            for (int a = 1; a < 16; ++a) {
                int byte = (k & 1 ? a : 0) | (k & 2 ? a << 4 : 0);
                entry[i][n][a] = uint64_t(byte) << (8*(i%8));
            }
        }
    }
}

struct Row {
    uint64_t a[3];
    void add(int i, int n, int v) { a[i/8] ^= entry[i][n][v]; }
};

int defect(const State &s, int cost) {
    Row piv[168];
    bool used[168] = {};
    int rank = 0;
    auto reduce = [&](Row r) {
        for (int i = 2; i >= 0; --i) {
            while (r.a[i]) {
                int j = 64*i + 63 - __builtin_clzll(r.a[i]);
                if (!used[j]) {
                    piv[j] = r;
                    used[j] = true;
                    ++rank;
                    return;
                }
                for (int k = 0; k <= i; ++k) r.a[k] ^= piv[j].a[k];
            }
        }
    };
    for (auto [x,y,z,n] : triples) {
        for (int v : basis[s[x] & s[y] & s[z]]) {
            Row r = {};
            r.add(x,n,v);
            Row b = r;
            r.add(y,n,v);
            b.add(z,n,v);
            reduce(r);
            reduce(b);
        }
    }
    return 2*cost - 12 - rank;
}

std::mt19937 rng(44);
int pick(int n) { return rng() % n; }

int mutate(int x, bool grow) {
    const auto &neighbors = grow ? up[x] : down[x];
    return neighbors.empty() ? x : neighbors[pick(neighbors.size())];
}

int main() {
    init();
    int best = 99;
    for (int run = 0; run < 3000; ++run) {
        State s;
        s.fill(E);
        int cost = 84, gap = 0;
        for (int j = 0; j < 8000; ++j) {
            State t = s;
            int d = cost;
            int count = 1 + (pick(5) == 0);
            bool grow = pick(100) < 38;
            for (int k = 0; k < count; ++k) {
                int i = pick(21);
                int a = mutate(t[i], grow);
                if (pick(4) == 0) a = mutate(a, !grow);
                d += dim[a] - dim[t[i]];
                t[i] = a;
                grow = !grow;
            }
            if (s == t) continue;
            bool full = true;
            for (int i = 0; i < 21; i += 3)
                if (hull[t[i] | t[i+1] | t[i+2]] != E) full = false;
            if (!full) continue;
            int g = defect(t, d);
            double temp = 0.8 - 0.77*j/8000.;
            double delta = d-cost + (g-gap)*(1.3 + 1.5*j/8000.);
            if (delta > 0 && std::exp(-delta/temp) < rng()/4294967296.) continue;
            s = t;
            cost = d;
            gap = g;
            if (g == 0 && d < best) {
                best = d;
                std::cout << "run " << run << " D " << best << " V";
                for (auto x : s) std::cout << " " << x;
                std::cout << std::endl;
                if (best < 40) return 0;
            }
        }
    }
}
