"""Random test of the rank claim in Dot's section 3.2.

For N places with frames (P_0, P_1, P_2) and right values (x_0, x_1, x_0 + x_1) in F_2^k, let K_c be
the kernel of phi_c : F_2^N -> (+)_P G_{P,c} (local relations in colour c).  Each k in K_c is written
as a formal equation sum_{t in k} rho_c(t) = 0 in the 2N formal values (rho_0, rho_1 per place,
rho_2 = rho_0 + rho_1).  Claim: the rank of all these equations is
sum_c dim K_c - dim(K_0 cap K_1 cap K_2).  With one relation (dim of the intersection 1) this is
Dot's gamma + sum a_c - 1.  Small k makes many local relations.  Fixed seed.
"""
import random
import sys

COEFF = (1, 2, 3)
FRAMES = [(a, b, a ^ b) for a in range(1, 8) for b in range(1, 8) if b != a]


def reduce_into(piv, v):
    while v:
        h = v.bit_length() - 1
        if h in piv:
            v ^= piv[h]
        else:
            piv[h] = v
            return True
    return False


def kernel(cols, n):
    piv, out = {}, []
    for i in range(n):
        v, comb = cols[i], 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]
                comb ^= piv[h][1]
            else:
                piv[h] = (v, comb)
                break
        if not v:
            out.append(comb)
    return out


def trial(rng):
    N = rng.randint(3, 14)
    k = rng.randint(1, 6)
    fr = [rng.choice(FRAMES) for _ in range(N)]
    vals = []
    for _ in range(N):
        x0, x1 = rng.randrange(1 << k), rng.randrange(1 << k)
        vals.append((x0, x1, x0 ^ x1))
    Ks = []
    eqs = {}
    for c in range(3):
        pts = sorted({f[c] for f in fr})
        sl = {P: i for i, P in enumerate(pts)}
        cols = [vals[t][c] << (sl[fr[t][c]] * k) for t in range(N)]
        K = kernel(cols, N)
        Ks.append(K)
        for kv in K:
            reduce_into(eqs, sum(COEFF[c] << (2 * t) for t in range(N) if (kv >> t) & 1))
    # intersection of the three kernels: kernel of the stacked map
    pts = sorted({(f[c], c) for f in fr for c in range(3)})
    sl = {key: i for i, key in enumerate(pts)}
    cols = [sum(vals[t][c] << (sl[(fr[t][c], c)] * k) for c in range(3)) for t in range(N)]
    inter = len(kernel(cols, N))
    return len(eqs) == sum(len(K) for K in Ks) - inter


def main():
    rng = random.Random(20261224)
    n = 20000
    good = sum(trial(rng) for _ in range(n))
    print("random configurations %d, rank identity holds in %d" % (n, good))
    return 0 if good == n else 1


if __name__ == "__main__":
    sys.exit(main())
