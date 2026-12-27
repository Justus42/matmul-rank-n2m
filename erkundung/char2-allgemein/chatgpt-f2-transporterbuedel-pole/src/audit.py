"""Small independent checks for Fano relation lemma and diagonal local equations."""
from linear import *
from diag_lift import *
import json,sys
def fano():
    lines=sorted({tuple(sorted((p,q,p^q))) for p in range(1,8) for q in range(p+1,8)})
    # core and U relations separately, explicit inclusion of line supports.
    for missing in (0,*range(1,8)):
        pts=[p for p in range(1,8) if p!=missing]
        for banned in ((),*lines):
            ls=[L for L in lines if missing not in L and L!=banned]
            # scalar ordinary label relations:
            S=[sum(1<<(p-1) for p in L) for L in ls]
            assert rk(S)==len(pts)-3
            if missing:continue
            # core relation, line has normal n; store 7x3 entries
            T=[]
            for L in ls:
                n=next(n for n in range(1,8) if all(not dot(p,n) for p in L))
                T.append(sum(n<<(3*(p-1)) for p in L))
            assert rk(T)==6
    print("Fano line-generation: full core 6, scalar 4/3, all single line deletions")
    # Evaluation of quadratics modulo R(p) full: rank26 ordinary 5-label case.
    def mon(p):
        a,b,c=(p>>i&1 for i in range(3));return a|(b<<1)|(c<<2)|((a*b)<<3)|((a*c)<<4)|((b*c)<<5)
    D=[sum(eta<<(5*i) for i in range(6) if mon(p)>>i&1) for p in range(1,8) for eta in ker([p],5)]
    assert rk(D)==26
    print("pure Fano rank",rk(D))
def diag_direct(x,a,b):
    # independent evaluation at six GF256 values: degree<=5.
    R=sum(t<<(5*i) for i,t in enumerate(x['R']));S=sum(t<<(5*i) for i,t in enumerate(x['S']))
    D=x['d'];E=x['e'];rows=x['rows'];cols=[]
    for bit in range(34):
        k=bit%17;j=bit//17
        d0=(dot(R,1<<k) if k<15 else D>>(k-15)&1)
        d1=(dot(S,1<<k) if k<15 else E>>(k-15)&1)
        val=(d0|(d1<<1))<<(2*j)
        for t,z in enumerate((0,1,2,3,4,5)):
            zz=M[z][z];den=z^zz;weights=(z^1,M[z][den],z)
            af=z if j else 1;L=[((a>>i)&1)^(((b>>i)&1)*z) for i in range(3)]
            X=[0]*15
            if k<15:X[k]=M[den][af]
            else:
                c=k-15
                for lab in range(5):
                    s=0
                    for i,r in enumerate(rows):
                        if r[c]>>lab&1:s^=weights[i]
                    X[5*c+lab]=M[af][s]
            for g in range(5):
                v=[X[5*i+g] for i in range(3)]
                for i in range(3):
                    y=M[L[(i+1)%3]][v[(i+2)%3]]^M[L[(i+2)%3]][v[(i+1)%3]]
                    val|=y<<(4+120*t+8*(3*g+i))
        cols.append(val)
    K=mapker(cols)
    return basis(prod(a,b,k&131071,k>>17) for k in K)
def main(inp):
    fano()
    records=list(map(json.loads,open(inp)))
    # one per Q, pole pattern and degree, spread sample; exact direct checks
    sel={};n=0;bad=False
    for x in records:
        sel.setdefault((x['i'],tuple(tuple(v) for v in x['P']),x['deg']),x)
    for x in list(sel.values())[:40]:
        R=sum(v<<(5*i) for i,v in enumerate(x['R']));S=sum(v<<(5*i) for i,v in enumerate(x['S']))
        for a,b in Atypes:
            cols=[]
            for j in range(30):
                i=j%15;s=j//15
                v=polshift(crosspoly(a,b,1<<(15*s+i)),DEN)
                v|=(dot(R,1<<i)|(dot(S,1<<i)<<1))<<(96+2*s);cols.append(v)
            B,K=buildtrack(cols)
            A=basis([prod(a,b,k&32767,k>>15) for k in K]+local(B,a,b,x['rows'],x['d'],x['e']))
            C=diag_direct(x,a,b)
            assert A==C,(x,a,b,len(A),len(C))
            if A and not bad:
                assert basis(A[:-1])!=C;bad=True
            n+=1
    print("diagonal independent local kernels",n,"missing-factor probe detected",bad)
if __name__=="__main__":main(sys.argv[1])
