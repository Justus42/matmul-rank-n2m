"""Binary seven-dimensional coefficient models V for h=7 with dim V_sat=7.

D2 models: normal form (7) of chatgpt-14-8-d-vier.md section 6.3 with
alpha=beta=0 (the other residual tables have fewer than 23 pure directions).
D3 models: the three quotient forms of chatgpt-14-8-d-vier-rest.md section 3.1.
The coordinate conventions follow chatgpt-14-8-d-vier-rest/h7/pencil-gen.py.
Output: one block per model with the seven maps G (three 14-bit row forms on X),
the indices and outer points of the rank-one maps, and the generators of the
allowed basis shifts F_i -> F_i + sum_j s_ij G_(rank-one j).
"""


def basis(xs):
    b = {}
    for x in xs:
        while x:
            i = x.bit_length() - 1
            if i in b:
                x ^= b[i]
            else:
                b[i] = x
                break
    return b


def ker(eq, n):
    b = basis(eq)
    out = []
    for i in range(n):
        if i in b:
            continue
        x = 1 << i
        for j in sorted(b):
            if (b[j] & x).bit_count() & 1:
                x |= 1 << j
        out.append(x)
    return out


def dot(x, y):
    return (x & y).bit_count() & 1


def model2(a, b):
    pts = (a, b)
    n, k, r = 17, 5, 2
    eq = [1 << (3 * i + i) for i in range(3)]
    G = [[1 << (3 * i + j) for j in range(3)] for i in range(k)]
    G += [[(1 << (15 + i)) if p >> j & 1 else 0 for j in range(3)]
          for i, p in enumerate(pts)]
    shifts = [[(i, j)] for i in range(k) for j, p in enumerate(pts)
              if i >= 3 or not (p >> i & 1)]
    return n, eq, G, shifts, pts


def model3(rank, p0):
    pts = (1, 2, 4)
    n, k, r = 15, 4, 3
    V = [1, 2, 4] if rank == 3 else ker([p0], 3)
    eq = [sum(v << (3 * i) for i, v in enumerate(V))]
    G = [[1 << (3 * i + j) for j in range(3)] for i in range(k)]
    G += [[(1 << (12 + i)) if p >> j & 1 else 0 for j in range(3)]
          for i, p in enumerate(pts)]
    cond = [sum(1 << (i * r + j) for i, v in enumerate(V) if v >> j & 1)
            for j in range(r)]
    shifts = [[(i, j) for i in range(k) for j in range(r) if s >> (i * r + j) & 1]
              for s in ker(cond, k * r)]
    return n, eq, G, shifts, pts


def transform(m):
    n, eq, G, sh, pts = m
    X = ker(eq, n)
    assert len(X) == 14
    G = [[sum(dot(y, b) << i for i, b in enumerate(X)) for y in v] for v in G]
    return G, sh, pts


MODELS = [("same-7-7", model2(7, 7)), ("diff-3-5", model2(3, 5)),
          ("diff-3-7", model2(3, 7)), ("D3-3", model3(3, 0)),
          ("D3-2-3", model3(2, 3)), ("D3-2-7", model3(2, 7))]

if __name__ == "__main__":
    print(len(MODELS))
    for name, m in MODELS:
        G, sh, pts = transform(m)
        k = 7 - len(pts)
        print(name, len(pts), *pts)
        print(*(x for g in G for x in g))
        print(len(sh))
        for s in sh:
            print(len(s), *(f"{i} {k + j}" for i, j in s))
