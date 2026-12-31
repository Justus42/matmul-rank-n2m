#!/usr/bin/env python3
"""Independent real-Brent controls for the polynomial-pencil constraints."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cubic_profile import *
from cubic import pencil, brent, av, bp, data, komega
def maps_deg1(T,m):
    eq=[]
    for a,b,w in T:
        ls=[av(a,1),av(a,2)];rs=[bp(b,m,1),bp(b,m,2)]
        for k in range(4):
          for z in range(3):
            y=0
            for i,j,l in itertools.product(range(2),repeat=3):
                if i+j+l!=k:continue
                for c in range(3):
                    if (ls[i]>>c)&1 and c!=z:
                        d=3-c-z
                        y^=rs[l]<<(j*3*m+d*m)
            eq.append(y)
    return [([(v>>(j*m))&((1<<m)-1)for j in range(3)],[(v>>((3+j)*m))&((1<<m)-1)for j in range(3)])for v in ann(eq,6*m)]
def map_constraints(M,H,m):
    eq,N=exponents(H,m)
    # Build the actual offdiag scalar coefficients row by row from direct Brent tensor sums.
    for i in range(3*m):
        x=(1<<i)<<N
        for d in range(4):
            for p,(a,b) in enumerate(((0,1),(0,2),(1,2))):
                for j in range(m):
                    z=(M[d][a*m+j]>>(b*3*m+i))&1
                    x^=z<<((3*d+p)*m+j)
        assert all((x&e).bit_count()%2==0 for e in eq)
    return rank(eq),rank([x&((1<<N)-1)for x in eq])
def control(T,m,name):
    brent(T,m);M,h,_,_=pencil(T,m);H=maps_deg1(T,m)
    check=map_constraints(M,H,m)
    indep=rank([ten(a,b,2*m)for a,b,w in T])==len(T)
    eps=sum(data(T,m,c)[0]['eps']for c in (1,2,3))
    assert sum((r+1)//2 for r in h)<=eps
    b=len(komega(T))-m-(5*m-len(T));k=5*m-len(T)
    if indep:assert 3*eps<=m-5*k+2*b
    print(name,'AB independent',indep,'degree-one coefficient pairs',len(H),'cubic eq ranks',check,'h',h,'eps',eps,'budget',m-5*k+2*b)
def main():
    for name in NAMES:control(load(name),16,name)
    T=load('s0');a,b,w=T[61];a1=27;a2=a^a1
    control(T[:61]+[(a1,b,w),(a2,b,w)]+T[62:],16,'A-split')
    J=json.load(open('zeuge-verdreht.json'))
    def mask(M):return sum(v<<i for i,v in enumerate(sum(M,[])))
    T=[tuple(mask(t[k]) for k in ('u','v','w')) for t in J['products']]
    control(T,17,'Opus twisted 85er')
    # Negative control: reversing can fail the actual transporter test while passing this relaxation.
    H=maps_deg1(T,17);M,h,*_=pencil(T,17)
    assert any(g0!=g1 for g0,g1 in H)
    bad=0
    for g0,g1 in H:
        try:map_constraints(M,[(g1,g0)],17)
        except AssertionError:bad+=1
    print('reversed coefficient pairs rejected by cubic relaxation',bad,'of',len(H))
    # True falsification check: all single-coordinate perturbations of the polynomial pairs.
    base=H[0];bad=0;total=0
    for d,i,j in itertools.product(range(2),range(3),range(17)):
        pair=[list(x)for x in base];pair[d][i]^=1<<j;total+=1
        try:map_constraints(M,[pair],17)
        except AssertionError:bad+=1
    assert bad>0
    print('single-coordinate false transporter controls rejected',bad,'of',total)
if __name__=='__main__':main()
