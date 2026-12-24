"""Positive control for the marked-relation inequalities of Dot's section 3 (report sections 3.1-3.2).

Every inequality Dot uses on a marked relation T is claimed for every tight binary scheme of length
5m - 1 (the defect only enters through (1)).  The four known tight binary schemes (two 79s, the 84, the
89; all point-direct, b = 2, sum r_c = 2m - 1) must satisfy them for each of their three relations,
with m in place of 15 and |Omega| = m + 1 in place of 16.  An inequality in the wrong direction would
show up here as a violation.  The program also checks the rank claim of section 3.2: the local
equations of the marked family have rank gamma + sum a_c - 1 in the formal right values.

Own code; it reads only the scheme files (input factors).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMES = os.path.normpath(os.path.join(HERE, "..", "..", "steigung-fuenf", "pappus"))
NAMES = ["3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
VC = [(1, 0), (0, 1), (1, 1)]          # colour vectors v_1, v_2, v_3 = v_1 + v_2
COEFF = (1, 2, 3)                      # rho_c in the formal pair (rho_1, rho_2)
KNOWN_R = {0: 0, 1: 6, 2: 11, 3: 15, 4: 20, 5: 25, 6: 30, 7: 35, 8: 40, 9: 45}


def rank(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv)


def kernel(cols, n):
    """Kernel of the map F_2^n -> F_2^?, given the images cols[i] of the unit vectors."""
    piv = {}          # leading bit -> (image, combination)
    out = []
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


def ten(P, x, m):
    return sum(x << (a * m) for a in range(3) if (P >> a) & 1)


def load(name):
    d = json.load(open(os.path.join(SCHEMES, name)))
    m = d["m"]
    A = [[[int(x) & 1 for x in row] for row in p["u"]] for p in d["products"]]
    B = [[[int(x) & 1 for x in row] for row in p["v"]] for p in d["products"]]
    C = [[[int(x) & 1 for x in row] for row in p["w"]] for p in d["products"]]
    return m, A, B, C


def brent(m, A, B, C):
    # sum_t <A_t, a><B_t, b> C_t = a b for a = e_i e_k^T, b = e_k' e_j^T
    for i in range(3):
        for k in range(2):
            for k2 in range(2):
                for j in range(m):
                    acc = [0, 0, 0]
                    for t in range(len(A)):
                        if A[t][i][k] and B[t][k2][j]:
                            for ii in range(3):
                                acc[ii] ^= sum(C[t][ii][jj] << jj for jj in range(m))
                    want = [(1 << j) if (k == k2 and ii == i) else 0 for ii in range(3)]
                    if acc != want:
                        return False
    return True


def analyse(name):
    m, A, B, C = load(name)
    r = len(A)
    ok = brent(m, A, B, C)
    ell = [[sum(((A[t][i][0] & v[0]) ^ (A[t][i][1] & v[1])) << i for i in range(3)) for v in VC] for t in range(r)]
    rho = [[sum(((B[t][0][j] & v[1]) ^ (B[t][1][j] & v[0])) << j for j in range(m)) for v in VC] for t in range(r)]
    om = [t for t in range(r) if all(ell[t])]
    V0 = [ten(ell[t][c], rho[t][c], m) for t in range(r) for c in range(3) if ell[t][c]]
    dV0 = rank(V0)
    Dc = [[ten(ell[t][c], rho[t][c], m) for t in range(r) if ell[t][c]] for c in range(3)]
    tight = len(om) == m + 1 and dV0 == 2 * m - 1
    rc = [rank([ten(ell[t][c], rho[t][c], m) for t in om]) for c in range(3)]
    wc = [rank([rho[t][c] for t in om]) for c in range(3)]
    G = {}
    for t in om:
        for c in range(3):
            G.setdefault((ell[t][c], c), []).append(rho[t][c])
    e_tot = sum(rank(v) for v in G.values()) - sum(rc)
    l = m - rank([rho[t][c] for t in om for c in range(3)])
    print("%s: m=%d r=%d Brent %s |Omega|=%d tight %s e_tot=%d l=%d r=%s w=%s sum r=%d dim V0=%d"
          % (name, m, r, ok, len(om), tight, e_tot, l, rc, wc, sum(rc), dV0))
    ok &= tight and e_tot == 0 and l == 0 and sum(rc) == dV0
    slots = {key: k for k, key in enumerate(G)}
    cols = [sum(rho[t][c] << (slots[(ell[t][c], c)] * m) for c in range(3)) for t in om]
    lam = kernel(cols, len(om))
    words = [lam[0], lam[1], lam[0] ^ lam[1]] if len(lam) == 2 else []
    ok &= len(lam) == 2
    for T in words:
        minimal = not any(w and w != T and (w & ~T) == 0 for w in words)
        if not minimal:
            # Dot's inequalities are stated for a minimal relation (b = 1 forces minimality)
            print("   relation with %d places: not minimal, skipped" % bin(T).count("1"))
            continue
        # merge twins (same frame)
        merged = {}
        for i, t in enumerate(om):
            if (T >> i) & 1:
                key = tuple(ell[t])
                v = merged.get(key, (0, 0, 0))
                merged[key] = tuple(v[c] ^ rho[t][c] for c in range(3))
        fr = sorted(merged)
        vals = [merged[f] for f in fr]
        N = len(fr)
        grp = {}
        for i, f in enumerate(fr):
            for c in range(3):
                grp.setdefault((f[c], c), []).append(i)
        gamma = len(grp)
        p = [len({f[c] for f in fr}) for c in range(3)]
        eqs = [sum(COEFF[c] << (2 * i) for i in mem) for (P, c), mem in grp.items()]
        rho_grp = rank(eqs)
        j0 = 2 * N - rho_grp
        j = rank([x for v in vals for x in v])
        Ubasis = [x for v in vals for x in v]
        rT = [rank([ten(f[c], v[c], m) for f, v in zip(fr, vals)]) for c in range(3)]
        wT = [rank([v[c] for v in vals]) for c in range(3)]
        a = [N - p[c] - rT[c] for c in range(3)]
        Delta = j0 - j
        # local equations: kernels of phi_c^T, written as formal equations
        loc = []
        for c in range(3):
            gs = {}
            for i, f in enumerate(fr):
                gs.setdefault(f[c], []).append(i)
            sl = {P: k for k, P in enumerate(gs)}
            colsc = [vals[i][c] << (sl[fr[i][c]] * m) for i in range(N)]
            for kv in kernel(colsc, N):
                loc.append(sum(COEFF[c] << (2 * i) for i in range(N) if (kv >> i) & 1))
        loc_rank = rank(loc)
        # actual S1 quantity sum_c dim(D_c cap A (x) U), via dim(D_c) + dim(A(x)U) - dim(D_c + A(x)U)
        AU = [ten(P, x, m) for P in (1, 2, 4) for x in Ubasis]
        s1 = sum(rank(Dc[c]) + rank(AU) - rank(Dc[c] + AU) for c in range(3))
        h = m - j
        kap = 5 * h - KNOWN_R[h] if h in KNOWN_R else None
        checks = {
            "group rank gamma-1": rho_grp == gamma - 1,
            "local rank gamma+sum a-1": loc_rank == gamma + sum(a) - 1,
            "sum a <= Delta": sum(a) <= Delta,
            "N+j-1 <= sum rT": N + j - 1 <= sum(rT),
            "sum rT <= S1 value": sum(rT) <= s1,
            "S1 value <= 2j-1+kappa": kap is not None and s1 <= 2 * j - 1 + kap,
            "3wT-rT >= N": all(3 * wT[c] - rT[c] >= N for c in range(3)),
            "rT-wT <= r-w": all(rT[c] - wT[c] <= rc[c] - wc[c] for c in range(3)),
            "wT_a+wT_b >= j": all(wT[x] + wT[y] >= j for x, y in ((0, 1), (0, 2), (1, 2))),
            "(2)": all(3 * h <= 3 * (wc[c] - wT[c]) + sum(rc[d] - rT[d] for d in range(3) if d != c)
                       for c in range(3)),
            "(2) for W": all((wc[x] - wT[x]) + (wc[y] - wT[y]) >= h for x, y in ((0, 1), (0, 2), (1, 2))),
        }
        slack2 = [3 * (wc[c] - wT[c]) + sum(rc[d] - rT[d] for d in range(3) if d != c) - 3 * h for c in range(3)]
        print("   relation with %d places: N=%d p=%s gamma=%d j0=%d j=%d Delta=%d rT=%s wT=%s a=%s S1=%d<=%d h=%d slack(2)=%s"
              % (bin(T).count("1"), N, p, gamma, j0, j, Delta, rT, wT, a, s1, 2 * j - 1 + (kap or 0), h, slack2))
        SLACK.append(min(slack2))
        failed = [k for k, v in checks.items() if not v]
        print("      " + ("all inequalities hold" if not failed else "VIOLATED: " + ", ".join(failed)))
        ok &= not failed
    return ok


SLACK = []


def main():
    ok = all([analyse(n) for n in NAMES])
    # sensitivity: the smallest slack in (2); a value of 0 or 1 shows that (2) is not loose by
    # a wide margin at these schemes, so a wrong direction would have been visible
    print("relations checked: %d, smallest slack in (2): %d" % (len(SLACK), min(SLACK)))
    print("positive control passed" if ok else "POSITIVE CONTROL FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
