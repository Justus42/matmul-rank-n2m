#!/usr/bin/env python3
"""Exhaustive H-complement quotients of the two supplied Pappus 64ers.
Tests only Omega path skeletons, not full smaller algorithms."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from aprofile import analyze
from itertools import product,combinations

def subspaces(q,k,n=4):
    for piv in combinations(range(n),k):
        free=[(i,j) for i in range(k) for j in range(piv[i]+1,n) if j not in piv]
        for x in product(range(q),repeat=len(free)):
            M=[[int(j==piv[i]) for j in range(n)] for i in range(k)]
            for (i,j),v in zip(free,x):M[i][j]=v
            yield M

def search(path,q):
    f,O,hrows,comp,H,ts=analyze(path,q)
    hs=[[h[39+i] for h in H] for i in range(len(O))]
    nr=[f.tensor(f.cross(a,b),h) for (a,b,*_),h in zip(O,hs)]
    all_ix=range(len(O))
    for j in (1,2,3):
        m=9+j
        keep=[]
        for omit in combinations(all_ix,13-m):
            I=tuple(i for i in all_ix if i not in omit)
            assert len(I)==m+1
            if f.rank([nr[i] for i in I])==9:keep.append((omit,I))
        stats=[0,0,0,0,0,0]
        without=[0,0,0]
        histogram={}
        ytest={}
        first_without=None
        witness=None
        for Q in subspaces(q,j):
            stats[0]+=1
            pair=[];P=[];xi=[]
            for a,b,p,r,_ in O:
                def transform(v):
                    base=[f.dot(x,v) for x in hrows]
                    c=[f.dot(x,v) for x in comp]
                    return base+[f.dot(x,c) for x in Q]
                p,r=transform(p),transform(r)
                pair.append(p+r)
                P.append([f.tensor(a,r),f.minus(f.tensor(b,r),f.tensor(a,p)),f.scale(f.neg[1],f.tensor(b,p))])
                xi.append(f.tensor(b,r))
            ker=f.null(list(zip(*pair)),len(O))
            # Independently test every normal-rank subset without the pair budget.
            fullpath=[x for pp in P for x in pp]
            fullall=[x for i in all_ix for x in P[i]+[xi[i]]]
            kp=f.null(list(zip(*fullpath)),3*len(O))
            ka=f.null(list(zip(*fullall)),4*len(O))
            for omit,I in keep:
                stats[1]+=1
                d3=3*len(I)-len(kp)+f.rank([[v[3*i+k] for v in kp] for i in omit for k in range(3)])
                d4=4*len(I)-len(ka)+f.rank([[v[4*i+k] for v in ka] for i in omit for k in range(4)])
                if d3<=2*m-1:
                    without[0]+=1
                    defect=m+1-(d4-d3)
                    histogram[defect]=histogram.get(defect,0)+1
                    if defect==0:
                        without[1]+=1
                        hp=[v for i in I for v in P[i]]
                        hpart=[[v[i*m+k] for i in range(3) for k in range(9)] for v in hp]
                        if 3*j-(d3-f.rank(hpart))>=j+1:
                            without[2]+=1
                            upair=len(I)-len(ker)+f.rank([[v[i] for v in ker] for i in omit])
                            if first_without is None:first_without=(Q,omit,d3,upair)
                            point_rank=-1;sumdim=-1;bad=-1
                            if d3==2*m-1:
                                # V forced by Omega; check span of all rank-one point fibres over the given field.
                                V=f.rref(hp)[0]; annih=f.null(V,3*m)
                                pointrows=[];blocks=[]
                                for pp in subspaces(q,1,3):
                                    P0=pp[0]
                                    eqs=[[f.dot(P0,[v[i*m+k] for i in range(3)]) for k in range(m)] for v in annih]
                                    block=[f.tensor(P0,v) for v in f.null(eqs,m)]
                                    if block:blocks.append(block)
                                    pointrows.extend(block)
                                point_rank=f.rank(pointrows);sumdim=len(pointrows)
                                if point_rank==sumdim==d3:
                                    # Compute coordinates in the unique direct point decomposition.
                                    aug=[r+[int(i==k) for k in range(d3)] for i,r in enumerate(pointrows)]
                                    reduced,piv=f.rref(aug,3*m)
                                    Tco=[r[3*m:] for r in reduced]
                                    def coords(v):return [f.dot([v[j] for j in piv],[r[i] for r in Tco]) for i in range(d3)]
                                    loc=[[coords(v) for v in P[i]] for i in I]
                                    off=0;bad=0
                                    for block in blocks:
                                        db=len(block)
                                        rk=f.rank([v[0][off:off+db]+v[1][off:off+db]+v[2][off:off+db] for v in loc])
                                        bad+=int(rk>db)
                                        off+=db
                            key=(d3,upair,point_rank,sumdim,bad)
                            ytest[key]=ytest.get(key,0)+1
                if len(ker)-f.rank([[v[i] for v in ker] for i in omit])<2:continue
                stats[2]+=1
                paths=[x for i in I for x in P[i]]
                V=f.rref(paths)[0]
                d=len(V)
                assert d==d3
                if d>2*m-1:continue
                stats[3]+=1
                assert f.rank(V+[xi[i] for i in I])==d4
                if d4!=d+m+1:continue
                stats[4]+=1
                # Projection to H coordinates; no pure quadratic relation needed for L18.
                hpart=[[v[i*m+k] for i in range(3) for k in range(9)] for v in paths]
                dH=f.rank(hpart)
                mixedrel=3*j-(d-dH)
                if mixedrel<j+1:continue
                stats[5]+=1
                if witness is None:witness=(Q,omit,d,dH,m+1-(len(ker)-f.rank([[v[i] for v in ker] for i in omit])))
        print('skeleton q',q,'m',m,'normal subsets',len(keep),'cuts, pairs, pair budget, path budget, quotient, mixed relations:',stats,'first survivor',witness,flush=True)
        print('  without pair budget: path, quotient, mixed:',without,'quotient deficiency histogram:',sorted(histogram.items()),flush=True)
        print('  surviving forced point span histogram',sorted(ytest.items()),'first without pair budget',first_without,flush=True)

if __name__=='__main__':
    base=Path(__file__).resolve().parent
    for q in (3,4):search(base/'data'/f'3x2x13-r64-gf{q}-new.json',q)
