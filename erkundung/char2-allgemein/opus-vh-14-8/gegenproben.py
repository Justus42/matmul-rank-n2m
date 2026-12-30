"""Counter-checks: deliberately falsified inputs or conditions must be detected.

G1  a flipped output bit in the binary 79er breaks the Brent check;
G2  falsified input test (only Y-products in P): the real 79er fails it,
    so the test with the correct P is not vacuous;
G3  falsified output price (the cross products of one hull element are left
    out of L_0): the real 79er gets a positive price, while with the true
    outputs it is 0;
G4  orbit reduction: random relation planes of the degree-one rank-one type
    give the same verdict as their orbit representative; with a falsified
    symmetry (a left basis change that moves w = e_1) the verdict changes for
    at least one plane;
G5  falsified rank-two filter in the injective search: requiring the constant
    covectors of a rank-two relation to lie in H(rho) (the opposite of the
    table) is contradicted by the computed single-relation table.
"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kontrolle
import grad1
import injektiv
from modell import Model
from gf2 import rank


def g1():
    m, prods = kontrolle.load("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")
    p, q, u, v, Cm = prods[0]
    Cm2 = list(Cm)
    Cm2[0] ^= 1
    bad = [(p, q, u, v, Cm2)] + prods[1:]
    return kontrolle.brent(m, prods) and not kontrolle.brent(m, bad)


class YOnlyModel(Model):
    def products(self, Wb, only_dependent=False):
        return Model.products(self, Wb, only_dependent=True)


def g2_g3():
    res = kontrolle.control("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")
    ok_true = res["input"][0] == res["input"][-1] and res["price(true L)"] == 0
    # rebuild the model to falsify
    m, prods = kontrolle.load("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")
    info = kontrolle.control_model("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json")
    M, Wb = info["model"], info["W"]
    Y = YOnlyModel(M.d, M.hull, M.trans)
    Wf, seq = Y.input_fixpoint(Wb)
    g2 = len(Wf) < len(Wb)
    prices = [M.price(Wb, l0_indices=[i for i in range(len(M.hull)) if i != k])
              for k in range(len(M.hull))]
    g3 = all(p > 0 for p in prices)
    return ok_true, g2, g3, seq, prices


def g4(samples=60, seed=7):
    rnd = random.Random(seed)
    G = grad1.group_elements()
    reps = grad1.orbits(4)
    table = {}
    for g, z, U in reps:
        key = min((ct[g], zt[z], tuple(sorted(ct[u] for u in U))) for ct, zt in G)
        table[key] = (g, z, U)
    agree = 0
    for _ in range(samples):
        g = rnd.randrange(64)
        z = rnd.randrange(4)
        S = [rnd.randrange(64) for _ in range(rnd.randrange(0, 4))]
        U = grad1.span_set(S + [g])
        Sb = grad1.complement_basis(U, g)
        if len(Sb) > 4:
            continue
        key = min((ct[g], zt[z], tuple(sorted(ct[u] for u in U))) for ct, zt in G)
        rg, rz, rU = table[key]
        a = grad1.evaluate(g, z, Sb)
        b = grad1.evaluate(rg, rz, grad1.complement_basis(rU, rg))
        agree += (a is None) == (b is None) and (a is None or a == b or (a[0] == b[0] == 'input'))
    # falsified symmetry: dual action of the matrix with columns (e2, e1, e3),
    # which moves w = e1; apply it to the columns and compare verdicts
    swap = [0, 2, 1, 3, 4, 6, 5, 7]  # covector e1* <-> e2*
    def act(v):
        return swap[v & 7] | (swap[v >> 3] << 3)
    changed = 0
    for g, z, U in reps:
        Sb = grad1.complement_basis(U, g)
        a = grad1.evaluate(g, z, Sb)
        U2 = {act(u) for u in U}
        b = grad1.evaluate(act(g), z, grad1.complement_basis(U2, act(g)))
        if (a is None) != (b is None) or (a is not None and a[0] != b[0]):
            changed += 1
            if changed >= 1:
                break
    return agree, changed


def g5():
    # the computed single table for 'quad': a rank-two relation with E = [] must not be allowed
    for (hs, E) in injektiv.single_relations('quad'):
        if rank(list(hs)) == 2 and not E:
            c, indep, seq = injektiv.closure('quad', hs, E)
            return not (c <= 4 and indep)
    return False


def main():
    print("G1 flipped bit detected:", g1())
    ok_true, b2, b3, seq, pr = g2_g3()
    print("G2/G3 true model passes:", ok_true, "| Y-only input test fails:", b2, seq,
          "| prices with one hull element left out of L_0:", pr, "all positive:", b3)
    agree, changed = g4()
    print("G4 orbit invariance agreements:", agree, "| falsified symmetry changes a verdict:", changed >= 1)
    print("G5 falsified rank-two filter contradicted by the table:", g5())


if __name__ == "__main__":
    main()
