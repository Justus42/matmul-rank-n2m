#!/usr/bin/env python3
"""Positive control for the three-root statements of fable-farben-jenseits-f2.md
on known decompositions of <3,2,m> (files over Q or a prime field).

Frame-free: the three root classes are read off the rank-one alpha matrices
(alpha = P v^T, class = [v] in P^1).  For a root class c let k_c in F^2 with
v_c . k_c = 0, scaled so that k_1 + k_2 + k_3 = 0.  Path value of a term t at colour c:
    Z_t(c) = (alpha_t k_c) (x) (k_c^T J beta_t),   J = [[0,1],[-1,0]].
Checked:
  (1) exactly three root classes, multiplicities m_c;
  (2) V = span of all path coefficients has dimension r - 3m;  V_c = span{Z_t(c)} has
      dimension dim V - m_c;  V = V_1 + V_2 + V_3 is direct;
  (3) V_c is the direct sum of the node spaces X_(P,c) = span{Z_t(c) : t in Y, point P};
  (4) incidence: every Omega endpoint Z_w(c) lies in the node space at its own point,
      and the endpoints span every node space;
  (5) w_c = dim D_c (right factors), transversality 3 w_c - dim(V cap A(x)D_c) = |Omega|;
  (6) node tensors [second point of the line mod P] (x) endpoint are independent,
      hence t_nu <= 2 d_nu, and sum(2 d_nu - t_nu) = 2 d_c - |Omega| when w_c = d_c;
  (7) relation space of the right rows (q,p) of the Omega terms (in the scaling of the file)
      and its rank at every node, compared with t_nu - d_nu; for comparison the relation
      space of the concatenated paths, which needs consistent point representatives.
Usage: python3 farbkontrolle.py FILE.json [PRIME]
"""
import json, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "fable-a10-nichtinzidenz"))
from linalg import Field, tensor, cross, frac_mod


def load(fn, p):
    d = json.load(open(fn))
    m = d["m"]
    terms = []
    for t in d["products"]:
        u = [[frac_mod(x, p) for x in r] for r in t["u"]]
        v = [[frac_mod(x, p) for x in r] for r in t["v"]]
        terms.append((u, v))
    return m, terms


def proj(v, F):
    k = next(i for i, x in enumerate(v) if x)
    iv = F.inv(v[k])
    return tuple(x * iv % F.p for x in v)


