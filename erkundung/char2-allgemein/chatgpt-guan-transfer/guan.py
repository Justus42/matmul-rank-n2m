#!/usr/bin/env python3
from itertools import combinations
from collections import Counter, defaultdict
from pathlib import Path
import json

def rank(vs):
    basis={}
    for v in vs:
        while v:
            p=v.bit_length()-1
            if p in basis: v^=basis[p]
            else: basis[p]=v;break
    return len(basis)

def basis(vs):
    out=[]
    for v in vs:
        if rank(out+[v])>len(out): out.append(v)
    return out

def planes(V):
    return sorted({tuple(sorted((a,b,a^b))) for a,b in combinations(V,2)})

def cols(h):
    return ((h&1)|((h>>1)&2)|((h>>2)&4),((h>>1)&1)|((h>>2)&2)|((h>>3)&4))

def matrix_rank(h):return rank(cols(h))
def exception(H):return rank([c for h in H for c in cols(h)])==1

def orthogonal(H):
    return basis(v for v in range(1,64) if all((v&h).bit_count()%2==0 for h in H))
def koszul(H):
    D=orthogonal(H)
    assert len(D)==4
    pairs=list(combinations(range(4),2)); triples=list(combinations(range(4),3))
    C=[]
    for S in pairs:
        for j in range(2):
            col=0
            for k,d in enumerate(D):
                if k in S:continue
                T=tuple(sorted(S+(k,)))
                for i in range(3):
                    if d>>(2*i+j)&1:col ^=1<<(3*triples.index(T)+i)
            C.append(col)
    return rank(C)
allh=planes(range(1,64));assert len(allh)==651
count=Counter(koszul(H) for H in allh)
print("planes",len(allh),"koszul",sorted(count.items()))
print("exceptions",sum(exception(H) for H in allh))
assert count=={8:7,9:21,10:203,11:252,12:168}
print("rank1-free F2 points",sum(all(matrix_rank(h)==2 for h in H) for H in allh))
# d=1 old moving-line exceptional space with four rank2 points.
E= tuple(sorted({a^b^c for a in (0,6) for b in (0,16) for c in (0,32)}-{0}))
EH=planes(E);print("d1 points",[(h,matrix_rank(h)) for h in E])
print("d1 nonexception",sum(not exception(H) for H in EH))
for m in (13,14,15):
    feasible=[(o,y) for o in range(2*m) for y in range(2*m-o) if 3*o+2*y<=6*(m-1)]
    print("m",m,"pure-rank2 max",max(o for o,y in feasible if y==0),"min rank1 at old saturation",min(y for o,y in feasible if o+y==2*m-1))
# Two counter/positive probes: common output line and full 2x2 support with rank1 defining form
for H in [(1,2,3),(1,4,5),(6,16,22),(6,24,30),(7,9,14)]:
    print("probe",H,"exception",exception(H),"rank",koszul(H))
# Verify all coefficient equations of existing 79er, and independently inspect all planes.
data=json.loads(Path(__file__).with_name("pappus79.json").read_text())
def mask(M):return sum(int(x)<<i for i,x in enumerate(x for row in M for x in row))
terms=[(mask(t["u"]),mask(t["v"]),mask(t["w"])) for t in data["summanden"]]
assert len(terms)==79
for a in range(6):
    for b in range(32):
        C=0
        for u,v,w in terms:
            if u>>a&1 and v>>b&1:C^=w
        expected=(1<<(a//2*16+b%16)) if a%2==b//16 else 0
        assert C==expected,(a,b,C,expected)
print("Brent",6*32*48,"coefficients OK")
N=Counter(u for u,_,_ in terms)
occ=defaultdict(list)
for H in allh:occ[koszul(H)].append(sum(N[h] for h in H))
print("pappus79 max occupancy by Koszul rank",sorted((k,max(v)) for k,v in occ.items()))
print("pappus79 exception max",max(sum(N[h] for h in H) for H in allh if exception(H)))
assert all(sum(N[h] for h in H)<=15 for H in allh if not exception(H))
print("pappus79 all 644 nonexception caps OK")
print("pappus79 H=(5,34,39)",sum(N[h] for h in (5,34,39)),koszul((5,34,39)))
# Integer Koszul matrices of the canonical Hankel restrictions.
# Rows vs columns ordered as (exterior subset, matrix coordinate).
def integer_koszul(n,p):
    # Hankel of size n x 2, n=2 or 3; D dim n+1.
    S=list(combinations(range(n+1),p));T=list(combinations(range(n+1),p+1))
    M=[[0]*(len(S)*2) for _ in range(len(T)*n)]
    for c,s in enumerate(S):
        for j in range(2):
            for i in range(n):
                b=i+j
                if b in s: continue
                sign=(-1)**sum(x<b for x in s)
                M[n*T.index(tuple(sorted((*s,b))))+i][2*c+j]=sign
    return M
def det(M):
    from fractions import Fraction
    M=[[Fraction(x) for x in row] for row in M];v=Fraction(1)
    for i in range(len(M)):
        j=next((j for j in range(i,len(M)) if M[j][i]),None)
        if j is None:return 0
        if j!=i:M[i],M[j]=M[j],M[i];v=-v
        p=M[i][i];v*=p
        for j in range(i+1,len(M)):
            q=M[j][i]/p
            for k in range(i,len(M)):M[j][k]-=q*M[i][k]
    return v
for n in (2,3):
    M=integer_koszul(n,n-1)
    assert len(M)==len(M[0])
    d=det(M);print("integer Hankel",n,"size",len(M),"det",d)
    assert abs(d)==1
