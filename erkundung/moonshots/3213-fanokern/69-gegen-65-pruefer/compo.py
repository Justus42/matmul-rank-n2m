from pool import *
def space(A,c):
 F0=pureFib(A);return components(F0)
def components(F):
 V=[];I=[]
 for a,L in F:
  for v in L:V.append(embed(a,v,26));I.append(a)
 K=ker(V);p=list(range(64))
 def bid(i):
  while p[i]!=i:i=p[i]
  return i
 for r in K:
  ids=[bid(I[j]) for j in bits(r)]
  for i in ids[1:]:p[bid(i)]=bid(ids[0])
 groups={}
 for a,L in F:groups.setdefault(bid(a),[]).append((a,L))
 return list(groups.values()),len(K)
def dims(C):
 return len(B(embed(a,b,26) for a,L in C for b in L))
def canon(c,G,Bd):
 X=B([c]);F=[]
 for a,L in G:
  J=ker([R(R(embed(a,b,26),Bd),X) for b in L])
  if J:F.append((a,[reduce(xor,[L[i] for i in bits(j)],0) for j in J]))
 return F
if __name__=="__main__":
 A,D=inputs();Bd=B(products(D))
 data=json.load(open('pool.json'))
 H=Counter()
 for X,Y,S,G,C in data[:3]:
  G=[(a,list(map(int,L))) for a,L in G];T=[]
  for c,I in C:
   F=canon(int(c),G,Bd)
   Co,d=components(F);sh=tuple(sorted(map(dims,Co),reverse=True));T.append((sh,d))
  print(X,Y,'structure hist',Counter(T).most_common(10),flush=True)