def analyse(fn, p=None):
    ring = json.load(open(fn)).get("ring", "Q")
    if p is None:
        mm = re.fullmatch(r"GF\((\d+)\)", ring)
        p = int(mm.group(1)) if mm else 1000003
    F = Field(p)
    m, terms = load(fn, p)
    r = len(terms)
    out = {"file": os.path.basename(fn), "mod": p, "m": m, "r": r}
    Y, Om, cls = [], [], {}
    for i, (u, v) in enumerate(terms):
        a = [u[k][0] for k in range(3)]
        b = [u[k][1] for k in range(3)]
        if any(cross(a, b, p)):
            Om.append(i)
        else:
            row = next(rw for rw in u if any(rw))
            cls.setdefault(proj(row, F), []).append(i)
            Y.append(i)
    out["Omega"], out["Y"] = len(Om), len(Y)
    out["root_classes"] = sorted((len(v) for v in cls.values()), reverse=True)
    if len(cls) != 3:
        out["three_roots"] = False
        return out
    vs = sorted(cls, key=lambda v: (-len(cls[v]), v))
    ks = [[(-v[1]) % p, v[0]] for v in vs]
    # scale: k1 + x k2 + y k3 = 0
    sol = F.solve_in_span([ks[1], ks[2]], [(-x) % p for x in ks[0]])
    ks[1] = [sol[0] * x % p for x in ks[1]]
    ks[2] = [sol[1] * x % p for x in ks[2]]
    assert all((ks[0][i] + ks[1][i] + ks[2][i]) % p == 0 for i in range(2))

    def left(i, c):
        u = terms[i][0]
        return [(u[k][0] * ks[c][0] + u[k][1] * ks[c][1]) % p for k in range(3)]

    def right(i, c):
        v = terms[i][1]
        return [(-ks[c][1] * v[0][k] + ks[c][0] * v[1][k]) % p for k in range(m)]

    Zc = {(i, c): tensor(left(i, c), right(i, c), p) for i in range(r) for c in range(3)}
    for c in range(3):
        assert all(not any(Zc[(i, c)]) for i in cls[vs[c]])
    allrows = [Zc[k] for k in Zc if any(Zc[k])]
    Vb, _ = F.rref(allrows)
    dimV = len(Vb)
    out["dimV"], out["r-3m"] = dimV, r - 3 * m
    dc = []
    Vc = []
    for c in range(3):
        R, _ = F.rref([Zc[(i, c)] for i in range(r) if any(Zc[(i, c)])])
        Vc.append(R)
        dc.append(len(R))
    out["m_c"] = [len(cls[v]) for v in vs]
    out["d_c"] = dc
    out["d_c == dimV - m_c"] = all(dc[c] == dimV - len(cls[vs[c]]) for c in range(3))
    out["V direct sum of V_c"] = (sum(dc) == dimV == F.rank(Vc[0] + Vc[1] + Vc[2]))
    # nodes
    wc, trans, incid, spans, direct, tens_ok, defic, nodes_all = [], [], True, True, [], True, [], []
    conc = F.left_kernel([Zc[(i, 0)] + Zc[(i, 1)] + Zc[(i, 2)] for i in Om])
    out["dim relation space of concatenated Omega paths"] = len(conc)
    pairs = [terms[i][1][0] + terms[i][1][1] for i in Om]
    out["u_Omega (rank of (q,p) pairs)"] = F.rank(pairs)
    rel = F.left_kernel(pairs)   # relations of the right rows in the scaling of the file
    out["dim relation space of the right rows"] = len(rel)
    kern_sum, relrank_sum, rel_is_kernel = 0, 0, True
    for c in range(3):
        nodeY, nodeO = {}, {}
        for i in Y:
            L = left(i, c)
            if any(L):
                nodeY.setdefault(proj(L, F), []).append(i)
        for i in Om:
            nodeO.setdefault(proj(left(i, c), F), []).append(i)
        X = {P: F.rref([Zc[(i, c)] for i in nodeY[P]])[0] for P in nodeY}
        X = {P: R for P, R in X.items() if R}   # Y terms with rank-one beta vanish at two colours
        direct.append(sum(len(X[P]) for P in X) == dc[c])
        D = F.rref([right(i, c) for i in range(r) if any(left(i, c))])[0]
        wc.append(len(D))
        AD = [tensor([1 if k == j else 0 for k in range(3)], dvec, p) for j in range(3) for dvec in D]
        inter = len(Vb) + len(AD) - F.rank(Vb + AD)
        trans.append(3 * len(D) - inter)
        dsum = 0
        for P, sites in nodeO.items():
            if P not in X:
                incid = False
                continue
            dnu = len(X[P])
            ends = [Zc[(i, c)] for i in sites]
            if F.rank(X[P] + ends) != dnu:
                incid = False
            if F.rank(ends) != dnu:
                spans = False
            # node tensors: second point of the line modulo P, tensor right endpoint
            Pv = list(P)
            comp = [v for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1])]
            basis = [Pv]
            for v in comp:
                if F.rank(basis + [v]) > len(basis) and len(basis) < 3:
                    basis.append(v)
            tens = []
            for i in sites:
                Q = left(i, (c + 1) % 3)
                co = F.solve_in_span(basis, Q)
                tens.append(tensor(co[1:], right(i, c), p))
            if F.rank(tens) != len(sites):
                tens_ok = False
            dsum += 2 * dnu - len(sites)
            kern_sum += len(sites) - dnu
            idx = [Om.index(i) for i in sites]
            rr = F.rank([[lam[j] for j in idx] for lam in rel]) if rel else 0
            relrank_sum += rr
            # is the restriction of the relation space the whole local kernel?
            if rr != len(sites) - dnu:
                rel_is_kernel = False
            nodes_all.append((len(sites), dnu, rr))
        for P in X:
            if P not in nodeO:
                spans = False
        defic.append(dsum)
    out["V_c direct sum of node spaces"] = direct
    out["w_c"] = wc
    out["3 w_c - dim(V cap A(x)D_c)"] = trans
    out["incidence of all Omega endpoints"] = incid
    out["endpoints span every node space"] = spans
    out["node tensors independent"] = tens_ok
    out["sum(2 d_nu - t_nu) per colour"] = defic
    out["2 d_c - |Omega|"] = [2 * x - len(Om) for x in dc]
    out["sum(t_nu - d_nu)"] = kern_sum
    out["3|Omega| - dimV"] = 3 * len(Om) - dimV
    out["sum of relation ranks at nodes"] = relrank_sum
    out["relations = full local kernel at every node"] = rel_is_kernel
    hist = {}
    for x in nodes_all:
        hist[x] = hist.get(x, 0) + 1
    out["nodes (t, d, relation rank): count"] = dict(sorted(hist.items()))
    return out


if __name__ == "__main__":
    fn = sys.argv[1]
    p = int(sys.argv[2]) if len(sys.argv) > 2 else None
    res = analyse(fn, p)
    for k, v in res.items():
        print("  ", k, "=", v)
