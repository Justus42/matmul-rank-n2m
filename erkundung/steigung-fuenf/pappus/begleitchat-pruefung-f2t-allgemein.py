"""Independent symbolic check (Begleitchat) of a <3,2,m> scheme over F2(t).
Polynomials over F2 are Python ints (bit i = coeff of t^i). Every entry is num/den with arbitrary den; all entries are brought to the lcm L of the denominators.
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
def pgcd(a, b):
    while b: a, b = b, pdivmod(a, b)[1]
    return a
def parse(s):
    num, den = (s.split('/') + ['1'])[:2]
    num, den = poly(num), poly(den)
    assert den, s
    g = pgcd(num, den) if num else den
    return pdivmod(num, g)[0], pdivmod(den, g)[0]
raw = open(sys.argv[1], 'rb').read(); d = json.loads(raw)
n, k, m, r = d['n'], d['k'], d['m'], d['rank']
P = [{key: [[parse(x) for x in row] for row in t[key]] for key in 'uvw'} for t in d['products']]
assert len(P) == r
L = 1
for t in P:
    for key in 'uvw':
        for row in t[key]:
            for num, den in row:
                L = pmul(L, pdivmod(den, pgcd(L, den))[0])
def lift(e):
    num, den = e
    q, rem = pdivmod(L, den); assert rem == 0
    return pmul(num, q)
P = [{key: [[lift(e) for e in row] for row in t[key]] for key in 'uvw'} for t in P]
D3 = pmul(pmul(L, L), L)
A, B = L.bit_length() - 1, 0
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
      'common denominator bits %s deg %d' % (bin(L), A), 'identities', n * k * k * m * n * m, 'failed', bad)
