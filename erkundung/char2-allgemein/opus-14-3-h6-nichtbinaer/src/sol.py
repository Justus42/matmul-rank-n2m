from itertools import product
SP=(frozenset([0]),frozenset([0,1]),frozenset([0,2]),frozenset([0,3]),frozenset(range(4)))
def dim(s):return len(s).bit_length()-1
def support(K,a):return tuple(c for c in range(3) if a not in K[c])
def coset(K,a):return min(a^x for x in K)
def types(u):
    ys=tuple(range(1,3-u))
    for K in product(SP,repeat=3):
        if K[0]&K[1]&K[2]!={0}:continue
        ds=tuple(2-dim(k) for k in K);th=sum(ds)-2
        if th<2:continue
        ss={a:support(K,a) for a in range(1,4)}
        if any(len(ss[a])<2 or (a in ys and len(ss[a])!=2) for a in (1,2)):continue
        if any(len(ss[a])<2 for a in (1,2,3)):continue
        yield K,ds,th,ys
def dot(a,b):return bin(a&b).count('1')&1
# variable layout: w[c][d] d in {1,2}, 3 bits each: bit index 3*(2c+(d-1))+j
def wval(v,c,d):
    if d==3:return wval(v,c,1)^wval(v,c,2)
    return (v>>(3*(2*c+d-1)))&7
def constraints(K,refs):
    rows=[]
    def lin(f):  # f: function v->bit, build row by evaluating on unit vectors (linear)
        r=0
        for i in range(18):
            if f(1<<i):r|=1<<i
        rows.append(r)
    for c in range(3):
        for d in (1,2,3):
            if d in K[c]:
                for j in range(3):lin(lambda v,c=c,d=d,j=j:(wval(v,c,d)>>j)&1)
    for d in (1,2):
        for j in range(3):lin(lambda v,d=d,j=j:((wval(v,0,d)^wval(v,1,d)^wval(v,2,d))>>j)&1)
    for (lab,l) in refs:  # l=(l0,l1,l2) left points; Y: invisible colours have 0
        for c in range(3):
            if l[c]:lin(lambda v,c=c,lab=lab,p=l[c]:dot(wval(v,c,lab),p))
    return rows
def kernel(rows,n=18):
    # basis of {v: row.v=0 for all rows}
    piv={}
    for r in rows:
        for b,pr in piv.items():
            if r>>b&1:r^=pr
        if r:
            b=r.bit_length()-1
            for bb in list(piv):
                if piv[bb]>>b&1:piv[bb]^=r
            piv[b]=r
    free=[i for i in range(n) if i not in piv]
    basis=[]
    for f in free:
        v=1<<f
        for b,pr in piv.items():
            if dot(pr,v):v|=1<<b
        basis.append(v)
    return basis
def refsets(u,K,ys):
    nulls={a:[c for c in range(3) if a in K[c]][0] for a in ys}
    def yleft(a,P):return tuple(0 if c==nulls[a] else P for c in range(3))
    if u==0:
        for pl in ((1,1),(1,2)):
            yield pl,[(1,yleft(1,pl[0])),(2,yleft(2,pl[1]))]
    elif u==1:
        for q0 in range(1,8):
            for q1 in range(1,8):
                if q0==q1:continue
                yield (1,q0,q1),[(1,yleft(1,1)),(2,(q0,q1,q0^q1))]
    else:
        for r0 in range(1,8):
            for r1 in range(1,8):
                if r0==r1:continue
                yield (1,2,r0,r1),[(1,(1,2,3)),(2,(r0,r1,r0^r1))]
if __name__=="__main__":
    from collections import Counter
    for u in (0,1,2):
        cnt=Counter()
        for K,ds,th,ys in types(u):
            for pl,refs in refsets(u,K,ys):
                b=kernel(constraints(K,refs))
                cnt[(th,ds,len(b))]+=1
        print(u,sorted(cnt.items()))
