"""Independent re-check of the ell = 13 kernel witnesses (ChatGPT, g2-unter-14).

Recomputes rank N, m, dim W, dim (W+Q)/W, dim U modulo K^3 (x) N with an own
elimination routine, checks that every Q generator space has exactly one
relation modulo W and that the relation printed in the report lies in W.
Does NOT check condition H.
Usage: python3 -I begleitchat-pruefung-g2-unter-14.py KERN.json [RELATION]
"""
import json, sys


class Span:
    def __init__(self, p):
        self.p, self.piv = p, {}

    def reduce(self, v):
        p = self.p
        v = [x % p for x in v]
        for j in sorted(self.piv):
            if v[j]:
                f, b = v[j], self.piv[j]
                v = [(x - f * y) % p for x, y in zip(v, b)]
        return v

    def add(self, v):
        v = self.reduce(v)
        nz = [j for j, x in enumerate(v) if x]
        if not nz:
            return False
        j = nz[0]
        inv = pow(v[j], -1, self.p)
        v = [x * inv % self.p for x in v]
        for k, b in self.piv.items():
            if b[j]:
                f = b[j]
                self.piv[k] = [(x - f * y) % self.p for x, y in zip(b, v)]
        self.piv[j] = v
        return True

    def dim(self):
        return len(self.piv)


def rank(rows, p):
    s = Span(p)
    for r in rows:
        s.add(r)
    return s.dim()


def main(path, rel=None):
    d = json.load(open(path))
    p, L, A, pts = d["p"], d["ell"], d["weights"], d["points"]
    n = 2 * L

    def e(i):
        return [int(k == i) for k in range(n)]

    def unit(t, c):
        v = [0] * n
        if c == 0:
            v[2 * t + 1] = 1
        elif c == 1:
            v[2 * t] = -1
        else:
            v[2 * t], v[2 * t + 1] = 1, -1
        return v

    def kron(a, b):
        return [x * y % p for x in a for y in b]

    groups = {}
    for t, tri in enumerate(pts):
        assert len({tuple(v) for v in tri}) == 3
        for c, z in enumerate(tri):
            groups.setdefault((c, tuple(z)), []).append(t)
    N = []
    for (c, _), ids in groups.items():
        for row in A:
            N.append([sum(row[t] * unit(t, c)[k] for t in ids) % p for k in range(n)])
    rn = rank(N, p)
    NN = [kron(e3, v) for e3 in ([1, 0, 0], [0, 1, 0], [0, 0, 1]) for v in N]
    W, Q, U = [], [], []
    for t, (a, b, c) in enumerate(pts):
        sol = [(k, l) for k in range(1, p) for l in range(1, p)
               if all((k * x + l * y - z) % p == 0 for x, y, z in zip(a, b, c))]
        assert len(sol) == 1, "third point not a unique combination"
        k, l = sol[0]
        g = [k * x % p for x in a]
        h = [l * x % p for x in b]
        W += [kron(g, unit(t, 0)), kron(h, unit(t, 1)), kron(c, unit(t, 2))]
        rho, sig = e(2 * t), e(2 * t + 1)
        Q.append(kron(g, rho))
        U += [kron(z, v) for z in (g, h) for v in (rho, sig)]
    s = Span(p)
    for r in NN:
        s.add(r)
    base = s.dim()
    for r in W:
        s.add(r)
    w = s.dim() - base
    deps = [i for i, q in enumerate(Q) if not Span.add(s, q)]
    u = s.dim() - base
    u2 = rank(NN + U, p) - base
    print(path, "p", p, "ell", L, "rankN", rn, "m", n - rn, "W", w, "U", u, "U_direct", u2,
          "QmodW", u - w, "Q_dependent", deps)
    if rel:
        a = [int(x) for x in rel.split(",")]
        assert len(a) == L
        v = [sum(a[t] * Q[t][j] for t in range(L)) % p for j in range(3 * n)]
        sw = Span(p)
        for r in NN + W:
            sw.add(r)
        print("  relation", a, "support", sum(1 for x in a if x % p),
              "in W+K3(x)N:", not any(sw.reduce(v)), "nonzero:", any(v) or "zero vector")


if __name__ == "__main__":
    main(*sys.argv[1:])
