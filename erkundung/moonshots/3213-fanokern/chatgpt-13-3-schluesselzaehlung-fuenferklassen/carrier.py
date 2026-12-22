from itertools import product
from collections import Counter
import json
# No dependence on previous checker module.
def val(pts,bits):
    x=0
    for j,p in enumerate(pts):
        if bits>>j&1:x^=p
    return x
def cross(p,q):
    return ((p>>1&1)*(q>>2&1)^(p>>2&1)*(q>>1&1))|(((p>>2&1)*(q&1)^(p&1)*(q>>2&1))<<1)|(((p&1)*(q>>1&1)^(p>>1&1)*(q&1))<<2)
def kernel(rows,n):
    b={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in b:x^=b[k]
            else:b[k]=x;break
    K=[]
    for i in range(n):
        if i in b:continue
        x=1<<i
        for k,r in sorted(b.items()):
            if (r&x).bit_count()%2:x|=1<<k
        K.append(x)
    return K
def solve(cols,z):
    B={}
    for i,x in enumerate(cols):
        coeff=1<<i
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j][0];coeff^=B[j][1]
            else:B[j]=(x,coeff);break
    coeff=0
    while z:
        j=z.bit_length()-1
        if j not in B:return None
        z^=B[j][0];coeff^=B[j][1]
    return coeff
def carry(roles,extra,n,U):
    # variables: scalar per pure slot, 3 coords of new right if t=1, epsilon.
    pts=(*extra,1,2);d=len(extra);w=len(roles);nv=w+3*bool(n)+1
    C=[]
    for a,P in roles:
        col=sum(cross(Q,P)<<(3*i) for i,Q in enumerate(pts) if a>>i&1)
        C.append(col)
    if n:
        for j in range(3):
            C.append(sum(cross(P,1<<j)<<(3*(d+i)) for i,P in enumerate((1,2)) if n>>i&1))
    C.append(sum(cross(P,U)<<(3*(d+i)) for i,P in enumerate((1,2))))
    eqs=[sum(1<<j for j,v in enumerate(C) if v>>i&1) for i in range(3*len(pts))]
    K=kernel(eqs,nv)
    assert all(not ((z&r).bit_count()%2) for z in K for r in eqs)
    target=sum((U if z>>(nv-1)&1 else 0)<<(3*i) for i,z in enumerate(K))
    cols=[sum((P if z>>j&1 else 0)<<(3*i) for i,z in enumerate(K)) for j,(a,P) in enumerate(roles)]
    if n:cols.append(sum(((z>>w)&7)<<(3*i) for i,z in enumerate(K)))
    if not target:return None # no inhomogeneous solution, not counted here
    s=solve(cols,target)
    if s is not None:
        chk=0
        for i,col in enumerate(cols):
            if s>>i&1:chk^=col
        assert chk==target
    return s
def test(m,c):
    lab=m['local'][c];t=m['t'][c];n=m['n'][c]
    cl=m['cls'];d=1 if cl==9 and c==1 else 0
    U=next(U for U in range(4,8) if tuple(m['normals'][1])==(cross(1,U),cross(2,U)))
    # t=0, d=0: every nonzero role preserving the label mask.
    if d==0:
        roles=[(a,D) for a,D in product(range(1,4),range(1,8)) if all(val((1,2),a&l) in (0,p,D,p^D) for p,l in lab['labels'] if not n or val((1,2),l&n) in (0,p))]
        s=carry(roles,(),n,U)
        return s is not None, [[[],roles,s]]
    # t=1,d=1: label 3 at 3 requires a single choice of extra coefficient k.
    assert n==3 and (3,3) in map(tuple,lab['labels'])
    out=[]
    for D,k in product(range(1,8),range(2)):
        roles=[(a,p) for a,p in product(range(1,8),range(1,8)) if val((D,1,2),a&(6+k)) in (0,3,p,p^3)]
        s=carry(roles,(D,),n,U);out.append([[D,k],roles,s])
    return all(x[2] is not None for x in out),out
if __name__=="__main__":
    M=[json.loads(l) for l in open("models-stage1.jsonl")];cnt=Counter()
    for m in M:
        cs=[test(m,c) for c in (1,2)]
        U=next(U for U in range(4,8) if tuple(m['normals'][1])==(cross(1,U),cross(2,U)))
        clean=all(not t for a in m['local'] for p,t in a['labels'] if p==U)
        cnt[m['cls'],tuple(m['t']),tuple(x[0] for x in cs),clean]+=1
        if m["cls"]==9 and not all(x[0] for x in cs) and U==4:print("class9 fail",[(D,s) for D,roles,s in cs[0][1] if s is None])
    print(*sorted(cnt.items()),sep="\n")
