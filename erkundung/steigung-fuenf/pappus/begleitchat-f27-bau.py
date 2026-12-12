"""Außerhalb der Stufen, ungeprüft, kein Status.

Build Fable's candidate F27 (claude/fable-e4.md, section 5) as a kernel JSON over GF(11).
Usage: python3 -I begleitchat-f27-bau.py coord > KERN.json
       python3 -I begleitchat-f27-bau.py rand SEED > KERN.json   (random bases of H, H_A, H_B, H_C)
"""
import json, random, sys
p = 11
def cross(u, v):
    return [(u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p]
def norm(v):
    i = next(i for i, x in enumerate(v) if x % p); inv = pow(v[i], p-2, p)
    return [x*inv % p for x in v]
def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % p
A1, A2, A3 = [1,0,0], [0,0,1], [1,5,9]
B1, B2, B3 = [0,1,0], [1,10,1], [1,1,2]
C1, C2, C3 = [1,1,0], [0,1,10], [1,10,9]
meet = lambda P, Q, R, S: norm(cross(cross(P, Q), cross(R, S)))
a_ = meet(A2, C1, A1, C2); b_ = meet(A1, C1, A3, C2); c_ = meet(A1, C3, A3, C1)
print('a\'', a_, 'b\'', b_, 'c\'', c_, file=sys.stderr)
e0, eA, eB, eC = [1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]
add = lambda u, v: [(x+y) % p for x, y in zip(u, v)]
H, HA, HB, HC = [eA, eB, eC], [e0, eB, eC], [e0, eA, eC], [e0, eA, eB]
mode = sys.argv[1] if len(sys.argv) > 1 else 'coord'
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
def basis(B):
    if mode == 'coord': return B
    while True:
        M = [[rng.randrange(p) for _ in range(3)] for _ in range(3)]
        if det(*M): break
    return [[sum(M[i][k]*B[k][j] for k in range(3)) % p for j in range(4)] for i in range(3)]
terms = []
terms += [((A1,B1,C1), eB), ((A1,b_,C1), add(e0,eB))]
terms += [((A1,B3,C3), eC), ((A1,B3,c_), add(e0,eC))]
terms += [((A2,B3,C1), eA), ((a_,B3,C1), add(e0,eA))]
terms += [((A2,B2,C3), w) for w in basis(H)]
terms += [((A2,B1,C2), w) for w in basis(H)]
terms += [((A3,B1,C3), w) for w in basis(H)]
terms += [((A1,B2,C2), w) for w in basis(HA)] + [((a_,B2,C2), add(e0,eA))]
terms += [((A3,B2,C1), w) for w in basis(HC)] + [((A3,B2,c_), add(e0,eC))]
terms += [((A3,B3,C2), w) for w in basis(HB)] + [((A3,b_,C2), add(e0,eB))]
bad = [i for i, (t, w) in enumerate(terms) if det(*t)]
print('terms', len(terms), 'non-collinear', bad, file=sys.stderr)
json.dump({'p': p, 'ell': len(terms), 'points': [list(map(list, t)) for t, _ in terms],
           'weights': [[w[i] for _, w in terms] for i in range(4)]}, sys.stdout)
