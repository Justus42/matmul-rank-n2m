from compo import *
def coord(V):
 Q={}
 for i,x in enumerate(V):
  z=1<<i
  while x:
   k=x.bit_length()-1
   if k not in Q:Q[k]=(x,z);break
   y,w=Q[k];x^=y;z^=w
  assert x
 def f(x):
  z=0
  while x:
   y,w=Q[x.bit_length()-1];x^=y;z^=w
  return z
 return f
def mask(i,n):return ((1<<n)-1)<<i
def pre(F):
 V=[];bounds=[]
 for a,L in F:
  bounds.append((a,len(V),len(L)));V.extend(embed(a,b,26) for b in L)
 K=ker(V);p=[];B0=B(V)
 assert all(not R(t,B0) for t in T)
 inds=[]
 for i,z in enumerate(V):
  if rex:=R(z,B(inds)):inds.append(z);p.append(i)
 # get particular lifts
 f=coord(inds)
 H=[sum(1<<p[j] for j in bits(f(t))) for t in T]
 parts=[];base=0
 for a,o,n in bounds:
  proj=lambda x:(x>>o)&((1<<n)-1)
  KH=[proj(x) for x in K];X=[proj(t) for t in H];Q=[z for _,z in B(KH)];w=len(Q)
  QB=B(Q);Z=[R(x,QB) for x in X];rank=len(B(Z));base+=rank
  if not w:continue
  tker=ker(Z);C=coord(Q);box=[]
  for h in tker:
   v=reduce(xor,[X[j] for j in bits(h)],0);v=C(v)
   if v or h:box.append((h,v))
  Y=[C(u) for u in KH]
  parts.append((a,w,box,Y))
 return base,K,H,parts,bounds,V
if __name__=="__main__":
 A,D=inputs();Bd=B(products(D))
 data=json.load(open('pool.json'))
 for j,(X,Y,S,G,C) in enumerate(data):
  G=[(a,list(map(int,L))) for a,L in G]
  H=Counter()
  for c,I in C:
   z,K,H0,parts,bb,V=pre(canon(int(c),G,Bd))
   H[64-z,len(K),tuple(sorted(Counter(y[1] for y in parts).items()))]+=1
  print(j,[(a,b,n) for (a,b,_),n in H.most_common(6)], 'max budget',max(x[0] for x in H),'max rel',max(x[1] for x in H),flush=True)
