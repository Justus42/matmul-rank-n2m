import itertools,sys
def add(a,b):
    return tuple((x+y)%3 for x,y in zip(a,b))
def smul(t,a):
    return tuple(t*x%3 for x in a)
def span(rows):
    out={(0,)*len(rows[0])}
    for r in rows:
        out={add(x,smul(t,r)) for x in out for t in range(3)}
    return out
S=[]
for l in sys.stdin:
    if not l.startswith('triple '): continue
    L=[tuple(map(int,x)) for x in l.split()[6:]]
    fam=set()
    for w in span(L):
        b=span([w[:9],w[9:]])
        if len(b)==9: fam.add(frozenset(v for v in b if any(v)))
    S.append(fam)
assert len(S)==6
pairs=[(i+1,j+1) for i in range(6) for j in range(i,6) if any(not a&b for a in S[i] for b in S[j])]
assert not pairs,pairs
print(pairs)
