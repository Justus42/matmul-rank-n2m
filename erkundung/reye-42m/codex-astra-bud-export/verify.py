"""Check the full scaled Brent tensor from each file in isolation."""
import json
import sys
from pathlib import Path


def multiply(x, y):
    # Polynomial multiplication in F_2[t], low bit first.
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        y >>= 1
    return z


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError('duplicate key')
    return dict(pairs)


def check(path):
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    n, h, m = data['shape']
    ring, d = data['ring'], data['scale']
    if ring not in ('q','gf2','f2t') or type(d) is not int or d <= 0:
        raise ValueError('bad ring or scale')
    if ring == 'gf2' and d != 1:
        raise ValueError('bad binary scale')
    sizes = n*h, h*m, n*m
    tensor = [0] * (sizes[0]*sizes[1]*sizes[2])
    for term in data['terms']:
        if len(term) != 3:
            raise ValueError('bad term')
        factors = []
        for v, size in zip(term,sizes):
            row = []
            for key, x in v.items():
                i = int(key)
                if str(i) != key or not 0 <= i < size or type(x) is not int or not x:
                    raise ValueError('bad coefficient')
                if (ring == 'gf2' and x != 1) or (ring == 'f2t' and x < 0):
                    raise ValueError('bad bit encoding')
                row.append((i,x))
            if not row:
                raise ValueError('zero factor')
            factors.append(row)
        u,v,w = factors
        for i,x in u:
            for j,y in v:
                start = (i*sizes[1]+j)*sizes[2]
                if ring == 'q':
                    xy = x*y
                    for k,z in w:
                        tensor[start+k] += xy*z
                else:
                    xy = multiply(x,y)
                    for k,z in w:
                        tensor[start+k] ^= multiply(xy,z)
    for i in range(n):
        for j in range(h):
            for k in range(m):
                index = ((i*h+j)*sizes[1]+j*m+k)*sizes[2]+i*m+k
                tensor[index] -= d
    errors = sum(x != 0 for x in tensor)
    print(path, data['shape'], ring, len(data['terms']), d, len(tensor), errors)
    return errors


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('usage: python verify.py FILE ...')
    sys.exit(int(sum(check(Path(f)) for f in sys.argv[1:]) != 0))
