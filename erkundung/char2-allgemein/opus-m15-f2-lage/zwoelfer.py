"""Exact continuation test for the four twelve-site marked data sets of the
one-relation rest of 15.1 (opus56-moonshot-m14-m15.md, sections 6 and 7:
the three closed there by hand and the open type gamma).

The four data sets have N = 12 marked sites with w_T = dim U = 14 and
ds = w^T; M = 16 - 12 = 4 unmarked sites, W = U + <u*>.

Reduction used (derived in the report, section 5.3):
  * one ordinary colour is saturated (ds_c = r_c): every unmarked value of it
    lies in G^T_{P,c} for a marked point P of that colour;
  * the other ordinary colour has exactly one new dimension: one point P*
    with G_{P*,c} = G^T_{P*,c} + <u*>, u* outside U; coordinates u* = e_14;
  * colour 0 value = sum of the other two, point = sum of the other two.
So every unmarked site is one of finitely many candidates.  The program
enumerates P* and all 4-subsets of candidates with monotone pruning and then
applies the full conditions of a straight scheme of length 74 at m = 15:
  the ranks r and widths w of the case; point-directness in colours 1, 2;
  colour 0 has point-dimension sum r_0 + 1, every unmarked site adds a new
  dimension at its colour-0 point (the local kernel sum 4 is used up by the
  four marked groups); the site map phi has a one-dimensional kernel; V_0 is
  direct of dimension 29 and the 16 classes are independent modulo V_0; the
  colour-0 tensor relation meets at least six points.
Exact arithmetic over F_2 (bit masks).  Standard library only.
"""
import json
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRCDIR = HERE.parent / "opus56-moonshot-m14-m15"

NW = 15            # dim W
USTAR = 1 << 14    # u* = e_14
RR = None   # set per data set
WW = None


def red(B, v):
    for i in sorted(B, reverse=True):
        if v >> i & 1:
            v ^= B[i]
    return v


def add(B, v):
    v = red(B, v)
    if v:
        B[v.bit_length() - 1] = v
        return 1
    return 0


def span(vs):
    out = {0}
    for v in vs:
        out |= {x ^ v for x in out}
    return out


def ten(p, v):
    x = 0
    for j in range(3):
        if p >> j & 1:
            x ^= v << (j * NW)
    return x


def phi_vec(f, vals):
    x = 0
    for c in range(3):
        blk = c * 7 + (f[c] - 1)
        x ^= vals[c] << (blk * NW)
    return x


class State:
    """Incremental data of a partial scheme."""

    def __init__(self):
        self.G = {}                      # (c, P) -> basis dict
        self.T = [{}, {}, {}]            # tensor bases per colour
        self.Wc = [{}, {}, {}]           # right spans per colour
        self.Phi = {}                    # phi images
        self.sites = []

    def copy(self):
        s = State()
        s.G = {k: dict(v) for k, v in self.G.items()}
        s.T = [dict(b) for b in self.T]
        s.Wc = [dict(b) for b in self.Wc]
        s.Phi = dict(self.Phi)
        s.sites = list(self.sites)
        return s

    def push(self, f, vals, unmarked):
        """Add a site; return False if a monotone condition fails."""
        if unmarked:
            # new colour-0 dimension at its point (no further local kernel)
            g = self.G.setdefault((0, f[0]), {})
            if not add(g, vals[0]):
                return False
            for c in (1, 2):
                add(self.G.setdefault((c, f[c]), {}), vals[c])
        else:
            for c in range(3):
                add(self.G.setdefault((c, f[c]), {}), vals[c])
        for c in range(3):
            add(self.T[c], ten(f[c], vals[c]))
            add(self.Wc[c], vals[c])
        add(self.Phi, phi_vec(f, vals))
        self.sites.append((f, vals))
        n = len(self.sites)
        if len(self.Phi) < n - 1:
            return False
        gs = [sum(len(b) for (c, p), b in self.G.items() if c == cc) for cc in range(3)]
        rs = [len(b) for b in self.T]
        if any(rs[c] > RR[c] for c in range(3)):
            return False
        if any(len(self.Wc[c]) > WW[c] for c in range(3)):
            return False
        for c in (1, 2):
            if gs[c] != rs[c]:
                return False
        if gs[0] - rs[0] > 1 or gs[0] > RR[0] + 1:
            return False
        return True

    def final(self):
        rs = tuple(len(b) for b in self.T)
        ws = tuple(len(b) for b in self.Wc)
        if rs != RR or ws != WW:
            return 'ranks'
        gs0 = sum(len(b) for (c, p), b in self.G.items() if c == 0)
        if gs0 != RR[0] + 1:
            return 'colour0-points'
        if len(self.Phi) != len(self.sites) - 1:
            return 'phi'
        B = {}
        for c in range(3):
            for v in self.T[c].values():
                add(B, v)
        if len(B) != sum(RR):
            return 'V0-direct'
        nc = sum(add(B, ten(f[1], vals[0])) for f, vals in self.sites)
        if nc != 16:
            return 'classes'
        # colour-0 tensor relation: number of points it meets
        items = []
        for (c, p), b in self.G.items():
            if c == 0:
                for v in b.values():
                    items.append((p, v))
        vecs = [ten(p, v) for p, v in items]
        # kernel of the evaluation sum_P P (x) g_P
        Bk, tags, rel = {}, {}, []
        for i, w in enumerate(vecs):
            t = 1 << i
            while w:
                j = w.bit_length() - 1
                if j in Bk:
                    w ^= Bk[j]
                    t ^= tags[j]
                else:
                    Bk[j] = w
                    tags[j] = t
                    break
            if not w:
                rel.append(t)
        if len(rel) != 1:
            return 'colour0-relation'
        pts = {items[i][0] for i in range(len(items)) if rel[0] >> i & 1}
        if len(pts) < 6:
            return 'six-points'
        return None


