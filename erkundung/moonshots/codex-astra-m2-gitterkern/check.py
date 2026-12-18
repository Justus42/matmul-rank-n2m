"""Contract all coefficients from a standalone F_10007 product file."""
import json
import sys
from pathlib import Path


def check(path):
    data = json.loads(Path(path).read_text())
    m,p = data['m'],data['p']
    if p != 10007 or type(m) is not int or m <= 0 or not data['terms']:
        raise ValueError(path)
    tensor = [0]*(8*2*m*4*m)

    def entries(matrix,h,w):
        if len(matrix)!=h or any(len(row)!=w for row in matrix):
            raise ValueError('shape')
        for i,row in enumerate(matrix):
            for j,x in enumerate(row):
                if type(x) is not int:
                    raise ValueError('coefficient')
                if x:
                    yield i*w+j,x

    for a,b,c in data['terms']:
        out = list(entries(c,4,m))
        right = list(entries(b,2,m))
        for i,x in entries(a,4,2):
            for j,y in right:
                offset = (i*2*m+j)*4*m
                for k,z in out:
                    tensor[offset+k] += x*y*z
    for i in range(4):
        for j in range(2):
            for k in range(m):
                tensor[((2*i+j)*2*m+j*m+k)*4*m+i*m+k] -= 1
    bad = sum(x%p != 0 for x in tensor)
    print(path,'products',len(data['terms']),'equations',len(tensor),'violations',bad)
    if bad:
        raise SystemExit(1)


for path in sys.argv[1:]:
    check(path)
