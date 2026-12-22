from itertools import product
P,Q=1,1
F=range(1,8)
frames=[(p,q) for p in F for q in F if p!=q]
keys=[(p,q,a,b) for p,q in frames for a,b in product(range(4),repeat=2) if a or b]
def para(a): return a.bit_count()%2
def ten(p,q,x,y):
    v=p|q<<3
    return (v if x else 0)^(v<<6 if y else 0)
def path(v):
    a,b,c,d=[v>>(3*i)&7 for i in range(4)]
    return a,d,a^b^c^d
def pure(c,P):
    for p,q,x,y in product([0,P],[0,P],[0,1],[0,1]):
        v=ten(p,q,x,y)
        if path(v)==tuple(P if i==c else 0 for i in range(3)):return v
    assert False
def pack(P,rs):
    a,b,c=rs
    return [ten(P,P,a,b),ten(P,0,a,a^c),ten(0,P,b^c,b)]
types=[]
for R,S in frames:
    if 1 in [R,S,R^S]:continue
    for bits in range(64):
        rs=[[bits>>(3*i+c)&1 for c in range(3)] for i in range(2)]
        packs=[pack(P,rs[0]),pack(Q,rs[1])]
        nu=next(n for n in F if not para(n&R) and not para(n&S))
        mask=[para(nu&p)*para(sum(r<<j for j,r in enumerate(rs[i]))) for i,p in enumerate([P,Q])]
        vals=[]
        for p,q,a,b in keys:
            ts=[a,b,a^b]
            tar=[(P if ts[c]&1 and rs[0][c] else 0)^(Q if ts[c]&2 and rs[1][c] else 0) for c in range(3)]
            poss=set()
            for x,y in product(range(2),repeat=2):
                v=ten(p,q,x,y); cv=path(v)
                e=[cv[i]^tar[i] for i in range(3)]
                if e[0] or e[1] not in [0,R] or e[2] not in [0,S]:continue
                for i in range(2):
                    if a>>i&1:v^=packs[i][1]
                    if b>>i&1:v^=packs[i][2]
                if e[1]:v^=pure(1,R)
                if e[2]:v^=pure(2,S)
                assert path(v)==(0,0,0)
                poss.add(para(nu&(v>>3&7)))
            assert len(poss)<=1
            vals.append(next(iter(poss)) if poss else -1)
        if any(mask) or 1 in vals:types.append((R,S,bits,mask,vals))
# remove identical rows: same mask and same ternary key table
D={}
for t in types:D.setdefault(tuple(t[3]+t[4]),t)
types=list(D.values())
print(len(types),len(keys))
for R,S,bits,mask,vals in types: print(R,S,bits,''.join(str(x) for x in mask),''.join('.' if v<0 else str(v) for v in vals))
