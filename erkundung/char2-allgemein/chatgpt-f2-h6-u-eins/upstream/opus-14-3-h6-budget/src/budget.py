"""Budget rows (colour widths) joined with the weighted-keil masks of the non-binary H6.

For a label type K, a reference placement and a mask S (allowed keys), and for
every budget profile of the row generator (gen.py logic: Lemma S, (Q), Sigma w >= 14,
transversal kernels Q_c), test whether enough active Omega fit:

  * per colour c and non-zero local class lambda in D/K_c a set of simple point
    places of size <= cap_c(lambda): 1 if transversal (a not in Q_c), else
    2, 3, 7 for gap beta_c - w_c = 0, 1, >= 2 (H6 section 1);
  * every reference occupies its points in its visible colours;
  * every active Omega sits at an allowed key (p, q; b) of the mask, its points
    lie in the place sets of its local classes; at most two actives per left
    matrix (independent defect bits);
  * the number of actives must reach |Omega| - kappa0max, where kappa0max is the
    Griesmer bound with Delta = 11 + rho', rho' <= sum floor(gap_c / 2).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, product
from sol import *
from masks import allowed, common_normal, subspaces, basis_of, span

def fS(j):  # Lemma S
    if j == 0: return 0
    return {12: 22, 13: 24, 14: 27}.get(j, 2 * j - 1)

def griesmer(b): return sum((9 + (1 << j) - 1) >> j for j in range(b))

def kappa_max(rho, O):
    D = 11 + rho
    return max(k for k in range(O + 1) if k <= D or griesmer(k - D) <= k)

def options(B, K, O, u, j):
    dc = 2 - dim(K)
    for w in range(1, min(B, 14) + 1):
        if B > fS(w): continue
        for t in range(dc + 1):
            if w + t > 14 or 3 * (w + t) - B + u + j < O: continue
            for Q in SP:
                if not K <= Q: continue
                rg = 2 - dim(Q)
                if (t == 0 and rg != 0) or (t > 0 and not (t <= rg <= dc)): continue
                yield (w, t, Q)

def classes(Kc):
    """non-zero local classes of D/K_c, as representatives"""
    return sorted({coset(Kc, a) for a in (1, 2, 3) if a not in Kc})

def colour_cap(Kc, Q, gap):
    out = {}
    for lam in classes(Kc):
        out[lam] = 1 if lam not in Q else 2 if gap == 0 else 3 if gap == 1 else 7
    return tuple(sorted(out.items()))

def profiles(u, K, ys, rho_from_gap=True):
    """set of (caps, kappa0max, rows) ; caps = tuple over colours of ((lam, cap), ...)"""
    O = 17 + u
    js = tuple(sum(a in K[c] for a in ys) for c in range(3))
    opts = {(c, B): list(options(B, K[c], O, u, js[c])) for c in range(3) for B in range(1, 25)}
    prof = {}
    for B0 in range(1, 24):
        for B1 in range(1, 25 - B0):
            B = (B0, B1, 25 - B0 - B1)
            if min(B) <= 0: continue
            ol = [opts[c, B[c]] for c in range(3)]
            if any(not l for l in ol): continue
            for V in product(*ol):
                if sum(v[0] for v in V) < 14: continue
                gaps = [B[c] - V[c][0] for c in range(3)]
                caps = tuple(colour_cap(K[c], V[c][2], gaps[c]) for c in range(3))
                rho = sum(g // 2 for g in gaps) if rho_from_gap else 0
                key = (caps, kappa_max(rho, O))
                prof[key] = prof.get(key, 0) + 1
    return prof

def max_active(K, refs, keys, caps, need):
    """True if some choice of place sets admits >= need actives (refs included)."""
    capd = [dict(c) for c in caps]
    lam = lambda c, a: coset(K[c], a)
    forced = {}
    omega_refs = []
    for (a, l) in refs:
        if 0 in l or l[0] == l[1]:  # Y reference: visible colours only
            for c in range(3):
                if l[c]: forced.setdefault((c, lam(c, a)), set()).add(l[c])
        else:
            omega_refs.append((l[0], l[1], a))
            for c in range(3):
                if a not in K[c]: forced.setdefault((c, lam(c, a)), set()).add(l[c])
    for (c, lm), pts in forced.items():
        if len(pts) > capd[c][lm]: return False
    keyset = set(keys)
    if any(k not in keyset for k in omega_refs): raise AssertionError('reference key not allowed')
    relevant = {}
    for (p, q, b) in keys:
        l = (p, q, p ^ q)
        for c in range(3):
            if b not in K[c]: relevant.setdefault((c, lam(c, b)), set()).add(l[c])
    cons = []
    for c in range(3):
        for lm, cp in capd[c].items():
            if cp >= 7: continue
            f = forced.get((c, lm), set())
            avail = sorted(relevant.get((c, lm), set()) - f)
            r = max(0, min(cp - len(f), len(avail)))
            cons.append(((c, lm), f, avail, r))
    choices = [[frozenset(f) | frozenset(x) for x in combinations(av, r)] for (_, f, av, r) in cons]
    names = [x[0] for x in cons]
    for ch in product(*choices):
        place = dict(zip(names, ch))
        per = {}
        for (p, q, b) in keys:
            l = (p, q, p ^ q); ok = True
            for c in range(3):
                if b in K[c]: continue
                s = place.get((c, lam(c, b)))
                if s is not None and l[c] not in s: ok = False; break
            if ok: per.setdefault((p, q), set()).add(b)
        tot = sum(min(2, len(v)) for v in per.values())
        if tot >= need: return True
    return False

def selections(K, refs, keys, caps, need):
    """Yield the distinct sets of usable keys (one per choice of place sets)
    that admit at least `need` actives; references included."""
    capd = [dict(c) for c in caps]
    lam = lambda c, a: coset(K[c], a)
    forced = {}
    for (a, l) in refs:
        if 0 in l or l[0] == l[1]:
            for c in range(3):
                if l[c]: forced.setdefault((c, lam(c, a)), set()).add(l[c])
        else:
            for c in range(3):
                if a not in K[c]: forced.setdefault((c, lam(c, a)), set()).add(l[c])
    for (c, lm), pts in forced.items():
        if len(pts) > capd[c][lm]: return
    relevant = {}
    for (p, q, b) in keys:
        l = (p, q, p ^ q)
        for c in range(3):
            if b not in K[c]: relevant.setdefault((c, lam(c, b)), set()).add(l[c])
    cons = []
    for c in range(3):
        for lm, cp in capd[c].items():
            if cp >= 7: continue
            f = forced.get((c, lm), set())
            avail = sorted(relevant.get((c, lm), set()) - f)
            r = max(0, min(cp - len(f), len(avail)))
            cons.append(((c, lm), f, avail, r))
    choices = [[frozenset(f) | frozenset(x) for x in combinations(av, r)] for (_, f, av, r) in cons]
    names = [x[0] for x in cons]
    seen = set()
    for ch in product(*choices):
        place = dict(zip(names, ch))
        use = []
        per = {}
        for (p, q, b) in keys:
            l = (p, q, p ^ q); ok = True
            for c in range(3):
                if b in K[c]: continue
                s = place.get((c, lam(c, b)))
                if s is not None and l[c] not in s: ok = False; break
            if ok:
                use.append((p, q, b)); per.setdefault((p, q), set()).add(b)
        if sum(min(2, len(v)) for v in per.values()) < need: continue
        fs = frozenset(use)
        if fs in seen: continue
        seen.add(fs)
        yield fs
