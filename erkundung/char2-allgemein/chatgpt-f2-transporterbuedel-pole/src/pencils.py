"""Binary two-row-relation pencil register, marked independent pole directions."""
from linear import *
import json,sys
def quo(n,K):
    free=[j for j in range(n) if j not in {x.bit_length()-1 for x in K}]
    return [sum(((red(1<<j,K)>>k)&1)<<i for i,k in enumerate(free)) for j in range(n)]
def gen():
    Ks=[K for K in subspaces(6) if 1<=len(K)<=3]
    gs=[]
    # change basis of Q: swap rows or R += S
    gs.append([1<<((i+3)%6) for i in range(6)])
    a=[1<<i for i in range(6)]
    for i in range(3):a[i]^=1<<(3+i)
    gs.append(a)
    # outer GL fixing p,q: add row0 or row1 to row2 in both matrices
    for j in (0,1):
        a=[1<<i for i in range(6)];a[2]^=1<<j;a[5]^=1<<(3+j);gs.append(a)
    # simultaneous pole and outer interchange (optional; transforms f,g and d accordingly)
    a=[1<<i for i in range(6)];a[0],a[1]=a[1],a[0];a[3],a[4]=a[4],a[3];gs.append(a)
    seen=set();reps=[];hist={}
    for K in Ks:
        if K in seen:continue
        O={K};stack=[K]
        while stack:
            z=stack.pop()
            for g in gs:
                n=basis(lincomb(g,k) for k in z)
                if n not in O:O.add(n);stack.append(n)
        assert not (seen&O);seen|=O
        a=quo(6,K);l=6-len(K)
        R=a[:3];S=a[3:]
        if not any(R) or not any(S) or R==S:continue
        ranks=[];A=[]
        for p in range(1,8):
            x=lincomb(R,p);y=lincomb(S,p)
            A += [x,y];ranks.append(rk([x,y]))
        B=35-sum(ranks)-(5-rk(A))
        hist[B]=hist.get(B,0)+1
        if B>=22:reps.append(dict(K=K,R=R,S=S,l=l,B=B,ranks=ranks,orbit=len(O)))
    assert len(seen)==len(Ks)
    print("graphs",len(Ks),"hist",sorted(hist.items()),"keep",len(reps))
    return reps
def pairs(l):
    for f in range(1<<l):
      for g in range(1<<l):
        P=basis(((f>>i)&1)|(((g>>i)&1)<<1) for i in range(l))
        # reps of all complements modulo image P. Quotient relabel into actual 2-space.
        # Enumerate subspaces of quotient by choosing linearly independent cosets; dimension <=2.
        sp=set()
        for b in subspaces(2):
            B=basis(red(v,P) for v in b)
            if len(B)<=5-l:sp.add(B)
        for B in sorted(sp):
            ff=f;gg=g
            for i,v in enumerate(B):
                ff|=(v&1)<<(l+i);gg|=(v>>1)<<(l+i)
            if ff and gg:yield ff,gg
def main(out):
    reps=gen();tot=0
    with open(out,'w') as F:
        for i,x in enumerate(reps):
            ps=list(pairs(x["l"]))
            print(i,x["B"],x["l"],x["R"],x["S"],len(ps))
            for f,g in ps:
                # d R,S both four possible; packed as 2 bits
                F.write(" ".join(map(str,[i,x["B"],*x["R"],*x["S"],f,g]))+"\n")
            tot+=len(ps)
    print("pairs",tot,"including d",4*tot)
if __name__=="__main__":main(sys.argv[1])
