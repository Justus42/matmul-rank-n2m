"""Element types of the non-directness space N (report section 2.4).

Z = {(z0,z1,z2) in S^3 : z0+z1+z2 = 0} (scalar M).  For base colour c and point r,
Im_r^(c) is the image of the families (alpha_s)_{s != r} with alpha_s + alpha_{r+s} = const
under alpha -> (r^2 * const, sum_s s^2 alpha_s, sum_s (r+s)^2 alpha_s) (colours c, d, e with
the Omega at base point r in colour c, s in colour d, r+s in colour e).
For each nonzero z in Z: R_c(z) = {r : z in Im_r^(c)}.  Prints the set of size vectors
(|R_0|,|R_1|,|R_2|) together with the zero pattern, and writes them to ref/types.txt.
"""
import itertools, sys
pts = range(1, 8)
def sq(p):
    v = 0
    for i in range(3):
        for j in range(3):
            if (p >> i & 1) and (p >> j & 1): v |= 1 << (3 * i + j)
    return v
def reduce(v, basis):
    for b in basis: v = min(v, v ^ b)
    return v
def mkbasis(vs):
    b = []
    for v in vs:
        v = reduce(v, b)
        if v: b.append(v); b.sort(reverse=True)
    # keep echelon by repeated reduction
    return b
def inspan(v, vs):
    b = []
    for w in vs:
        w = reduce(w, b)
        if w: b.append(w)
    return reduce(v, b) == 0
SQ = {p: sq(p) for p in pts}
# S coordinates: 9-bit; triple packed as 27 bits
def T(a, b, c): return a | b << 9 | c << 18
lines_through = {r: [(s, r ^ s) for s in pts if s != r and s < (r ^ s)] for r in pts}
def im_gens(c, r):
    d, e = [x for x in range(3) if x != c]
    gens = []
    def put(vals):
        v = [0, 0, 0]
        for col, x in vals.items(): v[col] = x
        return T(*v)
    for s, t in lines_through[r]:
        X = SQ[s] ^ SQ[t]
        gens.append(put({d: X, e: X}))
    # constant c: alpha_s = 1 at one point per line
    X = 0; Y = 0
    for s, t in lines_through[r]:
        X ^= SQ[s]; Y ^= SQ[t]
    gens.append(put({c: SQ[r], d: X, e: Y}))
    return gens
IM = {(c, r): im_gens(c, r) for c in range(3) for r in pts}
# Z: all zero-sum triples over span S
Sspan = set([0])
for p in pts:
    Sspan |= {x ^ SQ[p] for x in Sspan}
Sspan = sorted(Sspan)
assert len(Sspan) == 64
types = {}
for a in Sspan:
    for b in Sspan:
        z = T(a, b, a ^ b)
        if not z: continue
        R = tuple(frozenset(r for r in pts if inspan(z, IM[c, r])) for c in range(3))
        zero = tuple(int(x == 0) for x in (a, b, a ^ b))
        key = (zero, tuple(len(x) for x in R))
        types[key] = types.get(key, 0) + 1
out = []
for k in sorted(types):
    out.append(f"zero {k[0]} sizes {k[1]} count {types[k]}")
print('\n'.join(out))
if len(sys.argv) > 1:
    open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
