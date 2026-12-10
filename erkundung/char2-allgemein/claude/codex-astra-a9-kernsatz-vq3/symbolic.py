"""One-parameter rank obstruction in the single triple chart, over F_2(t)."""
from itertools import combinations_with_replacement
from functools import reduce
from time import monotonic

from sympy import GF

field = GF(2).frac_field("t")
t, = field.gens
zero, one = field.zero, field.one


def scalar(bits):
    return sum((t**i for i in range(bits.bit_length()) if bits & (1 << i)), zero)


def solve(matrix, rhs):
    """Solve a square system with several right hand sides over the function field."""
    rows = [list(a) + list(b) for a, b in zip(matrix, rhs)]
    size = len(rows)
    for j in range(size):
        pivot = next(i for i in range(j, size) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        d = rows[j][j]
        rows[j][j:] = [x/d if x else zero for x in rows[j][j:]]
        for i, row in enumerate(rows):
            if i != j and row[j]:
                m = row[j]
                row[j:] = [x + m*y if y else x for x, y in zip(row[j:], rows[j][j:])]
    return [r[size:] for r in rows]


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), zero)


def cross(a, b):
    return [a[(i+1) % 3]*b[(i+2) % 3] + a[(i+2) % 3]*b[(i+1) % 3] for i in range(3)]


def frame(n):
    a = [one, zero, zero]
    i = 1 if n[1] else 2
    a[i] = n[0]/n[i]
    return a, [zero, n[2], n[1]]


def columns(n):
    a, d = frame(n)
    pairs = list(combinations_with_replacement(range(3), 2))
    factors = ([a[i]*a[j] for i,j in pairs],
               [a[i]*d[j]+d[i]*a[j] for i,j in pairs],
               [d[i]*d[j] for i,j in pairs])
    return [[x*y**2 for x in factor for y in n] for factor in factors]


def product(values):
    out = one
    for v in values:
        out *= v
    return out


def main():
    start = monotonic()
    # Coefficients in binary polynomial notation, e.g. 3 = 1+t.
    regular = [[0,1,0],[0,0,1],[0,1,1],[1,1,2],[1,3,1],[1,2,3]]
    defect = [[1,4,13],[1,8,8],[1,5,10],[1,10,12]]
    regular, defect = [[list(map(scalar, n)) for n in group] for group in (regular, defect)]
    # For B_L = G_L/c_L, interpolate its coefficients linearly in rho_H=1/t_H.
    monomials = list(combinations_with_replacement(range(3), 3))
    evaluation = [[n[i]*n[j]*n[k] for i,j,k in monomials] for n in regular+defect]
    solve(evaluation, [[] for _ in evaluation])  # ten nonzero pivots
    interpolation = []
    for n in regular:
        a, d = frame(n)
        rows, rhs = [], []
        for j,h in enumerate(defect):
            u,v = dot(h,a),dot(h,d)
            rows.append([v**3,u*v**2,u**2*v,u**3])
            determinant_product = product(dot(h,cross(n,m)) for m in regular if m!=n)
            assert determinant_product
            rhs.append([determinant_product if i==j else zero for i in range(4)])
        interpolation.append(solve(rows,rhs))
    # Three lines through (1,0,0) have a mark there, so B_L has factor u.
    constraints = [m[0] for m in interpolation[:3]]
    weights = [one]+[x[0] for x in solve([r[1:] for r in constraints],[[r[0]] for r in constraints])]
    assert all(weights)
    cubics = []
    for coeff in interpolation:
        b = [dot(row,weights) for row in coeff]
        f = [x/b[3] for x in b[:3]]
        assert f[0] != f[1]*f[2]  # separability in characteristic two
        cubics.append(f)
    # In the regular-line basis (A², A*d+d*A, d²) the marked vector is
    # (1,s,s²). Multiplication by s therefore has companion last row (f0,f1,f2).
    blocks = [columns(n) for n in regular]
    keep = [(l,j) for l in range(6) for j in range(3) if (l,j)!=(2,0)]
    # The omitted column is the third copy direction at the triple point.
    # Trace eliminates the very last ambient coordinate (22,2).
    basis = list(zip(*(blocks[l][j][:-1] for l,j in keep)))
    sample = [(0,0),(0,1),(0,2),(1,0)]
    targets = [columns(defect[h])[j][:-1] for h,j in sample]
    coords = list(zip(*solve(basis,list(zip(*targets)))))
    images = []
    for (h,_), coord in zip(sample,coords):
        entries = [[zero]*3 for _ in regular]
        for (l,j),x in zip(keep,coord):
            entries[l][j] = x
        out = [zero]*18
        for n,f,base,x in zip(regular,cubics,blocks,entries):
            a,d = frame(n)
            u,v = dot(defect[h],a),dot(defect[h],d)
            sx = [x[1],x[2],dot(f,x)]
            for vec,coeff,shift in zip(base,x,sx):
                w = u*coeff+v*shift
                out = [a+b*w if b and w else a for a,b in zip(out,vec)]
        images.append(out)
    # A nonzero pivot in each column certifies a nonzero four-row minor.
    rows = [list(r) for r in zip(*images)]
    row_ids = list(range(18))
    for j in range(3):
        p = next(i for i in range(j,18) if rows[i][j])
        rows[p],rows[j]=rows[j],rows[p]
        row_ids[p],row_ids[j]=row_ids[j],row_ids[p]
        for i in range(j+1,18):
            if rows[i][j]:
                m = rows[i][j]/rows[j][j]
                rows[i][j:] = [x+m*y for x,y in zip(rows[i][j:],rows[j][j:])]
    last = next(i for i in range(3,18) if rows[i][3])
    print("nonzero minor, ambient rows (zero-based):", row_ids[:3]+[row_ids[last]],flush=True)
    # On this pivot chart rank <= 3 requires all residuals to vanish.
    # Their univariate Groebner basis is the monic gcd of their numerators.
    residuals = [r[3].numer for r in rows[3:] if r[3]]
    common = reduce(lambda a,b: a.gcd(b), residuals)
    print("residual gcd:", common, flush=True)
    # Both factors of this gcd divide determinants required by p_H=6.
    h = defect[0]
    forbidden = dot(h, cross(regular[0],regular[5])) * dot(h, cross(regular[2],regular[4]))
    assert forbidden.denom == one.denom
    assert forbidden.numer % common == 0
    print("saturated univariate ideal on the pivot chart: (1)", flush=True)
    print("seconds:", round(monotonic()-start,3),flush=True)


if __name__ == "__main__":
    main()
