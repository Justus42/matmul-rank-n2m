def rank(rows, width):
    a = list(rows)
    r = 0
    for j in range(width):
        i = next((i for i in range(r, len(a)) if (a[i] >> j) & 1), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        for k in range(r+1, len(a)):
            if (a[k] >> j) & 1:
                a[k] ^= a[r]
        r += 1
    return r

for n, expected in [(3,[136,96]), (4,[712,864])]:
    def rows(x):
        return [(x >> (i*n)) & ((1<<n)-1) for i in range(n)]
    A = 1 | (1 << (n+1))
    counts = [0,0]
    for b in range(1 << (n*n)):
        B = rows(b)
        if rank(B,n)>2 or rank(rows(b^A),n)>2:
            continue
        s = rank([x>>2 for x in B[2:]],n-2)
        assert s <= 1
        counts[s] += 1
    assert counts == expected
    print(n, sum(counts), counts)

# Sieben Fano-Geraden als die Kerne der sieben binären Linearformen.
points = list(range(1,8))
lines = [{p for p in points if (p & ell).bit_count()%2 == 0}
         for ell in points]
assert len(lines)==7 and all(len(L)==3 for L in lines)
assert all(sum(p in L for L in lines)==3 for p in points)
assert all(sum(p in L and q in L for L in lines)==1
           for p in points for q in points if p!=q)
print("Fano: 7 Geraden; pro Punkt 3; pro Punktpaar 1.")
