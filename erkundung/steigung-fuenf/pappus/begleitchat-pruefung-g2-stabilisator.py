"""Independent check (Begleitchat): stabiliser algebra {X : X W_tau <= W_tau} for the
11 subspaces W_tau of the G2 block (GF(7)^4), bases as printed in chatgpt-t1-t2-dichte-bloecke.md §5.
Condition: X a lies in W for each basis vector a, i.e. P X a = 0 with P a projection onto a complement."""
p = 7
W = ["1003 0100 0010", "1360", "1031 0106", "1000 0100 0010 0001", "1003 0100 0010",
     "1030 0100 0001", "1006 0106 0014", "1033 0130", "1360", "1030 0100 0001", "1000 0100 0010 0001"]

def vecs(s):
    return [[int(c) for c in w] for w in s.split()]

def nullspace(rows, n):
    rows = [r[:] for r in rows]; piv = []; r = 0
    for c in range(n):
        f = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if f is None: continue
        rows[r], rows[f] = rows[f], rows[r]
        inv = pow(rows[r][c], -1, p); rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                z = rows[i][c]; rows[i] = [(x - z * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-rows[i][fc]) % p
        basis.append(v)
    return basis

eqs = []
for s in W:
    B = vecs(s)
    ann = nullspace(B, 4)          # b with b.a = 0 for all a in W
    for a in B:
        for b in ann:              # b^T X a = 0, X flattened row-major
            eqs.append([b[i] * a[j] % p for i in range(4) for j in range(4)])
sol = nullspace(eqs, 16)
print("dim stabiliser algebra:", len(sol), "basis:", sol)
