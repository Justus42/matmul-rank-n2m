# Außerhalb der Stufen, ungeprüft, kein Status.
"""Sanity test of the Rado filter in filt.py: random decompositions A (x) F_2^8 = B_2 (+) sum P (x) Y_P
must pass, and random data that fail the exact rank test must be detected by brute force on small cases."""
import random
from filt import colour2_ok, rado_data, rado_ok, tens, add

random.seed(1)
passed = tried = 0
while passed < 200:
    tried += 1
    R = [random.randint(1, 7) for _ in range(8)]
    V = [1 << j for j in range(8)]
    random.shuffle(V)
    B2 = colour2_ok(R, V)
    if B2 is None:
        continue
    m = {P: 0 for P in range(1, 8)}
    Y = {P: [] for P in range(1, 8)}
    basis = list(B2)
    for _ in range(200):
        if len(basis) == 24:
            break
        P = random.randint(1, 7)
        y = random.randint(1, 255)
        if add(basis, tens(P, y)):
            m[P] += 1
    if len(basis) < 24:
        continue
    t, f = rado_data(B2, (1, 1), [])
    assert rado_ok(t, f, m, (1, 1)), (R, m)
    passed += 1
print("rado positive test ok", passed, tried)

# (N1) cross-check: NP against the definition A (x) r in B_2 + P (x) F_2^8, brute force
from filt import NP, reduce
for trial in range(300):
    w = random.choice([6, 7, 8])
    R = [random.randint(1, 7) for _ in range(8)]
    V = [1 << j for j in range(w)] + [random.randint(1, (1 << w) - 1) for _ in range(8 - w)]
    P = random.randint(1, 7)
    span = []
    for Rj, vj in zip(R, V):
        add(span, tens(Rj, vj))
    for x in range(8):
        add(span, tens(P, 1 << x))
    brute = [r for r in range(1, 1 << w) if all(reduce(span, tens(a, r)) == 0 for a in (1, 2, 4))]
    assert brute == NP(P, R, V, w), (R, V, P)
print("N1 cross-check ok")
