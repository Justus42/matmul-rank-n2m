#!/usr/bin/env python3
"""Own enumeration of the numeric register of D3 (chatgpt-13-3-pi-drei.md §6)
with switchable rules, written from the report text, not from budget.py.

For pi' = 3 and 4 it counts the rows (kappa0, j, r, b, D) and the width
signatures, compares them with refs/rest.jsonl, and measures for every
excluding rule which rows appear when that rule alone is dropped.

Python 3 standard library only. Reads refs/rest.jsonl as data.
"""
from itertools import product, combinations_with_replacement
from collections import Counter
from pathlib import Path
import json, sys

REF = Path(__file__).resolve().parent.parent / 'chatgpt-13-3-pi-drei' / 'refs' / 'rest.jsonl'

def fj(j):
    # Lemma S with the rank list of Fable's m13 report §0 (taken over)
    if j == 0: return 0
    if j == 11: return 20
    if j == 12: return 22
    return 2 * j - 1

def sides(pi):
    # result of D3 §§2-4.1 (cross-read by GK): pi'=3 -> 3 tuples, pi'=4 -> (0,1,1)
    return {3: [(0, 0, 1), (0, 1, 1), (1, 1, 1)], 4: [(0, 1, 1)], 5: []}[pi]

def widths(k, j, r, beta):
    """Width signatures: inactive widths w, whole ranks, whole widths."""
    out = []
    ranges = [range(max(0, -(-(k + a) // 3)), min(a, j) + 1) for a in r]
    for w in product(*ranges):
        if any(w[c] + w[(c + 1) % 3] < j for c in range(3)):
            continue
        rest = beta - sum(r)
        if rest < 0:
            continue
        for x0 in range(rest + 1):
            for x1 in range(rest - x0 + 1):
                x = (x0, x1, rest - x0 - x1)
                for W in product(*[range(w[c], min(13, w[c] + x[c]) + 1) for c in range(3)]):
                    if sum(W) >= 13:
                        out.append((w, tuple(r[c] + x[c] for c in range(3)), W))
    return out

RULES = ['kmax', 'budget_b', 'b_marked', 'dense_cut', 'span13', 'marked_rim', 'widths']

def rows(pi, drop=()):
    beta = 25 - pi
    res = {}
    if not sides(pi):
        return res
    for k in range(0, 15):
        if 'kmax' not in drop and k > 11:
            continue  # SK §2.2: kappa0 >= 12 only at pi'=1
        for j in range(0, 14):
            if k == 0 and j != 0:
                continue  # kappa0 = 0: no inactive right span
            if k > 0 and j == 0:
                continue
            if 'kmax' not in drop and k >= 11 and k > j:
                continue  # SK §2.2: inherited descent (Teil 1 with width j)
            for r in combinations_with_replacement(range((k + 1) // 2, k + 1), 3):
                D = sum(r)
                if D > min(3 * j - k, beta, fj(j)):
                    continue
                for b in range(0, 4):
                    if 'budget_b' not in drop:
                        if b < k - D + j or 7 * b > 3 * k - D or 6 * b > 2 * k - j:
                            continue
                    if b and 'b_marked' not in drop:
                        if any(a > k - 3 for a in r):
                            continue
                        if k < 9:
                            continue
                        if k == 9 and (j != 9 or D < 17):
                            continue
                        if k == 10 and (j not in (10, 11) or D < (19 if j == 10 else 20)):
                            continue
                    if 'dense_cut' not in drop and j in (10, 11, 12) and D == fj(j):
                        continue
                    if 'span13' not in drop and j + beta - D < 13:
                        continue
                    if 'marked_rim' not in drop and j == 9 and D == 17:
                        if pi == 4 and k <= 10:
                            continue
                        if pi == 3 and k == 9:
                            continue
                    W = widths(k, j, r, beta)
                    if 'widths' not in drop and not W:
                        continue
                    res[(k, j, r, b, D)] = len(W)
    return res

def main():
    ref = Counter(); refsig = Counter()
    for line in REF.read_text().splitlines():
        o = json.loads(line)
        key = (o['kappa0'], o['j'], tuple(o['r']), o['b'], o['D'])
        ref[(o['pi'], key)] += 1
        refsig[o['pi']] += len(o['width_signatures'])
    for pi in (3, 4, 5):
        R = rows(pi)
        refrows = {key for (p, key) in ref if p == pi}
        print(f'pi={pi}: own rows {len(R)}, reference rows {len(refrows)}, '
              f'equal sets {set(R) == refrows}, own signatures {sum(R.values())}, '
              f'reference signatures {refsig[pi]}')
        if R:
            print('  by kappa0', sorted(Counter(k for (k, *_ ) in R).items()))
    print()
    print('Ablation: rows that appear if exactly one rule is dropped')
    for pi in (3, 4):
        base = rows(pi)
        for rule in RULES:
            extra = sorted(set(rows(pi, (rule,))) - set(base))
            ks = Counter(k for (k, *_ ) in extra)
            print(f'pi={pi} drop {rule:10s}: +{len(extra):3d} rows, by kappa0 {sorted(ks.items())}')
            if 0 < len(extra) <= 12:
                for e in extra:
                    print('     ', e)
    print()
    # rows that a marked-type quotient argument could also reach (Teil 2)
    base3 = rows(3)
    nine = sorted(key for key in base3 if key[1] == 9 and key[4] == 17)
    print('pi=3 rows with j=9, D=17 still in the register:', len(nine))
    for key in nine:
        print('     ', key, 'active Omega >=', 15 - key[0])

if __name__ == '__main__':
    main()
