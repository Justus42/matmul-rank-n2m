"""Hyperplane test for every distinct product span in an fgdump file.
usage: spantest.py dumpfile result.tsv
Spans are identified by the reduced echelon form of their path space V (exact equality, no symmetry
reduction).  For each new span: hyp over all nonzero phi in V*; result line per span:
hash, N, NK, hits.  A hit is extracted and checked with extract.py."""
import sys, subprocess, hashlib, os
from brute import path

def rref_key(m, terms):
    ech = {}
    for A, B, *_ in terms:
        v = path(A, B, m)
        while v:
            h = v.bit_length()
            if h not in ech:
                ech[h] = v; break
            v ^= ech[h]
    hs = sorted(ech, reverse=True)
    for h in hs:                       # full reduction
        for h2 in hs:
            if h2 != h and ech[h2] >> (h - 1) & 1:
                ech[h2] ^= ech[h]
    return hashlib.sha256(str(sorted(ech.values())).encode()).hexdigest()[:16]

def schemes(fn):
    L = open(fn).read().split('\n'); i = 0
    while i < len(L) and L[i].strip():
        m, r = map(int, L[i].split()); out = []
        for k in range(r):
            u, v, w = L[i + 1 + k].split()
            out.append(tuple(sum(1 << q for q, ch in enumerate(s) if ch == '1') for s in (u, v, w)))
        yield m, out; i += r + 1

seen = set()
if os.path.exists(sys.argv[2]):
    seen = {l.split('\t')[0] for l in open(sys.argv[2])}
tmp = sys.argv[2] + '.tmp.txt'
n = new = 0
for m, t in schemes(sys.argv[1]):
    n += 1
    key = rref_key(m, t)
    if key in seen:
        continue
    seen.add(key); new += 1
    with open(tmp, 'w') as f:
        f.write(f'# m={m}\n' + ''.join(f'{A} {B} {C}\n' for A, B, C in t))
    p = subprocess.run(['./hyp', str(m), tmp], capture_output=True, text=True)
    err = p.stderr; hits = int(p.stdout.strip().split('hits=')[-1])
    N = err.split('generators N=')[1].split()[0]; NK = err.split('NK=')[1].split()[0]
    with open(sys.argv[2], 'a') as f:
        f.write(f'{key}\t{N}\t{NK}\t{hits}\n')
    if hits:
        keep = sys.argv[2] + f'.hit_{key}.txt'; os.replace(tmp, keep)
        print('HIT', key, p.stdout, flush=True)
print('schemes', n, 'new spans', new, flush=True)
