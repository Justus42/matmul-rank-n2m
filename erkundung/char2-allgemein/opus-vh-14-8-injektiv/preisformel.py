"""Price formula of the injective case (report section 3), two implementations.

Maps A -> V are tuples (f(e_1), f(e_2), f(e_3)) of 4-bit ints here; families
over A \\ 0 are 28-bit ints (slot a-1 holds the value at a).
price_brute : enumerates all 4096 x 16 affine maps (definition)
price_fast  : the same by linear algebra (template for preis.c)
The C scanner and the model price (modell.Model.price) are compared with these
in pruefe.py, section F.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lage  # noqa: E402,F401  (puts ../opus-vh-14-8 on sys.path)
from gf2 import nullspace, rank, echelon, reduce_vec, basis  # noqa: E402


NZ = range(1, 8)


def ev(f, a):
    r = 0
    if a & 1:
        r ^= f[0]
    if a & 2:
        r ^= f[1]
    if a & 4:
        r ^= f[2]
    return r


def fam(f, c=0):
    x = 0
    for a in range(1, 8):
        x |= (ev(f, a) ^ c) << (4 * (a - 1))
    return x


def par(x):
    return bin(x).count('1') & 1


def tup(m):
    return tuple((m >> (4 * i)) & 15 for i in range(3))


def span_list(vs):
    s={0}
    for v in vs: s|={x^v for x in s}
    return s
ALLMAPS=[(x,y,z) for x in range(16) for y in range(16) for z in range(16)]
def comp(h,phi):
    # h: A->F2^4, phi: A->A as tuple of images (3-bit)
    return tuple(ev(h,phi[i]) for i in range(3))
ENDA=[(x,y,z) for x in range(8) for y in range(8) for z in range(8)]
def price_brute(typ, maps):
    """maps: list of maps A->F2^4 : lin: [h1,h2,y...]; full: [h1,h2,h3,y...]"""
    Fsp=span_list([fam(f) for f in maps])
    Fa={a: span_list([ev(f,a) for f in maps]) for a in NZ}
    # Aff = affine families phi(a)+c with values in F(a): enumerate phi (4096) x c (16)
    aff=[]
    for f in ALLMAPS:
        vals=[ev(f,a) for a in NZ]
        for c in range(16):
            if all((vals[a-1]^c) in Fa[a] for a in NZ):
                aff.append(fam(f,c))
    dAff=rank(aff)
    if typ=='full':
        return dAff-rank(list(Fsp))
    h1,h2=maps[0],maps[1]; ys=maps[2:]
    F1=span_list([fam(f) for f in [h2]+ys]); F2=span_list([fam(f) for f in [h1]+ys])
    ker1=[c for c in range(8) if ev(h1,c)==0]; ker2=[c for c in range(8) if ev(h2,c)==0]
    def V(hA,hB,Fother,kerA):
        out=[]
        for phi in ENDA:
            g=fam(comp(hA,phi))
            for c in kerA:
                # need hA(zeta_a) = hA(phi a)+hA(c)= linear family in Fother: c in ker hA
                if g not in Fother: continue
                w=fam(comp(hB,phi),ev(hB,c))
                ok=all(((w>>(4*(a-1)))&15) in Fa[a] for a in NZ)
                if ok: out.append(w)
        return out
    V1=V(h1,h2,F1,ker1); V2=V(h2,h1,F2,ker2)
    Fb=basis(list(Fsp))
    A1=basis(V1+Fb); A2=basis(V2+Fb)
    inter=rank(A1)+rank(A2)-rank(A1+A2)
    return dAff-inter




def perp4(vs):
    """basis of annihilator in F2^4 of span(vs)"""
    return nullspace(list(vs),4)

def aff_dim(Fa_perp):
    # unknowns: phi = 12 bits (img e1 bits0-3, e2 bits 4-7, e3 bits 8-11), c bits 12-15
    rows=[]
    for a in NZ:
        for chi in Fa_perp[a]:
            row=0
            for i in range(3):
                if a>>i&1: row|=chi<<(4*i)
            row|=chi<<12
            rows.append(row)
    return 16-rank(rows)

def price_fast(typ, maps):
    Fb=basis([fam(f) for f in maps])
    dF=len(Fb)
    Fa={}
    Fa_perp={}
    for a in NZ:
        s=basis([ev(f,a) for f in maps])
        Fa[a]=s
        Fa_perp[a]=perp4(s)
    dAff=aff_dim(Fa_perp)
    if typ=='full': return dAff-dF
    h1,h2=maps[0],maps[1]
    ys=maps[2:]
    Vs=[]
    for hA,hB,other in ((h1,h2,[h2]+ys),(h2,h1,[h1]+ys)):
        Op=echelon([fam(f) for f in other])
        kerA=nullspace([ (hA[0]>>k&1)|((hA[1]>>k&1)<<1)|((hA[2]>>k&1)<<2) for k in range(4)],3)
        # unknowns: phi in End A: 9 bits (phi(e_i) bits 3i..3i+2), c: coefficients on kerA basis
        nk=len(kerA)
        n=9+nk
        # linear map unknown -> family hA(phi(a)) (28 bit) and family hB(phi a)+hB(c)
        colsA=[];colsB=[]
        for j in range(9):
            i,bit=divmod(j,3)
            phi=[0,0,0]; phi[i]=1<<bit
            colsA.append(fam(tuple(ev(hA,phi[t]) for t in range(3))))
            colsB.append(fam(tuple(ev(hB,phi[t]) for t in range(3))))
        for c in kerA:
            colsA.append(0)
            colsB.append(fam((0,0,0),ev(hB,c)))
        # constraints: famA mod Op ==0 ; famB(a) in F(a)
        R=[]
        resA=[reduce_vec(x,Op) for x in colsA]
        for bitpos in range(28):
            row=0
            for j,x in enumerate(resA):
                if x>>bitpos&1: row|=1<<j
            if row: R.append(row)
        for a in NZ:
            for chi in Fa_perp[a]:
                row=0
                for j,x in enumerate(colsB):
                    if par(chi & (x>>(4*(a-1)))&15): row|=1<<j
                if row: R.append(row)
        ker=nullspace(R,n)
        V=[]
        for z in ker:
            w=0
            for j in range(n):
                if z>>j&1: w^=colsB[j]
            V.append(w)
        Vs.append(basis(V+Fb))
    A1,A2=Vs
    inter=len(A1)+len(A2)-rank(A1+A2)
    return dAff-inter
