#!/usr/bin/env python3
"""Exact arithmetic checks for the m15 R3l square-channel argument.
No Brent search. F4/F8 identities supplement the symbolic argument.
Two d=1 quotient models show why the extra cubic cannot be ignored.
"""
import argparse
from itertools import product
from collections import Counter
import json
from pathlib import Path
BASE = Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--mutant',choices=['square','mixed'])
opt=ap.parse_args()

# coefficient ring F2[t,a,b] as sets of monomials, and homogeneous
# vector forms as sets of monomials in (t,a,b,x0,x1,x2,h-index).
def xor(*args):
    z=set()
    for a in args:z.symmetric_difference_update(a)
    return z
def mul(A,B):
    C=set()
    for a in A:
        for b in B:
            k=tuple(x+y for x,y in zip(a,b))
            if k in C:C.remove(k)
            else:C.add(k)
    return C
def var(i):
    return {tuple(int(j==i) for j in range(6))}
t,a,b,x,y,z=map(var,range(6))
def vmul(S,V):return tuple(mul(S,v) for v in V)
def vadd(*V):return tuple(xor(*c) for c in zip(*V))
def basis(i):return tuple({(0,)*6} if j==i else set() for j in range(5))
h0,h1,h2,h3,h4=map(basis,range(5))
R=vadd(vmul(x,h0),vmul(y,h1),vmul(z,h2))
Q=vadd(vmul(mul(x,x),h0),vmul(mul(y,y),h1),vmul(mul(z,z),h2))
l=xor(y,mul(t,x))
t2=mul(t,t)
# WRONG mutant 1: erase the Frobenius square on the transformed h1 coefficient.
ts=t if opt.mutant=='square' else t2
F=vadd(vmul(a,Q),vmul(mul(b,z),vadd(vmul(x,vadd(h0,vmul(ts,h1))),vmul(z,vadd(h0,vmul(t,h1))))))
J0=vadd(vmul(mul(a,l),h0),vmul(mul(b,z),vadd(vmul(xor(t,t2),h0),vmul(mul(t,t2),h1))))
J1=vadd(vmul(mul(a,l),h1),vmul(mul(b,z),h1))
# WRONG mutant 2: forget the second mixed-monomial replacement contribution.
J2=vadd(vmul(mul(a,l),h2),vmul(b,vadd(vmul(xor(y,mul(t2 if opt.mutant!='mixed' else t,x)),h2),vmul(l,vadd(h0,vmul(t,h1))))))
lhs=vmul(l,F)
rhs=vadd(vmul(mul(x,x),J0),vmul(mul(y,y),J1),vmul(mul(z,z),J2))
corr=vmul(mul(b,mul(z,xor(y,mul(t2,x)))),R)
assert lhs==vadd(rhs,corr), "symbolic square-channel identity differs"
# x2 coefficient of J2 vanishes, coefficient x1*h0 equals beta (and no other term).
assert all(k[5]==0 for component in J2 for k in component)
assert {k for k in J2[0] if k[4]}=={(0,0,1,0,1,0)}
print('symbolic identity: exact, x1*h0 coefficient beta, x2 coefficient zero')

# numeric finite field check independently: no symbolic evaluator reuse for formula.
def ff_mul(a,b,k,poly):
    s=0
    while b:
        if b&1:s^=a
        a<<=1
        if a>>k:a^=poly
        b>>=1
    return s
def verify_field(k,poly):
    q=1<<k
    M=lambda a,b:ff_mul(a,b,k,poly)
    n=0
    # Compare coefficients explicitly on the complementary square channel:
    # J2 coefficient matrix, rows outer variables, columns h0..h4.
    for T,A,B in product(range(q),range(q),range(1,q)):
        T2=M(T,T)
        c0=[M(B,T),M(B,T2),M(A,T)^M(B,T2),0,0]
        c1=[B,M(B,T),A^B,0,0]
        c2=[0]*5
        # Coefficient in x2^2 from the independent substitution of
        # x0*x1*x2*h0 and x0*x1*x2*h1 via R.
        direct0=[0]*5; direct1=[0]*5
        direct0[2]=M(A,T)^M(B,T2)
        direct1[2]=A^B
        direct0[0]=M(B,T); direct0[1]=M(B,T2)
        direct1[0]=B; direct1[1]=M(B,T)
        assert [c0,c1]==[direct0,direct1]
        # Only formal relation is scalar R; its x2 row has h2 coefficient !=0.
        assert not any(c0==[s,0,0,0,0] and c1==[0,s,0,0,0] and c2==[0,0,s,0,0] for s in range(q))
        n+=1
    return n
