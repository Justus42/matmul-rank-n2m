"""Read/convert/check <3,2,m> schemes over F2.
Text format: one term per line "A B C" (decimal), A: bit i*2+j of u, B: bit j*m+l of v, C: bit i*m+l of w.
Convention as in the repo JSON: X Y = sum_t <u_t,X> <v_t,Y> w_t."""
import json, sys


def load_json(path):
    d = json.load(open(path))
    terms = d.get('products') or d.get('summanden')
    m = len(terms[0]['v'][0])
    out = []
    for t in terms:
        A = sum((int(t['u'][i][j]) % 2) << (i * 2 + j) for i in range(3) for j in range(2))
        B = sum((int(t['v'][j][l]) % 2) << (j * m + l) for j in range(2) for l in range(m))
        C = sum((int(t['w'][i][l]) % 2) << (i * m + l) for i in range(3) for l in range(m))
        out.append((A, B, C))
    return m, out


def load_txt(path):
    m, out = None, []
    for line in open(path):
        if line.startswith('#'):
            for tok in line.split():
                if tok.startswith('m='):
                    m = int(tok[2:])
            continue
        p = line.split()
        if len(p) >= 2:
            out.append(tuple(int(x) for x in p) + ((0,) if len(p) == 2 else ()))
    return m, out


def brent_errors(m, terms):
    """Full check of all 6*2m*3m coefficients of the matrix multiplication tensor."""
    bad = 0
    for i in range(3):
        for j in range(2):
            for jj in range(2):
                for l in range(m):
                    for ii in range(3):
                        for ll in range(m):
                            s = 0
                            for A, B, C in terms:
                                s ^= (A >> (i * 2 + j)) & (B >> (jj * m + l)) & (C >> (ii * m + ll)) & 1
                            want = int(j == jj and ii == i and ll == l)
                            bad += s != want
    return bad


def write_txt(path, m, terms, note=''):
    with open(path, 'w') as f:
        f.write(f'# m={m} r={len(terms)} {note}\n')
        for t in terms:
            f.write(' '.join(map(str, t)) + '\n')


def direct_sum(blocks):
    """Column direct sum of schemes [(m_i, terms_i)]."""
    out, off = [], 0
    M = sum(m for m, _ in blocks)
    for m, terms in blocks:
        for A, B, C in terms:
            r0, r1 = B & ((1 << m) - 1), B >> m
            B2 = (r0 << off) | (r1 << (M + off))
            C2 = 0
            for i in range(3):
                C2 |= ((C >> (i * m)) & ((1 << m) - 1)) << (i * M + off)
            out.append((A, B2, C2))
        off += m
    return M, out


if __name__ == '__main__':
    m, t = (load_json if sys.argv[1].endswith('.json') else load_txt)(sys.argv[1])
    print(sys.argv[1], 'm', m, 'r', len(t), 'brent errors', brent_errors(m, t))
