"""Independent audit of corrected pure paths and cross spans.
Build via coordinate transposition and the earlier local_terms routine; not make().
"""
from slot import incoming,make,PTS
from model import local
from core import *
from duals import cross
from collections import Counter
import ast,random
def tr(v,d):
    # A ⊗ A ⊗ N, index first outer coord fastest, coefficient last
    return sum(((v>>(a*3*d+b*d+c))&1)<<(a+3*b+9*c) for a in range(3)for b in range(3)for c in range(d))
def independently(z):
    src,k,d,c,p,r,L,*_=z
    # local_terms is independent of slot.make construction.
    ans,why=local(k+1,d,L,c,p,r,25-3*k)
    assert ans,why
    T,U,M,S0,cap,jp=ans
    w=3*d
    sb=basis(tr(tensor(P,tensor(P,x,d),w),d)for P in PTS for x in M[P])
    dS=null(sb,9*d)
    # corrected Omega paths against common (arbitrary) Y choice.
    ys={1:[],2:[]};om={}
    for a,b,x,y,t in T:
        if not t:continue
        if a and b and a!=b:om.setdefault((a,b,t),[]).append((a,b,x,y))
        else:ys[t].append((a,b,x,y))
    def path3(t):
        a,b,x,y=t
        return tuple(tr(tensor(p,v,w),d)for p,v in ((a,x),(b,y),(a^b,x^y)))
    def psi(t):
        a,b,x,y=t
        return tr(tensor(b,x^y,w),d)
    yy=[ys[i][0]for i in (1,2)]
    y=[path3(a)for a in yy];py=list(map(psi,yy))
    # quotient against pure directions and all zero-label nonpure crosses
    I=basis(psi((a,b,x,y))for a,b,x,y,t in T if t==0 and a and b and a!=b)
    SI=basis((*sb,*I))
    good=[];E=[]
    for key,vs in om.items():
        t=key[2]
        yp=[reduce(xor,(y[j][i]for j in range(2)if t>>j&1),0)for i in range(3)]
        yp0=reduce(xor,(py[j]for j in range(2)if t>>j&1),0)
        possible=[]
        for v in vs:
            gg=tuple(a^b for a,b in zip(path3(v),yp))
            ok=all(not dot(g,z)for g in gg for z in dS)
            possible.append(ok)
            if ok:E.append(psi(v)^yp0)
        assert len(set(possible))==1
        if possible[0]:good.append(key)
    # pure free directions contribute 9 each to E_U and to S+I; no change in residual rank.
    goodcap=sum(min(2,sum(1 for a,b,l in good if(a,b)==(p,q)))for p in PTS for q in PTS if p!=q)
    return set(good),goodcap,rank((*SI,*E))==3*len(U)
def main():
    H=Counter();sample=Counter();rng=random.Random(831)
    # All small classes; stratified representatives of the large group input
    Z=list(incoming())
    for z in Z:
        src,k,d,c,p,r,L,l,de,s,DN,cap,b=z
        group=(src,k,l,de,s,DN)
        if src=='new' and k==1 and sample[group]>=16 and rng.randrange(32):continue
        if src=='zero' and sample[group]>=8 and rng.randrange(8):continue
        A,K0,ok=independently(z)
        LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
        assert A=={(a,b,t)for a,b,t,*_ in V}
        assert K==K0 and ok==(rank((*SI,*(a[4]for a in V)))==3*len(U))
        sample[group]+=1;H[src,k]+=1
    print('independent selected normal forms',sorted(H.items()),'strata',sorted(sample.items()))
    # deliberate weakening: allow every keil-zero corrected path (not just S_U)
    # A previously rejected model then has both sufficient keys and cross span.
    failures=[]
    for z in Z:
        src,k,d,c,p,r,L,*_=z
        if src!='new':continue
        LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
        if K>=5 and rank((*SI,*(a[4]for a in V)))==3*len(U):continue
        ans,why=local(k+1,d,L,c,p,r,25-3*k)
        T,U0,M0,S0,cap,jp=ans
        w=3*d
        # The previous weaker max-product-span test is true in these input models.
        assert cap>=5
        R=basis(prodv(a,b,x,y,w)|(t<<(12*w))for a,b,x,y,t in T)
        assert all(not rem(tau(a,x,w),R)for a in (1,2,4)for x in U0)
        failures.append((z,K,len(bad)))
        if len(failures)>=3:break
    assert len(failures)==3
    print('wrong condition (only keil / maximal product span) admits',failures)
if __name__=='__main__':main()
