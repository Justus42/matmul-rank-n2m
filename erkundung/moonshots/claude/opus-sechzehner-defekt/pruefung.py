"""The test chain for one configuration in the universal model (report, section 7).

check(frames, K, prof) runs, in this order, and returns the name of the first test that fails
(or 'pass'):
  lambda      dim Lambda = 1 (b = 1; equivalently rank L = m + 2 and dim X_univ = m)
  dimension   dim X_univ = m
  kernels     every induced local kernel equals the prescribed one (no further local dependency)
  T3          rho_1(t), rho_2(t) independent for every place
  profile     (r_a, w_a, e_a) as in the profile, colour by colour
  T1          rank V_0 = 2m - 1 = sum of the colour ranks
  T2          V_0 together with the m + 1 classes spans E (dimension 3m)
  S1          Lemma S under (IH_m) for the subspaces of s1_subspaces
prof = (m, ((r, w, e) for the colours 0, 1, 2)).
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modell import Model, rank, echelon, lambda_space, kappa_bound, span_all

ORDER = ["lambda", "dimension", "kernels", "T3", "profile", "T1", "T2", "S1", "pass"]


def s1_subspaces(mod, lam):
    """Subspaces U' of X_univ on which Lemma S is tested, with a tag."""
    n = mod.n
    rho = mod.rho
    out = []
    seen = set()

    def add(vecs, tag):
        piv = echelon(vecs)
        key = tuple(sorted(piv.values()))
        if 0 < len(piv) < mod.m and key not in seen:
            seen.add(key)
            out.append((list(piv.values()), tag))

    for a in range(3):
        add([rho[t][a] for t in range(n)], "W_%d" % (a + 1))
        for (b, P), pl in mod.loc.items():
            if b == a:
                add([rho[t][a] for t in pl], "G_(%d,%d)" % (P, a + 1))
    for x in span_all(lam)[1:]:
        add([rho[t][i] for t in range(n) if (x >> t) & 1 for i in range(2)], "U_T")
    for k in (1, 2):
        for sub in combinations(range(n), k):
            add([rho[t][i] for t in sub for i in range(2)], "U(%s)" % ",".join(map(str, sub)))
            add([rho[t][i] for t in range(n) if t not in sub for i in range(2)],
                "U(all but %s)" % ",".join(map(str, sub)))
    # pairs of point spaces
    keys = sorted(mod.loc)
    for k1, k2 in combinations(keys, 2):
        add([rho[t][k1[0]] for t in mod.loc[k1]] + [rho[t][k2[0]] for t in mod.loc[k2]],
            "G_(%d,%d)+G_(%d,%d)" % (k1[1], k1[0] + 1, k2[1], k2[0] + 1))
    return out


def check(frames, K, prof, tests=None):
    m, colours = prof
    lam = lambda_space(frames, K)
    if len(lam) != 1:
        return "lambda", None
    mod = Model(frames, K)
    if mod.m != m:
        return "dimension", mod
    if not mod.local_kernels_exact():
        return "kernels", mod
    if not mod.injective():
        return "T3", mod
    for a in range(3):
        r, w, e, _ = mod.colour_profile(a)
        if (r, w, e) != tuple(colours[a]):
            return "profile", mod
    rv, rs, r2 = mod.t1_t2()
    if rv != 2 * m - 1 or rs != rv:
        return "T1", mod
    if r2 != 3 * m:
        return "T2", mod
    for U, tag in s1_subspaces(mod, lam):
        lhs, j = mod.s1_lhs(U)
        if lhs > 2 * j - 1 + kappa_bound(j, m):
            return "S1", mod
    return "pass", mod
