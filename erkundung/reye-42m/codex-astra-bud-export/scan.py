"""Numerical screening only. No assumption of field compatibility."""
from itertools import product
from math import prod
from sys import argv
from buds import sources, groups, read, Path, re


def key(*dims):
    return tuple(sorted(dims))


def catalogues(lille, ranks):
    html = Path(lille).read_text()
    table = Path(ranks).read_text()
    return [{key(int(a), int(b), int(c)): int(r) for a,b,c,r in rows}
            for rows in (re.findall(r'<td data-col="name"><a [^>]+>&lang;(\d+)&times;(\d+)&times;(\d+):(\d+)&rang;', html),
                         re.findall(r'`(\d+)x(\d+)x(\d+)`\s*\|\s*\d+\s*\|\s*\d+\s*\|\s*(\d+)', table))]


def scan(table, n, m, sizes):
    limit = max(max(k) for k in table)
    for a,b,c in product(range(1, limit//n+1),range(1, limit//2+1),range(1,limit//m+1)):
        target = key(n*a,2*b,m*c)
        if target not in table or a*b*c == 1:
            continue
        cost = [0]
        for k in range(1, max(sizes)+1):
            dims = key(a,b,c*k)
            fallback = 7*(dims[2]//2)+4*(dims[2]%2) if dims[:2] == (2,2) else prod(dims)
            cost.append(min([min(table.get(dims, fallback), fallback)] +
                            [cost[i]+cost[k-i] for i in range(1,k)]))
        rank = sum(cost[k] for k in sizes)
        yield target, (a,b,c), rank, table[target], sum(sizes)*cost[1]


if __name__ == '__main__':
    for table in catalogues(*argv[1:]):
        print(len(table))
        seen = set()
        for path in sources():
            p, terms = read(path)
            n, m = len(terms[0][0])//2, len(terms[0][1])//2
            sizes = tuple(sorted(map(len, groups(terms,0,p))))
            if (n,m,sizes) in seen:
                continue
            seen.add((n,m,sizes))
            rows = list(scan(table,n,m,sizes))
            print(n,m,len(rows),[r for r in rows if r[2]<min(r[3:])])