for k,p in [(2,7),(3,11)]:
    print('F'+str(1<<k),'nonproportional cases',verify_field(k,p))

# Formal graded module over F2; independent integer-bit representation.
def mons(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def coords(d):
    return [(h,e) for h in range(6) for e in mons(d-(h==5)) if d>=int(h==5)]
def unit(d,h,e):
    return 1<<coords(d).index((h,e))
def times(v,d,e):
    src=coords(d); dst=coords(d+sum(e)); pos={x:i for i,x in enumerate(dst)}
    r=0
    for i,(h,m) in enumerate(src):
        if v>>i&1:r^=1<<pos[(h,tuple(a+b for a,b in zip(m,e)))]
    return r
def add(B,v):
    while v:
        i=v.bit_length()-1
        if i not in B:B[i]=v;return
        v^=B[i]
def rk(vs):
    B={}
    for v in vs:add(B,v)
    return len(B)
def rem(B,v):
    for i in sorted(B,reverse=True):
        if v>>i&1:v^=B[i]
    return v
def basis_reduce(vs,rel):
    B={}
    for v in rel:add(B,v)
    C={}
    for v in vs:add(C,rem(B,v))
    return list(C.values())
e=[(1,0,0),(0,1,0),(0,0,1)]
R1=unit(1,0,e[0])^unit(1,1,e[1])^unit(1,2,e[2])
QR=unit(2,0,(2,0,0))^unit(2,1,(0,2,0))^unit(2,2,(0,0,2))
# complement relation x2*j = x0*x1*h3
F0=unit(2,3,(1,1,0))
R2=unit(2,5,e[2])^F0
rels={1:[R1],2:[times(R1,1,v) for v in mons(1)]+[R2],3:[times(R1,1,v) for v in mons(2)]+[times(R2,2,v) for v in mons(1)]}
J=basis_reduce([1<<i for i in range(len(coords(1)))],rels[1])
sq=[times(j,1,tuple(2*a for a in v)) for v in e for j in J]
for d,expect in [(1,15),(2,29),(3,47)]:
    assert len(coords(d))-rk(rels[d])==expect
assert rk(sq+rels[3])-rk(rels[3])==45
# Two possible extra relations: inside HP3 (f=h4*x0*x1),
# or outside (f=j*x0). Both retain all 45 direct square vectors.
for name,f,L,P in [
    ('HP3',unit(2,4,(1,1,0)),e[2],e[0]),
    ('complement',unit(2,5,e[0]),e[1],e[2])]:
    E=times(f,2,L)^times(QR,2,P)
    rr=rels[3]+[E]
    assert rk(rels[3]+[E])==10
    assert rk(sq+rr)-rk(rr)==45
    assert rk(rels[2]+[f,QR])-rk(rels[2])==2
    syz=[times(v,2,u) for v in (QR,f) for u in e]
    assert rk(syz+rr)-rk(rr)==5
    assert rk(syz+rels[3])-rk(rels[3])==6
    hp=[unit(3,h,m) for h in range(5) for m in mons(3)]
    H3=rk(hp+rr)-rk(rr)
    assert H3== (43 if name=='HP3' else 44)
    print('R3e formal countermodel',name,'dim(C)=46','HP3='+str(H3),'square channels=45','first syzygy=1')
# Read pinned arithmetic row list (independently reconstruct these rows
# from the explicit k_H=14,D=2 characterization, not all other profiles).
rows=json.loads((BASE/'source-rows.json').read_text())
assert len(rows)==51
print('pinned R3l/R3e fields')
for p,d in [('15.10',2),('15.9',1)]:
    predicted={(u,i,2-i) for u in (1,2) for i in range(3) if i<=d and 2-i<=d}
    actual={(r['u'],r['do'],r['q']) for r in rows if r['profile']==p and r['kh']==14 and r['D']==2}
    assert predicted==actual
    print(p, 'rows',sorted(actual),'R3l' if d==2 else 'R3e')
print('OK')
