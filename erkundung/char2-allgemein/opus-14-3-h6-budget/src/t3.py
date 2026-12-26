"""Masks with n = 1: UC1, UC2, UC3 and C in N with Delta_f from budget selections.

Usage: t3.py U [--all-keys] [--no-gamma] [--no-uc3] [--no-frank] [--part I/M]
  --all-keys   use all allowed keys instead of the budget selections (monotone run)
  --no-gamma   drop the test C in N (diagnostic / falsified run)
  --no-uc3     drop UC3 (diagnostic)
  --no-frank   drop the F-rank condition rank_F U_C >= 3 - u at v = 3 (diagnostic)
  --part I/M   only masks with running number = I mod M
Prints per mask the surviving patterns (k, v, dim U_C) and totals.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from budget import *
from kmc import vvis_refs, delta_vectors, rank, reduce_basis, Nb, epsN
from uc1 import AT, fcontract, subs_of, frank
from uc23 import *
from masks import capacity
from uc1 import uc1_ok
u = int(sys.argv[1]); O = 17 + u
PART = [int(x) for x in sys.argv[sys.argv.index('--part') + 1].split('/')] if '--part' in sys.argv else [0, 1]
ALLKEYS = '--all-keys' in sys.argv
NOGAMMA = '--no-gamma' in sys.argv
NOUC3 = '--no-uc3' in sys.argv
NOFRANK = '--no-frank' in sys.argv
AC = frozenset(range(64))
SUBS = {}
for UC in subs_of([1, 2, 4, 8, 16, 32]):
    SUBS.setdefault(len(UC).bit_length() - 1, []).append(UC)
PATS = [(k, v, 14 - k - 3 * v) for k in range(0, 3 + u) for v in range(3, 6) if 0 <= 14 - k - 3 * v <= 6]
def maximal(d):
    items = sorted(d.items(), key=lambda x: len(x[0]), reverse=True); out = []
    for s, need in items:
        if not any(s <= t and nt <= need for t, nt in out): out.append((s, need))
    return out
def count_act(keys):
    per = {}
    for p, q, b in keys: per.setdefault((p, q), set()).add(b)
    return sum(min(2, len(v)) for v in per.values())
def uc1_holds(UCb, UC, Dspan, Df):
    if len(UC | Dspan) < 64 and span(list(UC) + list(Dspan)) != AC: return False
    for f in range(1, 8):
        T = span(list(UC) + Df[f])
        for x in UCb:
            if any(y not in T for y in AT(fcontract(f, x))): return False
    return True
stat = Counter()
def test(Sb, keys, need, refkeys, have=frozenset()):
    out = set(have)
    D0, Df0 = delta_vectors(Sb, keys, 1)
    Ds0 = span(D0)
    for dU in sorted({p[2] for p in PATS}):
        pats = [p for p in PATS if p[2] == dU]
        for UC in SUBS[dU]:
            if all(p in out for p in pats): break
            UCb = basis_of(UC)
            if not uc1_holds(UCb, UC, Ds0, Df0): continue
            ks = list(keys)
            while True:
                if count_act(ks) < need or any(r not in ks for r in refkeys): ok = False; break
                D, Df = delta_vectors(Sb, ks, 1)
                if len(ks) < len(keys) and not uc1_holds(UCb, UC, span(D), Df): ok = False; break
                SL = solve_SL(UCb, Df)
                nk = [(p, q, b) for (p, q, b) in ks
                      if NOUC3 or uc3_ok(SL, UCb, *(lambda ns: (epsN(ns, 0, 1), epsN(ns, 1, 1)))(Nb(Sb, p, q, b)), p, q)]
                if len(nk) == len(ks): ok = NOGAMMA or gamma_span(SL, UCb) == 2; break
                ks = nk
            for (k, v, d) in pats:
                good = ok and not (v == 3 and not NOFRANK and frank(UCb) < 3 - u)
                stat[(k, v, d, good)] += 1
                if good: out.add((k, v, d))
    return out
res = Counter()
MASKNO = [-1]
for K, ds, th, ys in types(u):
    prof = profiles(u, K, ys)
    for pl, refs in refsets(u, K, ys):
        refkeys = [(l[0], l[1], a) for a, l in refs if not (0 in l or l[0] == l[1])]
        B = kernel(constraints(K, refs))
        for S in sorted(subspaces(B), key=sorted):
            if len(S) != 2 or common_normal(S): continue
            MASKNO[0] += 1
            if MASKNO[0] % PART[1] != PART[0]: continue
            t0 = time.time()
            ks = allowed(S, K); Sb = basis_of(S)
            if ALLKEYS:
                sel = [(frozenset(ks), 0)]
            else:
                sels = {}
                for pr in prof:
                    nd = O - pr[1]
                    for fs in selections(K, refs, ks, pr[0], nd):
                        sels[fs] = min(sels.get(fs, 99), nd)
                sel = maximal(sels)
            pats = set()
            if len(sel) > 1:
                uni = frozenset().union(*[x[0] for x in sel])
                if not test(Sb, sorted(uni), min(x[1] for x in sel), refkeys): sel = []
            for fs, nd in sel:
                pats |= test(Sb, sorted(fs), nd, refkeys, frozenset(pats))
                if len(pats) == len(PATS): break
            # status in the register of opus-14-3-h6-nichtbinaer: capacity filter |Omega| - 15, then UC1 with all keys
            old = capacity(ks) >= O - 15 and bool(uc1_ok(u, vvis_refs(Sb, refs, 1), *delta_vectors(Sb, ks, 1)))
            res[(th, ''.join(map(str, ds)), 'old' if old else 'new', bool(pats))] += 1
            print('mask', th, ''.join(map(str, ds)), pl, 'w=' + ','.join('%d%d' % (wval(Sb[0], c, 1), wval(Sb[0], c, 2)) for c in range(3)), 'sel', len(sel), 'old', int(old), 'pats', sorted(pats), 'sec', round(time.time() - t0, 1), file=sys.stderr, flush=True)
for k, v in sorted(res.items()): print('RES u=%d theta=%d delta=%s register=%s survive=%s masks=%d' % ((u,) + k + (v,)))
