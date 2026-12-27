"""Independent finite linear checks and two deliberately sharp controls."""
from linear import *
from random import Random
from itertools import product,combinations
import json
from isotables import hom
from simdual import joint,rankmask
from poleblocks import pp,rawp,dec
def free():
    for p0 in range(1,8):
      for missing in range(8):
        rows=[pt(n,p,3) for p in range(1,8) if p!=missing for n in ker([p,p0],3)]
        V=ker(rows,9)
        D=basis([273]+[pt(p0,1<<i,3) for i in range(3)])
        assert len(V)==len(D)==4
        assert basis(V)==D
    print('free-label lift: 56 exact ranks 4, no extra mode')
    # Deliberately omit a second point. This is not a valid single-cut model;
    # some of these rank counts must change.
    x=[]
    for p0 in range(1,8):
      for a,b in combinations(range(1,8),2):
        V=ker([pt(n,p,3) for p in range(1,8) if p not in (a,b) for n in ker([p,p0],3)],9)
        x.append(len(V))
    assert max(x)>4
    print('negative control double omission detected:',max(x))
def diag():
    # Compare raw decoding against direct coefficient product for all
    # nonzero left types and all right vectors in widths 2 and 3.
    num=0
    for w in (2,3):
      for a,b in product(range(8),repeat=2):
        for x,y in product(range(1<<w),repeat=2):
            assert dec(pp(a,b,x,y,w),w)==rawp(a,b,x,y,w);num+=1
    print('raw independent bit-products',num)
    # Graphpair colours: removing the middle coefficient gives a false
    # assertion of equality, detected by direct multiplication.
    gs=[2,3,6]
    for a,b in combinations((1,2,3),2):
        # binary polynomial multiplication of two homogeneous linears
        r=((a&1)*(b&1))|((((a&1)*(b>>1))^((a>>1)*(b&1)))<<1)|(((a>>1)*(b>>1))<<2)
        assert r in gs and r&2
        assert r^2 not in gs
    print('negative control erased middle coefficient detected: 3/3')
    # joint recursion independently checked against all products on small masks
    rng=Random(8823)
    for _ in range(250):
        A=[(rng.randrange(8),0,0) for _ in range(8)]
        L=[(j,[rng.randrange(256) for _ in range(rng.randrange(4))]) for j in range(4)]
        ok,_=joint(A,L,3)
        brute=False
        for sk in range(-1,len(L)):
          for C in product(*(a[1] for i,a in enumerate(L) if i!=sk)):
            z=255
            for v in C:z&=v
            if rankmask(A,z)>=3:brute=True
        assert ok==brute
    print('joint masks vs brute: 250')
def singular(inp):
    A=json.loads(open(inp).readline())['T'];B=[65793,98342,86656,524288,64,8192]
    g=hom(A,B);assert g
    print('binary singular T isomorphism',g)
    # The six core full points have input dim12, span dim8, 4 relations.
    C=[(p,pt(p,e,3)) for p in range(1,8) if p!=4 for e in ker([p],3)]
    assert rk(x for p,x in C)==8
    for n in (1,2,3,5,6,7):pass
    lines=[ker([p],3) for p in range(1,8) if dot(p,4)]
    # direct check of independence of the four line relations via their
    # coordinate words in the direct sum of the six point fibres
    rels=[]
    for n in range(1,8):
      if not dot(n,4):continue
      v=0
      for p in range(1,8):
        if dot(n,p):continue
        L=[(i,x) for i,(p0,x) in enumerate(C) if p0==p]
        a=next(k for k in range(4) if lincomb([x for i,x in L],k)==pt(p,n,3))
        v^=sum(1<<i for j,(i,x) in enumerate(L) if a>>j&1)
      assert not lincomb([x for p,x in C],v)
      rels.append(v)
    assert rk(rels)==4
    print('six-core line relations: 4')
def f4():
    from curvepilot import rank as r4
    rng=Random(8823)
    def mul4(a,b):
        x=0
        while b:
            if b&1:x^=a
            a<<=1
            if a&4:a^=7
            b>>=1
        return x
    for _ in range(250):
      M=[[rng.randrange(4) for j in range(5)] for i in range(3)]
      S={tuple(lincomb([mul4(M[i][j],a[i]) for i in range(3)],7) for j in range(5)) for a in product(range(4),repeat=3)}
      assert len(S)==4**r4([sum(x<<(2*j) for j,x in enumerate(row)) for row in M])[0]
    print('independent F4 rank controls: 250')
if __name__=='__main__':
    free();diag();singular(__import__('sys').argv[1]);f4()
