"""Binary exceptional line: normalize real projected deficits and lift all
ordinary Fano dependencies. Outer p0=e2, line normal e0, core at p0=e0.
"""
from liftline import *
def gen():
    L=[ker([p],5) if p!=4 else ker([p,2],5) for p in range(1,8)]
    # Core cut p0=e2 retains e0; line normal e0 has points 2,4,6.
    # User's exceptional case requires all remaining pure projected deficits
    # to be independent restrictions on the common U. Canonical cuts.
    for d in range(3):
      for pp in product(range(1,8),repeat=d):
        S=[ker([*ker(B,5),*[1<<(3+j) for j,p in enumerate(pp) if p==a]],5) for a,B in enumerate(L,1)]
        I=ker([x for B in S for x in ker(B,5)],5)
        assert sum(map(len,S))-len(I)==25
        assert rk(pt(a,l,5) for a,B in enumerate(S,1) for l in B)==14
        yield pp,S

def solve(S,v):
    # All lifts can be normalized by a section on six core full points
    # plus independent U-summands. Only p0's core direction can remain
    # shifted (v=0/1). Extra coordinate k is bit15.
    rights=[(p,pt(p,e,5)|((v if p==4 and e&1 else 0)<<15)) for p,B in enumerate(S,1) for e in B]
    Z=ker([pt(n,x,16) for p,x in rights for n in ker([p],3)],48)
    # impose maps are defined on X'' plus k, not redundant R coordinate.
    H=basis([pt(p,R,16) for p in (1,2,4)])
    V=basis(red(g,H) for g in Z)
    assert len(V)>=5
    kimage=rk(sum(((g>>(16*i+15))&1)<<i for i in range(3)) for g in V)
    return V,kimage

def table(V):
    X=list(ker([R],15))+[1<<15]
    def row(x):return sum(dot((g>>(16*k))&65535,x)<<(len(V)*k+i) for k in range(3) for i,g in enumerate(V))
    B=basis(row(x) for x in X)
    return ker(B,3*len(V)),len(B)

def run(out):
    C=Counter();Ts={};F=open(out,'w')
    for cuts,S in gen():
        for v in (0,1):
            V,k=solve(S,v)
            B,m=table(V)
            C[len(cuts),v,len(V),k,m]+=1
            if len(V)==7 and k>=2 and m==15:Ts.setdefault(tuple(B),[]).append((cuts,v))
    for T,a in sorted(Ts.items()):
        F.write(json.dumps(dict(T=T,origins=a),sort_keys=True,separators=(',',':'))+'\n')
    print('hist',sorted(C.items()),'tables',len(Ts))
if __name__=='__main__':run(__import__('sys').argv[1])
