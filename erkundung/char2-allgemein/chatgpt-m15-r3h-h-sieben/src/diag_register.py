"""Binary diagonal correction plane, full-width generic rank14.
Q on ker(y1,y2), pure saturation B0=23 and e1=e2=1.
"""
from linear import *
from collections import Counter
from pencils import gen,quo
from bundle14 import pmul,pdiv,pgcd,det,binroots
import json,sys
# represent correction functions by numerator of common D=z(z+1)=z^2+z (mask6).
# simple poles at z=0, infinity, 1: h0/z + hinf*z + h1/(z+1).
DEN=6; mult=[3,12,2]
# bit rows D basis diag e0*y1 and e1*y2; residue subspace in F2^2
patterns2=[((),(),(1,2)),((),(1,),(2,)),((),(1,),(3,)),((),(2,),(3,))]
patterns3=[((),(1,),(1,2)),((),(1,2),(2,)),((),(1,2),(3,)),((1,),(1,),(2,)),((1,),(2,),(2,)),((1,),(2,),(3,))]
def tuples(l,k):
    # k residue row functionals nonzero; canonical extensions modulo GL of extra labels
    # row restrictions specify image of F2^l -> F2^k.
    Sp=subspaces(k)
    for a in product(range(1<<l),repeat=k):
        images=basis(sum(((x>>j)&1)<<i for i,x in enumerate(a)) for j in range(l))
        ss={basis(red(v,images) for v in S) for S in Sp}
        for S in ss:
            if len(S)>5-l:continue
            v=list(a)
            for i,s in enumerate(S):
                for j in range(k):
                    if s>>j&1:v[j]|=1<<(l+i)
            if all(v):yield tuple(v)
def build(P,L):
    # residue functions a_{pole,channel} as binary 5bit row forms
    out=[[0,0] for _ in range(3)];j=0
    for i,B in enumerate(P):
        for d in B:
            for c in range(2):
                if d>>c&1:out[i][c]^=L[j]
            j+=1
        if len(B)==2 and rk(out[i])<2:return None
    return out
def gamma(R,d,rows,c):
    return ((d>>c&1)*DEN)^lincomb(mult,sum(dot(R[c],r[c])<<i for i,r in enumerate(rows)))
def relation(R,S,d,e,rows):
    a=gamma(R,d,rows,0);b=gamma(R,d,rows,1);c=gamma(S,e,rows,0);d_=gamma(S,e,rows,1)
    if not(a|c) or not(b|d_) or pmul(a,d_)!=pmul(b,c):return (False,False,0)
    gg=pgcd(a,c);aa=pdiv(a,gg)[0];bb=pdiv(c,gg)[0]
    # relation c*R+a*S, primitive
    P=[[(bb if R[i]>>j&1 else 0)^(aa if S[i]>>j&1 else 0) for j in range(5)] for i in range(3)]
    ddd=0
    for J in combinations(range(5),3):
        ddd=pgcd(ddd,det([[x[j] for j in J] for x in P]))
        if ddd==1:break
    if not ddd:return (False,False,0)
    # generic rank14 relation rank3 everywhere at nonbinary; Gamma matrix must not vanish
    # at such color (DEN only binary factors).
    gg2=pgcd(pgcd(a,c),pgcd(b,d_))
    return True,binroots(gg2) and binroots(ddd),max(aa.bit_length(),bb.bit_length())-1
def run(out,cost3=False):
    Q=[x for x in gen() if x['B']==23];hist=Counter();keep=[]
    for i,x in enumerate(Q):
        R,S,l=x['R'],x['S'],x['l']
        P1=span(basis([(R[0]>>j&1)|((S[0]>>j&1)<<1) for j in range(5)]))
        P2=span(basis([(R[1]>>j&1)|((S[1]>>j&1)<<1) for j in range(5)]))
        D=[((a&1)|((b&1)<<1),(a>>1)|((b>>1)<<1)) for a in P1 for b in P2]
        for patterns,k in [(patterns2,2)]+([(patterns3,3)] if cost3 else []):
          for L in tuples(l,k):
            for P in patterns:
                rows=build(P,L)
                if rows is None:continue
                for d,e in D:
                    hist[k,"all"]+=1
                    ok,spec,deg=relation(R,S,d,e,rows)
                    if not ok:continue
                    hist[k,"gen"]+=1
                    if not spec:continue
                    hist[k,"spec"]+=1
                    keep.append(dict(i=i,l=l,R=R,S=S,d=d,e=e,P=P,rows=rows,deg=deg))
    print("counts",sorted(hist.items()),"kept",len(keep))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":run(sys.argv[1],len(sys.argv)>2)
