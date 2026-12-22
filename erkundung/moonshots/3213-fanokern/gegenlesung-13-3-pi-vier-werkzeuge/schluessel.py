"""theta-zwei §3 (binary branch, sigma=0, alpha=0 forced): independent, permissive
count of admissible active Omega keys (left matrix, label tuple).
Own rules, derived from the raw Fano relation with values in the kernel line K:
  * every point with collected value k enters the point sum, which must vanish;
  * the only pure K path is S (outer point) in colour cstar (f_1 = 1);
  * a representative point R that is not a packet point of the label has value k;
  * a packet point not merged with R carries a nonzero class, hence value k,
    and then its packet label has a K representative in that colour;
  * K package price: one label never has K representatives in two colours.
Everything else is left free (permissive), so the counts are upper bounds."""
from itertools import product

def keys():
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            for t0 in range(4):
                for t1 in range(4):
                    if t0 or t1:
                        yield p, q, t0, t1

def admissible(c, t, R, pts, S, cstar, Ktab):
    """pts[k] = packet point of label e_{k+1}. Returns True if some value assignment works."""
    groups = {}            # point -> labels of packets at that point (as int mask)
    for k in range(2):
        if t >> k & 1:
            groups[pts[k]] = groups.get(pts[k], 0) ^ (1 << k)
    points = sorted(set(groups) | {R})
    for w in product((0, 1), repeat=len(points)):
        for useS in ((0, 1) if c == cstar else (0,)):
            ok = True
            need = []
            tot = 0
            for P, wv in zip(points, w):
                lab = groups.get(P, 0)
                if P != R and lab == 0:
                    ok = False          # cannot happen by construction
                if P == R and lab == 0 and not wv:
                    ok = False          # R not a packet point: value k
                if P != R and lab and not wv:
                    ok = False          # unmerged packet point: nonzero class
                if P != R and lab and wv:
                    need.append(lab)    # K representative of label lab in colour c
                if wv:
                    tot ^= P
            if useS:
                if S in points:
                    ok = False          # S is collected into that point; keep strict sum below
                tot ^= S
            if not ok or tot:
                continue
            if all(Ktab.get((lab, c), False) for lab in need):
                return True
    return False

def count(pts, S, plane):
    best = None
    labels = sorted({1, 2} if pts[0] != pts[1] else {1, 2, 3})
    slots = [(lab, c) for lab in labels for c in range(3)]
    for cstar in range(3):
        for bits in product((0, 1), repeat=len(slots)):
            Ktab = {s: bool(b) for s, b in zip(slots, bits)}
            if any(sum(Ktab[(lab, c)] for c in range(3)) > 1 for lab in labels):
                continue      # K package price
            if pts[0] != pts[1] and any(Ktab[(3, c)] for c in range(3) if (3, c) in Ktab):
                continue
            n_all = n_out = 0
            for p, q, t0, t1 in keys():
                ls = (p, q, p ^ q)
                ts = (t0, t1, t0 ^ t1)
                if all(ts[c] == 0 or admissible(c, ts[c], ls[c], pts, S, cstar, Ktab) for c in range(3)):
                    n_all += 1
                    if not all(l in plane for l in ls):
                        n_out += 1
            cand = (n_all, n_out, cstar, bits)
            if n_out and (best is None or cand[:2] > best[:2]):
                best = cand
            if not n_out:
                pass
    return best

# distinct packet points P1=1, P2=2, plane L={1,2,3}, outer S=4 (GL-normalised)
res = count((1, 2), 4, {1, 2, 3})
print("distinct points: max admissible keys with an outer key =", res[0], "(outer keys", res[1], ")")
assert res[0] <= 7
# equal packet points P=1, S=2: every admissible key must lie in the plane <P,S>={1,2,3}
res = count((1, 1), 2, {1, 2, 3})
print("equal points: configurations with a key outside <P,S>:", "none" if res is None else res)
assert res is None
