"""Simultaneous path and output tests for the linear rank-one pencil."""
import sys
from pathlib import Path
from itertools import combinations
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[2] / 'char2-allgemein'
sys.path.insert(0, str(ROOT / 'opus-14-8-d2'))
import h6inst as lin
from h6inst import basis, bits, remainder, tensor, split
sys.path.insert(0, str(ROOT / 'opus-vh-14-8'))
import grad1


def forms():
    for g, z, space in grad1.orbits(4):
        if (g, z) != (1, 2):
            continue
        cols = grad1.complement_basis(space, g)
        if not any(x & 8 for x in cols):
            continue
        yield tuple(cols)


def relations(cols):
    # Four constants followed by G and w xi, coordinate-major.
    rows = [16, 32, 1 << 11, 1 << 17]
    for j, col in enumerate(cols):
        for i in bits(col):
            rows[i // 3] |= 1 << (6 * (i % 3) + j)
    return tuple(rows)


def pure_rank(pure):
    return len(basis(tensor(p,x,18) for p in pure for x in pure[p]))


def f4(path):
    # Interpolate f(omega) from values at 0, infinity, 1.
    a, rest = split(path,54)
    b, c = split(rest,54)
    return (a ^ b) | ((a ^ c) << 54)


def rank4(paths):
    rows = []
    for path in paths:
        x = f4(path)
        a,b = split(x,54)
        rows.extend((x,b | ((a^b)<<54)))
    return len(basis(rows))//2


def search(cols, targets, rows, blocks, pure, u, out):
    counts = Counter()
    width = len(lin.output_coordinates(targets, ())[1])
    need = width - 15
    reduced = {r[-1]:r[0] for r in rows}
    for size in range(max(1,need-u),5-u):
        for chosen in combinations(blocks,size):
            extra = [v for _,_,vs,*_ in chosen for v in vs]
            paths = [lin.path(v) for v in extra]
            if rank4(paths) < need-u or rank4(paths)>4-u:
                continue
            quotient,piv = lin.output_coordinates(targets,extra)
            assert len(piv)==width
            errors=basis(e for _,_,_,es,_ in chosen for e in es)
            groups=defaultdict(list)
            for v,n,xi,error,left,trace,word in rows:
                comp,dev,t=lin.coordinates(v,n,quotient,piv)
                key=comp | ((dev | (xi<<18) | (remainder(error,errors)<<23))<<216)
                groups[key].append((t,left,xi,trace,word))
            for keys in lin.output_spaces(groups,width,u,counts):
                images=paths+[lin.path(reduced[groups[k][0][4]]) for k in keys if k in groups]
                if rank4(images)!=need:
                    continue
                counts['joint']+=1
                counts['single'] += all(x[1]==1 for x in chosen)
                lin.emit(out, relations(cols), u, chosen, groups, keys, width, pure)
    return counts


def main():
    hist = Counter()
    with open(sys.argv[1], 'w') as stream:
        for cols in forms():
            targets, rows, blocks, pure = lin.model_data(relations(cols))
            extra = [v for _,_,vs,*_ in blocks for v in vs]
            pool = basis([v for v,*_ in rows]+extra)
            if any(remainder(v,pool) for v,_ in targets):
                continue
            width = len(lin.output_coordinates(targets, extra)[1])
            b = pure_rank(pure)
            hist[width,b] += 1
            if width>19 or b<23:
                continue
            out = []
            for u in (1,2):
                counts = search(cols, targets, rows, blocks, pure, u, out)
                print(cols,b,u,counts['joint'],counts['single'],flush=True)
            if out:
                print(*out, sep='\n', file=stream)
    print(sorted(hist.items()))


if __name__ == '__main__':
    main()
