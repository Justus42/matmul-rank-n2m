import sys
from pathlib import Path
from class_basis import *
from random import Random
def sat(T,m):
 O,Pi,Y,I,D,L,*_=data(T,m);VP=basis(Pi);P=LB()
 for x in VP:P.add(x)
 Ls=[]
 for a in range(1,64):
  K=fk([red(pf(a,1<<i,m),VP)for i in range(2*m)])
  Ls.append((a,K))
 return VP,Ls
def run(tag):
 m,T=load(tag);brent(T,m);v,Ls=sat(T,m);R=LB();cols=[];labels=[];groups=[]
 for a,W in Ls:
  groups.append(len(W))
  for b in W:cols.append(prod(a,b,m));labels.append(a);R.add(cols[-1])
 assert R.n==len(T)
 print(tag,m,len(T),'saturation',len(cols),'redundancy',len(cols)-R.n,'label dims',sorted(Counter(groups).items()),flush=True)
 return m,T,v,Ls,cols,labels
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','aug1.json','aug3.json','mixed-mult.json'):
  run(tag)
