from itertools import product, permutations, combinations

def parity(x): return x.bit_count() & 1
def dot(x,y): return parity(x&y)
def cross(x,y):
    return sum((( (x>>((i+1)%3)&1)*(y>>((i+2)%3)&1)
                ^ (x>>((i+2)%3)&1)*(y>>((i+1)%3)&1))<<i) for i in range(3))
def pair(p):return (p&7,p>>3)
def pack(a,b):return a|(b<<3)
def mix(a,b):return (a^b,b)
def outer(x):
    return ( ((x&1)<<1) | ((x&2)>>1) | (x&4), (x^((x&1)<<1)),
             ((x&1) | ((x&2)<<1) | ((x&4)>>1)) )
def nbr(P):
    a,b=P
    yield b,a
    yield a^b,b
    u,v=pair(a); w,x=pair(b)
    yield pack(v,u),pack(x,w)
    yield pack(u^v,v),pack(w^x,x)
    oa,ob,oc,od=map(outer,(u,v,w,x))
    for j in range(3):
        yield pack(oa[j],ob[j]),pack(oc[j],od[j])
mt=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
iv=(0,1,3,2)
def rank(rows):
    B={}
    for x in rows:
        a=list(x)
        for j in range(len(a)):
            if not a[j]:continue
            if j in B:
                c=a[j]
                a=[d^mt[c][e] for d,e in zip(a,B[j])]
            else:
                B[j]=[mt[iv[a[j]]][e] for e in a]
                break
    return len(B)
def fv(p,z):
    a,b=pair(p)
    return tuple((a>>j&1)^mt[z][b>>j&1] for j in range(3))
local={}
for a,b in permutations(range(1,8),2):
    for d in range(1,8):
        local.setdefault(pack(cross(a,d),cross(b,d)),[]).append((a,b,d))
assert set(local)==set(range(1,64))
print("local triples", {k:sum(len(L)==k for L in local.values()) for k in set(map(len,local.values()))})
todo={(a,b) for a,b in permutations(range(1,64),2)}
result=[]
while todo:
    p=min(todo); orb={p}; stack=[p]
    while stack:
        for x in nbr(stack.pop()):
            if x not in orb:orb.add(x);stack.append(x)
    todo-=orb
    if max(rank([fv(p[0],z),fv(p[1],z)]) for z in range(4))<2:continue
    if any(not(fv(p[0],z)!= (0,0,0) or fv(p[1],z)!=(0,0,0)) for z in (0,1)) or all(not y for _,y in map(pair,p)):
        continue # common binary linear factor
    marks=tuple(sorted(1 if (not a or not b or a==b) else 2
                       for a,b in map(pair,(*p,p[0]^p[1]))))
    result.append((p,len(orb),marks))
def span(B):
    S={0}
    for b in B:S |= {b^s for s in S}
    return S
def spaces(n,k):
    # Unique RREF via canonical pivot tuple, pivot is largest nonzero bit.
    for piv in __import__('itertools').combinations(range(n),k):
        q=set(piv)
        opts=[[1<<p|sum(((m>>i)&1)<<k for i,k in enumerate(lo))
               for m in range(1<<len(lo))]
              for p in piv for lo in [[j for j in range(p) if j not in q]]]
        for rows in product(*opts):yield span(rows)-{0}
def signature_linear(B):
    return all(len(set(g))==1 for g in B) and (B[0][0]^B[1][0]^B[2][0])==0
def g1(P,n,x):
    ls,lt=pair(n)
    blocks=[]
    for F in (*P,P[0]^P[1]):
        block=[]
        for a,b,d in local[F]:
            bv=dot(b,ls); bw=dot(b,lt); xd=dot(x,d)
            v=dot(lt,d)
            block.append((v*dot(x,a)^xd*bv)|((v*dot(x,b)^xd*bw)<<1))
        blocks.append(block)
    return signature_linear(blocks)
norms=(1,2,3)
act={n:[(a,b) for a,b in permutations(range(1,8),2) if cross(a,b)==n] for n in norms}
def g0(cs,n,x):
    ls,lt=pair(n&63); ll=n>>6
    L=[(ls if cs[0]>>j&1 else 0)^(lt if cs[1]>>j&1 else 0)^(ll if len(cs)>2 and cs[2]>>j&1 else 0) for j in range(3)]
    L0,L1,L2=L
    blocks=[]
    for sig in norms:
        block=[]
        for a,b in act[sig]:
            xa,xb=dot(x,a),dot(x,b)
            L2a,L2b=dot(L2,a),dot(L2,b)
            block.append((xa*(L2a^dot(L1,b)) ^ xb*dot(L0,b)) |
                         ((xb*L2a ^ xa*L2b)<<1))
        blocks.append(block)
    return signature_linear(blocks)
def pair_rank(n,r):
    L=[(n>>(3*i))&7 for i in range(r)]
    return len(span(L)).bit_length()-1
def bad_pairs(r,test):
    bad=set()
    for n in range(1,1<<(3*r)):
        good=[x for x in range(1,8) if test(n,x)]
        if good and (pair_rank(n,r)>1 or len(span(good))==8):
            bad.add(n)
    return bad

def counts(k,bad):
    out={}
    for V in spaces(6,k):
        if V&bad:continue
        gr=max(rank([fv(n,z) for n in V]) for z in range(4))
        out[gr]=out.get(gr,0)+1
    return sorted(out.items())

for P,size,marks in result:
    bad=bad_pairs(2,lambda n,x:g1(P,n,x))
    print("e1",P,size,marks,"bad",len(bad),"dim3",counts(3,bad),"dim4",counts(4,bad))
assert len(result)==5 and sum(z[1] for z in result)==3738
for cs in [P[:2] for P in sorted({tuple(sorted((p,q,p^q)))
              for p,q in combinations(range(1,8),2)})]+[(1,2,4)]:
    bad=bad_pairs(len(cs),lambda n,x:g0(cs,n,x))
    print("e0",cs,"bad",len(bad),"any X",sum(any(g0(cs,n,x) for x in range(1,8)) for n in range(1,1<<(3*len(cs)))))
    assert not bad
