from itertools import product,combinations
from collections import defaultdict,Counter
def cross(a,b):
    return sum(((((a>>j)&1)*((b>>k)&1))^(((a>>k)&1)*((b>>j)&1)))<<i for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
def dot(a,b): return (a&b).bit_count()%2
def mul(a,b):
    c=0
    while b:
        if b&1:c^=a
        a<<=1;b>>=1
    return c
def det(rows):
    a,b,c=rows
    return mul(a[0],mul(b[1],c[2])^mul(b[2],c[1]))^mul(a[1],mul(b[0],c[2])^mul(b[2],c[0]))^mul(a[2],mul(b[0],c[1])^mul(b[1],c[0]))
def coord(a,b):return tuple(((a>>i)&1)|(((b>>i)&1)<<1) for i in range(3))
FR=list((a,b) for a,b in product(range(1,8),repeat=2) if a!=b)
ACT=[coord(a,b) for a,b in FR]+[coord(4,0)]
DS=[sum(1<<j for j in c) for c in combinations(range(43),3) if det([ACT[j] for j in c])]
def spans(m): return any(m&t==t for t in DS) if m.bit_count()>=3 else False
G=(1,2)
def gen(labels):
    out=defaultdict(list)
    for i,(a,b) in enumerate(FR):
        for c,d in labels:
            for x,y in product(range(8),repeat=2):
                k=tuple(cross(v,w)^(flag*g) for v,flag in ((a,c),(b,d)) for w,g in zip((x,y),G))
                out[k].append((i,c,d))
    return out
def masks(tr,keep=False):
    labels=list(product(range(2),repeat=2)) if tr else [(0,0),(1,0)]
    tab=gen(labels)
    if not keep:
        print('Dreier' if tr else 'Einzel','Rohpaare',len(tab))
    def checks(a,b):
        for m in ((1,2,3,4,5,6,7) if tr else (1,4,5)):
            flags=(1<<42) if m&3 else 0
            for i,c,d,h in a+b:
                if dot(m,c+2*d+4*h):flags|=1<<i
            if not spans(flags):return False
        return True
    zeros=[(*row,0) for row in tab[(0,)*4]]
    n=0
    for k,entries in sorted(tab.items()):
        entries=[(*row,1) for row in entries]
        if checks(zeros,entries):
            n+=1
            yield k, zeros+entries
    if not keep:print('nach Traegerfilter:',n)
if __name__=='__main__':
    for tr in (False,True):
        v=list(masks(tr))
        print('Histogramm Anzahl Omega-Rahmen mit U=1:', sorted(Counter(len({i for i,c,d,h in z if h}) for k,z in v).items()))
        print('Histogramm Anzahl Normalen mit U=1:', sorted(Counter(len({cross(*FR[i]) for i,c,d,h in z if h}) for k,z in v).items()))