def candidates(GT, sat, exc, Pstar):
    """Unmarked sites: saturated colour value in a marked G^T, excess colour
    value in G^T (+ u* at P*), colour 0 the sum."""
    marks = sorted(p for (c, p) in GT if c == sat)
    out = []
    for Ps in marks:
        for vs in sorted(span(GT[(sat, Ps)].values()) - {0}):
            for Px in range(1, 8):
                if Px == Ps:
                    continue
                pool = span(GT.get((exc, Px), {}).values())
                if Px == Pstar:
                    pool = pool | {x ^ USTAR for x in pool}
                for vx in sorted(pool - {0}):
                    v0 = vs ^ vx
                    if v0 == 0:
                        continue
                    f = [0, 0, 0]
                    v = [0, 0, 0]
                    f[sat], f[exc], f[0] = Ps, Px, Ps ^ Px
                    v[sat], v[exc], v[0] = vs, vx, v0
                    out.append((tuple(f), tuple(v)))
    return out


def test(d):
    global RR, WW
    RR, WW = tuple(d['r']), tuple(d['w'])
    fs = [tuple(f) for f in d['frames']]
    R = [tuple(v) for v in d['values']]
    N, wT, ds, wTc = d['key']
    assert N == 12 and wT == 14 and len(fs) == 12
    sat = [c for c in (1, 2) if RR[c] == ds[c]]
    exc = [c for c in (1, 2) if RR[c] == ds[c] + 1]
    assert len(sat) == 1 and len(exc) == 1, (RR, ds)
    sat, exc = sat[0], exc[0]
    assert WW[sat] == wTc[sat] and WW[exc] == wTc[exc] + 1
    base = State()
    for f, v in zip(fs, R):
        assert base.push(f, v, False)
    GT = {k: dict(b) for k, b in base.G.items()}
    print(f'case r={RR} w={WW} key={d["key"]}: saturated colour {sat},'
          f' one new dimension in colour {exc}')
    print('  marked points per colour:',
          [sorted(p for (c, p) in GT if c == cc) for cc in range(3)],
          ' tensor ranks', [len(b) for b in base.T], ' phi rank', len(base.Phi))
    stats = {}
    surv = []
    for Pstar in range(1, 8):
        cands = candidates(GT, sat, exc, Pstar)
        cnt = {'nodes': 0, 'leaves': 0}

        def walk(state, start, depth):
            if depth == 4:
                cnt['leaves'] += 1
                why = state.final()
                stats[why] = stats.get(why, 0) + 1
                if why is None:
                    surv.append((Pstar, state.sites[12:]))
                return
            for i in range(start, len(cands)):
                f, v = cands[i]
                s = state.copy()
                cnt['nodes'] += 1
                if s.push(f, v, True):
                    walk(s, i + 1, depth + 1)

        walk(base, 0, 0)
        print(f'  P* = {Pstar}: candidates {len(cands)}, nodes {cnt["nodes"]},'
              f' complete 4-sets {cnt["leaves"]}', flush=True)
    print('  final checks:', {str(k): v for k, v in sorted(stats.items(), key=lambda kv: str(kv[0]))})
    print('  survivors:', len(surv))
    return len(surv)


def main():
    total = 0
    for i in range(4):
        for d in json.loads((SRCDIR / f'survivors-{i}.json').read_text()):
            if d['key'][0] == 12:
                total += test(d)
    print('all twelve-site data sets: survivors', total)
    return 0 if total == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
