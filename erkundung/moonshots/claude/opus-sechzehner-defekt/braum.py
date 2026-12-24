"""The space B = ker phi_{c'} cap ker phi_{c''} (report, section 5): necessary conditions, search.

Python implementation of the same search as bsuche.c, written separately; it reads the output of
tlisten.py on stdin and prints the same lines as bsuche.c.

Usage: python3 tlisten.py M | python3 braum.py [--mutation=coloop-off]

In the three one-relation profiles B has dimension 4 and contains T.  Write an element of B as
x = s T + alpha_v (s in F_2, v in F_2^3).  Each place t then has a membership functional
f_t in (F_2 + F_2^3)^*, f_t(x) = [t in x], coded as a 4-bit integer (bit 0: coefficient of s,
bits 1..3: a vector of F_2^3 paired with v):
  - T-place at the point P_i of the defect colour:  f_t = (1, eta_i + b_t P_i),
  - other place at the point P of the defect colour:  f_t = (0, sigma_t P),  sigma_t in {0, 1}.
Normalisation (a change of coordinates of B): eta of the first T-point is 0, and b_t = 0 for the
first T-place at every T-point.  sigma_t = 1 means t lies in beta_P, the set of places at (P, c)
whose right values sum to the defect value w_P.

Necessary conditions (report, section 5, Lemma B):
  (B1) in every box (a, Q), a in {c', c''}, no nonzero f_t is a coloop of the box (B|_box lies in
       the local kernel, which has no vector of weight one);
  (B2) sum over the boxes of colour a of rank{f_t : t in box} <= delta_a;
  (B3) w_P != 0 at six or seven points P of the defect colour (Lemma H): at a T-point some b_t = 1
       or some sigma = 1 there, at another point some sigma = 1 there;
  (B4) the caps of the defect colour: at most 2 + ex_c places at a point outside T, at most
       4 + ex_c at a T-point, total excess at most ex_c.
Places with f_t = 0 (sigma = 0) do not enter (B1)-(B3), and (B4) only gets stronger when places
are added.  The search therefore runs over the multisets S_1 of places with sigma = 1 only (at most
s = m + 1 - |T| of them): if no S_1 passes, no configuration exists.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modell import FRAMES, POINTS, MUTATION


def span_set(vs):
    """Span of a list of 4-bit vectors, as a 16-bit membership set."""
    sp = 1
    for v in vs:
        if not (sp >> v) & 1:
            add = 0
            x = sp
            while x:
                b = x & -x
                add |= 1 << ((b.bit_length() - 1) ^ v)
                x ^= b
            sp |= add
    return sp


def box_state(vs):
    """(rank, coloop-free) of the nonzero vectors of a box."""
    nz = [v for v in vs if v]
    r = bin(span_set(nz)).count("1").bit_length() - 1
    if MUTATION == "coloop-off":
        return r, True
    for i, v in enumerate(nz):
        if not (span_set(nz[:i] + nz[i + 1:]) >> v) & 1:
            return r, False
    return r, True


class Search:
    def __init__(self, m, deltas, exc):
        self.m = m
        self.delta = deltas
        self.ex_c = exc[0]
        self.wneed = 6
        self.nodes = self.found = self.assign_all = self.assign_pass = 0
        self.pass_b1 = self.pass_b3 = 0
        self.examples = []

    def run_tlist(self, name, cd, c1, c2, tframes):
        self.name, self.cd, self.c1, self.c2 = name, cd, c1, c2
        self.s = self.m + 1 - len(tframes)
        pts = sorted({f[cd] for f in tframes})
        assert len(pts) == 3
        cnt0 = [0] * 8
        for f in tframes:
            cnt0[f[cd]] += 1
        self.cap = [0] + [4 if P in pts else 2 for P in POINTS]
        excess0 = sum(max(0, cnt0[P] - self.cap[P]) for P in POINTS)
        if excess0 > self.ex_c:
            return
        seen = set()
        free = []
        for t, f in enumerate(tframes):
            if f[cd] in seen:
                free.append(t)
            seen.add(f[cd])
        for e2 in range(8):
            for e3 in range(8):
                eta = {pts[0]: 0, pts[1]: e2, pts[2]: e3}
                for bm in range(1 << len(free)):
                    b = [0] * len(tframes)
                    for j, t in enumerate(free):
                        b[t] = (bm >> j) & 1
                    fv = [1 | ((eta[f[cd]] ^ (f[cd] if b[t] else 0)) << 1) for t, f in enumerate(tframes)]
                    boxes = [{Q: [] for Q in POINTS}, {Q: [] for Q in POINTS}]
                    for t, f in enumerate(tframes):
                        boxes[0][f[c1]].append(fv[t])
                        boxes[1][f[c2]].append(fv[t])
                    self.assign_all += 1
                    st = [{Q: box_state(boxes[i][Q]) for Q in POINTS} for i in range(2)]
                    if any(sum(st[i][Q][0] for Q in POINTS) > self.delta[i] for i in range(2)):
                        continue
                    if any(sum(1 for Q in POINTS if not st[i][Q][1]) > self.s for i in range(2)):
                        continue
                    self.assign_pass += 1
                    self.boxes, self.st, self.fv, self.tframes = boxes, st, fv, tframes
                    self.cntc = list(cnt0)
                    self.wcnt = [0] * 8
                    for t, f in enumerate(tframes):
                        if b[t]:
                            self.wcnt[f[cd]] = 1
                    self.nw = sum(self.wcnt)
                    self.chosen = []
                    self._dfs(0, excess0)

    def _record(self):
        b1 = all(self.st[i][Q][1] for i in range(2) for Q in POINTS)
        self.pass_b1 += b1
        if self.nw < self.wneed:
            return
        self.pass_b3 += 1
        if not b1:
            return
        self.found += 1
        if len(self.examples) < 20:
            self.examples.append((self.name, self.cd, self.c1, self.c2, list(zip(self.tframes, self.fv)),
                                  [FRAMES[i] for i in self.chosen]))

    def _dfs(self, start, excess):
        self.nodes += 1
        self._record()
        depth = len(self.chosen)
        if depth == self.s:
            return
        if self.wneed - self.nw > self.s - depth:
            return
        left = self.s - depth - 1
        cd, c1, c2 = self.cd, self.c1, self.c2
        st0, st1 = self.st
        for fi in range(start, 42):
            fr = FRAMES[fi]
            P = fr[cd]
            inc = 1 if self.cntc[P] + 1 > self.cap[P] else 0
            if excess + inc > self.ex_c:
                continue
            v = P << 1
            q1, q2 = fr[c1], fr[c2]
            b1 = self.boxes[0][q1]
            b2 = self.boxes[1][q2]
            b1.append(v)
            b2.append(v)
            o1, o2 = st0[q1], st1[q2]
            st0[q1] = box_state(b1)
            st1[q2] = box_state(b2)
            if (sum(st0[Q][0] for Q in POINTS) <= self.delta[0]
                    and sum(st1[Q][0] for Q in POINTS) <= self.delta[1]
                    and sum(1 for Q in POINTS if not st0[Q][1]) <= left
                    and sum(1 for Q in POINTS if not st1[Q][1]) <= left):
                self.cntc[P] += 1
                self.wcnt[P] += 1
                if self.wcnt[P] == 1:
                    self.nw += 1
                self.chosen.append(fi)
                self._dfs(fi, excess + inc)
                self.chosen.pop()
                self.wcnt[P] -= 1
                if self.wcnt[P] == 0:
                    self.nw -= 1
                self.cntc[P] -= 1
            st0[q1], st1[q2] = o1, o2
            b1.pop()
            b2.pop()


def main():
    if MUTATION not in ("", "coloop-off"):
        sys.stderr.write("unknown mutation\n")
        return 2
    sys.stderr.write("mutation %s\n" % (MUTATION or "none"))
    tok = sys.stdin.read().split()
    m, d1, d2, e0, e1, e2 = (int(x) for x in tok[:6])
    print("m = %d: delta = (%d, %d), excess = (%d, %d, %d)" % (m, d1, d2, e0, e1, e2))
    S = Search(m, (d1, d2), (e0, e1, e2))
    pos = 6
    per_type = []
    ntl = 0
    while pos < len(tok):
        name = tok[pos]
        cd, c1, c2, nt = (int(x) for x in tok[pos + 1:pos + 5])
        tframes = [FRAMES[int(x)] for x in tok[pos + 5:pos + 5 + nt]]
        pos += 5 + nt
        if not per_type or per_type[-1][0] != name:
            per_type.append([name, 0, 0, 0])
        n0, f0 = S.nodes, S.found
        S.run_tlist(name, cd, c1, c2, tframes)
        ntl += 1
        per_type[-1][1] += 1
        per_type[-1][2] += S.nodes - n0
        per_type[-1][3] += S.found - f0
    for name, tl, nodes, found in per_type:
        print("   type %-9s T-lists %6d, search nodes %10d, survivors %d" % (name, tl, nodes, found))
    print("   T-lists %d, T-assignments %d, after the T-only test %d, search nodes %d"
          % (ntl, S.assign_all, S.assign_pass, S.nodes))
    print("   nodes with (B1) %d, nodes with (B3) %d, survivors %d" % (S.pass_b1, S.pass_b3, S.found))
    for name, cd, c1, c2, tl, s1 in S.examples:
        print("   survivor: %s cd=%d roles=%d,%d T=%s  S1=%s" % (
            name, cd + 1, c1 + 1, c2 + 1, " ".join("%d%d%d/%x" % (f + (v,)) for f, v in tl),
            " ".join("%d%d%d" % f for f in s1)))
    print("SOME CONFIGURATION SURVIVES" if S.found else "no space B exists")
    return 0


if __name__ == "__main__":
    sys.exit(main())
