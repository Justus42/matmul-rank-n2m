#!/usr/bin/env python3
"""Independent counts for the review of Dot's pi'=3 side-tuple reports.

Reads only data files from the neighbouring report folders. Own code; nothing
is imported from those folders. Python 3 standard library only.

Parts:
  A  input register: D3 rest.jsonl (pi'=3) against the N3 input.jsonl
  A2 own enumeration of the numeric rows from the budget rules stated in D3 §6
  B  row, signature and model counts of the N3 final registers and of the
     inputs of E111, N011 and the lifting report
  C  sum of dim D_c per model and the wedge lower bound L_D = 23 + rank
  D  small arithmetic checks for the E111 normal-form counts
"""
from pathlib import Path
from itertools import product, combinations_with_replacement
from collections import Counter
import hashlib, json, sys

BASE = Path(__file__).resolve().parent.parent
def blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
def jl(path):
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
def rank2(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)

out = []
def say(*a):
    out.append(' '.join(str(x) for x in a))

# ---------------------------------------------------------------- A
d3 = BASE / 'chatgpt-13-3-pi-drei/refs/rest.jsonl'
n3in = BASE / 'chatgpt-13-3-pi-drei-nebentupel/input.jsonl'
say('A blob D3 rest.jsonl', blob(d3))
say('A sha256 N3 input.jsonl', hashlib.sha256(n3in.read_bytes()).hexdigest())
R3 = [r for r in jl(d3) if r['pi'] == 3]
IN = jl(n3in)
say('A rows pi=3 in D3:', len(R3), ' rows in N3 input:', len(IN))
same = all({k: v for k, v in a.items() if k != 'sides'} == {k: v for k, v in b.items() if k != 'sides'}
           for a, b in zip(R3, IN)) and len(R3) == len(IN)
say('A rows identical apart from sides:', same)
say('A sides in D3:', sorted(Counter(tuple(map(tuple, r['sides'])) for r in R3).items()))
say('A sides in N3 input:', sorted(Counter(tuple(map(tuple, r['sides'])) for r in IN).items()))
say('A width signatures per side tuple:', sum(len(r['width_signatures']) for r in IN))
say('A rows by kappa0:', sorted(Counter(r['kappa0'] for r in IN).items()))
say('A (b,e) values:', sorted(Counter((r['b'], tuple(r['e'])) for r in IN).items()))
say('A rows with D_in = sum r:', sum(r['D'] == sum(r['r']) for r in IN), ' with D_in >= kappa0 + j:',
    sum(r['D'] >= r['kappa0'] + r['j'] for r in IN), ' with D_in = kappa0 + j:',
    sum(r['D'] == r['kappa0'] + r['j'] for r in IN))
rim = sorted((r['j'], tuple(r['r']), r['D'], json.dumps(r.get('width12_cut_sides')))
             for r in IN if r['kappa0'] == 9)
for x in rim:
    say('A kappa0=9 row', x)

# ---------------------------------------------------------------- A2
# Own enumeration of the numeric rows (kappa0, j, r, D_in), pi'=3, beta=22,
# from the rules written in D3 §6 and §5 (not from budget.py):
#   r_c >= ceil(kappa0/2), r_c <= kappa0, D_in = r0+r1+r2 (e_c = 0),
#   D_in <= min(3j - kappa0, beta, f_j), b = 0 needs D_in >= kappa0 + j,
#   no saturated pure cut D_in = f_j at j = 10, 11, 12,
#   whole pure right span 13: j + beta - D_in >= 13,
#   the marked nine (kappa0 = 9, j = 9, D_in = 17) is excluded,
#   widths: kappa0 <= 3 w_c - r_c, w_c <= min(r_c, j), w_c + w_c' >= j,
#   whole colour ranks r_c + extra_c with sum beta, whole widths w_c..w_c+extra_c,
#   at most 13, sum >= 13.
def fj(j):
    return {0: 0, 11: 20, 12: 22}.get(j, 2 * j - 1)
