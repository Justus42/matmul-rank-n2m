"""Independent symbolic check (Begleitchat) of a <3,2,m> scheme over F2[t, 1/(t(t+1))].
Polynomials over F2 are Python ints (bit i = coeff of t^i). Every entry is num/den; den must factor as t^a (t+1)^b.
All entries are brought to the common denominator t^A (t+1)^B and the identity Z = XY is checked on all
matrix-unit pairs as an exact identity in F2[t]."""
import json, sys, hashlib, itertools, re
def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
    return r
def pdivmod(a, b):
    q = 0
    while a and a.bit_length() >= b.bit_length():
        s = a.bit_length() - b.bit_length(); q |= 1 << s; a ^= b << s
    return q, a
def ppow(a, e):
    r = 1
    for _ in range(e): r = pmul(r, a)
    return r
def poly(s):
    s = s.strip()
    if s.startswith('(') and s.endswith(')'): s = s[1:-1]
    r = 0
    for term in s.split('+'):
        term = term.strip()
        if term == '0': continue
        if term == '1': r ^= 1
        elif term == 't': r ^= 2
        else:
            m = re.fullmatch(r't\^(\d+)', term); assert m, term; r ^= 1 << int(m.group(1))
    return r
T1 = 0b11  # t + 1
def parse(s):
    num, den = (s.split('/') + ['1'])[:2]
    num, den = poly(num), poly(den)
    a = b = 0
    while True:
        q, r = pdivmod(den, 2)
        if r: break
        den, a = q, a + 1
    while True:
        q, r = pdivmod(den, T1)
        if r or den == 1: break
        den, b = q, b + 1
    assert den == 1, ('denominator has other factor', s)
    return num, a, b
raw = open(sys.argv[1], 'rb').read(); d = json.loads(raw)
n, k, m, r = d['n'], d['k'], d['m'], d['rank']
P = [{key: [[parse(x) for x in row] for row in t[key]] for key in 'uvw'} for t in d['products']]
assert len(P) == r
A = max(e[1] for t in P for key in 'uvw' for row in t[key] for e in row)
B = max(e[2] for t in P for key in 'uvw' for row in t[key] for e in row)
def lift(e, A, B):  # e = num / (t^a (t+1)^b)  ->  numerator over t^A (t+1)^B
    num, a, b = e
    return pmul(pmul(num, ppow(2, A - a)), ppow(T1, B - b))
P = [{key: [[lift(e, A, B) for e in row] for row in t[key]] for key in 'uvw'} for t in P]
D3 = pmul(ppow(2, 3 * A), ppow(T1, 3 * B))  # common denominator of a product u*v*w
bad = 0
for i, j, b_, l in itertools.product(range(n), range(k), range(k), range(m)):
    for x in range(n):
        for y in range(m):
            s = 0
            for t in P:
                c = pmul(t['u'][i][j], t['v'][b_][l])
                if c and t['w'][x][y]: s ^= pmul(c, t['w'][x][y])
            want = D3 if (x == i and j == b_ and y == l) else 0
            bad += s != want
print('sha256', hashlib.sha256(raw).hexdigest()[:16], 'ring', d['ring'], 'm', m, 'r', r,
      'common denominator t^%d (t+1)^%d' % (A, B), 'identities', n * k * k * m * n * m, 'failed', bad)
