# Independent counter-check of the line step in projection.cpp (chatgpt-c12-nr1-rest.md section 3):
# for every compatible candidate list on a line (dumped unchanged from projection.cpp, after its
# seed filters), find all subsets of candidate pairs whose projected moment columns
#   (Qbar = q + z p  (15 entries),  form(etabar))  with form a nonzero functional killing xbar + z ybar
# admit a dependency with all coefficients nonzero. No capacity / output filter is applied here.
# Exact ranks: evaluation at a generator of GF(2^13), minor degrees <= 6.
import sys
from itertools import combinations
P=(1<<13)|(1<<4)|(1<<3)|(1<<1)|1
def gm(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a>>13&1:a^=P
    return r
def gi(a):
    r,e=1,(1<<13)-2
    while e:
        if e&1:r=gm(r,a)
        a=gm(a,a);e>>=1
    return r
AL=2
def lin(c0,c1):return (1 if c0 else 0)^(AL if c1 else 0)
def rank(rows):
    A=[list(r) for r in rows];r=0;m=len(A[0])
    for c in range(m):
        p=next((i for i in range(r,len(A)) if A[i][c]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r];iv=gi(A[r][c]);A[r]=[gm(x,iv) for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]:
                f=A[i][c];A[i]=[x^gm(f,y) for x,y in zip(A[i],A[r])]
        r+=1
    return r
def point(p,x):return (x if p&1 else 0)^(x<<5 if p&2 else 0)^(x<<10 if p&4 else 0)
def form(t,x,y):
    # nonzero K-linear form on F2^2 (label space mod ker M) killing x + z y; value at t
    if x and y and x!=y:
        for cx in (0,1):
            for cy in (0,1):
                if (x if cx else 0)^(y if cy else 0)==t:return lin(cy,cx)  # ell(x)=z, ell(y)=1
    k=x or y  # dependent case: kill the binary nonzero one among x,y
    assert k
    return 0 if t in (0,k) else 1
res={}
seen=set()
for line in open(sys.argv[1]):
    if not line.startswith('HITS'):continue
    f=line.split();typ,x,y,n,k=map(int,f[1:6]);items=[tuple(map(int,s.split(','))) for s in f[6:]]
    key=(typ,x,y,n,tuple(items))
    if key in seen:continue
    seen.add(key)
    cols=[]
    for a,b,d,q,p,eta in items:
        # recompute raw form and check uniqueness of (d, eta) for this projected pair
        sol={(dd,t) for dd in range(1,8) for t in range(4) if q==point(dd,x)^point(a,t) and p==point(dd,y)^point(b,t)}
        assert (d,eta) in sol and len(sol)==1
        cols.append([lin(q>>i&1,p>>i&1) for i in range(15)]+[form(eta,x,y)])
    for s in range(2,len(items)+1):
        for sub in combinations(range(len(items)),s):
            C=[cols[i] for i in sub];r=rank(C)
            if r==s:continue
            if any(rank([C[j] for j in range(s) if j!=i])!=r for i in range(s)):continue
            frames=len({(items[i][0],items[i][1]) for i in sub})
            kk=(typ,'cands',s,'frames',frames,'rank',r,'listsize',len(items))
            res[kk]=res.get(kk,0)+1
print('distinct line lists',len(seen))
for kk in sorted(res):print(kk,res[kk])
