"""Pure codimension-one spaces: exact local nonzero restrictions, no symmetry."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pure import *
from itertools import combinations
def pure_hyperplanes(L,P):
    co=coordinate(P);Bs=len(P)
    I=set.intersection(*(set(l) for l in L[1:]));dI=len(I).bit_length()-1
    # list all scalar restrictions at point, encoded by values on a fixed local basis
    B=[[]]+[list(basis(l).values()) for l in L[1:]]
    opts=[[] for _ in range(8)]
    # ensure unique maps on local label space; reconstruct by basis coordinate
    for p in range(1,8):
        cb=coordinate(basis(B[p]))
        C=[co(square(p,e)) for e in B[p]]
        for f in range(1,1<<len(C)):
            v=tuple(par(f&cb(e)) for e in sorted(I))
            opts[p].append((f,v,C))
    # m local nonzero maps; pure codimension-one implies m-rank on I=1.
    seen=set()
    for m in range(1,dI+2):
        for ps in combinations(range(1,8),m):
            for choices in product(*(opts[p] for p in ps)):
                # recover global functional by solving linear equations on P* basis
                common=[sum(x<<i for i,x in enumerate(v)) for _,v,_ in choices]
                if len(basis(common))!=m-1 or xor(common):continue
                eq=[];selected=dict(zip(ps,choices))
                for p in range(1,8):
                    if p in selected:
                        f,_,C=selected[p]
                    else:
                        f=0;C=[co(square(p,e)) for e in B[p]]
                    eq += [x|(((f>>j)&1)<<Bs) for j,x in enumerate(C)]
                # solve equations for f global
                rows=basis(eq); # if inconsistent row pivot Bs=1? rhs highest pivot misleading
                piv={};bad=False
                for e in eq:
                    x=e&((1<<Bs)-1);y=e>>Bs
                    while x:
                        k=x.bit_length()-1
                        if k not in piv:piv[k]=(x,y);break
                        v,w=piv[k];x^=v;y^=w
                    if not x and y:bad=True;break
                if bad:continue
                assert len(piv)==Bs
                f=0
                for k,(x,y) in sorted(piv.items()):
                    f|=(y^par(x&f))<<k
                assert f not in seen;seen.add(f)
                yield f
def main():
    root=Path(__file__).resolve().parent.parent;H=[json.loads(l)for l in (root/'work/hyper.jsonl').read_text().splitlines()]
    C=Counter()
    with (root/'work/pure1.jsonl').open('w') as fout:
        for a in H:
            if a['hyper'] is not None or not a['model'].startswith('26 '):continue
            head,T,pl,L,P,P0,E0,W0,S0=getupper(a,a['case']);co=coordinate(P)
            hist=Counter();rest=[]
            loc=[[square(p,e)for e in L[p] if e]for p in range(1,8)]
            cr=[[co(x)for x in l]for l in loc]
            for f in pure_hyperplanes(L,P):
                B=basis(x for l,k in zip(loc,cr)for x,y in zip(l,k)if not par(y&f))
                assert len(B)==25
                D,S=calc(B,E0,W0);hist[(D,S)]+=1
                if D+S>=45:rest.append(f)
            C[(tuple(T),len(rest),tuple(sorted(hist.items())))]+=1
            fout.write(json.dumps({'model':a['model'],'case':a['case'],'hist':[[*k,v]for k,v in sorted(hist.items())],'rest':rest},separators=(',',':'))+'\n')
    print(sorted(C.items()))
if __name__=='__main__':main()
