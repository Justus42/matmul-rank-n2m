from itertools import combinations, product
from collections import Counter
def basis(xs):
    p={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in p: x^=p[j]
            else: p[j]=x;break
    return p
def red(x,p):
    for j in sorted(p,reverse=True):
        if x>>j&1:x^=p[j]
    return x
def rref(xs):
    p=basis(xs)
    for j in sorted(p):
        for k in sorted(p):
            if k>j and (p[k]>>j&1):p[k]^=p[j]
    return tuple(p[j] for j in sorted(p))
def spaces(n):
    # all RREF row spaces with highest pivot convention
    for d in range(n+1):
        for piv in combinations(range(n),d):
            free=[(i,j) for i in piv for j in range(i) if j not in piv]
            for mask in range(1<<len(free)):
                rows={i:1<<i for i in piv}
                for bit,(i,j) in enumerate(free):
                    if mask>>bit&1:rows[i]^=1<<j
                yield tuple(rows[i] for i in piv)
def lin_solve(eqs, rhs, n):
    A={}
    for x,b in zip(eqs,rhs):
        while x:
            k=x.bit_length()-1
            if k in A:
                y,c=A[k];x^=y;b^=c
            else:A[k]=(x,b);break
        else:
            if b:return None
    def lift(x, particular):
        for k,(y,b) in sorted(A.items()):
            if ((y&x).bit_count()%2)^ (b if particular else 0):x^=1<<k
        return x
    return lift(0,True),[lift(1<<j,False) for j in range(n) if j not in A]
# F2[x] poly bits
def pmul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a<<=1;b>>=1
    return v
def rank3_pencil(forms):
    # rows j,k,i each polynomial of degree1. rank 3 iff some 3x3 minor nonzero
    d=max((x.bit_length() for x in forms),default=0)
    for cols in combinations(range(d),3):
        q=[[((forms[2*i]>>c)&1)|(((forms[2*i+1]>>c)&1)<<1) for c in cols] for i in range(3)]
        v=0
        for perm in ((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)):
            v^=pmul(pmul(q[0][perm[0]],q[1][perm[1]]),q[2][perm[2]])
        if v:return True
    return False
def tensor(a,b,d):
    return sum(b<<(2*d*j) for j in range(4) if a>>j&1)
def test(forms,d):
    # rho(v) = right values for (v0,v1); choose bit layout b=[b0 | b1<<d].
    # coefficient of l_j(v) * [ (form0+z form1) . (b0+z b1) ].
    allprods=[]
    active_count=0
    for a in range(1,16):
        l=[a&3,a>>2,(a&3)^(a>>2)]
        eqs=[]; rhs=[]
        for i in range(3):
            p,q=forms[2*i:2*i+2]; s=l[i]
            e0=p;e1=q|(p<<d);e2=q<<d
            # bitmask polynomials, multiplication by inner linear l with independent coeffs
            coeff=[e0,e1,e2]
            for j in range(4):
                z=0
                if s&1 and j<3:z^=coeff[j]
                if s&2 and j>0:z^=coeff[j-1]
                eqs.append(z)
            rhs.extend([0,1,1,0]) # Δ(1,z)=z+z²
        off=lin_solve(eqs,[0]*12,2*d)
        assert off is not None
        allprods.extend(tensor(a,v,d) for v in off[1])
        on=lin_solve(eqs,rhs,2*d)
        if on is not None:
            active_count+=1
            p,b=on;allprods.extend(tensor(a,v,d) for v in [p]+b)
    P=basis(allprods)
    # product coeff matrix input A_{row,inner} and B_{inner,data}
    # desired output row, data dot both inner components:
    targets=[(1<<(2*d*(2*i)+d+j)) ^ (1<<(2*d*(2*i+1)+j)) for i in range(2) for j in range(d)]
    miss=sum(bool(red(t,P)) for t in targets)
    return (len(P),miss,active_count)
def run():
    counts=Counter(); survivors=[]
    for L in spaces(6):
        piv=basis(L)
        nonpiv=[j for j in range(6) if j not in piv]
        d=len(nonpiv)
        forms=[]
        for j in range(6):
            q=red(1<<j,piv)
            forms.append(sum(1<<i for i,p in enumerate(nonpiv) if q>>p&1))
        if not rank3_pencil(forms):continue
        R,miss,active=test(forms,d)
        counts[d,miss==0]+=1
        if miss==0:survivors.append((L,forms,R,active))
    print("counts", sorted(counts.items()))
    print("survivors",len(survivors))
    for L,f,R,a in survivors[:80]:print(L,f,R,a)
if __name__=="__main__":run()
