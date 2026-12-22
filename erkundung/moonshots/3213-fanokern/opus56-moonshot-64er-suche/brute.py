"""Independent check of hyp's criterion: for given phi (bits w.r.t. the same V basis as hyp: the
independent path vectors in list order) compute directly the rank of all rank-one tensors A (x) B
with z(A,B) in ker(phi).  Pure Python, slow.  usage: brute.py m file phi..."""
import sys, io64


def path(A, B, m):
    c0 = sum(((A >> (i * 2)) & 1) << i for i in range(3)); c1 = sum(((A >> (i * 2 + 1)) & 1) << i for i in range(3))
    r0, r1 = B & ((1 << m) - 1), B >> m
    def outer(p, y, off):
        v = 0
        for i in range(3):
            if p >> i & 1:
                v |= y << (off + i * m)
        return v
    return outer(c0, r1, 0) | outer(c1, r0, 3 * m) | outer(c0 ^ c1, r0 ^ r1, 6 * m)


def prod(A, B, m):
    v = 0
    for a in range(6):
        if A >> a & 1:
            v |= B << (a * 2 * m)
    return v


def main():
    m = int(sys.argv[1]); _, terms = io64.load_txt(sys.argv[2]); r = len(terms)
    basis, ech = [], {}  # ech: top bit -> (vec, coordmask)
    for A, B, *_ in terms:
        v, c = path(A, B, m), 0
        while v:
            h = v.bit_length()
            if h not in ech:
                ech[h] = (v, c ^ (1 << len(basis))); basis.append(v); break
            v ^= ech[h][0]; c ^= ech[h][1]
    def coords(v):
        c = 0
        while v:
            h = v.bit_length(); v ^= ech[h][0]; c ^= ech[h][1]
        return c
    def inV(v):
        while v:
            h = v.bit_length()
            if h not in ech: return False
            v ^= ech[h][0]
        return True
    for phi in map(int, sys.argv[3:]):
        gens = []
        for A in range(1, 64):
            # Y_A cap ker phi: solve by enumerating a basis of Y_A via elimination of unit images
            imgs = []
            for b in range(2 * m):
                imgs.append(b)
            # basis of Y_A by Gaussian elimination on residues modulo V
            red = {}
            def resid(v):
                while True:
                    hs = [h for h in ech if v >> (h - 1) & 1]
                    if not hs: return v
                    h = max(hs); v ^= ech[h][0]
            piv, kern = {}, []
            for b in range(2 * m):
                v, c = resid(path(A, 1 << b, m)), 1 << b
                while v:
                    h = v.bit_length()
                    if h not in piv: piv[h] = (v, c); break
                    v ^= piv[h][0]; c ^= piv[h][1]
                if not v: kern.append(c)
            # restrict to ker phi
            odd = [B for B in kern if bin(coords(path(A, B, m)) & phi).count('1') % 2]
            even = [B for B in kern if B not in odd]
            sel = even + [odd[0] ^ B for B in odd[1:]]
            gens += [prod(A, B, m) for B in sel]
        e = {}
        for v in gens:
            while v:
                h = v.bit_length()
                if h not in e: e[h] = v; break
                v ^= e[h]
        print(phi, 'rank', len(e), 'hit' if len(e) == r - 1 else '')


if __name__ == "__main__":
    main()
