from itertools import combinations
from collections import Counter
import math
from mu import basis, red, dot
from sat8 import rref, models
from field import fbas as f7, ker_col
import phi

def mul(a,b):
    s=0
    while b:
        if b&1:s^=a
        a<<=1;b>>=1
    return s

def det(M):
    if not M:return 1
    s=0
    for j,a in enumerate(M[0]):
        if a:s^=mul(a,det([r[:j]+r[j+1:] for r in M[1:]]))
    return s

def jet(f,d,n):
    # homogeneous degree d in (s,t); 0=(1,0), 1=(1,1), inf=(0,1)
    sizes=[(d+1)//3+(i<(d+1)%3) for i in range(3)]
    result=0;k=0
    for point,v in enumerate(sizes):
        for j in range(v):
            if point==0:a=(f>>j)&1
            elif point==2:a=(f>>(d-j))&1
            else:a=sum(((f>>i)&1)*(math.comb(i,j)%2) for i in range(j,d+1))%2
            result|=a<<k;k+=1
    assert k==d+1
    return result

def rank_jet3(M):
    n=len(M[0])
    ranks=[]
    for p in (1,2,3):
        rows=[sum(((a&p).bit_count()%2)<<j for j,a in enumerate(r)) for r in M]
        ranks.append(len(basis(rows)))
    if max(ranks)==3:return True,'value'
    if sum(3-r for r in ranks)>3:return False,'multiplicity'
    assert ranks==[2,2,2]
    # rank of [[P,0],[Q,P]], columns represent polynomial input mod t^2
    P=[sum((a&1)<<j for j,a in enumerate(r)) for r in M]
    Q=[sum((a>>1&1)<<j for j,a in enumerate(r)) for r in M]
    r=len(basis(P+[q|(p<<n) for p,q in zip(P,Q)]))
    # rank T2 - rank T1 = #local invariant factors of valuation <2.
    return r==5,'jet'

def hermite_members(P,D,d):
    # P has independent rows. For each nonpivot j, all (r+1)-minors
    # using the selected pivot r columns and j vanish identically.
    r=len(P);n=len(P[0])
    idx=next(I for I in combinations(range(n),r) if det([[row[j] for j in I] for row in P]))
    out=[];deg=r*D+d
    # Construct polynomial coefficient/jet constraints on w.
    columns=[0]*(n*(d+1));coeff=[0]*len(columns)
    o=0
    for j in range(n):
        if j in idx:continue
        J=idx+(j,)
        cof=[det([[row[h] for h in J if h!=k] for row in P]) for k in J]
        for k,a in zip(J,cof):
            for l in range(d+1):
                ix=k//3*(3*(d+1)) + 3*l + k%3
                p=a<<l
                assert p.bit_length()<=deg+1
                columns[ix]^=jet(p,deg,0)<<o
                coeff[ix]^=p<<o
        o+=deg+1
    a=basis(ker_col(columns));b=basis(ker_col(coeff))
    assert len(a)==len(b) and all(red(x,b)==0 for x in a.values())
    return a,idx

def check_rank():
    curr={()};ss=set(curr)
    for d in range(1,7):
        curr={rref(s+(x,)) for s in curr for x in range(1,64) if red(x,basis(s))}
        ss|=curr
    assert len(ss)==2825
    C=Counter();filterC=Counter();D=set()
    for M in sorted(ss):
        if not 1<=len(M)<=5:continue
        P=[[(m>>j&1)|((m>>(3+j)&1)<<1) for m in M] for j in range(3)]
        a,method=rank_jet3(P); b=len(f7(P))==3
        assert a==b
        C[(method,a)]+=1
        if any(all(((m&7) if v&1 else 0)^((m>>3) if v&2 else 0)==0 for m in M) for v in (1,2,3)):continue
        filterC[(method,a)]+=1
        if a and 30+len(M)-sum(len(basis(dot(p,m&7)|(dot(p,m>>3)<<1) for m in M)) for p in range(1,8))>=23:D.add(M)
    assert D=={M for M,t in models()}
    print('tau all',len(ss)-2,'class counts',sorted(C.items()),'after point filter',sorted(filterC.items()),'final',len(D))

def check_members():
    C=Counter();piv=Counter()
    for line in open('phi-spaces.txt'):
        sp=tuple(map(int,line.split()));gen=list(basis(sp).values());assert len(gen)==4
        D=phi.make_rows(gen);P=[phi.evalv(w,4,2) for w in D];B=phi.fbas(P)
        assert len(B)==3
        E=[]
        for d in (0,1):
            a,I=hermite_members(P,2,d)
            old=basis(phi.polyspan(B,4,d))
            assert len(a)==len(old) and all(red(x,old)==0 for x in a.values())
            E.append(list(a.values()))
            piv[sum(i<3 for i in I)]+=1
        Ep=basis(phi.scale(w,4,l) for w in E[1] for l in (0,1))
        k=3-len(basis(red(w,Ep) for w in D))
        C[(len(E[0]),len(E[1]),k)]+=1
    print('phi all true input spaces',sum(C.values()),'tuple distribution',sorted(C.items()),'pivot count',sorted(piv.items()))

def counter():
    # product s*t*(s+t) vanishes at all three points; degree3,
    # diagonal matrix has three rank2 fibers but a nonzero first jet.
    P=[[1,0,0],[0,2,0],[0,0,3]]
    assert rank_jet3(P)==(True,'jet')
    # matrix of rank two with rank2 at each point; linear zero row
    P=[[1,2,0,0],[0,0,1,2],[0,0,0,0]]
    assert rank_jet3(P)==(False,'jet')
    # repeated-root trap: t^2, usual derivative zero but Hasse coefficient not zero
    assert jet(4,2,0)!=0
    # exact coordinate transformation injectivity for degrees 0...12
    for d in range(13):
        assert len(basis(jet(1<<j,d,0) for j in range(d+1)))==d+1
    print('counterprobes: three point values miss nonzero cubic; rank-two pencil; inseparable square; Hasse maps degrees0..12 full')

if __name__=='__main__':
    counter();check_rank();check_members()
