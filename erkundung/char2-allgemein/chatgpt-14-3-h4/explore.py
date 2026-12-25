from itertools import product, permutations
from collections import defaultdict
def rank(V):
    b={}
    for v in V:
        while v:
            k=v.bit_length()-1
            if k in b:v^=b[k]
            else:b[k]=v;break
    return len(b)
def tn(a,b,d):return sum(b<<(i*d) for i in range(a.bit_length()) if a>>i&1)
def sx(vs):
    a=0
    for v in vs:a^=v
    return a
def kerimg(rows,ld,zd):
    return rank([t|(z<<ld) for t,z in rows])-rank(t for t,z in rows)
def trip(G,p,d):
    for a in range(1<<d):
        if tn(p,a,d)==G:return a
    return None
def run(P,Q,a,b,d):
    # label mask t0,t1, each 2 bits; Z= q x a0
    # pair Y labels: fixed e_i in two visible colours
    rows=[]
    for i,(p,aa) in enumerate(((P,a),(Q,b))):
        for c,(p0,q0) in enumerate(((0,p),(p,0),(p,p))):
            t0=(1<<i) if c!=0 else 0
            t1=(1<<i) if c!=1 else 0
            rows.append((t0|(t1<<2),tn(q0,aa[0],d)))
    ny=len(rows)
    oms=[]
    for p,q in permutations((1,2,3),2):
        for t0,t1 in product(range(4),repeat=2):
            t2=t0^t1
            if not (t0 or t1):continue
            av=[trip(sx(tn(r,abc[c],d) for i,(r,abc) in enumerate(((P,a),(Q,b))) if t>>i&1),l,d) for c,(t,l) in enumerate(zip((t0,t1,t2),(p,q,p^q)))]
            if None in av or sx(av):continue
            rows.append((t0|(t1<<2),tn(q,av[0],d)))
            oms.append((p,q,t0,t1,tuple(av)))
    return kerimg(rows,4,2*d),oms
cases=[('only1',(1,2,3),(0,0,0),2),('only2',(0,0,0),(1,2,3),2),('equal',(1,2,3),(1,2,3),2),('indep',(1,2,3),(4,8,12),4),('proportional4',(1,2,3),(4,8,12),4)]
# ratios implemented: generate polynomials gamma2/gamma1 with numerator/denom from 1,z,1+z.
# a=(den, den*z, den*(1+z)), b=(num,num*z,num*(1+z)), all degree<=2
for u,v in permutations((1,2,3),2):
    cases.append((f'{u}/{v}',(v,v<<1,v^(v<<1)),(u,u<<1,u^(u<<1)),3))
if __name__=='__main__':
    for n,a,b,d in cases:
     for P,Q in [(1,1),(1,2)]:
        k,oms=run(P,Q,a,b,d)
        print(n,P,Q,'labelzero cross',k,'omega keys',len(oms),'nonzero projected',sum(any(av) for *_,av in oms))
