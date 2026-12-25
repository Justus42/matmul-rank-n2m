from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixed import *
from itertools import combinations
def hyperplanes27(L,P):
    co=coordinate(P)
    I=set.intersection(*(set(l)for l in L[1:]));assert I==set(range(8))
    B=[[]]+[list(basis(list(I)+l).values()) for l in L[1:]]
    assert all(x[:3]==[1,2,4] for x in B[1:])
    for m in range(1,5):
        for ps in combinations(range(1,8),m):
            hs=[1<<j for j in range(m-1)];hs.append(xor(hs))
            vals=[range(1<< (len(B[p])-3))for p in ps]
            for es in product(*vals):
                if any(not (a or b)for a,b in zip(hs,es)):continue
                fs=dict(zip(ps,(a|(b<<3)for a,b in zip(hs,es))))
                piv={}
                for p in range(1,8):
                    f=fs.get(p,0)
                    for j,e in enumerate(B[p]):
                        x=co(square(p,e));y=(f>>j)&1
                        while x:
                            k=x.bit_length()-1
                            if k not in piv:piv[k]=(x,y);break
                            z,v=piv[k];x^=z;y^=v
                        if not x:assert not y
                assert len(piv)==len(P)
                f=0
                for k,(x,y)in sorted(piv.items()):f|=(y^par(x&f))<<k
                yield f
def diag():
    root=Path(__file__).resolve().parent.parent
    a=next(x for x in map(json.loads,(root/'work/cases.jsonl').read_text().splitlines())if x['rep']==3)
    h,T,pl,L,P,A,tar=raw_all(a['model']);co=coordinate(P)
    F=list(hyperplanes27(L,P));assert len(F)==2358 and len(set(F))==2358
    for f in F[:10]:
        N=[[]]+[[e for e in L[p]if not par(f&co(square(p,e)))]for p in range(1,8)]
        B=basis(square(p,e)for p in range(1,8)for e in N[p]);assert len(B)==26
        BP3=basis(x<<(54*v)for x in B.values()for v in range(3));sg=set(red(eps(z),BP3)|(n<<162)for n,z,*_ in A)
        print(f,len(sg),len(basis(sg)),flush=True)
if __name__=='__main__':diag()
