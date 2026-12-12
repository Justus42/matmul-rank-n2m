"""Independent exact check (Begleitchat) of a <3,2,m> scheme over F_p(t).
Usage: python3 -I begleitchat-pruefung-fpt.py ZERT.json [p]   (default p = 3)
Every entry is num/den with polynomials over F_p in t. All entries are scaled by the
lcm L of the denominators; then every Brent identity is checked as an exact identity
in F_p[t] with target 0 or L^3. Tensor sums are computed by float64 matrix products
on coefficient arrays (all partial sums stay far below 2^53) and reduced mod p."""
import json, sys, hashlib, re
import numpy as np

path = sys.argv[1]; p = int(sys.argv[2]) if len(sys.argv) > 2 else 3
raw = open(path, 'rb').read(); d = json.loads(raw)
m, r = d['m'], d['rank']

def trim(a):
    a = [c % p for c in a]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i + j] += x * y
    return trim(c)
def pdivmod(a, b):
    a = trim(a)[:]; b = trim(b); inv = pow(b[-1], p - 2, p)
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        c = a[-1] * inv % p; k = len(a) - len(b); q[k] = c
        for i, y in enumerate(b): a[k + i] = (a[k + i] - c * y) % p
        a = trim(a)
        if a == [0]: break
    return trim(q), trim(a)
def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b != [0]: a, b = b, pdivmod(a, b)[1]
    inv = pow(a[-1], p - 2, p); return [c * inv % p for c in a]
def plcm(a, b): return trim(pdivmod(pmul(a, b), pgcd(a, b))[0])

def poly(s):
    s = s.strip()
    if s.startswith('(') and s.endswith(')') and s.count('(') == 1: s = s[1:-1]
    s = s.replace(' ', '').replace('-', '+-')
    out = [0]
    for term in filter(None, s.split('+')):
        sign = -1 if term.startswith('-') else 1; term = term.lstrip('-')
        c, e = 1, 0
        for f in term.split('*'):
            if f.startswith('t'): e = int(f[2:]) if f.startswith('t^') else 1
            else: c = int(f)
        if len(out) <= e: out += [0] * (e + 1 - len(out))
        out[e] += sign * c
    return trim(out)
def parse(s):
    s = s.strip()
    if s.startswith('-('):
        num, den = parse(s[1:]); return trim([-c for c in num]), den
    depth = 0
    for i, ch in enumerate(s):
        depth += (ch == '(') - (ch == ')')
        if ch == '/' and depth == 0: return poly(s[:i]), poly(s[i + 1:])
    return poly(s), [1]

E = {k: [[[parse(x) for x in row] for row in t[k]] for t in d['products']] for k in 'uvw'}
L = [1]
for k in 'uvw':
    for t in E[k]:
        for row in t:
            for num, den in row: L = plcm(L, den)
def scaled(num, den):
    q, rem = pdivmod(L, den); assert rem == [0]
    return pmul(num, q)
S = {k: [[[scaled(*x) for x in row] for row in t] for t in E[k]] for k in 'uvw'}
deg = 1 + max(len(c) for k in 'uvw' for t in S[k] for row in t for c in row)
def arr(k, rows, cols):
    A = np.zeros((deg, r, rows * cols))
    for s, t in enumerate(S[k]):
        for i, row in enumerate(t):
            for j, c in enumerate(row):
                for e, x in enumerate(c): A[e, s, i * cols + j] = x
    return A
U, V, W = arr('u', 3, 2), arr('v', 2, m), arr('w', 3, m)
KR = np.zeros((2 * deg - 1, r, 6 * 2 * m))
for a in range(deg):
    for b in range(deg):
        KR[a + b] += (U[a][:, :, None] * V[b][:, None, :]).reshape(r, -1) % p
KR %= p
T = np.zeros((3 * deg - 2, 6 * 2 * m, 3 * m))
for a in range(2 * deg - 1):
    if not KR[a].any(): continue
    for b in range(deg):
        if W[b].any(): T[a + b] = (T[a + b] + KR[a].T @ W[b]) % p
L3 = pmul(pmul(L, L), L)
target = np.zeros_like(T)
for i in range(3):
    for a in range(2):
        for j in range(m):
            for e, x in enumerate(L3): target[e, (i * 2 + a) * 2 * m + a * m + j, i * m + j] = x
diff = (T - target) % p
bad_pairs = int(diff.any(axis=(0, 2)).sum()); bad_eq = int(diff.any(axis=0).sum())
print('sha256', hashlib.sha256(raw).hexdigest()[:16], f'F{p}(t)', 'm', m, 'r', r,
      'L coefficients (low to high)', L, 'pairs', 6 * 2 * m, 'failed pairs', bad_pairs,
      'identities', 36 * m * m, 'failed identities', bad_eq)
