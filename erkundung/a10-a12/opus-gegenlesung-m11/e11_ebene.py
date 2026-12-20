"""Check of the rank-13 statement in codex-astra-e11-c12-f2.md 3: a 3x2 matrix L of
linear forms in a (18 binary coefficients) with P x L(P)h = 0 for every binary point P
and every h in F_2^2 with (P0,P1).h = 0 has a 5-dimensional solution space, spanned by
a*phi(h) (phi a fixed form on the plane) and c*(X0 h0 + X1 h1) (c in F_2^3)."""
from itertools import product
PTS = [p for p in product((0, 1), repeat=3) if any(p)]
idx = {(i, k, l): 3 * (2 * i + k) + l for i in range(3) for k in range(2) for l in range(3)}
rows = []
for P in PTS:
    for h in product((0, 1), repeat=2):
        if not any(h) or (P[0] * h[0] + P[1] * h[1]) % 2: continue
        for f in product((0, 1), repeat=3):
            if not any(f) or sum(a * b for a, b in zip(f, P)) % 2: continue
            row = [0] * 18          # f . L(P) h  as linear function of coefficients
            for i, k, l in idx:
                row[idx[(i, k, l)]] ^= f[i] & h[k] & P[l]
            rows.append(row)
def rref_rank(rows):
    rs = [int("".join(map(str, r)), 2) for r in rows]; basis = []
    for r in rs:
        for b in basis: r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis), basis
rk, basis = rref_rank(rows)
print("constraint rank", rk, "kernel dim", 18 - rk)
# expected kernel generators
gens = []
for phi in ((1, 0), (0, 1)):          # L_{ik}(a) = a_i * phi_k
    g = [0] * 18
    for i in range(3):
        for k in range(2):
            if phi[k]: g[idx[(i, k, i)]] = 1
    gens.append(g)
for c in range(3):                     # L_{ik}(a) = delta_{ic} X_k
    g = [0] * 18
    for k in range(2): g[idx[(c, k, k)]] = 1
    gens.append(g)
ok = all(all(sum(r[j] & g[j] for j in range(18)) % 2 == 0 for r in rows) for g in gens)
print("expected generators satisfy constraints:", ok, "; their rank", rref_rank(gens)[0])
