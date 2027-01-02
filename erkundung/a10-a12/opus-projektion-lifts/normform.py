#!/usr/bin/env python3
"""Check that the survivors of the projection step reduce to the normal forms
used by the lifts (left point 3, d = 1, pencil (x, y) = (1, 161)).

Symmetries used (prose of both reports):
  * point change k in GL3 with equation change g in GL3: m -> g m k^-1,
    P -> k P; only pairs (g, k) fixing the matrices 1 and 160 keep x and y;
  * inner shear t -> t + s at the single atom (b = 0 kept): x -> x + y;
  * inner GL2 for the triple atom: (x, y) -> any ordered basis of D,
    the three colours of the triple are permuted;
  * d -> d + a: the same product (absorbed into tau, ups).
Matrices are 9-bit, column j in bits 3j..3j+2 (as in proj.cpp).
"""
import sys
from itertools import product

def mv(m, v):
    r = 0
    for j in range(3):
        if v >> j & 1:
            r ^= (m >> (3 * j)) & 7
    return r

def mm(g, m):
    return sum(mv(g, (m >> (3 * j)) & 7) << (3 * j) for j in range(3))

def inv(m):
    for x in range(512):
        if mm(m, x) == 0b100010001:
            return x
    return None

GL = [m for m in range(512) if inv(m) is not None]
assert len(GL) == 168
I = 0b100010001

def cross(u, v):
    b = lambda x, i: x >> i & 1
    return ((b(u,1)&b(v,2))^(b(u,2)&b(v,1))) | ((b(u,2)&b(v,0))^(b(u,0)&b(v,2))) << 1 | ((b(u,0)&b(v,1))^(b(u,1)&b(v,0))) << 2

stab = [(g, k) for g in GL for k in GL
        if mm(mm(g, 1), inv(k)) == 1 and mm(mm(g, 160), inv(k)) == 160]
print("pairs (g,k) fixing 1 and 160:", len(stab))
ks = sorted({k for g, k in stab})
print("distinct point changes k:", len(ks))
orb3 = sorted({mv(k, 3) for k in ks})
print("orbit of the left point 3 under these k:", orb3)

# case 1 survivors (from the rebuild and from ausgabe.txt)
surv1 = [(x, 161, a) for x in (1, 160) for a in (3, 5, 7)]
ok = True
for x, y, a in surv1:
    x2 = x if x == 1 else x ^ y            # shear to x = 1
    assert (x2, y) == (1, 161)
    hit = [k for k in ks if mv(k, a) == 3]
    ok &= bool(hit)
print("case 1: every survivor maps to (1,161), left 3:", ok)

# the reference point d: with a = 3 the classes d mod 3 are {1,2}, {4,7}, {5,6};
# survivors have a x d = 4, i.e. d in {1, 2}: normal form d = 1
print("case 1: d with 3 x d = 4:", [d for d in range(1, 8) if cross(3, d) == 4])

# case 2: the 36 survivors are all ordered bases (x, y) of D times
# (a, d) with a in {3,5,7} and d in the two lifts of one class
D = {1, 160, 161}
pairs = [(x, y) for x in D for y in D if x != y]
print("case 2: ordered bases of D:", len(pairs), "(one GL2 orbit)")
print("case 2: delta values per left point:",
      {a: [d for d in range(1, 8) if cross(a, d) == cross(a, 1)] for a in (3, 5, 7)})