beta = 22
mine = {}
for k in range(0, 12):
    for j in range(0, 14):
        if k == 0:
            cands = [((0, 0, 0), 0)] if j == 0 else []
        else:
            if j == 0 or (k >= 11 and k > j):
                continue
            cands = []
            for r in combinations_with_replacement(range((k + 1) // 2, k + 1), 3):
                D = sum(r)
                if D > min(3 * j - k, beta, fj(j)):
                    continue
                if D < k + j:          # b = 0 only; b >= 1 needs a marked relation
                    continue
                cands.append((r, D))
        for r, D in cands:
            if D == fj(j) and j in (10, 11, 12):
                continue
            if j + beta - D < 13:
                continue
            if k == 9 and j == 9 and D == 17:
                continue
            sig = 0
            ws = [range(max((k + a + 2) // 3, 0), min(a, j) + 1) for a in r]
            for w in product(*ws):
                if any(w[i] + w[(i + 1) % 3] < j for i in range(3)):
                    continue
                n = beta - sum(r)
                for e0 in range(n + 1):
                    for e1 in range(n - e0 + 1):
                        ex = (e0, e1, n - e0 - e1)
                        for ww in product(*(range(s, min(13, s + t) + 1) for s, t in zip(w, ex))):
                            if sum(ww) >= 13:
                                sig += 1
            if sig:
                mine[(k, j, tuple(r), D)] = sig
theirs = {(r['kappa0'], r['j'], tuple(r['r']), r['D']): len(r['width_signatures']) for r in IN}
say('A2 own numeric rows:', len(mine), ' own signatures:', sum(mine.values()))
say('A2 rows equal to register:', set(mine) == set(theirs), ' signature counts equal:', mine == theirs)
if set(mine) != set(theirs):
    say('A2 only mine:', sorted(set(mine) - set(theirs)))
    say('A2 only register:', sorted(set(theirs) - set(mine)))

# ---------------------------------------------------------------- B
N3 = BASE / 'chatgpt-13-3-pi-drei-nebentupel/ref'
def regcount(rows):
    sigs = sum(len(r['width_signatures']) for r in rows)
    models = sorted({e[-1] for r in rows for s in r['width_signatures'] for e in s[3]})
    return len(rows), sigs, models
for name in ('final-0', 'final-1'):
    rows = jl(N3 / 'final' / (name + '.jsonl'))
    n, s, ms = regcount(rows)
    say('B', name, 'rows', n, 'signatures', s, 'models', len(ms), ms)
    say('B', name, 'rows by kappa0', sorted(Counter(r['kappa0'] for r in rows).items()),
        'beta/w types', sorted(Counter((tuple(s[1]), tuple(s[2])) for r in rows for s in r['width_signatures']).items()))
pairs = [('chatgpt-13-3-pi-drei-nebentupel/ref/final/final-0.jsonl', 'chatgpt-13-3-pi-drei-null-eins-eins/rows.jsonl'),
         ('chatgpt-13-3-pi-drei-nebentupel/ref/pencilout/contract-0.jsonl', 'chatgpt-13-3-pi-drei-null-eins-eins/models.jsonl'),
         ('chatgpt-13-3-pi-drei-nebentupel/ref/final/final-1.jsonl', 'chatgpt-13-3-pi-drei-eins-eins-eins/rows.jsonl'),
         ('chatgpt-13-3-pi-drei-nebentupel/ref/pencilout/contract-1.jsonl', 'chatgpt-13-3-pi-drei-eins-eins-eins/models.jsonl'),
         ('chatgpt-13-3-pi-drei-null-eins-eins/ref/rest.jsonl', 'chatgpt-13-3-pi-drei-null-eins-eins-hebung/input/rest.jsonl'),
         ('chatgpt-13-3-pi-drei-null-eins-eins/ref/rest-models.jsonl', 'chatgpt-13-3-pi-drei-null-eins-eins-hebung/input/rest-models.jsonl')]
for a, b in pairs:
    say('B handover', a.split('/')[-1], '->', b, (BASE / a).read_bytes() == (BASE / b).read_bytes(), blob(BASE / b))
rest011 = jl(BASE / 'chatgpt-13-3-pi-drei-null-eins-eins/ref/rest.jsonl')
n, s, ms = regcount([dict(r, width_signatures=[[x[0], x[1], x[2], x[3]] for x in r['width_signatures']]) for r in rest011])
say('B N011 rest rows', n, 'signatures', s, 'models', ms,
    [(r['kappa0'], r['j'], r['r'], r['D']) for r in rest011])
f0rows = {(r['kappa0'], r['j'], tuple(r['r']), r['D']) for r in jl(N3 / 'final/final-0.jsonl')}
say('B N011 rest rows contained in the 66:', all((r['kappa0'], r['j'], tuple(r['r']), r['D']) in f0rows for r in rest011))
say('B 111 -> 66 removes', 111 - len(f0rows), 'rows; 66 -> 3 removes', len(f0rows) - len(rest011))

# ---------------------------------------------------------------- C
def eps(c, v):
    return (v, v << 3, v ^ (v << 3))[c]
def model_table(path, u, used=None, label=''):
    # keil encoding of N3 normal.py: s = bits 0-2; for u = 1 the extra Omega has
    # t0 = bits 3-5, t1 = bits 6-8, t2 = t0 + t1; for u = 0 the extra Y has one t
    # (bits 3-5) in both visible colours and no keil in its missing colour.
    res = Counter()
    for i, v in enumerate(jl(path)):
        if used is not None and i not in used:
            continue
        B, W, m = v[0], v[1], v[2]
        N = v[8]
        P, Qs, es = m[0], m[1], m[2]
        dims = [B[c] + 1 + (es[c] == 2) for c in range(3)]
        assert len(N) == 2 and N[0] == 0
        s = N[1] & 7
        if u == 1:
            t = [N[1] >> 3 & 7, N[1] >> 6 & 7]
            t.append(t[0] ^ t[1])
        else:
            t = [N[1] >> 3 & 7] * 3
            assert N[1] >> 6 == 0
        gens = [eps(c, s) for c in range(3)] + [eps(c, t[c]) for c in range(3) if es[c]]
        LD = 23 + rank2(gens)
        res[(tuple(dims), sum(dims), LD)] += 1
        say('C', label, 'model', i, 'beta', B, 'w', W, 'e_c', es, 'dims D_c', dims, 'sum', sum(dims), 'L_D', LD)
    say('C', label, 'summary', sorted(res.items()))
used0 = sorted({e[-1] for r in jl(N3 / 'final/final-0.jsonl') for s in r['width_signatures'] for e in s[3]})
model_table(N3 / 'pencilout/contract-1.jsonl', 1, None, '(1,1,1)')
model_table(N3 / 'pencilout/contract-0.jsonl', 0, set(used0), '(0,1,1)')

# ---------------------------------------------------------------- D
def gauss(n, k):
    num = den = 1
    for i in range(k):
        num *= 2 ** (n - i) - 1
        den *= 2 ** (i + 1) - 1
    return num // den
subs = sum(gauss(6, k) for k in range(4))
say('D subspaces of F2^6 of dim <= 3:', [gauss(6, k) for k in range(4)], subs)
say('D forms per Z nonzero on ker Psi:', subs * 4096 - 64, ' times 64:', 64 * (subs * 4096 - 64))
say('D forms per Z also killing both carriers:', subs * 1024 - 64, ' times 64:', 64 * (subs * 1024 - 64))
say('D Lemma S at width four: 64 - 3*4 - 45 =', 64 - 12 - 45)

text = '\n'.join(out) + '\n'
sys.stdout.write(text)
