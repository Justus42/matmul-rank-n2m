#!/usr/bin/env python3
"""Per-color relaxation of exact joint saturation. All actual maps included."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from saturation import *
from contract import pivot8,contract
def img_fixed(m,F,P):
    J=basis([jval(f,m)for f in F]);p=pivot(J);P0=[reduce(jval(x,m),p)for x in P]
    K=ann(sum([jrows(h,m)for h in J],[]),9*m);C=jmatrix(P0,m)
    return basis([lin(C,v)for v in K])
def cmatrix(P,m):
    rows=[0]*(9*m)
    # 3*m output scalar coords; each output row indexed i*3m+z. domain length3m.
    for z,a in enumerate(P):
      for i,r in enumerate(arows(a,m)):rows[i*3*m+z]=r
    return trans(rows,3*m)
def color(m,F,P,I,c):
    J=basis([peval(f,m,c)for f in F]);p=pivot(J)
    P0=[reduce(peval(x,m,c),p)for x in P];C=cmatrix(P0,m)
    piv=pivot(I)
    def flat(C):return sum(reduce(x,piv)<<(9*m*j)for j,x in enumerate(C))
    V=[]
    for z in range(3*m):
      for h in J:
        R=[0]*(9*m)
        for i,r in enumerate(arows(h,m)):R[i*3*m+z]=r
        V.append(flat(trans(R,3*m)))
    base=coords(V,flat(C))
    if base is None:return None
    def dec(v):return [lin(J,(v>>(len(J)*z))&((1<<len(J))-1))for z in range(3*m)]
    B=[x^y for x,y in zip(P0,dec(base))]
    Ksol=kernel(V)
    if len(Ksol)>16:return len(Ksol),None
    KK=[dec(v)for v in Ksol]
    hist=Counter()
    for x in range(1<<len(Ksol)):
        S=[b^lin([r[i]for r in KK],x)for i,b in enumerate(B)]
        h=rank([r for v in S for r in arows(v,m)])
        hct=len(pivot8([contract(v,m)for v in S]))
        hist[(h,max((h+1)//2,hct))]+=1
    return len(Ksol),hist
def main():
    H=Counter();E=Counter();examples={}
    for line in open('joint-survivors.txt'):
        q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
        typ,price,a,us,maps=q.groups();a=int(a);price=int(price);us=literal_eval(us);maps=literal_eval(maps)
        R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2)
        I=img_fixed(m,F,P)
        sat_us=[u for u in us if 2*((9+2*(a+u))//3)-u==len(I)]
        if not sat_us:continue
        Ls=[color(m,F,P,I,c)for c in (1,2,3)]
        if None in Ls:
            remain=[];k=('no solution',)
        elif any(x[1] is None for x in Ls):
            remain=sat_us;k=('too big',tuple(x[0]for x in Ls))
        else:
            k=(tuple(x[0]for x in Ls), tuple(tuple(sorted(x[1]))for x in Ls))
            remain=[]
            for u in sat_us:
                cap=(9+2*(a+u))//3
                if any(sum(h for h,e in T)>=len(I)+u and sum(e for h,e in T)<=cap for T in itertools.product(*(x[1] for x in Ls))):remain.append(u)
        H[(price,len(I),k)]+=1
        E[(price,tuple(us),tuple(sat_us),tuple(remain))]+=1
        examples.setdefault((price,tuple(us),tuple(sat_us),tuple(remain)),(maps,k))
    print('local saturation distribution',sorted(H.items(),key=str))
    print('local saturation results',sorted(E.items()))
    print('examples',sorted(examples.items()))
if __name__=='__main__':main()
