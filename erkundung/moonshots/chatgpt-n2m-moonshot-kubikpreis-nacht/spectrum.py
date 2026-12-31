#!/usr/bin/env python3
"""All one-color image subspaces (not just one section), no rank-optimality assumption."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from contract import *
from omegalift import data as omega
def spectrum(m,F,P,c):
    J=basis([peval(f,m,c)for f in F]);p=pivot(J);R0=basis([reduce(peval(x,m,c),p)for x in P]);assert len(J)<=2
    Hlist=[[]]+[[x]for x in span(J)if x]+([J]if len(J)>1 else [])
    spec=set()
    for H in Hlist:
        assert len(H)<=2
        q=pivot(H);Hquo=basis([reduce(j,q)for j in J])
        # section representatives mod H, add H itself
        options=[[r^h for h in span(Hquo)]for r in R0]
        for lifts in itertools.product(*options):
            S=H+list(lifts)
            h=rank([r for v in S for r in arows(v,m)])
            e=max((h+1)//2,len(pivot8([contract(v,m)for v in S])))
            spec.add((h,e))
    return spec
def main():
  from joint import fixed,contracted_joint
  H=Counter();E=Counter();examples={};res=[]
  for line in open('joint-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);price=int(price);us=literal_eval(us);maps=literal_eval(maps)
    if a!=4 or price!=1:continue
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2)
    j=fixed(m,F,P)[-1];jct=contracted_joint(m,F,P)
    if j==12:continue # exact joint saturation already excludes
    jo,b,pr,I=omega(R,a,price)
    if not any(u+b<=2*((9+2*(a+u))//3)for u in us):continue
    sp=[spectrum(m,F,P,c)for c in (1,2,3)]
    H[(j,tuple(tuple(sorted(x))for x in sp))]+=1
    remain=[]
    for u in us:
        cap=(9+2*(a+u))//3
        if any(sum(h for h,e in T)+cap-sum(e for h,e in T)>=max(b,j)+u and sum(e for h,e in T)<=cap for T in itertools.product(*sp)):remain.append(u)
    E[(tuple(us),tuple(remain))]+=1
    examples.setdefault((tuple(us),tuple(remain)),(maps,j,b,tuple(sorted(x)for x in sp)))
    if remain:res.append((typ,price,a,remain,maps))
  print('spectrum results',sorted(E.items()))
  print('spectrum examples',sorted(examples.items()))
  with open('spectrum-survivors.txt','w')as f:
      for x in res:print(*x,file=f)
if __name__=='__main__':main()
