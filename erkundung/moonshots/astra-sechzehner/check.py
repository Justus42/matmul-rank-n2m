"""Binary product bases. Integers store vectors, lowest bit first."""
from itertools import product


def outer(a, b, width):
    return sum(b << (i * width) for i in range(a.bit_length()) if a >> i & 1)


def tensor(t, m):
    p, q, u, v = t
    return outer(p | q << 3, v | u << m, 2*m)


def reduce_column(x, basis):
    mask = 0
    while x and x.bit_length() in basis:
        y, z = basis[x.bit_length()]
        x ^= y
        mask ^= z
    return x, mask


def targets(m):
    for i, j in product(range(3), range(m)):
        yield (1 << (2*m*i+j)) | (1 << (2*m*(i+3)+m+j))


def span(columns):
    basis = {}
    for value in columns:
        x, _ = reduce_column(value, basis)
        if x:
            basis[x.bit_length()] = x, 0
    return basis


def require(test, label):
    if not test:
        raise ValueError(label)


def brent(rows):
    for bit, target in enumerate(targets(6)):
        value = 0
        for p,q,u,v,c in rows:
            if c >> bit & 1:
                value ^= tensor((p,q,u,v), 6)
        require(value == target, "Brent")


def group(rows):
    sums = {}
    matrix = 0
    for p,q,u,v,c in rows:
        require(p and q and p != q, "Omega")
        for color,(point,right) in enumerate(((p,u),(q,v),(p^q,u^v))):
            key = color,point
            sums[key] = sums.get(key,0) ^ right
        matrix ^= outer(p,v,6)
    require(not any(sums.values()), "group")
    return matrix


def main():
    with open("witness.txt", encoding="ascii") as f:
        rows = [tuple(map(int,line.split())) for line in f]
    require(len(rows) == 58, "length")
    paths = []
    for p,q,u,v,c in rows:
        require(0 <= p < 8 and 0 <= q < 8 and 0 <= u < 64 and
                0 <= v < 64 and 0 < c < 2**18, "range")
        # Polynomial coefficients of G(s)(u+s*v) = (a+s*b)(p+s*q).
        require(any((u&7, (u>>3)^(v&7), v>>3) == (a*p, (a*q)^(b*p), b*q)
                    for a,b in product(range(2),repeat=2)), "transporter")
        paths.append(outer(p,u,6) | (outer(q,v,6)<<18) |
                     (outer(p^q,u^v,6)<<36))
    require(len(span(tensor(row[:4],6) for row in rows)) == 58, "rank")
    brent(rows)
    dim = len(span(paths))
    theta = sum(len(span((z>>shift)&0x3ffff for z in paths))
                for shift in (0,18,36)) - dim
    require((dim,theta) == (40,2), "dimensions")
    print("m=6 r=58 independent Brent G(s) dimV=%d theta=%d" % (dim,theta))
    first = group(rows[:8])
    second = group(rows[8:14])
    require(first == outer(3,8,6), "first matrix")
    require(second == outer(1,2,6)^outer(2,1,6), "second matrix")
    require(not reduce_column(second,span(paths))[0], "pure path")
    print("x: group N=(e1+e2)*f4^T pairing=s")
    print("y: group N=e1*f2^T+e2*f1^T pure path (N,0,0)")
    bad = rows.copy()
    bad[0] = (*rows[0][:4],rows[0][4]^1)
    for check,data in [(brent,bad),(group,rows[1:8])]:
        try:
            check(data)
        except ValueError as error:
            print("rejected:",error)
        else:
            raise ValueError("negative control accepted")


if __name__ == "__main__":
    main()
