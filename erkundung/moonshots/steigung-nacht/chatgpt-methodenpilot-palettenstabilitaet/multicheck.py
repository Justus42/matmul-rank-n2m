from check import *
from local_model import frames
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def get(A,B,d):
    S=[ten(a,b,d)for a,b in zip(A,B)];r=len(S)
    if rank(S)<r:return
    # saturated rank-one-A products in whole normal group
    for a in range(1,16):
        p,q=a&3,a>>2
        if p and q and p!=q:continue
        L=[a]+[1<<i for i in range(4) if i!=a.bit_length()-1]
        Q=[Bcoords(L,x)>>1 for x in A]
        if rank(ten(x,b,d)for x,b in zip(Q,B))<r:return
    ell=r-rank(B)
    sigs=[r-rank(ten((a&3 if c&1 else 0)^(a>>2 if c&2 else 0),b,d)for a,b in zip(A,B))for c in range(1,4)]
    assert all(2*t<=ell for t in sigs)
    return ell,sigs
def main():
    rng=random.Random(222);C=Counter();best=0
    for d in range(3,10):
        for _ in range(2000):
            A=[];B=[]
            for p,q in frames:
                for v in basis(rng.randrange(1,1<<d)for _ in range(rng.randrange(0,4))):
                    A.append(p|(q<<2));B.append(v)
            X=get(A,B,d)
            if X:
                e,s=X;C[d]+=1
                if sum(s)>e:
                    print('counterprobe sigma>ell',d,A,B,e,s);return
    print('random accepted by width',dict(C),'no sigma>ell found')
if __name__=='__main__':main()
