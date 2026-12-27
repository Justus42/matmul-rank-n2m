"""Universal exact product-space test on the exceptional canonical T.
linear annihilator curves, polynomial row membership via N*P1."""
from linear import *
import json,sys
from collections import Counter
T=[65793,98342,86656,524288,64,8192]
def prod(a,b,x0,x1):
    B=x1|(x0<<21);return sum(B<<(42*i) for i in range(6) if (a|(b<<3))>>i&1)
def z(p,x):return prod(p,0,0,x)^prod(0,p,x,0)
def local(a,b,N):
    A=[]
    for j in range(42):
        r=j%21;k=j//21;i=r//7;g=r%7
        # cross(a+zb, (e_i label_g)*z^k)
        c0=cross(a,1<<i);c1=cross(b,1<<i)
        s=0
        for t in range(3):
            v=(((c0>>t)&1)<<(7*k+g))^(((c1>>t)&1)<<(7*(k+1)+g))
            s|=red(v,N)<<(21*t)
        s|=sum(dot(t,1<<r)<<(63+6*k+l) for l,t in enumerate(T))
        A.append(s)
    return mapker(A)
def direct_check(a,b,n1,n2):
    # independent evaluation in GF256 at 5 distinct points.
    cols=[]
    for j in range(42):
        r=j%21;k=j//21;i=r//7;g=r%7
        s=sum(dot(t,1<<r)<<(6*k+l) for l,t in enumerate(T))
        for jj,v in enumerate((0,1,2,3,4)):
            l=[((a>>k)&1)^(((b>>k)&1)*v) for k in range(3)]
            mat=[]
            for n in (n1,n2):
                mat.append(tuple(((n>>g)&1)^(((n>>(7+g))&1)*v) for g in range(7)))
            B=gf_rref(mat,7);assert len(B)==2
            for t in range(3):
                c=l[(t+1)%3] if i==(t+2)%3 else l[(t+2)%3] if i==(t+1)%3 else 0
                x=[0]*7;x[g]=M[c][v if k else 1]
                s|=residual_field(x,B,7)<<(12+jj*168+56*t)
        cols.append(s)
    return mapker(cols)
def run(inp,out):
    Z=basis(z(p,x) for p in (1,2,4) for x in ker(T,21))
    P=basis(pt(p,pt(p,x,7),21) for p in range(1,8) for x in ker([sum(((t>>(7*i))&127) for i in [])],7)) if False else None
    Ls=[ker([lincomb([(t>>(7*i))&127 for i in range(3)],p) for t in T],7) for p in range(1,8)]
    P=basis(pt(p,pt(p,x,7),21) for p,L in enumerate(Ls,1) for x in L)
    assert len(P)==25
    print("B",len(P),"local",list(map(len,Ls)),"target",len(Z))
    H=Counter();keep=[];check=0
    for i,line in enumerate(open(inp)):
        a,b,c,d,deg=map(int,line.split())
        if not deg:continue
        n1=a|(b<<7);n2=c|(d<<7);N=basis((n1,n2,n1<<7,n2<<7))
        B=[]
        for aa in range(8):
          for bb in range(8):
            if aa|bb:
                K=local(aa,bb,N)
                if i%100==0:assert basis(K)==basis(direct_check(aa,bb,n1,n2));check+=1
                B+= [prod(aa,bb,k&((1<<21)-1),k>>21) for k in K]
        B=basis(B);miss=rk(red(z,B) for z in Z)
        H[deg,miss]+=1
        if not miss:keep.append(dict(i=i,a=a,b=b,c=c,d=d,deg=deg))
    print("counts",sorted(H.items()),"keep",len(keep),"independent",check)
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":run(*sys.argv[1:])
