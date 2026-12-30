"""Coupling-free bound r_N = dim Xi(E) <= rank W(0): can the key outputs of one
choice of local options reach rank 7 in the direct sum of the seven quotients?
(no relation T, every key that lifts locally is allowed).  Tuple (1,1,1), pi'=2."""
from itertools import product
from collections import Counter
import oq

def reach(d, refs, target, stats):
    KEYS = oq.keys(len(refs))
    cs = []
    for n in oq.PTS:
        if d[n - 1]:
            o = oq.units(n, d[n - 1], refs, KEYS)
            if not o:
                return False
            cs.append((n, o))
    cs.sort(key=lambda t: len(t[1]))
    def rec(i, ma, ev, used):
        stats['nodes'] += 1
        rr = oq.rank(ev[k] for k in oq.inds(ma))
        if rr + sum(d[n - 1] for n, _ in cs[i:]) < target:
            return False
        if i == len(cs):
            return rr >= target
        n, os_ = cs[i]
        for m, e, *_ in os_:
            mm = ma & m
            if mm and rec(i + 1, mm, tuple(a | (b << used) for a, b in zip(ev, e)), used + d[n - 1]):
                return True
        return False
    return rec(0, (1 << len(KEYS)) - 1, (0,) * len(KEYS), 0)

def main():
    H = Counter(); C = Counter()
    for P in (1, 2, 3, 4):
        for c in range(3):
            refs = (oq.ref_Y(P, c), oq.ref_O(1, 2))
            hi = [oq.i_n(n, refs) for n in oq.PTS]
            for d in product(*(range(h + 1) for h in hi)):
                if sum(d) < 7:
                    continue
                H[sum(d), 'all'] += 1
                if reach(d, refs, 7, C):
                    H[sum(d), 'reach7'] += 1
    print('rank >= 7 reachable without coupling:', [(s, H[s, 'all'], H[s, 'reach7']) for s in range(7, 11)])
    print('nodes', C['nodes'])

if __name__ == '__main__':
    main()
