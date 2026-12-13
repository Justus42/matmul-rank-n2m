#!/usr/bin/env python3
"""Independent re-implementation of the necessary combinatorial model of
section 5.2 (A10, two simple special lines, global Z7 exclusion).

Model (as read from section 5.2 only):
  * parameters M (active sites), H (high groups), p (pair groups) with
    9<=M<=11, 5<=H<=9, 0<=p<=min(M//2, 19-2H),
    3H <= a=3M-2p <= 4H,  19 <= 2H+p+3(11-M)                      (B)
  * H high points; n4=a-3H of degree 4, n3=4H-a of degree 3.
  * every active site is a 2- or 3-subset of high points ("high set");
    2p low sites (2-sets), M-2p sites with 3-sets.
  * raw groups: each raw group is one set, multiplicity 1 (simple) or 2
    (double, at most one); degrees are counted with multiplicity.
  * packing: every pair of high points lies in at most one raw group.
  * at a high point of degree 3 the three sites get equal f-class;
    every class has size <= M-6 (checked during generation).
  * the 2p low sites need a perfect matching: partners on different raw
    groups with disjoint high sets; partners get equal f-class; the class
    bound M-6 must still hold.
Nothing else is imposed.

Usage: python3 a10-zwei-sondergeraden-modell.py [--ohne-filter]
"""
import itertools
import sys
import time


