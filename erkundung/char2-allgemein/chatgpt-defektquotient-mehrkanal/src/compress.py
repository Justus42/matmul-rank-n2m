"""Compress the relaxed annihilator curves by explicit binary label equivalences."""
from linear import *
import json,sys
from collections import Counter

def flatten(rows,s):
    return [rows[i][0] for i in range(s)]+[rows[i][1] for i in range(s)]+(list(rows[s]) if len(rows)>s else [])
def transform(K,cols):
    return basis(lincomb(cols,k) for k in K)
def generators(s,q):
    n=2*s+3*q;res=[]
    # Elementary change of basis of the marked linear rows, simultaneously on both halves.
    for i in range(s):
        for j in range(s):
            if i==j:continue
            a=[1<<k for k in range(n)];a[i]^=1<<j;a[s+i]^=1<<(s+j);res.append(a)
    if q:
        for i in range(s):
            for k in (0,1):
                a=[1<<j for j in range(n)];a[2*s+k]^=1<<i;a[2*s+k+1]^=1<<(s+i);res.append(a)
    # Inner binary GL2 generators: z0<->z1 and z0 -> z0+z1.
    a=[1<<k for k in range(n)]
    for i in range(s):a[i],a[s+i]=a[s+i],a[i]
    if q:a[2*s],a[2*s+2]=a[2*s+2],a[2*s]
    res.append(a)
    a=[1<<k for k in range(n)]
    for i in range(s):a[i]^=1<<(s+i)
    if q:a[2*s]^=(1<<(2*s+1))|(1<<(2*s+2))
    res.append(a)
    return res

def canon(K,s,q,cache):
    key=s,q,K
    if key in cache:return cache[key]
    O={K};stack=[K];gs=generators(s,q)
    while stack:
        x=stack.pop()
        for g in gs:
            y=transform(x,g)
            if y not in O:O.add(y);stack.append(y)
    a=min(O)
    for k in O:cache[s,q,k]=a
    return a
def qmap(n,K):
    free=[j for j in range(n) if j not in {x.bit_length()-1 for x in K}]
    return [sum(((red(1<<j,K)>>k)&1)<<i for i,k in enumerate(free)) for j in range(n)]

def pmul(a,b):
    c=0
    while b:
        if b&1:c^=a
        a<<=1;b>>=1
    return c
def det(A):
    if not A:return 1
    out=0
    for i,x in enumerate(A[0]):
        if x:out^=pmul(x,det([r[:i]+r[i+1:] for r in A[1:]]))
    return out
def symbolic_C(rows,h,d):
    # All augmented minors; each equation is linear in coefficient vector.
    pol=[[sum(((c>>j)&1)<<i for i,c in enumerate(row)) for j in range(h)] for row in rows]
    r=len(rows)
    assert any(det([[row[j] for j in S] for row in pol]) for S in combinations(range(h),r))
    eq=[]
    for S in combinations(range(h),r+1):
        cs=[det([[row[j] for j in S if j!=k] for row in pol]) for k in S]
        for l in range(2*r+d+1):
            eq.append(sum((cs[i]>>(l-k)&1)<<(k*h+j) for i,j in enumerate(S) for k in range(d+1) if l>=k))
    return ker(eq,(d+1)*h)

def main(inp,out):
    cache={}; kept={}; raw=Counter()
    for x in map(json.loads,open(inp)):
        nr,h,r,s=x['nr'],x['h'],x['r'],x['sY'];q=r-s
        cols=flatten(x['rows'],s);K=tuple(mapker(cols))
        K=canon(basis(K),s,q,cache)
        k=(nr,h,s,K);raw[(nr,h,s)]+=1
        if k in kept:
            y=kept[k]
            assert all(y[a]==x[a] for a in ('c','s','degree','minK0'))
            continue
        E=qmap(len(cols),K)
        R=[[E[i],E[s+i]] for i in range(s)]+([E[2*s:]] if q else [])
        assert rk(E)==h-x['c']
        B=gf_basis(R,h);assert len(B)==r and not degree_vectors(B,h,0)
        assert not symbolic_C(R,h,0)
        assert basis(symbolic_C(R,h,1))==basis(degree_vectors(B,h,1))
        assert len(degree_vectors(B,h,1))==x['s']
        lowdim=H_sections(R,h,1)-2*x['c'] # independent nonconstant linear directions
        # The u=1 relation lift M_0,M_1,M_2 has homogeneous degree one,
        # not wholly in H0. If lowdim=0, it cannot exist.
        if nr==14 and lowdim==0:
            drop=True
        else:drop=False
        y=dict(nr=nr,h=h,r=r,sY=s,K=list(K),rows=R,c=x['c'],s=x['s'],degree=x['degree'],minK0=x['minK0'],linearH=lowdim,drop_u1=drop)
        kept[k]=y
    hist=Counter();drops=Counter()
    for k,y in sorted(kept.items()):
        xx=tuple(y[a] for a in ('nr','h','sY'))
        hist[xx]+=1
        if y['drop_u1']:drops[xx]+=1
    for k,n in sorted(hist.items()):print("curve-orbits",*k,"raw",raw[k],"representatives",n,"u1-drop",drops[k],"remaining",n-drops[k])
    print("symbolic minors independent",len(kept),"comparisons")
    with open(out,'w') as f:
        for k,y in sorted(kept.items()):
            if not y['drop_u1']:f.write(json.dumps(y,sort_keys=True,separators=(',',':'))+"\n")
    for k,y in sorted(kept.items()):
        if y['drop_u1']:print("excluded",y)
    print("remaining",len(kept)-sum(drops.values()))
if __name__=="__main__":main(*sys.argv[1:])
