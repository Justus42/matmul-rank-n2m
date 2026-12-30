import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fibres import *
from twist import cross
# General output price on the binary coefficient image U.
def tau_u(Y,d=15):
    out=0
    for a in range(3):
        v=(Y>>(a*d))&((1<<d)-1)
        out^=v<<(2*d*a+d);out^=v<<(2*d*(a+3))
    return out
def data(z):
    src,k,d,c,p1,p2,L,*_=z
    _,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p1,p2,L);E=[tensor(a,u,15)for a in (1,2,4)for u in U];n=len(E)
    # L0: output rows cross of 5 coefficient-coordinate maps, on U.
    cs=[]
    for j in range(5):
      for w in (1,2,4):
        row=[]
        for a in (1,2,4):
          for u in U:
            g=bits((u>>(5*i+j))&1 for i in range(3))
            row.append(dot(a,cross(w,g)))
        cs.append(bits(row))
    L0=basis(cs)
    # Universal pure pair Y-product span using every maximal point.
    pure=[]
    for P in PTS:
      for v in basis(M[P]):
        x=tensor(P,v,5)
        for p,q in ((P,0),(0,P),(P,P)):
          pure.extend((prodv(p,q,x,0,15),prodv(p,q,0,x,15)))
    P0=basis(pure)
    Q0=[reduce(xor,(E[j]for j in range(n)if v>>j&1),0)for v in null(L0,n)]
    # If two active Y each adds only one row, price0 <= L gap +2.
    price0=rank(rem(tau_u(Y),P0)for Y in Q0)
    gap=17-len(L0)
    return len(U),len(L0),price0,gap

if __name__=='__main__':
 H=Counter()
 for i,(z,r) in enumerate(readforms()):
    u,l,pr,g=data(z)
    H[z[0],z[1],pr,g,pr>g]+=1
 print('TOTAL',sorted(H.items()))