def profiles():
    out = []
    for M in (9, 10, 11):
        for H in range(5, 10):
            for p in range(0, min(M // 2, 19 - 2 * H) + 1):
                a = 3 * M - 2 * p
                if 3 * H <= a <= 4 * H and 19 <= 2 * H + p + 3 * (11 - M):
                    out.append((M, H, p))
    return out


class UF:
    def __init__(self, n):
        self.par = list(range(n))
        self.sz = [1] * n

    def find(self, x):
        while self.par[x] != x:
            x = self.par[x]
        return x

    def union(self, a, b, log):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.sz[a] < self.sz[b]:
            a, b = b, a
        self.par[b] = a
        self.sz[a] += self.sz[b]
        log.append(b)

    def undo(self, log, upto):
        while len(log) > upto:
            b = log.pop()
            a = self.par[b]
            self.sz[a] -= self.sz[b]
            self.par[b] = b


def solve_profile(M, H, p, dbl, bound=None):
    """dbl in (None, 2, 3): size of the doubly occupied set.
    Yields (blocks, mult) for every labelled pattern (degree-4 points are
    0..n4-1) that passes the 3-class filter, with flag matching_ok."""
    a = 3 * M - 2 * p
    n4 = a - 3 * H
    deg = [4] * n4 + [3] * (H - n4)
    if bound is None:
        bound = M - 6
    n_hi_sites = M - 2 * p
    n_lo_sites = 2 * p
    if dbl == 3:
        if n_hi_sites < 2:
            return
        c3, c2 = n_hi_sites - 2, n_lo_sites
    elif dbl == 2:
        if n_lo_sites < 2:
            return
        c3, c2 = n_hi_sites, n_lo_sites - 2
    else:
        c3, c2 = n_hi_sites, n_lo_sites
    pts = range(H)
    all_blocks = sorted([tuple(b) for k in (2, 3) for b in itertools.combinations(pts, k)])
    dbl_choices = [None] if dbl is None else [b for b in all_blocks if len(b) == dbl]

    for D in dbl_choices:
        # sites: list of (block_index_in_solution)
        rem = list(deg)
        used = set()
        blocks = []  # list of (block, mult)
        site_of = []  # site -> raw group index
        point_sites = [[] for _ in pts]
        uf = UF(M)
        log = []

        def add_block(b, m):
            g = len(blocks)
            blocks.append((b, m))
            new_sites = []
            for _ in range(m):
                s = len(site_of)
                site_of.append(g)
                new_sites.append(s)
            for x in b:
                rem[x] -= m
                point_sites[x].extend(new_sites)
            for e in itertools.combinations(b, 2):
                used.add(e)

        def remove_block():
            b, m = blocks.pop()
            for _ in range(m):
                site_of.pop()
            for x in b:
                rem[x] += m
                del point_sites[x][-m:]
            for e in itertools.combinations(b, 2):
                used.discard(e)

        def close_points(b, mark):
            # union sites at degree-3 points that became full
            ok = True
            for x in b:
                if rem[x] == 0 and deg[x] == 3:
                    s = point_sites[x]
                    uf.union(s[0], s[1], log)
                    uf.union(s[0], s[2], log)
            for x in b:
                if uf.sz[uf.find(point_sites[x][0])] > bound:
                    ok = False
            return ok

        if D is not None:
            if any(deg[x] < 2 for x in D):
                continue
            add_block(D, 2)
            if not close_points(D, 0):
                uf.undo(log, 0)
                remove_block()
                continue

        def rec(n3, n2, last):
            v = next((x for x in pts if rem[x] > 0), None)
            if v is None:
                if n3 == 0 and n2 == 0:
                    yield matching_ok()
                return
            if rem[v] > 0 and n3 == 0 and n2 == 0:
                return
            for b in all_blocks:
                if b[0] != v or b <= last:
                    continue
                k = len(b)
                if k == 3 and n3 == 0:
                    continue
                if k == 2 and n2 == 0:
                    continue
                if any(rem[x] < 1 for x in b):
                    continue
                if any(e in used for e in itertools.combinations(b, 2)):
                    continue
                mark = len(log)
                add_block(b, 1)
                if close_points(b, mark):
                    yield from rec(n3 - (k == 3), n2 - (k == 2), b)
                uf.undo(log, mark)
                remove_block()

        def matching_ok():
            low = [s for s in range(M) if len(blocks[site_of[s]][0]) == 2]
            assert len(low) == 2 * p

            def mrec(rest):
                if not rest:
                    return True
                s = rest[0]
                bs = set(blocks[site_of[s]][0])
                for t in rest[1:]:
                    if site_of[t] == site_of[s]:
                        continue
                    if bs & set(blocks[site_of[t]][0]):
                        continue
                    mark = len(log)
                    uf.union(s, t, log)
                    good = uf.sz[uf.find(s)] <= bound
                    if good and mrec([x for x in rest if x not in (s, t)]):
                        uf.undo(log, mark)
                        return True
                    uf.undo(log, mark)
                return False

            return (tuple(blocks), mrec(low))

        lastinit = ()
        for res in rec(c3, c2, lastinit):
            yield res
        uf.undo(log, 0)
        if D is not None:
            remove_block()


def canon(blocks, H, deg):
    """Canonical form under point permutations preserving degree."""
    groups = {}
    for x in range(H):
        groups.setdefault(deg[x], []).append(x)
    keys = sorted(groups)
    best = None
    for perms in itertools.product(*[itertools.permutations(groups[k]) for k in keys]):
        mp = {}
        for k, pr in zip(keys, perms):
            for src, dst in zip(groups[k], pr):
                mp[src] = dst
        form = tuple(sorted((tuple(sorted(mp[x] for x in b)), m) for b, m in blocks))
        if best is None or form < best:
            best = form
    return best


def main_unfiltered():
    """Labelled pattern counts without the class bound (diagnostics)."""
    t0 = time.time()
    for (M, H, p) in profiles():
        for dbl in (None, 3, 2):
            n = sum(1 for _ in solve_profile(M, H, p, dbl, bound=99))
            print(f"M={M} H={H} p={p} double={dbl}: unfiltered labelled={n}", flush=True)
    print(f"time {time.time()-t0:.1f}s")


def main():
    if "--ohne-filter" in sys.argv:
        return main_unfiltered()
    t0 = time.time()
    rows = []
    for (M, H, p) in profiles():
        a = 3 * M - 2 * p
        n4 = a - 3 * H
        deg = [4] * n4 + [3] * (H - n4)
        for dbl in (None, 3, 2):
            lab = 0
            surv_lab = 0
            iso = set()
            iso_surv = set()
            for blocks, ok in solve_profile(M, H, p, dbl):
                lab += 1
                c = canon(blocks, H, deg)
                iso.add(c)
                if ok:
                    surv_lab += 1
                    iso_surv.add(c)
            rows.append((M, H, p, a, n4, H - n4, dbl, lab, len(iso), surv_lab, len(iso_surv)))
            print(f"M={M} H={H} p={p} a={a} deg4={n4} deg3={H-n4} double={dbl}: "
                  f"after3filter labelled={lab} iso={len(iso)} survivors labelled={surv_lab} iso={len(iso_surv)}",
                  flush=True)
            if iso_surv:
                for c in sorted(iso_surv):
                    print("   SURVIVOR", c, flush=True)
    print(f"profiles (M,H,p) satisfying (B): {len(profiles())}")
    print(f"time {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
