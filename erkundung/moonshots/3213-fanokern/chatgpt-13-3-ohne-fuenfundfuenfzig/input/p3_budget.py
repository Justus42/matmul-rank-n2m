#!/usr/bin/env python3
"""Numeric necessary conditions. Larger k means the nearer-to-saturated rim."""
from itertools import combinations_with_replacement, product
from pathlib import Path
from collections import Counter
import json
import re
import sys

def span(xs):
    a={0}
    for x in xs: a|={y^x for y in a}
    return frozenset(a)

def dim(s): return len(s).bit_length()-1

def kernels(t):
    """For packet-only spans: all compatible three color kernels."""
    subs={span(x for x in range(1<<t) if m>>x&1) for m in range(1<<(1<<t))}
    for a,b,c in product(sorted(subs,key=lambda s:tuple(sorted(s))),repeat=3):
        if len(a&b)>1 or len(a&c)>1 or len(b&c)>1:continue
        L=span(a|b|c)
        if any(1<<i in L for i in range(t)):continue
        rs=tuple(dim(x) for x in (a,b,c))
        yield 2*t-sum(rs)+dim(L),t-dim(L),tuple(sorted(rs)),dim(L)

ks={t:Counter(kernels(t)) for t in (1,2,3)}
print('Packet dimensions (defect rank, theta, sorted color nullities, sum rank):')
for t,J in ks.items():print(t,sorted(J.items()))

def sides(pi):
    for u,d,q in product(range(3),range(2),range(2)):
        if u>d+q or 25-pi<22+u+d-2*q:continue
        t=pi-1-q
        aY=2*pi-u-d-q
        if t<1 or aY<3*t:continue
        if t==1 and pi-u==2 and aY>3:
            continue # §4.1: every null class is already supplied by the packet
        # t=2 packet span actually has rank 4; t=1 it has rank 2.
        if not any(r0<=pi-u<=r0+(aY-3*t) for r0,_,_,_ in ks[t]):continue
        if aY==3*t and t==3:
            thetas={th for rr,th,_,_ in ks[t] if rr==pi-u}
            if thetas=={1} and u==0 and 11+11+6>25+1:continue # §3 normal bound
        if aY==3*t+1 and t==2 and pi-u==4 and u==0 and 11+11+6>25+1:
            continue # §4: extra Y yields theta=1 and 3 collisions
        yield u,d,q

def f(j): return {0:0,11:20,12:22}.get(j,2*j-1)

def compositions(n):
    for i in range(n+1):
        for j in range(n-i+1): yield i,j,n-i-j

def width_data(k,j,r,beta):
    """Width tuples from independent crosses and each pair of right color spaces spanning X'."""
    for w in product(*(range((k+a+2)//3,min(a,j)+1) for a in r)):
        if any(w[i]+w[(i+1)%3]<j for i in range(3)):continue
        for extra in compositions(beta-sum(r)):
            for ww in product(*(range(s,min(13,s+t)+1) for s,t in zip(w,extra))):
                if sum(ww)>=13:
                    yield w,tuple(a+x for a,x in zip(r,extra)),ww

def base(pi,k,j):
    beta=25-pi
    if not k:
        if j==0: yield (0,0,0),0,0
        return
    if not j or (k>=11 and k>j):return # inherited descent, §2.2
    for r in combinations_with_replacement(range((k+1)//2,k+1),3):
        D=sum(r) # point excess e=0; u<=1 and k<=11
        if D>min(3*j-k,beta,f(j)):continue
        for b in range(max(0,k-D+j),min((3*k-D)//7,(2*k-j)//6)+1):
            if b and any(a>k-3 for a in r):continue
            if b:
                # Marked relation: >=9 sites; with k<=10 only N=9,10.
                # For k=11 keep the whole numerical range.
                if k<9:continue
                if k==9 and (j!=9 or D<17):continue
                if k==10 and (j not in (10,11) or D<(19 if j==10 else 20)):continue
            yield r,b,D

def rank_holds(path):
    ans={}
    for line in path.read_text().splitlines():
        if re.fullmatch(r'\d+ \d+',line):
            k,v=map(int,line.split());ans[k]=ans.get(k,0)+v
    return ans

run=Path(sys.argv[1])
one=(run/'one.txt').read_text()
assert 'no optimal width-1 space contains a nonzero Y triple' in one
two=(run/'two.txt').read_text()
two_rank=re.findall(r'rank11 (\d+)',two)
assert len(two_rank)==5 and max(map(int,two_rank))==0
h3=rank_holds(run/'pi3marked.txt')
h4=rank_holds(run/'pi4marked.txt')
assert h3 and h4
marked={3:max(h3)<20,4:max(h4)<20}
ow=(run/'onewide.txt').read_text()
onewide_sides={(int(u),int(dd),1) for u,dd,_,_ in re.findall(r'profile (\d) (\d) (\d+) (\d+)',ow)}
assert onewide_sides and '4: 3309747 V; 15456 generated' in ow
thin_data=(run/'pi4thin.txt').read_text()
thin={}
for block in re.split(r'(?=^[1-3] checked)',thin_data,flags=re.M):
    if not block.strip():continue
    mh=re.match(r'(\d) checked \d+ dependent \d+ target (\d+)',block)
    assert mh
    nn,target=map(int,mh.groups())
    ranks=[int(v) for v in re.findall(r'^(\d+) \d+$',block,flags=re.M)]
    thin[nn]=target in ranks
assert thin.keys()=={1,2,3}
print('Two-packet, defect-preserving cut reaches target?',sorted(thin.items()))
print('Width-1 branches with 21 lost paths (k>=9)', sorted(onewide_sides))
print('Marked maximum attainable ranks',max(h3),max(h4))
for pi in (3,4,5):print('Values of (u,dOmega,qOmega)',pi,list(sides(pi)))

out=[]
for pi in (3,4,5):
    beta=25-pi
    for k,j in product(range(12),range(14)):
        for r,b,D in base(pi,k,j):
            T=list(sides(pi))
            if not T:continue
            if D==f(j) and j in (10,11,12):continue # pure dense cut
            # Whole B spans X on the right, for pi=3 by the pure dense cut;
            # for pi=4 also by the two-packet argument in §5.
            if j+beta-D<13:continue
            if k<=10 and j==9 and D==17 and marked[pi]:
                if pi==4:continue # two-packet full V/B, independent of the marking
                if pi==3 and k==9:continue # certified marked rim k=9
            W=list(width_data(k,j,r,beta))
            if not W:continue
            row={'pi':pi,'kappa0':k,'j':j,'r':r,'e':[0,0,0],'b':b,'D':D,
                 'sides':T,'width_signatures':W}
            if pi==3 and k>=9 and j==12 and D==21:
                row['width12_cut_sides']={21:[a for a in T if a in onewide_sides],22:T}
            if pi==4:
                row['theta']=[1,2]
                if k==8 and j in (10,11,12) and beta-D==13-j:
                    row['cut_loss']=[f0 for f0 in range(D,f(j)+1)
                                     if f0>D or thin[13-j]]
            out.append(row)
for pi in (3,4,5):
    R=[r for r in out if r['pi']==pi]
    print('pi',pi,'rows',len(R),'by kappa',sorted(Counter(r['kappa0'] for r in R).items()))
    if R:
        k=max(r['kappa0'] for r in R)
        for r in R:
            if r['kappa0']==k:
                print({a:b for a,b in r.items() if a!='width_signatures'},'number of widths',len(r['width_signatures']))
with (run/'rest.jsonl').open('w',encoding='utf-8') as f0:
    for r in out:print(json.dumps(r,separators=(',',':')),file=f0)

