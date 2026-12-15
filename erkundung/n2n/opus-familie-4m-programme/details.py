# Details for familie.py: load-bearing conditions, rest lists, and which state tests carry.
# Usage, in this folder: python3 -I details.py [m ...]
import sys
from collections import Counter, defaultdict
sys.path.insert(0, '.')
import familie as F

def fmt_states(sts):
    # compress (Delta, eta1, eta2, gamma) lists into Delta:{gammas}
    d = defaultdict(set)
    for D, a, b, g in sts:
        d[(D, a, b)].add(g)
    return ' '.join(f'({D},{a},{b})g{sorted(gs)}' for (D, a, b), gs in sorted(d.items()))

def main(ms):
    for m in ms:
        variants = ['D0=0', 'raw'] if m >= 11 else ['D0=0']
        for variant in variants:
            base = F.base_fast(m, variant)
            print(f'=== m={m} variant {variant}: base {len(base)} slack {F.by_slack(base)}')
            if variant == 'D0=0':
                # load-bearing base conditions (universe filter, one condition dropped)
                full = F.survivors(m, F.ALL, variant)
                assert set(full) == set(base), 'fast filter differs from universe filter'
                row = []
                for c in F.ALL:
                    S = F.survivors(m, [x for x in F.ALL if x != c], variant)
                    row.append(f'{c}:+{len(S) - len(full)}')
                print('  dropping one base condition:', ' '.join(row))
                print('  delta values in base:', sorted(Counter(P[3] for P in base).items()),
                      ' s values:', sorted(Counter(P[4] for P in base).items()))
            rest = F.rest_of(m, base)
            print(f'  rest {len(rest)} slack {F.by_slack(rest)}')
            for P in sorted(rest, key=lambda P: (F.slack(P), P)):
                r, l, h, d, s = P
                print(f'    {P} slack {F.slack(P)} k {m-s} j {m-s-r} q {l-r} t {base[P]} states {fmt_states(rest[P])}')
            revived = {}
            for test in F.TESTS:
                R = F.rest_of(m, base, off=(test,))
                extra = sorted(set(R) - set(rest))
                revived[test] = len(extra)
            print('  switching one state test off revives:', ' '.join(f'{k}:{v}' for k, v in revived.items()))
            R_none = F.rest_of(m, base, off=tuple(F.TESTS))
            print(f'  all state tests off: {len(R_none)} profiles (= base)')

if __name__ == '__main__':
    ms = [int(x) for x in sys.argv[1:]] or list(range(6, 15))
    main(ms)
