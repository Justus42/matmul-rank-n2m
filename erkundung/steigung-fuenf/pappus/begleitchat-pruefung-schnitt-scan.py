"""Außerhalb der Stufen, ungeprüft, kein Status.

Scan all hyperplanes ker(beta) of K^4 (prime field, e = 4) whose terms inside the
hyperplane span rank 3, take S = terms outside the hyperplane, and compute x of the
shortened subkernel with begleitchat-pruefung-teilkern.py (Satz B construction).
Reports every cut with x > 0.

Usage: python3 -I begleitchat-pruefung-schnitt-scan.py KERN.json [MAX_S]
  MAX_S: only cuts with |S| <= MAX_S are evaluated (default 20).
"""
import itertools
import json
import os
import subprocess
import sys

d = json.load(open(sys.argv[1]))
p = d['p']
A = d['weights']
e = len(A)
L = d['ell']
max_s = int(sys.argv[2]) if len(sys.argv) > 2 else 20
teilkern = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'begleitchat-pruefung-teilkern.py')
cols = [tuple(A[i][t] for i in range(e)) for t in range(L)]


def rank(vs):
    m = [list(v) for v in vs]
    r = 0
    for c in range(e):
        piv = next((i for i in range(r, len(m)) if m[i][c] % p), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][c], p - 2, p)
        m[r] = [x * inv % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] % p:
                f = m[i][c]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[r])]
        r += 1
    return r


seen = set()
hits = []
for beta in itertools.product(range(p), repeat=e):
    if not any(beta) or next(x for x in beta if x) != 1:
        continue
    S = tuple(t for t in range(L)
              if sum(x * y for x, y in zip(beta, cols[t])) % p)
    T = [t for t in range(L) if t not in S]
    if len(S) > max_s or S in seen or rank([cols[t] for t in T]) != e - 1:
        continue
    seen.add(S)
    out = subprocess.run(['python3', '-I', teilkern, sys.argv[1],
                          ','.join(map(str, S))],
                         capture_output=True, text=True).stdout.strip()
    if int(out.split()[-1]) > 0:
        hits.append((beta, out))
print('rank-%d cuts scanned (|S| <= %d):' % (e - 1, max_s), len(seen),
      ' with x > 0:', len(hits))
for beta, out in hits:
    print(beta, out)
