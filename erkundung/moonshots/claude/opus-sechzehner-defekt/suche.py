"""The enumeration for the three one-relation profiles (report, section 7; used there for m = 13).

Usage: python3 suche.py M   (M in 13, 14, 15).

A configuration consists of
  - the relation T: a type F from the list of opus-sechzehner-keimpaare/typen.py with |F| <= m - 2
    and a colour with exactly three points (the defect colour c), with twin multiplicities;
  - the other places S, s = m + 1 - |T| >= 3 of them, with arbitrary frames;
  - local kernels: in the defect colour exactly the three T-groups; in the two other colours
    subspaces K_{P,a} containing the T-group, without vectors of weight one, of dimension
    k_P <= floor(n_P / 2), with sum delta_a, passing the local (T2) test (lokal.py).
Frame filters (report, sections 3 and 4): in the defect colour at most 2 + ex_c places at a point
outside T and at most 4 + ex_c at a point of T, with total excess at most ex_c, and at least three
points outside T occupied; in the other colours at most ex_a points with an odd number of places.
Every configuration that survives the filters runs through pruefung.check.

Printed: per profile the number of type choices, of frame configurations before and after the
filters, of kernel choices, and how many configurations end at which test of the chain.
"""
import os
import sys
import time
from itertools import combinations_with_replacement, product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "..", "opus-sechzehner-keimpaare"))
from modell import FRAMES, POINTS, local_places
from lokal import local_options, local_independent
from pruefung import check, ORDER
from tlisten import PROFILES, deltas_and_excess
import typen


def members(mask):
    return [i for i in range(42) if (mask >> i) & 1]


def type_choices(m, reps):
    """(rep, frames, defect colour cd, (c1, c2)): roles of the profile colours."""
    out = []
    for rep in reps:
        fr = [FRAMES[i] for i in members(rep)]
        if len(fr) > m - 2:
            continue
        for cd in range(3):
            if len({f[cd] for f in fr}) != 3:
                continue
            o = [a for a in range(3) if a != cd]
            for c1, c2 in ((o[0], o[1]), (o[1], o[0])):
                out.append((rep, fr, cd, (c1, c2)))
    return out


def s_multisets(m, tframes, cd, roles, deltas, exc):
    """Frame multisets for S (indices into FRAMES, nondecreasing) passing the frame filters."""
    s = m + 1 - len(tframes)
    ex_c = exc[0]
    tpts = {f[cd] for f in tframes}
    cnt = [[0] * 8 for _ in range(3)]
    for f in tframes:
        for a in range(3):
            cnt[a][f[a]] += 1
    # colour cd: caps
    cap = [0] * 8
    for P in POINTS:
        cap[P] = 4 + ex_c if P in tpts else 2 + ex_c
    if any(cnt[cd][P] > cap[P] for P in POINTS):
        return
    excess0 = sum(max(0, cnt[cd][P] - (4 if P in tpts else 2)) for P in POINTS)
    if excess0 > ex_c:
        return
    chosen = []

    def rec(start, left, excess):
        if left == 0:
            occ = sum(1 for P in POINTS if P not in tpts and cnt[cd][P] > 0)
            if occ < 3:
                return
            for idx, a in enumerate(roles):
                odd = sum(1 for P in POINTS if cnt[a][P] % 2)
                if odd > exc[idx + 1]:
                    return
            yield list(chosen)
            return
        for i in range(start, 42):
            f = FRAMES[i]
            P = f[cd]
            if cnt[cd][P] + 1 > cap[P]:
                continue
            lim = 4 if P in tpts else 2
            inc = 1 if cnt[cd][P] + 1 > lim else 0
            if excess + inc > ex_c:
                continue
            for a in range(3):
                cnt[a][f[a]] += 1
            chosen.append(i)
            yield from rec(i, left - 1, excess + inc)
            chosen.pop()
            for a in range(3):
                cnt[a][f[a]] -= 1

    yield from rec(0, s, excess0)


