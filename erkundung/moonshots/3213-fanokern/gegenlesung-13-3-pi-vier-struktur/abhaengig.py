"""Dependency alternative (K13 par. 3.2, F5 par. 5), recomputed.

A dependent eta gives phi = U chi with wedge triple eps in {(1,0,1),(0,1,1),(1,1,0)}.
For every key (p, q, a, b) of the generous key set and every scalar right pair
(x_s, y_s) that satisfies the three raw wedge equations
    l_c x_c + eps_c P(t_c)  in <U>      (l = (p, q, p+q), x = (x_s, y_s, x_s+y_s),
                                          t = (a, b, a+b)),
the three representative formulas of Fable's Satz 1 give, after chi and mod U,
    q x_s + eps_0 P(b),   p y_s + eps_1 P(a),   q (x_s + y_s) + eps_2 P(b).
The images must span A/<U> (rank two).  Printed: rank triple per (model, eps).
"""
import os

from common import HERE, Basis, load_jsonl, pkg_point, repo_path
from normalen import carrier, normal_solutions

EPS = ((1, 0, 1), (0, 1, 1), (1, 1, 0))


def rank_mod(vecs, U):
    b = Basis([U])
    for v in vecs:
        b.add(v)
    return b.rank - 1


def triple(P1, P2, U, keys, eps):
    imgs = ([], [], [])
    for p, q, a, b in keys:
        ell = (p, q, p ^ q)
        tt = (a, b, a ^ b)
        for xs in (0, 1):
            for ys in (0, 1):
                x = (xs, ys, xs ^ ys)
                if all(((ell[c] if x[c] else 0) ^ (pkg_point(P1, P2, tt[c]) if eps[c] else 0)) in (0, U)
                       for c in range(3)):
                    imgs[0].append((q if xs else 0) ^ (pkg_point(P1, P2, b) if eps[0] else 0))
                    imgs[1].append((p if ys else 0) ^ (pkg_point(P1, P2, a) if eps[1] else 0))
                    imgs[2].append((q if xs ^ ys else 0) ^ (pkg_point(P1, P2, b) if eps[2] else 0))
    return tuple(rank_mod(v, U) for v in imgs)


def main():
    e13 = load_jsonl(repo_path("chatgpt-13-3-klassen-elf-bis-dreizehn", "ref", "models.jsonl"))
    hist = {}
    for m in e13:
        P1, P2, U = m["P"], m["Q"], m["carrier_point"]
        I, R = m["I"][1], m["R"][1]
        common = (I in (1, 2) and R == U ^ (P1 if I == 1 else P2)) or (I == 3 and R == P1 ^ P2)
        if not common:
            continue
        for eps in EPS:
            tr = triple(P1, P2, U, [tuple(k) for k in m["keys"]], eps)
            hist[tr] = hist.get(tr, 0) + 1
    print("E13, twelve common-carrier models x three eps:", dict(sorted(hist.items())))

    f5 = load_jsonl(os.path.join(HERE, "eingabe", "models-stage1.jsonl"))
    hist = {}
    hist_nzU = {}
    for m in f5:
        P1, P2 = m["P"], m["Q"]
        Ls = [[tuple(x) for x in loc["labels"]] for loc in m["local"]]
        U = carrier(P1, P2, normal_solutions(Ls))
        nzU = any(t for L in Ls for P, t in L if P == U)
        for eps in EPS:
            tr = triple(P1, P2, U, [tuple(k) for k in m["keys"]], eps)
            hist[tr] = hist.get(tr, 0) + 1
            if nzU:
                hist_nzU[tr] = hist_nzU.get(tr, 0) + 1
    print("F5, 148 models x three eps:", dict(sorted(hist.items())))
    print("F5, of these the 48 models with nonzero label at U:", dict(sorted(hist_nzU.items())))


if __name__ == "__main__":
    main()
