from shared import *
from pathlib import Path
import math
def subchain(k):
    V=1<<k;D={0:{(0,)}}
    for d in range(1,k+1):
        D[d]={tuple(sorted(W+tuple(x^w for w in W))) for W in D[d-1] for x in range(1,V) if x not in W}
    return {d:sorted(w[1:] for w in S) for d,S in D.items()}
DD=subchain(5)
def windows():
 W=[]
 for p in ["s0.json","s2.json"]:
  S=read(p);verify(S,16)
  l,d=read_cuts(p)["best"][0]
  P=comp(induced(S,l,d),0);assert len(P)==75;verify(P,15)
  for j,(F,s,lb,Y) in enumerate(json.load(open(p+".5sol")),1):
   G=[t for t in P if t[0] in F];assert len(G)==s and len(F)==31
   W.append((p[1]+'.'+str(j),p,l,d,F,s,G,Y))
 return sorted(W,key=lambda w:(w[5]!=41,not(w[1]=="s2.json" and w[5]==43),w[5],w[0]))
def koszul(A,k,p):
    pp=[sum(1<<i for i in v) for v in itertools.combinations(range(k),p)]
    qq={sum(1<<i for i in v):j for j,v in enumerate(itertools.combinations(range(k),p+1))}
    C=[]
    for a in pp:
      for j in range(30):
        x=0
        for i in range(k):
          if not a>>i&1:x^=A[i][j]<<(45*qq[a|(1<<i)])
        C.append(x)
    return len(basis(C)), math.comb(k-1,p)
def system(F,G):
 C=basis(F); coords={0:0}
 for j,v in enumerate(C): coords.update({u^v:x^(1<<j) for u,x in list(coords.items())})
 val=lambda z,u:(z&coords[u]).bit_count()%2
 A={z:[0]*30 for z in range(1,32)}
 for z,M in A.items():
  for u,v,w in G:
   if val(z,u):
    for i in bits(v):M[i]^=w
 RR={z:len(basis(a)) for z,a in A.items()}
 rows=[]
 for k in range(1,6):
  for Z in DD[k]:
   I=sum(int(any(val(z,u) for z in Z))<<i for i,u in enumerate(F))
   w=list(basis(w for j in Z for w in A[j]))
   r=list(basis(sum(((n>>c)&1)<<i for i,n in enumerate(A[j])) for j in Z for c in range(45)))
   b=max(len(w),len(r),(sum(RR[z] for z in Z)+(1<<(k-1))-1)//(1<<(k-1)))
   Q=[A[z] for z in basis(Z)]
   K=[koszul(Q,k,p) for p in range(1,k-1)]
   b2=max([b]+[(r+c-1)//c for r,c in K])
   rows.append((I,b,b2,r,w,Q,K))
 return rows
if __name__=="__main__":
 for name,p,l,d,F,s,G,Y in windows():
  S=system(F,G)
  print(name,s,s-1,max(x[1] for x in S),max(x[2] for x in S),sum(b!=c for i,b,c,*_ in S),S[-1][-1],flush=True)