def kernel_choices(frames, tmask, a, delta):
    """All choices of local kernels in colour a (lists of (key, basis)) with total dimension delta."""
    loc = local_places(frames)
    pts = []
    for P in POINTS:
        pl = loc.get((a, P), [])
        if not pl:
            continue
        tau = sum(1 << t for t in pl if (tmask >> t) & 1)
        opts = {}
        for k in range(0, len(pl) // 2 + 1):
            o = local_options(frames, a, P, pl, tau, k)
            if o:
                opts[k] = o
        if not opts:
            return []
        pts.append((P, opts))
    res = []

    def rec(i, left, acc):
        if i == len(pts):
            if left == 0:
                res.append(list(acc))
            return
        P, opts = pts[i]
        for k, olist in opts.items():
            if k > left:
                continue
            for o in olist:
                acc.append(((a, P), o))
                rec(i + 1, left - k, acc)
                acc.pop()

    rec(0, delta, [])
    return res


def run(m):
    prof = PROFILES[m]
    deltas, exc = deltas_and_excess(m, prof)
    print("m = %d: profile (r, w, e) = %s, delta = %s, excess = %s" % (m, prof, deltas, exc))
    reps, orbit = typen.enumerate_types()
    names = typen.type_names(reps)
    choices = type_choices(m, reps)
    print("   type choices (type, defect colour, order of the other two colours): %d over %d types"
          % (len(choices), len({c[0] for c in choices})))
    stats = {k: 0 for k in ORDER}
    nconf = 0
    nframe = 0
    nlocal_c = 0
    survivors = []
    per_type = {}
    for rep, tfr, cd, (c1, c2) in choices:
        colours_prof = [None] * 3
        colours_prof[cd] = prof[0]
        colours_prof[c1] = prof[1]
        colours_prof[c2] = prof[2]
        key_t = names[rep]
        for extra in range(0, m - 2 - len(tfr) + 1):
            for tw in combinations_with_replacement(range(len(tfr)), extra):
                tframes = list(tfr) + [tfr[i] for i in tw]
                # T-groups must be at exactly three points of cd (unchanged by twins)
                for S in s_multisets(m, tframes, cd, (c1, c2), deltas, exc):
                    nframe += 1
                    frames = tframes + [FRAMES[i] for i in S]
                    tmask = (1 << len(tframes)) - 1
                    loc = local_places(frames)
                    Kc = {}
                    ok = True
                    for P in POINTS:
                        pl = loc.get((cd, P), [])
                        tau = sum(1 << t for t in pl if (tmask >> t) & 1)
                        Kc[(cd, P)] = [tau] if tau else []
                        if pl and not local_independent(frames, cd, P, pl, Kc[(cd, P)]):
                            ok = False
                    if not ok:
                        continue
                    nlocal_c += 1
                    k1 = kernel_choices(frames, tmask, c1, deltas[1])
                    if not k1:
                        continue
                    k2 = kernel_choices(frames, tmask, c2, deltas[2])
                    for ch1, ch2 in product(k1, k2):
                        K = dict(Kc)
                        for key, o in ch1 + ch2:
                            K[key] = o
                        nconf += 1
                        res, mod = check(frames, K, (m, colours_prof))
                        stats[res] += 1
                        per_type.setdefault(key_t, {}).setdefault(res, 0)
                        per_type[key_t][res] += 1
                        if res == "pass":
                            survivors.append((key_t, cd, (c1, c2), frames, K))
    print("   frame configurations after the frame filters: %d, after the local test in the defect colour: %d"
          % (nframe, nlocal_c))
    print("   configurations with local kernels: %d" % nconf)
    for k in ORDER:
        print("      ended at %-9s %d" % (k, stats[k]))
    for key_t in sorted(per_type):
        print("   type %-9s %s" % (key_t, " ".join("%s:%d" % (k, per_type[key_t][k]) for k in ORDER if k in per_type[key_t])))
    print("   surviving configurations: %d" % len(survivors))
    for sv in survivors[:5]:
        print("      ", sv[0], "defect colour", sv[1] + 1, "frames", " ".join("%d%d%d" % f for f in sv[3]))
    return len(survivors)


def main():
    m = int(sys.argv[1])
    t0 = time.time()
    n = run(m)
    print("no configuration survives" if n == 0 else "SOME CONFIGURATION SURVIVES")
    sys.stderr.write("time %.1f s\n" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
