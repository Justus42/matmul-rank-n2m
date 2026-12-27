"""General width <= 4 residue-plane test for binary 7-hulls.
No assumption of evaluation rank two; common left plane suffices."""
from linear import *
from collections import Counter
import json
def mat_rows(T):
    X=ker(T,21);assert len(X)==15
    maps=[tuple(sum(((x>>(7*k+i))&1)<<j for j,x in enumerate(X)) for k in range(3)) for i in range(7)]
    return maps
def correction_planes(T):
    maps=mat_rows(T)
    for n in range(1,8):
        A=ker([sum(dot(n,sum(((m[k]>>j)&1)<<k for k in range(3)))<<i for i,m in enumerate(maps)) for j in range(15)],7)
        if len(A)<2:continue
        assert len(A)==2
        D=[tuple(lincomb([m[k] for m in maps],a) for k in range(3)) for a in A]
        B=basis(v for d in D for v in d)
        # right projection onto B, which is surjective, use pivot-bit coordinates 
        coords=lambda x:sum(((x>>(b.bit_length()-1))&1)<<j for j,b in enumerate(B))
        BB=tuple(tuple(coords(x) for x in d) for d in D)
        yield n,BB,len(B)
def local(D,w,P):
    pts=(1,2,3)
    Mv=[[sum(dot(lincomb([D[0][j],D[1][j]],d),x)<<j for j in range(3)) for x in range(1<<w)] for d in range(4)]
    # for each colour c and right value r, allowed left points mask
    good={}
    for i,c in enumerate(pts):
      for r in range(1<<w):
        good[c,r]=[p for p in range(1,8) if all(not cross(p,Mv[d][r]) for d in P[i])]
    def prod0(a,b,x,y):
        return pt(a|(b<<3),y|(x<<w),2*w) if False else sum((y|(x<<w))<<(2*w*j) for j in range(6) if (a|(b<<3))>>j&1)
    A=[]
    for a,b in product(range(8),repeat=2):
      if not(a|b):continue
      L=[a,b,a^b] if cross(a,b) else [a|b]*3
      for x,y in product(range(1<<w),repeat=2):
        if not(x|y):continue
        if all(l in good[c,r] for l,c,r in zip(L,pts,(x,y,x^y))):
            A.append(prod0(a,b,x,y))
    A=basis(A)
    return rk(red(prod0(a,0,0,x)^prod0(0,a,x,0),A) for a in (1,2,4) for x in (1<<j for j in range(w)))
def run(inp,out):
    hist=Counter();F=open(out,'w')
    for i,x in enumerate(map(json.loads,open(inp))):
        P=list(correction_planes(x['T']));keep=[2,3];logs=[]
        for n,D,w in P:
            ok=set();patterns=Counter()
            for S in product(subspaces(2),repeat=3):
                cost=sum(map(len,S))
                if cost not in (2,3) or rk(d for L in S for d in L)!=2 or S!=tuple(sorted(S)):continue
                miss=local(D,w,S)
                patterns[cost,miss]+=1
                if not miss:ok.add(cost)
            allowed=[d for d in (2,3) if any(c<=d for c in ok)]
            keep=[k for k in keep if k in allowed]
            logs.append(dict(n=n,D=D,w=w,patterns=[[k,v] for k,v in sorted(patterns.items())],keep=allowed))
            if not keep:break
        hist[len(P),tuple(keep)]+=1
        F.write(json.dumps(dict(**x,pole=logs,keep=keep),sort_keys=True,separators=(',',':'))+'\n');F.flush()
    print('hist',sorted(hist.items()))
if __name__=='__main__':run(*__import__('sys').argv[1:])
