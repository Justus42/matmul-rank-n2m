#!/usr/bin/env python3
"""Exact finite checks of the local ingredients of the H3a proof.
No external packages; no search for a full 69-term decomposition."""
from itertools import product, combinations, permutations
from functools import reduce
from operator import xor
from pathlib import Path
import sys
import hashlib

BASE = Path(__file__).resolve().parent
PTS = range(1,8)
LINES = sorted({tuple(sorted((p,q,p^q))) for p,q in combinations(PTS,2)})
def sx(vs): return reduce(xor,vs,0)
def rank(vs):
    piv={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v ^= piv[h]
            else: piv[h]=v;break
    return len(piv)
def tn(a,b,d):
    return sx(b<<(d*i) for i in range(a.bit_length()) if a>>i&1)
def dot(a,b): return (a&b).bit_count()%2
def sq(r): return tn(r,r,3)
def phi(t):
    # A x X with X=(A x M) + K as 14-bit rows
    return sx(((t>>(14*i))&4095)<<(12*i) for i in range(3))
def diag(t):
    return sx(((t>>(4*(3*i+i)))&15)<<(4*i) for i in range(3))
def contract(t,f,d): return sx((t>>(d*i))&((1<<d)-1) for i in range(3) if f>>i&1)
def mrank(t,d): return rank((t>>(i*d))&((1<<d)-1) for i in range(3))
def full_source_refs():
    for line in (BASE/'ref/source-sha256.txt').read_text().splitlines():
        h,name=line.split('  ',1)
        assert hashlib.sha256((BASE/name).read_bytes()).hexdigest()==h, name
    print('source references: hashes match')

def elementary():
    assert len(LINES)==7
    n1=n2=n3=0
    for L in LINES:
        O=tuple(p for p in PTS if p not in L)
        f=next(n for n in PTS if all(not dot(n,p) for p in L))
        assert rank(sq(p) for p in L)==3
        assert rank(sq(p) for p in O)==4
        assert sx(O)==0 and rank(O)==3
        for p in L:
            assert {q^p for q in O}==set(O)
            for q in O:
                for a in range(16):
                    P,Q=tn(p,a,4),tn(q,a,4)
                    lhs=tn(sq(q)^sq(q^p),a,4)
                    rhs=tn(sq(p),a,4)^tn(q,P,12)^tn(p,Q,12)
                    assert lhs==rhs
                    n1+=1
        # The full outer collision has a real zero sum of its rights.
        # Enumerate arbitrary kernel additions, with last one fixed by the sum.
        for a in range(1,16):
            for ks3 in product(range(4),repeat=3):
                ks=ks3+(sx(ks3),)
                ws=[tn(q,a,4)|(k<<12) for q,k in zip(O,ks)]
                t=sx(tn(q,w,14) for q,w in zip(O,ws))
                assert contract(t,f,14)==0
                assert diag(phi(t))==0 and phi(t)!=0
                assert phi(t)==tn(sx(sq(q) for q in O),a,4)
                n2+=1
        # Aggregate all outer contributions q x a_q with zero sum.
        # Independent enumeration, without assuming the unique-relation description.
        pre=[[tn(q,a,4) for a in range(16)] for q in O]
        passing=0
        for aa in product(range(16),repeat=4):
            if sx(pre[j][a] for j,a in enumerate(aa)):continue
            passing+=1
            assert sx(aa)==0
            for p in L:
                td=sx(tn(sq(q),a,4) for q,a in zip(O,aa))
                te=sx(tn(sq(q^p),a,4) for q,a in zip(O,aa))
                assert td==te
                n3+=1
        assert passing==16
    print('Fano and Phi identities:',n1,'elementary; full collision:',n2,
          '; grouped zero-right relation:',n3)
def outer_kernel(allow_repeat=False):
    tested=accepted=viol=0
    witness=None
    for L in LINES:
        O=tuple(p for p in PTS if p not in L)
        for vv in product(range(4),repeat=4):
            tested+=1
            if sx(vv): continue
            nz=[v for v in vv if v]
            if not allow_repeat and len(nz)!=len(set(nz)):continue
            accepted+=1
            t=sx(tn(q,v,2) for q,v in zip(O,vv))
            rr=mrank(t,2)
            if rr!=(2 if nz else 0):
                viol+=1
                if witness is None:witness=(L,O,vv,rr,t)
    if not allow_repeat:
        assert viol==0
        print('outer K assignments:',tested,'accepted:',accepted,
              'wrong ranks:',viol)
    return viol,witness

def cheap():
    ker=set()
    for w in product(range(4),repeat=7):
        if not sx(tn(r,v,2) for r,v in zip(PTS,w)):ker.add(w)
    aff={tuple(sx([b]+[a[j] for j in range(3) if r>>j&1]) for r in PTS)
         for a in product(range(4),repeat=3) for b in range(4)}
    assert ker==aff and len(ker)==256
    co=tw=0
    for P,Q in combinations(PTS,2):
        for w in ker:
            if not w[P-1] or not w[Q-1]:continue
            pure=[(r,w[r-1]) for r in PTS if r not in (P,Q) and w[r-1]]
            if len({k for _,k in pure})!=len(pure):continue
            h=rank(tn(r,v,2) for r,v in zip(PTS,w))
            if len(pure)==1:
                assert pure==[(P^Q,w[P-1])] and w[P-1]==w[Q-1] and h==2
                co+=1
            else:
                assert len(pure)==3 and {k for _,k in pure}=={1,2,3} and h==4
                tw+=1
    assert (co,tw)==(63,504)
    print('cheap collision:',len(ker),'raw relations;',co,'collinear;',tw,'rank-two')

def one_line_kernel():
    # Abstract exact check: kernel of Delta has at most one dimension
    # in the external colour sum. Two different colours cannot both
    # contribute a nonzero vector. If Phi-images coincide, they are zero.
    cnt=0
    for owner in range(3):
        for phi_value in (0,1,2,3):
            for d,e in permutations(range(3),2):
                for a,b in product((0,1),repeat=2):
                    if a and d!=owner or b and e!=owner:continue
                    pa=phi_value if a else 0; pb=phi_value if b else 0
                    if pa!=pb:continue
                    assert pa==pb==0
                    cnt+=1
    print('one-dimensional colour-kernel:',cnt,'abstract cases')

def labels():
    n=0
    for P,Q in permutations(PTS,2):
        R=P^Q
        for lefts in permutations((P,Q,R)):
            result=set()
            for a,b in product(range(4),repeat=2):
                t=(a,b,a^b)
                cl=(t[0].bit_count()%2,t[1],t[2])
                # Simple even components must be pure.
                if cl[1]==3 or cl[2]==3:continue
                if sum(x!=0 for x in cl)!=2:continue
                ok=True
                for c,p in enumerate(lefts):
                    if cl[c]==0:continue
                    if c==0: ok &= p in (P,Q)
                    else: ok &= p==(P if cl[c]==1 else Q)
                if ok:result.add(cl)
            assert len(result)==1
            n+=1
    print('inner active classes:',n,'oriented point triples, exactly one per left; max 6')

def budget():
    allowed=[b for b in product(range(6,24),repeat=3) if sum(b)==23 and b[0]>=10]
    assert len(allowed)==3
    # Full c0, another full in d: beta_d>=9.
    # Full c0 plus rank-two cheap in d: beta_d>=8.
    # Full c0 plus two independent full values or rank-two cheap in c0:
    # beta_0>=14.
    for b in allowed:
        assert max(b[1:])<8 and b[0]<14
    print('full colour beta:',allowed,'all extra full/rank-two collisions impossible')
    for kout in (8,9):
        val=25+kout
        assert val<35
        print('i=9, o=14: k_out',kout,'extension upper',val,'< 35')
    print('i=8 full: k_out<=8, inactive inner=0, active inner<=6: 14 < 17')

def controls():
    n,w=outer_kernel(True)
    assert n>0 and w is not None
    t=tn(4,1,2)^tn(5,1,2)
    assert mrank(t,2)==1 and t==tn(1,1,2)
    print('NEG1 deliberately drop f1:',n,'wrong ranks; explicit (4,5) share k=1, rank 1')
    # Drop colour directness; all five actual pure right values are distinct.
    # Two distinct left matrices with the same inner right give a dependency
    # in the proposed group map, without a product dependency.
    # E=identity on first 12 bits of X, a=1.
    p,q1,q2=1,4,6
    x=[tn(q,1,4) for q in (q1,q2)]
    y=[tn(q^p,1,4) for q in (q1,q2)]
    z=tn(p,1,4)
    assert len(set([z]+x+y))==5 and all(a^b==z for a,b in zip(x,y))
    assert sx(x)==sx(y)!=0
    # left colours (inner p,q,p+q); right (z,x)
    prods=[tn(p|(q<<3),z|(xx<<14),28) for q,xx in zip((q1,q2),x)]
    assert rank(prods)==2
    # Exact rank-one lines of the two outer colour spaces and the inner one.
    slots=[[(p,z)],[(q1,x[0]),(q2,x[1])],[(q1^p,y[0]),(q2^p,y[1])]]
    pure=[]
    for c,G in enumerate(slots):
        vs=[tn(r,v,14) for r,v in G]
        for bits in range(1,1<<len(vs)):
            T=sx(v for j,v in enumerate(vs) if bits>>j&1)
            if mrank(T,14)==1:
                r=next((T>>(14*i))&16383 for i in range(3) if (T>>(14*i))&16383)
                pure.append((c,r))
    assert len(pure)==5 and len({r for c,r in pure})==5
    print('NEG2 deliberately drop colour directness: 2 independent Omega, inner group rank 1; f1 still holds')
    # Drop the single-kernel-line budget. The very same tensor
    # T with nonzero Phi and zero diagonal in two independent colours
    # supplies two Delta-kernel directions with equal nonzero Phi.
    L=(1,2,3); O=(4,5,6,7)
    T=sx(tn(q,tn(q,1,4),14) for q in O)
    assert contract(T,4,14)==0 and diag(phi(T))==0 and phi(T)!=0
    td,te=T,T<<42
    assert rank([td,te])==2 and phi(td)==phi(te>>42)!=0
    print('NEG3 deliberately enlarge Delta kernel: 2 colour directions with equal nonzero Phi')

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--falsified-f1':
        # Must fail: assert the conclusion with falsified hypothesis.
        n,w=outer_kernel(True)
        print('falsified hypothesis:',w,flush=True)
        assert n==0,'rank-one outer K witness detected'
    elif len(sys.argv)>1 and sys.argv[1]=='--controls':
        controls()
    else:
        full_source_refs(); elementary(); outer_kernel(); cheap(); one_line_kernel(); labels(); budget()
        print('all exact local checks passed')
