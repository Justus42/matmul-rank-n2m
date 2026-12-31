from tri import *

def solve_sum(A,target):
 B={}
 for j,x in enumerate(A):
  z=1<<j
  while x:
   i=x.bit_length()-1
   if i not in B:B[i]=x,z;break
   y,v=B[i];x^=y;z^=v
 z=0;x=target
 while x:
  i=x.bit_length()-1
  if i not in B:return None
  y,v=B[i];x^=y;z^=v
 return z

def multi(T,axis):
 # axis=1 common input v, axis=2 common output w. First-factor slices
 # each have a rank factorization, so the common direction coefficient
 # determines an affine hyperplane of compatible second factors.
 A=tri_data(T);z=axis-1;D=collections.defaultdict(list)
 for a,G in sorted(A.items()):
  for i,v in enumerate(bitspan(G[z])):
   if v:D[v].append((a,i))
 counts=collections.Counter();tests=0
 for v,items in sorted(D.items()):
  if len(items)<=1:continue
  counts[len(items)]+=1
  labels=[a for a,_ in items]
  # all possible alpha dependence certificates: any nonzero relation suffices.
  R=ker(labels)
  if R:
   chosen=[]
   for j,(a,x) in enumerate(items):
    if R[0]>>j&1:
     w=A[a][1-z][(x&-x).bit_length()-1];chosen.append((a,w))
   return (axis,v,chosen,'alpha relation'),counts,tests
  # independent alpha labels, at most 6. Need a relation in the chosen
  # other factor, equivalent to 0 in the sum of affine hyperplanes.
  H=[]
  for a,x in items:
   Z=A[a][1-z];b=(x&-x).bit_length()-1;w0=Z[b]
   K=[w^(w0 if x>>j&1 else 0) for j,w in enumerate(Z) if j!=b]
   H.append((w0,K))
  for s in range(1,1<<len(items)):
   if s.bit_count()<2:continue
   tests+=1;idx=[i for i in range(len(items)) if s>>i&1]
   target=0;cols=[];lab=[]
   for i in idx:
    w,K=H[i];target^=w
    for k in K:cols.append(k);lab.append(i)
   z0=solve_sum(cols,target)
   if z0 is not None:
    W={i:H[i][0] for i in idx}
    for j,k in enumerate(cols):
     if z0>>j&1:W[lab[j]]^=k
    assert all(W.values()) and __import__('functools').reduce(int.__xor__,W.values(),0)==0
    return (axis,v,[(items[i][0],W[i]) for i in idx],'other relation'),counts,tests
 return None,counts,tests

def apply_multi(T,H):
 axis,v,chosen,*_=H
 # Remove one selected rank-one from each color (rank drops one), then
 # separately reinsert their sum compressed along the equal factor.
 selected=[(a,v,w) if axis==1 else (a,w,v) for a,w in chosen]
 U=merge_axis(T+selected);V=merge_axis(selected,axis)
 out=U+V
 assert len(out)<len(T)
 return out

def tensor(T):
 G={}
 for a,b,c in T:
  for i in range(a.bit_length()):
   if a>>i&1:
    for j in range(b.bit_length()):
     if b>>j&1:G[i,j]=G.get((i,j),0)^c
 return {k:v for k,v in G.items() if v}
def controls():
 T=[(1,2,1),(1,3,8),(2,4,2),(2,5,16),(4,8,3),(4,9,32)]
 assert len(merge_axis(T,1))==len(T)==len(merge_axis(T,2)) and shared(T) is None and tri_reduce(T) is None
 H,C,n=multi(T,1);assert H
 U=apply_multi(T,H);assert tensor(T)==tensor(U) and len(U)==5
 print('hidden 3-group common input counterprobe: raw compression and triangle none, multi',H,'6->5')
if __name__=='__main__':
 controls()
 for f in ['s0','s2','s3','s4','s5']:
  T=load(f)
  for axis in (1,2):print(f,axis,multi(T,axis))
