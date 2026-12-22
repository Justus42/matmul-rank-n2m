from itertools import product
from collections import Counter

def rank(xs):
    p={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in p:x^=p[j]
            else:p[j]=x;break
    return len(p)

def wedge(p,x):
    return sum((((p>>i & 1)*(x>>j & 1))^((p>>j & 1)*(x>>i & 1)))<<k for k,(i,j) in enumerate(((0,1),(0,2),(1,2))))

def mul(a,b):
    c=0
    while b:
        if b&1:c^=a
        b>>=1;a<<=1
        if a&16:a^=19
    return c
inv={a:next(b for b in range(1,16) if mul(a,b)==1) for a in range(1,16)}

def rank16(xs):
    p={}
    for x in xs:
        v=list(x)
        for j in range(len(v)):
            if not v[j]:continue
            if j in p:
                c=v[j];v=[x^mul(c,y) for x,y in zip(v,p[j])]
            else:
                p[j]=[mul(inv[v[j]],y) for y in v];break
    return len(p)

def main():
    H=Counter();H4=Counter();examples={}
    for r in range(4):
        a=tuple(1<<j if j<r else 0 for j in range(4))
        for b in product(range(8),repeat=4):
            v=[[(a_i>>k&1)^((b_i>>k&1)<<1) for k in range(3)] for a_i,b_i in zip(a,b)]
            # Every minor has degree <=3, z is root of degree 4.
            if rank16(v)!=3:continue
            rc=rank([x|(y<<3) for x,y in zip(a,b)])
            rw=rank([wedge(p,x)|(wedge(p,y)<<3) for x,y in zip(a,b) for p in (1,2,4)])
            spec=(r,rank(b),rank([x^y for x,y in zip(a,b)]))
            H[rc,rw]+=1;examples.setdefault((rc,rw),(a,b,spec))
            if rc==4:
                assert rw>=5
                assert (rw==5)==(1 in spec)
                assert spec.count(1)<=1
                H4[rw,tuple(sorted(spec))]+=1
    print('normalized pencils; generic rank 3; (joint rank, wedge rank):',sorted(H.items()))
    print('joint rank 4; (wedge rank, specialization ranks):',sorted(H4.items()))
    for k in sorted(examples):print('example',k,examples[k])
    # Normalization fixes a, not the simultaneous orbit of b; these are counts of
    # candidates in a covering list, not orbit multiplicities.
    assert set(H)=={(3,3),(3,5),(3,6),(4,5),(4,6)}
if __name__=='__main__':main()
