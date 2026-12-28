# Independent re-implementation of the tests of quot.cpp (report opus-14-3-h6-gleichheit).
# Tensors in A (x) Qbar are tuples (z0, z1, z2): z_i is the Qbar-coordinate belonging to the i-th
# coordinate of A.  Spans are computed as explicit sets of elements, (L) is solved by trying every
# pair (x, y) in Qbar^2, and (LS) counts the elements of phi(V) lying in (A (x) Q')^3.
#
#   verify.py surv D FILE      check every "SURV" line of a quot.cpp output: report whether the
#                              listed Y shape and rights satisfy (BR), independence and (LS)
#   verify.py dump D FILE K    recompute the per-shape counts of a "dump" output of quot.cpp for
#                              every K-th shape and compare
import sys

F = {j: 2 * j - 1 for j in range(1, 12)}
F.update({12: 22, 13: 24, 14: 27})


def ten(P, x):
    return tuple(x if (P >> i) & 1 else 0 for i in range(3))


def add(u, v):
    if isinstance(u[0], tuple):
        return tuple(add(a, b) for a, b in zip(u, v))
    return tuple(a ^ b for a, b in zip(u, v))


ZERO3 = (0, 0, 0)


def closure(vecs, zero):
    s = {zero}
    for v in vecs:
        if v not in s:
            s |= {add(w, v) for w in s}
    return s


def log2(n):
    k = 0
    while (1 << k) < n:
        k += 1
    assert (1 << k) == n
    return k


def subspaces(d):
    out = []
    for m in range(1 << (1 << d)):
        if not m & 1:
            continue
        el = [x for x in range(1 << d) if (m >> x) & 1]
        if all(((m >> (a ^ b)) & 1) for a in el for b in el):
            out.append(set(el))
    return out


class Setup:
    def __init__(self, d, masks):
        self.d = d
        self.j = 14 - d
        self.nq = 1 << d
        self.slots = [[x for x in range(self.nq) if (m >> x) & 1] for m in masks]
        self.phiBc = []
        for c in range(3):
            gens = [ten(P, x) for P in range(1, 8) for x in self.slots[c * 7 + P - 1]]
            self.phiBc.append(closure(gens, ZERO3))
        gens = [ten(P, x) for c in range(3) for P in range(1, 8) for x in self.slots[c * 7 + P - 1]]
        self.phiE = closure(gens, ZERO3)
        self.tdim = 3 * d - log2(len(self.phiE))
        vgens = []
        for c in range(3):
            for P in range(1, 8):
                for x in self.slots[c * 7 + P - 1]:
                    t = [ZERO3, ZERO3, ZERO3]
                    t[c] = ten(P, x)
                    vgens.append(tuple(t))
        self.vB = vgens
        self.dimB = log2(len(closure(vgens, (ZERO3,) * 3)))
        self.subs = subspaces(d)

    # Y with null colour n at point P and rights (a, b): colour parts and psi (table of OST section 4.2)
    @staticmethod
    def ycols(P, n, a, b):
        if n == 2:
            return (ten(P, a), ten(P, b), ZERO3), ten(P, a ^ b)
        if n == 0:
            return (ZERO3, ten(P, b), ten(P, a ^ b)), ten(P, a ^ b)
        return (ten(P, a), ZERO3, ten(P, a ^ b)), ZERO3

    def br(self, Y):
        return self.brdim(Y) == self.tdim

    def brdim(self, Y):
        # dimension of the span of all ebar modulo phi_E(B^E)
        (c1, s1), (c2, s2) = Y
        span = set(self.phiE)
        full = 1 << (3 * self.d)
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                ell = (p, q, p ^ q)
                for t in (1, 2, 3):
                    t1, t2 = t & 1, (t >> 1) & 1
                    for x in range(self.nq):
                        for y in range(self.nq):
                            v = (x, y, x ^ y)
                            ok = True
                            for c in range(3):
                                w = ten(ell[c], v[c])
                                if t1:
                                    w = add(w, c1[c])
                                if t2:
                                    w = add(w, c2[c])
                                if w not in self.phiBc[c]:
                                    ok = False
                                    break
                            if not ok:
                                continue
                            e = ten(q, x ^ y)
                            if t1:
                                e = add(e, s1)
                            if t2:
                                e = add(e, s2)
                            if e not in span:
                                span |= {add(w, e) for w in span}
                                if len(span) == full:
                                    return self.tdim
        return log2(len(span)) - log2(len(self.phiE))

    def phiV(self, Y):
        (c1, _), (c2, _) = Y
        return closure(self.vB + [c1, c2], (ZERO3,) * 3)

    def ind(self, Y):
        return log2(len(self.phiV(Y))) == self.dimB + 2

    def ls(self, Y):
        pv = self.phiV(Y)
        dv = log2(len(pv))
        if dv > F[14] - F[self.j]:
            return False
        for Qp in self.subs:
            k = log2(len(Qp))
            if k == 0:
                continue
            inside = sum(1 for v in pv if all(z in Qp for col in v for z in col))
            if log2(inside) > F[self.j + k] - F[self.j]:
                return False
        return True


