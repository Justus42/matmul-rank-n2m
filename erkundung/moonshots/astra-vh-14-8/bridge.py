"""Find explicit changes of coordinates to the older h=6 tables."""
import sys
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / 'char2-allgemein'
sys.path.insert(0, str(ROOT / 'opus-14-8-d2'))
from h6inst import basis, combine, dot, evaluate, kernel, span


def change(table, cols):
    xs = kernel(table, 18)
    for star in range(16, 64):
        if len(basis(image(x, star) for x in xs)) != 1:
            continue
        w = next(iter(basis(image(x, star) for x in xs).values()))
        for g in (16, 32, 48):
            if (g >> 4) == (star >> 4):
                continue
            for rows in permutations(range(1,8), 3):
                if len(basis(rows)) != 3 or apply(rows,w) != 1:
                    continue
                converted = [sum(apply(rows,image(x,f)) << (3*i)
                                 for i,f in enumerate((g,1,2,4,8))) |
                             ((image(x,star) != 0) << 15) for x in xs]
                rel = span(kernel(converted,16))[1:]
                if len(rel) != 3:
                    continue
                r = next((v for v in rel if (v & 32775)==1),None)
                s = next((v for v in rel if (v & 32775)==32768),None)
                if r is None or s is None:
                    continue
                actual = [((r >> i)&7) | (((s >> i)&7)<<3) for i in (3,6,9,12)]
                if set(span([1]+actual)) == set(span([1]+list(cols))):
                    return star,g,rows,actual


def image(x,f):
    return combine(f,[evaluate(x,i) for i in range(6)])


def apply(rows,w):
    return sum(dot(r,w)<<i for i,r in enumerate(rows))


def main():
    for line in (ROOT / 'opus-14-8-d2/ref/h6-tables.txt').read_text().splitlines():
        if line.endswith('witness'):
            table = tuple(map(int,line.split()[1:5]))
            for cols in ((2,40),(2,44),(2,4,24)):
                witness = change(table,cols)
                if witness:
                    print(table,cols,witness)


if __name__ == '__main__':
    main()
