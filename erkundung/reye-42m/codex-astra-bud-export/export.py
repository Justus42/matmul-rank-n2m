"""Expand U classes with Strassen and the repository's Hopcroft-Kerr blocks."""
import json
from math import lcm, prod
from buds import sources, read, groups, Path, ROOT


def source(pattern):
    path, = [f for f in sources() if pattern in f.name]
    return read(path)


def sparse(v):
    return {i: x for i, x in enumerate(v) if x}


def small(a, width):
    # All three matrices are row major, including the output.
    if a == 4 and width == 8:
        for term in source('8_r51.json')[1]:
            yield tuple(map(sparse, term))
    elif a == 4 and width == 4:
        path = ROOT.parent / 'verfahren/4x2x4-r26-s001.json'
        for t in json.loads(path.read_text())['products']:
            yield tuple(sparse([int(x) for row in t[k] for x in row]) for k in 'uvw')
    elif a == 3 and width in (3, 4):
        for term in source(f'hk{width}.json')[1]:
            yield tuple(sparse(list(map(int, v))) for v in term)
    elif a == 4 and width == 2:
        for i in (0, 4):
            for u, v, w in small(2, 2):
                yield {k+i:x for k,x in u.items()}, v, {k+i:x for k,x in w.items()}
    elif width == 2:
        yield from [
            ({0:1,3:1}, {0:1,3:1}, {0:1,3:1}),
            ({2:1,3:1}, {0:1}, {2:1,3:-1}),
            ({0:1}, {1:1,3:-1}, {1:1,3:1}),
            ({3:1}, {2:1,0:-1}, {0:1,2:1}),
            ({0:1,1:1}, {3:1}, {0:-1,1:1}),
            ({2:1,0:-1}, {0:1,1:1}, {3:1}),
            ({1:1,3:-1}, {2:1,3:1}, {0:1}),
        ]
        for i in range(2, a):
            for j in range(2):
                for k in range(2):
                    yield {2*i+j:1}, {2*j+k:1}, {2*i+k:1}
    else:
        assert width == 1
        for i in range(a):
            for j in range(2):
                yield {2*i+j:1}, {j:1}, {i:1}


def chunk(a, remaining):
    if a == 2:
        return min(2, remaining)
    if a == 4 and remaining in (2, 8):
        return remaining
    if a == 3 and remaining == 6:
        return 3
    return min(4, remaining)


def expand(terms, p, a, c):
    m = len(terms[0][1]) // 2
    for indices in groups(terms, 0, p):
        u = sparse(terms[indices[0]][0])
        pivot = next(iter(u))
        # Move relative scales into W.
        blocks = []
        for i in indices:
            x, v, w = terms[i]
            ratio = (x[pivot]*pow(u[pivot], -1, p) % p if p
                     else x[pivot]/u[pivot])
            blocks.append((sparse(v), {j:y*ratio for j,y in sparse(w).items()}))
        offset = 0
        remaining = len(blocks)*c
        while remaining:
            size = chunk(a, remaining)
            for left, right, out in small(a, size):
                alpha = {(i//2*a+j//2)*4+i%2*2+j%2:x*y
                         for i,x in u.items() for j,y in left.items()}
                result = [alpha]
                for axis, matrix, height in [(0,right,2),(1,out,a)]:
                    acc = {}
                    for j,y in matrix.items():
                        block, col = divmod(offset+j%size, c)
                        for i,x in blocks[block][axis].items():
                            pos = ((i//m*height+j//size)*m+i%m)*c+col
                            acc[pos] = acc.get(pos,0) + x*y
                    result.append(acc)
                yield result
            remaining -= size
            offset += size


def encode(terms, p, poly):
    if p:
        return 1, [[{i:x%p for i,x in v.items() if x%p} for v in t] for t in terms]
    if poly:
        def denominator(v):
            ds = iter(x.denom for x in v.values())
            d = next(ds)
            for other in ds:
                d = d.lcm(other)
            return d

        def integer(x):
            assert x.denom == 1
            return sum(1 << i for i, in x.numer.to_dict())

        def join(ds):
            d = ds[0]
            for other in ds[1:]:
                d = d.lcm(other)
            return d
    else:
        def denominator(v):
            return lcm(*(x.denominator for x in v.values()))

        def integer(x):
            assert x.denominator == 1
            return int(x)

        def join(ds):
            return lcm(*ds)

    scales = [[denominator(v) for v in t] for t in terms]
    total = join([prod(s) for s in scales])
    for term, scale in zip(terms, scales):
        scale[2] *= total // prod(scale)
        for v, d in zip(term, scale):
            for i, x in list(v.items()):
                if x:
                    v[i] = integer(x*d)
                else:
                    del v[i]
    return (sum(1 << i for i, in total.to_dict()) if poly else total), terms


def build(pattern, a, c):
    p, base = source(pattern)
    n, m = len(base[0][0])//2, len(base[0][1])//2
    poly = 'f2t' in pattern
    ring = 'f2t' if poly else f'gf{p}' if p else 'q'
    scale, terms = encode(list(expand(base,p,a,c)),p,poly)
    dims = [n*a,4,m*c]
    name = f'{n*a}x4x{m*c}_r{len(terms)}_{ring}.json'
    data = dict(shape=dims, ring=ring, scale=scale, terms=terms)
    Path(name).write_text(json.dumps(data,separators=(',',':')).replace('],[','],\n[')+'\n')
    print(name,scale,flush=True)


if __name__ == '__main__':
    build('15-r74-z2',2,1)
    build('15-r74-f2t',2,1)
    build('17-r84-gf2',2,1)
    build('108_q',3,1)
    build('89_q',3,2)
    build('15-r74-z2',3,2)
    build('16-r79-z2',3,2)
    build('15-r74-f2t',3,2)
    build('16-r79-f2t',3,2)
    build('15-r74-z2',4,2)
    build('16-r79-z2',4,2)
    build('8_r51.json',4,4)
