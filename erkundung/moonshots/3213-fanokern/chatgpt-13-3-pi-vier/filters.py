#!/usr/bin/env python3
from itertools import product, permutations
from collections import Counter
import json
import re
import sys
from pathlib import Path
from functools import lru_cache

def normal(a,b):
    return sum((((a>>i)&1)*((b>>j)&1)^((a>>j)&1)*((b>>i)&1))<<k for k,(i,j) in enumerate(((1,2),(2,0),(0,1))))
def parity(x): return x.bit_count()&1

def rk(xs):
    piv={}
    for x in xs:
        while x:
            j=x.bit_length()
            if j in piv:x^=piv[j]
            else:piv[j]=x;break
    return len(piv)

def trans(kind,P,Q,d):
    l,r=((0,0),(1,0),(0,1),(1,1),(1,2))[kind]
    if not d&1:l=0
    if not d&2:r=0
    if not l:return Q if r else 0,r
    if not r:return P,l
    if P==Q:return P,l^r
    if l==r:return P^Q,l
    return -1,-1

# Cross direction for each colour and either different colour; all factors jointly.
def make_tables():
    T={}
    for eq,ks in product((False,True),product(range(5),repeat=3)):
        P,Q=1,1 if eq else 2
        lines=[f for f in range(1,8) if not parity(f&P) and not parity(f&Q)]
        cross=[[[] for _ in range(3)] for _ in range(3)]
        cnt=[Counter() for _ in range(8)]
        exit_cnt={f:[Counter() for _ in range(8)] for f in lines}
        for a,b in product(range(4),repeat=2):
            if not (a or b):continue
            ts=(a,b,a^b)
            tr=[trans(ks[c],P,Q,ts[c]) for c in range(3)]
            if any(d<0 for p,d in tr):continue
            m=sum((1<<c) for c,(p,d) in enumerate(tr) if d)
            for x,y in product(range(1,8),repeat=2):
                if x==y:continue
                L=(x,y,x^y)
                if any(d and p!=L[c] for c,(p,d) in enumerate(tr)):continue
                for c,(p,d) in enumerate(tr):
                    if d:
                        for e in range(3):
                            if e!=c:cross[c][e].append((L[e] if d&1 else 0)^((L[e] if d&2 else 0)<<3))
                for i in range(1,8):
                    score=(m&i).bit_count()
                    cnt[i][score]+=1
                    for f in lines:
                        if any(parity(f&z) for z in L):exit_cnt[f][i][score]+=1
        cr=tuple(min(rk(cross[c][e]) for e in range(3) if e!=c) for c in range(3))
        T[eq,ks]=(cr,cnt,exit_cnt)
    return T
T=make_tables()

def top(C,k):
    total=0
    for j in (3,2,1,0):
        v=min(k,C[j]);k-=v;total+=j*v
    return total

@lru_cache(None)
def possible(k,bs,ws):
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    if any(v>6 for v in mu):return 0
    N=16-k
    I=[sum(mu[c] for c in range(3) if j>>c&1) for j in range(8)]
    eqs=0
    for eq,ix in ((False,1),(True,2)):
        for ks in product(range(5),repeat=3):
            if any(ks[c]>0 and ws[c]==13 or mu[c]>(0,3,3,3,6)[ks[c]] for c in range(3)):continue
            cr,C,E=T[eq,ks]
            if any(a>b for a,b in zip(mu,cr)):continue
            if sum(C[1].values())<N:continue
            if any(top(C[j],N)<I[j] for j in range(1,8)):continue
            ok=True
            for ext in E.values():
                if not ext[1]:ok=False;break
                for j in range(1,8):
                    # If the axis-plane must be left, reserve one exterior Omega.
                    z=max(ext[j])
                    tab=C[j].copy();tab[z]-=1
                    if z+top(tab,N-1)<I[j]:ok=False;break
                if not ok:break
            if ok:eqs|=ix;break
    return eqs

def main():
    root=Path(__file__).resolve().parent
    old=[json.loads(l) for l in Path(sys.argv[1]).read_text().splitlines()]
    thin={}
    n=0
    for l in Path(sys.argv[2]).read_text().splitlines():
        p=l.split()
        if 'checked' in l:n=int(p[0]);continue
        loss,c0,ny,cap,ct,mx,full,less,still=map(int,p)
        # loss 0 in width 2/3 already excluded in prior report by ≥8 active Omega.
        if still:thin.setdefault(n,set()).add(loss)
    old_thin = {}
    for block in re.split(r'(?=^[1-3] checked)', Path(sys.argv[3]).read_text(), flags=re.M):
        if not block.strip():continue
        n,target = map(int,re.match(r'(\d) checked \d+ dependent \d+ target (\d+)',block).groups())
        old_thin[n] = target in {int(x) for x in re.findall(r'^(\d+) \d+$',block,flags=re.M)}
    assert old_thin == {1:True,2:False,3:False}
    print('Thin losses from the new comparison',sorted((n,sorted(v)) for n,v in thin.items()))
    print('Loaded',len(old),'theta=2 numerical rows; theta=1 excluded analytically.')
    outs=[]; gone=Counter()
    for r in old:
        assert r['pi']==4 and r['sides']==[[0,1,1]]
        k,j,D=r['kappa0'],r['j'],r['D']
        if D==j+8 and j in (10,11,12):
            n=13-j
            oldloss=set(r.get('cut_loss',list(range(D,{10:19,11:20,12:22}[j]+1))))
            if not old_thin[n]:oldloss.discard(D)
            loss=sorted(v for v in oldloss if v-D in thin.get(n,set()))
            if not loss:
                gone['thin']+=1
                continue
            r['cut_loss']=loss
        fits=[];conf=0
        for w,b,W in r['width_signatures']:
            # prefilter (color labels move together, so no reassigning widths)
            if any(x<5 or 3*y<10+x for x,y in zip(b,W)):continue
            K=possible(k,tuple(b),tuple(W))
            if K:fits.append([w,b,W,K]);conf|=K
        if not fits:
            gone['cross']+=1
            continue
        r['width_signatures']=fits
        r['theta']=[2]
        r['packet_points']=conf
        outs.append(r)
    print('Excluded by filter',sorted(gone.items()))
    H=Counter(r['kappa0'] for r in outs)
    print('Remaining by kappa',sorted(H.items()),'total',len(outs))
    if H:
        kk=max(H)
        for r in outs:
            if r['kappa0']==kk:print({a:b for a,b in r.items() if a!='width_signatures'},'width signatures',len(r['width_signatures']))
    p=Path(sys.argv[4])
    with p.open('w') as f:
        for x in outs:print(json.dumps(x,separators=(',',':')),file=f)
if __name__=='__main__':main()
