"""Complete relaxed row-space register for H-annihilators; no T or Brent assertion."""
import json,sys
from collections import Counter
from itertools import product
from linear import *
def quotient(n,K):
    K=basis(K); piv={x.bit_length()-1 for x in K}; free=[j for j in range(n) if j not in piv]
    def q(v):
        v=red(v,K);return sum(((v>>j)&1)<<i for i,j in enumerate(free))
    return q,len(free)

def linears(s):
    # Graphs of identifications between two copies of the independent coefficient basis.
    Ks=[K for K in subspaces(2*s) if len(K)<=s and rk(k&((1<<s)-1) for k in K)==len(K) and rk(k>>s for k in K)==len(K)]
    unseen=set(Ks); out=[]; sizes=[]; bad=0
    G=gl(s)
    while unseen:
        K=min(unseen,key=lambda x:(len(x),x))
        orb={basis(lincomb(g,k&((1<<s)-1))|(lincomb(g,k>>s)<<s) for k in K) for g in G}
        assert orb<=unseen;unseen-=orb
        q,e=quotient(2*s,K)
        rows=tuple((q(1<<i),q(1<<(s+i))) for i in range(s))
        B=gf_basis(rows,e); assert len(B)==s
        if degree_vectors(B,e,0):
            bad+=len(orb);continue
        assert len(degree_vectors(B,e,1))==s
        out.append((K,e,rows,len(orb))); sizes.append(len(orb))
    assert bad+sum(sizes)==len(Ks)
    print("linear",s,"graphs",len(Ks),"constant_bad",bad,"orbit_sizes",sizes)
    return out

def supplemental(h,e,rows):
    # Complement shear kills base coefficient at a maximal independent subset of the
    # three outer coefficient vectors; all remaining choices are enumerated.
    for J in subspaces(3):
        q,f=quotient(3,J)
        if f>h-e:continue
        out=[q(1<<i) for i in range(3)]
        piv=[]; bb=()
        for i,v in enumerate(out):
            if red(v,bb):piv.append(i);bb=basis((*bb,v))
        assert len(piv)==f
        rest=[i for i in range(3) if i not in piv]
        for vals in product(range(1<<e),repeat=len(rest)):
            v=[x<<e for x in out]
            for i,a in zip(rest,vals):v[i]^=a
            yield tuple(v)

def main(path):
    ls={s:linears(s) for s in (1,2,3)}
    result=[]
    hist=Counter()
    for nr,eps,u,jU in [(23,1,3,1),(14,3,1,0),(20,2,2,0)]:
        for h in range(7,10):
            r=h-5
            if r>3:
                print("remove h",nr,h,"r>jL");continue
            for s in range(max(1,r-jU),min(r,2*eps)+1):
                for K,e,rows,orbit in ls[s]:
                    if e>h:continue
                    cand=[()] if r==s else [(q,) for q in supplemental(h,e,rows)]
                    nraw=len(cand); seen={}; counts=Counter()
                    for ext in cand:
                        R=rows+ext; B=gf_basis(R,h)
                        if len(B)!=r:counts["rank"]+=1;continue
                        if B in seen:counts["duplicate"]+=1;continue
                        seen[B]=1
                        if degree_vectors(B,h,0):counts["constant"]+=1;continue
                        S=len(degree_vectors(B,h,1))
                        c=h-rk(v for a in R for v in a)
                        # If K0=0 the dual is entirely linear. If K0=1 then k1<=4.
                        # Use inherited positive-degree sum <= jL + dim K0.
                        minK0=int(S<r)
                        if minK0>jU:counts["linear"]+=1;continue
                        costs=[5*(d+1)-H_sections(R,h,d) for d in range(5)]
                        if max(costs)>3+jU:counts["degree"]+=1;continue
                        if max(costs)>3 and minK0==0:
                            # K0=0 ruled out, K0=1 still possible only if jU=1.
                            minK0=1
                        if minK0>jU:counts["degree"]+=1;continue
                        # inherited constant part independent row evaluation gives 3c <=14
                        if c>4:counts["constantH"]+=1;continue
                        counts["keep"]+=1
                        result.append(dict(nr=nr,h=h,r=r,sY=s,eY=e,K=list(K),Y=[list(a) for a in rows],rows=[list(a) for a in R],c=c,s=S,degree=max(costs),minK0=minK0))
                        hist[(nr,h,s,c,S,max(costs),minK0)]+=1
                    print("curve",nr,h,s,"K",K,"e",e,"raw",nraw,"counts",sorted(counts.items()))
    print("histogram")
    for x,y in sorted(hist.items()):print(*x,":",y)
    print("marks",len(result))
    with open(path,"w") as f:
        for r in result:f.write(json.dumps(r,sort_keys=True,separators=(',',':'))+"\n")
    # Negative control: if the no-constant-vector requirement is omitted, the
    # generic row space of (1,z),(z,1) is the entire two-label space. Then the
    # two coefficient projections on the actual degree-one section are NOT injective.
    B=gf_basis(((1,2),(2,1)),2)
    assert len(B)==2 and len(degree_vectors(B,2,0))==2 and len(degree_vectors(B,2,1))==4
    print("control omitted constant-free: detected",len(degree_vectors(B,2,0)),len(degree_vectors(B,2,1)))
if __name__=="__main__":main(sys.argv[1])
