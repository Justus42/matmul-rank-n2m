from base import *
def fi(A,B):
 D={};K=[]
 for i,x in enumerate(list(A)+list(B)):
  c=1<<i
  while x:
   k=x.bit_length()-1
   if k in D:
    z,w=D[k];x^=z;c^=w
   else:D[k]=(x,c);break
  if not x:
   v=xor(y for j,y in enumerate(A)if c>>j&1);K.append(v)
 return canonical(K)
def lat(L):
 L=list(set(tuple(W)for W in L if W));Q=set(L);todo=L[:]
 while todo:
  A=todo.pop()
  for W in L:
   H=fi(A,W)
   if H and H not in Q:Q.add(H);todo.append(H)
 return Q
def fk(A):
 D={};K=[]
 for i,x in enumerate(A):
  c=1<<i
  while x:
   k=x.bit_length()-1
   if k in D:
    z,w=D[k];x^=z;c^=w
   else:D[k]=(x,c);break
  if not x:K.append(c)
 return K
