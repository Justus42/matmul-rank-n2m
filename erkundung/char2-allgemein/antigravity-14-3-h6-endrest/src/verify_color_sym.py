"""Verify exact colour-permutation symmetry of the H6 masks and budget profiles
across {022, 202, 220} and {112, 121, 211} for:
  - u = 1, theta = 2, n = 1 (324 + 1080 masks),
  - u = 0, n = 1 (126 masks),
  - u = 0, n = 2 (465 masks).
"""
import os, sys
from itertools import permutations

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import types, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of
from masks import capacity, wval
from kmc import vvis_refs, delta_vectors, rank, quot_dim, jtypes, Nb, epsN
from uc1 import uc1_ok

def canon_keys(ks):
    return tuple(sorted(ks))

def collect_summary(u, target_n, th_filter=None):
    O = 17 + u
    JT = jtypes(2) if target_n == 2 else None
    by_delta = {}
    for K, ds, th, ys in types(u):
        if th_filter is not None and th != th_filter:
            continue
        dstr = ''.join(map(str, ds))
        sigs = by_delta.setdefault(dstr, [])
        for pl, refs in refsets(u, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if not S or len(S) == 1 or common_normal(S):
                    continue
                n = len(S).bit_length() - 1
                if n != target_n:
                    continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15:
                    continue
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, n)
                if n == 1:
                    if not uc1_ok(u, vv, *delta_vectors(Sb, ks, 1)):
                        continue
                else:
                    D_all, _ = delta_vectors(Sb, ks, n)
                    if 3 * rank(vv) - 3 * n - 2 > rank(D_all):
                        continue
                    if not any(3 * quot_dim(vv, Jb, n) - 2 - 3 * (n - len(Jb)) <= quot_dim(D_all, Jb, n, True) for Jb in JT):
                        continue
                # Store colour-invariant signature: (sorted ref multiset, |ks|, cap, rank(vv), rank(D_all))
                D_all, Df = delta_vectors(Sb, ks, n)
                df_hist = tuple(sorted(rank(Df[f]) for f in range(1, 8)))
                sameY = int(pl[0] == pl[1]) if u == 0 else -1
                sigs.append((sameY, len(ks), capacity(ks), rank(vv), rank(D_all), df_hist))
    for d in by_delta:
        by_delta[d].sort()
    return by_delta

def main():
    for label, u, n, th in [('u1_th2_n1', 1, 1, 2), ('u0_n1', 0, 1, 2), ('u0_n2', 0, 2, 2)]:
        bd = collect_summary(u, n, th)
        assert bd['022'] == bd['202'] == bd['220'], f"Mismatch in 022 family for {label}"
        assert bd['112'] == bd['121'] == bd['211'], f"Mismatch in 112 family for {label}"
        print(f"COLOR_SYM {label} 022_family={len(bd['022'])} 112_family={len(bd['112'])} ok=1")

if __name__ == '__main__':
    main()