def glmaps(n):
    out = []
    for m in range(1 << (n * n)):
        cols = [(m >> (i * n)) & ((1 << n) - 1) for i in range(n)]
        img = [0] * (1 << n)
        for x in range(1 << n):
            r = 0
            for i in range(n):
                if (x >> i) & 1:
                    r ^= cols[i]
            img[x] = r
        if len(set(img)) == 1 << n:
            out.append(img)
    return out


_GL = {}


def canon(d, cfg):
    if d not in _GL:
        _GL[d] = (glmaps(3), glmaps(d))
    ga, gq = _GL[d]
    masks = [int(x) for x in cfg.split(',')]
    best = None
    for a in ga:
        for q in gq:
            img = [0] * 21
            for c in range(3):
                for P in range(1, 8):
                    m = masks[c * 7 + P - 1]
                    mm = 0
                    for x in range(1 << d):
                        if (m >> x) & 1:
                            mm |= 1 << q[x]
                    img[c * 7 + a[P] - 1] = mm
            t = tuple(img)
            if best is None or t < best:
                best = t
    return best


def parse_y(s):
    # (P1,n0,a3,b3)
    s = s.strip('()')
    P, n, a, b = s.split(',')
    return int(P[1:]), int(n[1:]), int(a[1:]), int(b[1:])


def main():
    mode, d, fn = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    if mode == 'surv':
        n = nbr = nind = nls = 0
        seen = set()
        for line in open(fn):
            if not line.startswith('SURV'):
                continue
            f = dict(x.split('=', 1) for x in line.split()[1:])
            if f['cfg'] in seen:
                continue
            seen.add(f['cfg'])
            st = Setup(d, [int(x) for x in f['cfg'].split(',')])
            y1, y2 = parse_y(f['Y1']), parse_y(f['Y2'])
            Y = (Setup.ycols(*y1), Setup.ycols(*y2))
            assert st.tdim == int(f['tdim'])
            n += 1
            bd = st.brdim(Y)
            print('cfg %s span %d of %d' % (f['cfg'], bd, st.tdim))
            nbr += bd == st.tdim
            nind += st.ind(Y)
            nls += st.ls(Y)
        print('surv lines %d br %d ind %d ls %d' % (n, nbr, nind, nls))
    elif mode == 'dump':
        stride = int(sys.argv[4])
        st = None
        idx = 0
        checked = bad = 0
        for line in open(fn):
            if line.startswith('REP'):
                st = Setup(d, [int(x) for x in line.split('cfg=')[1].split(',')])
            elif line.startswith('SHAPE'):
                w = line.split()
                P1, n1, P2, n2 = map(int, w[1:5])
                cnt = {k: int(v) for k, v in (x.split('=') for x in w[5:])}
                if idx % stride == 0 or any(cnt.values()):
                    cbr = cind = call = 0
                    for a1 in range(st.nq):
                        for b1 in range(st.nq):
                            for a2 in range(st.nq):
                                for b2 in range(st.nq):
                                    Y = (Setup.ycols(P1, n1, a1, b1), Setup.ycols(P2, n2, a2, b2))
                                    if not st.br(Y):
                                        continue
                                    cbr += 1
                                    if not st.ind(Y):
                                        continue
                                    cind += 1
                                    if st.ls(Y):
                                        call += 1
                    checked += 1
                    if (cbr, cind, call) != (cnt['br'], cnt['ind'], cnt['all']):
                        bad += 1
                        print('MISMATCH', line.strip(), cbr, cind, call)
                idx += 1
        print('dump shapes checked %d mismatches %d' % (checked, bad))
    elif mode == 'sym':
        # survival must be constant on orbits of GL(A) x GL(Qbar):
        #   verify.py sym D REPS_GLA SURV_GLA SURV_FULL
        reps = [line.split()[2] for line in open(fn) if line.startswith('REPCFG')]
        sg = {dict(x.split('=', 1) for x in line.split()[1:])['cfg'] for line in open(sys.argv[4]) if line.startswith('SURV')}
        sf = {dict(x.split('=', 1) for x in line.split()[1:])['cfg'] for line in open(sys.argv[5]) if line.startswith('SURV')}
        cf = {canon(d, c) for c in sf}
        bad = 0
        for c in reps:
            if (c in sg) != (canon(d, c) in cf):
                bad += 1
        print('sym reps %d survivors %d full-orbit survivors %d inconsistent %d' % (len(reps), len(sg), len(cf), bad))
    else:
        raise SystemExit('bad mode')


if __name__ == '__main__':
    main()
