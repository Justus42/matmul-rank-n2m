"""Convert between fg.c text (bit strings) and the 'A B C' text format of this folder; standard algorithm."""
import sys, io64


def fg2abc(fn):
    L = open(fn).read().split('\n'); m, r = map(int, L[0].split()); out = []
    for k in range(r):
        u, v, w = L[1 + k].split()
        out.append(tuple(sum(1 << q for q, ch in enumerate(s) if ch == '1') for s in (u, v, w)))
    return m, out


def abc2fg(fn, m, terms):
    with open(fn, 'w') as f:
        f.write(f'{m} {len(terms)}\n')
        for A, B, C in terms:
            f.write(' '.join(''.join(str(x >> q & 1) for q in range(n)) for x, n in ((A, 6), (B, 2 * m), (C, 3 * m))) + '\n')


def standard(m):
    return [(1 << (i * 2 + j), 1 << (j * m + l), 1 << (i * m + l)) for i in range(3) for j in range(2) for l in range(m)]


if __name__ == '__main__':
    if sys.argv[1] == 'std':
        m = int(sys.argv[2]); abc2fg(sys.argv[3], m, standard(m))
    elif sys.argv[1] == 'to_abc':
        m, t = fg2abc(sys.argv[2]); assert io64.brent_errors(m, t) == 0; io64.write_txt(sys.argv[3], m, t, 'from fg')
    elif sys.argv[1] == 'to_fg':
        m, t = io64.load_txt(sys.argv[2]); abc2fg(sys.argv[3], m, t)
