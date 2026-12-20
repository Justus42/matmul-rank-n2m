import random
from normal import *
from lift import lift
from check import *
def xf(S,x):return (S[0] if x&1 else 0)^(S[1] if x&2 else 0)
def gadget(i,j,k,x,y,z):
 old,R,U=constructZ(3,1,[])
 S=(i+1,j+1,k+1); Si=tuple(next(i for i in (1,2,3) if xf(S,i)==j) for j in (1,2,3))
 cols=[x,y,z]
 def mv(v):return sum(cols[w] for w in bits(v))
 L=[]
 for t in old:
  a=sum(xf(S,(t.left>>(2*l))&3)<<(2*l) for l in range(3))
  b0=t.right&7;b1=t.right>>3
  b=sum(mv((b0 if Si[l]&1 else 0)^(b1 if Si[l]&2 else 0))<<(13*l) for l in range(2))
  c=sum(mv(t.out>>(3*l)&7)<<(13*l) for l in range(3))
  L.append(Term(S[t.j]-1,a,b,c))
 return L
def go(i,p,lim=512):
 R,U,K=canonical(p);f,C,couplings,verifyN=trial(p,-1);L=[];active=0
 for u in U:active|=u
 for j in range(3):
  for u in K[j]:
   opts=[];other=[s for s in range(3) if s!=j]
   for i1,i2 in [other,other[::-1]]:
    x=u&R[i1];y=u&R[i2];assert x and y
    for v in bits((R[i2]&~active) if "--spare" in sys.argv else (R[i2]^y)):
     z=1<<v;G=gadget(j,i1,i2,x,y,z)
     a=[]
     for h in range(3):
      for w in [x,y]:
       if w&R[h]:continue
       for l in range(4):
        n=evaluate(G,1<<l,beta(h,w,13),group=h)>>26
        idx=C[h].index(w)
        a.extend((h,l,C[h].index(1<<b),1<<idx) for b in bits(n))
     opts.append(a)
   L.append(opts)
 rng=random.Random(13751+i);sz=mathprod([len(x) for x in L])
 if not sz:print(i,0,0,"empty motif",flush=True);return
 seq=list(product(*[range(len(x)) for x in L])) if sz<=lim else [tuple(rng.randrange(len(a)) for a in L) for _ in range(lim)]
 h=Counter();best=100;bestN=None; mem=[{} for _ in range(3)]
 def local(j,N):
  key=tuple(tuple(a) for a in N[j])
  if key not in mem[j]:mem[j][key]=f(j,N)
  return mem[j][key]
 for z in seq:
  N=[[[0]*len(c) for _ in range(4)] for c in C]
  for a,b in zip(L,z):
   for j,l,d,v in a[b]:N[j][l][d]^=v
  verifyN(N)
  q=tuple(local(j,N) for j in range(3));h[q]+=1
  if sum(q)<best:best=sum(q);bestN=N
  if q==(0,0,0):
   O=lift(p,N);assert len(O)==36 and reconstruct(O,U)==O
   print("OUTER",i,z,inner(O,U),flush=True)
   json.dump([list((t.j,t.left,t.right,t.out)) for t in O],open(f'gadget-{i}.json','w'))
   return
 if '--improve' in sys.argv and best:
  slots=[]
  for h0,(a,b,BB) in enumerate(couplings):
   for j in bits(R[h0]):
    for l in range(4):
     for v in BB:slots.append((a,b,l,C[a].index(1<<j),C[b].index(1<<j),v))
  pos=[[(x.copy()) for x in A] for A in bestN];dd=tuple(f(j,pos) for j in range(3))
  for it in range(4096):
   rng=random.Random(13751+i+it)
   if it%512==0:pos=[[x.copy() for x in A] for A in bestN];dd=tuple(f(j,pos) for j in range(3))
   edits=rng.sample(slots,1 if rng.randrange(3) else 2)
   def flip():
    for a,b,l,v,w,z in edits:
     pos[a][l][v]^=z&((1<<len(C[a]))-1);pos[b][l][w]^=z>>len(C[a])
   flip();v=tuple(f(j,pos) for j in range(3))
   if sum(v)<=sum(dd) or rng.randrange(30)==0:
    dd=v
    if sum(dd)<best:best=sum(dd);bestN=[[x.copy() for x in A] for A in pos]
    if best==0:
     O=lift(p,pos);assert len(O)==36 and reconstruct(O,U)==O
     print("OUTER improved",i,it,inner(O,U),flush=True)
     json.dump([list((t.j,t.left,t.right,t.out)) for t in O],open(f'gadget-{i}.json','w'))
     return
   else:flip()
 print(i,len(seq),sz,min(h,key=lambda x:(sum(x),x)),best,flush=True)
def mathprod(xs):
 from math import prod
 return prod(xs)
if __name__=="__main__":
 for i,p in enumerate(profiles()[:24]):
  if not any(z.isdigit() for z in sys.argv[1:]) or str(i) in sys.argv[1:]:go(i,p,1000000 if "--full" in sys.argv else 512)
