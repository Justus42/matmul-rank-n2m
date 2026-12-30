import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fibres import *
from random import Random
# independent: enumerate all reduced echelon matrices in coordinate space, row-space equality
def rref_sub(d):
    R=[]
    for k in range(d+1):
      for piv in combinations(range(d),k):
        free=[(i,j)for i,p in enumerate(piv)for j in range(p+1,d)if j not in piv]
        for mask in range(1<<len(free)):
          rr=[1<<p for p in piv]
          for b,(i,j) in enumerate(free):
            if mask>>b&1:rr[i]|=1<<j
          R.append(tuple(rr))
    return R
@lru_cache(None)
def indep_sub(M):
    B=basis(M);d=len(B);H=defaultdict(list)
    for Q in rref_sub(d):
        Z=frozenset(span(coeff(Q,B)));H[d-len(Q)].append(Z)
    assert len(set.union(*(set(V)for V in H.values())))==sum(map(len,H.values()))
    return dict(H)
def audit_counts(z):
    src,k,d,c,p1,p2,L,*_=z;_,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p1,p2,L)
    J=frozenset.intersection(*(frozenset(M[P])for P in PTS));jstar=setrank(J);bs=len(S)
    ds=[indep_sub(tuple(M[P]))for P in PTS]
    for P,a in zip(PTS,ds):
        b=allsubs(tuple(M[P]));assert {k:frozenset(v)for k,v in a.items()}=={k:frozenset(v)for k,v in b.items()}
    dp={(0,J):1}
    for dom in ds:
        new=Counter()
        for (used,J0),n in dp.items():
            for l,Vs in dom.items():
                if used+l>2:continue
                for V in Vs:new[used+l,J0&V]+=n
        dp=new
    counts=Counter()
    for a in range(max(0,25-bs),3*k+1):
      for rho in (0,1):
       for j0 in range(jstar+1):
        if rho and not j0:continue
        loss=bs-25+a+jstar-j0;t=a+rho-j0
        if not 0<=t<=3*k or not 0<=loss<=2 or (rho and K<7):continue
        counts[a,rho,j0]=sum(n for (l,J0),n in dp.items()if l==loss and setrank(J0)==j0)
    return counts

def brute(z):
    src,k,d,c,p1,p2,L,*_=z;_,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p1,p2,L)
    # Exact independent membership and e calculation for a chosen fibre.
    _,ss=scan(z,0);rng=Random(1202)
    chosen=rng.sample(ss,min(len(ss),2))
    t=0
    for a,rho,j0,fs,_,_ in chosen:
      F=tuple(frozenset(v for v in range(32)if m>>v&1)for m in fs)
      B=basis(tensor(P,tensor(P,v,5),15)for P,Q in zip(PTS,F)for v in basis(Q))
      DD=makeoptions(M,Y,V)
      for idx,(p,q,l,g,e,x,y) in enumerate(V):
        if l==3:continue # single reference brute independently; mixed references use exact linear graph
        j=l.bit_length()-1;P=Y[j][1];pY,qY,xY,yY=Y[j];assert pY==0
        out=[]
        for u,w in product(M[P],repeat=2):
          dy=tensor(P,u,5);dz=tensor(P,w,5);dx=dy^dz
          for n in set(M[p])&set(M[q]):
            xx=x^tensor(p,n,5);yy=y^tensor(q,n,5)
            path=lambda p,q,x,y:(tensor(p,x,15),tensor(q,y,15),tensor(p^q,x^y,15))
            # original Y paths with actual shifted values, not the precomputed g map
            vals=tuple(a^b for a,b in zip(path(p,q,xx,yy),path(pY,qY,xY^dx,yY^dy)))
            if any(rem(g,B)for g in vals):continue
            out.append(tensor(q,xx^yy,15)^tensor(qY,xY^dx^yY^dy,15))
        _,_,_,bb,ds=DD[idx];rr=exact_key(B,bb,ds)
        assert bool(out)==bool(rr)
        if out:
          # Exact affine spans, including the offset.
          A=basis(v^out[0]for v in out);C=basis(rr[1:])
          assert rank((*A,*C))==len(A)==len(C) and rem(out[0]^rr[0],A)==0
        t+=1
    return t

if __name__=='__main__':
    H=Counter();N=0;zlist=[z for z,_ in readforms()if z[0]=='new']
    for i,z in enumerate(zlist):
        A=audit_counts(z);hh,ss=scan(z,i);B=Counter({x[:3]:v for x,v in hh if x[-1]=='input'})
        assert {k:v for k,v in A.items()if v}==B
        H.update(A);N+=brute(z)
    print('independent RREF and intersection DP',len(zlist),sum(H.values()))
    print('independent affine key brute comparisons',N)
