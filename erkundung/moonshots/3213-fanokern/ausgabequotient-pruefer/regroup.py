from glue import *
import json
def basis(W):
 B={}
 for v in W:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return B
def reduced(v,B):
 for p,w in B:
  if v>>p&1:v^=w
 return v
def unpack(M,n,m):return [(M>>(i*m))&((1<<m)-1) for i in range(n)]
def rowmat(m,O,dimout=None,dimleft=6):
 e=2*m
 return [sum(t.right<<(i*e) for i in range(dimleft) if t.left>>i&1) for t in O]
def recover_group(m,O,j,rneed):
 P=[q for q in O if q.j==j]
 pp=rowmat(m,P)
 M=[0]*(3*m)
 for q,p in zip(P,pp):
  for i in range(3*m):
   if q.out>>i&1:M[i]^=p
 B=list(basis(M).values());assert len(B)==rneed
 pivot_data=sorted(basis(B).items(),reverse=True)
 allowed=[]
 for a in range(16):
  al=a|((j+1)<<4)
  def tensor(b):return sum(b<<(2*m*i) for i in range(6) if al>>i&1)
  K=lin_kernel([reduced(tensor(1<<l),pivot_data) for l in range(2*m)])
  allowed.extend((tensor(b),al,b) for b in K)
 T=[];BB={}
 for p,a,b in allowed:
  if reduced(p,sorted(BB.items(),reverse=True)):
   x=reduced(p,sorted(BB.items(),reverse=True));BB[x.bit_length()-1]=x;T.append((p,a,b))
  if len(T)==rneed:break
 if len(T)<rneed:return
 # coordinate solve in chosen basis
 Bs={}
 for k,(p,a,b) in enumerate(T):
  v=p;z=1<<k
  while v:
   i=v.bit_length()-1
   if i not in Bs:Bs[i]=(v,z);break
   x,y=Bs[i];v^=x;z^=y
 out=[0]*rneed
 for i,p in enumerate(M):
  while p:
   l=p.bit_length()-1;w,v=Bs[l];p^=w
   for k in range(rneed):
    if v>>k&1:out[k]^=1<<i
 return [Term(j,a,b,w) for (_,a,b),w in zip(T,out)]
def trycut(m,O,R,U,l,d,i):
 P,S,V=cut(m,O,R,U,l,d)
 res=[]
 for j in range(3):
  rg=rk(q.out&((1<<(2*m))-1) for q in O if q.j==j)
  if i==j:
   res.extend(q for q in P if q.j==j);continue
  # first project and then recover all rank-one bases of the output space via intersections
  ret=recover_group(m-1,P,j,m-1-S[j].bit_count()+rg)
  if ret is None:return
  res.extend(ret)
 chk(m-1,res,S,V)
 return res,S,V
def candidates(R,U,m,x):
 # Deliberately bounded: lambda and d of weight at most two, preserve the slots in U
 for i,r in enumerate(R):
  W=[1<<j for j in range(m) if r>>j&1]
  L=W+[a|b for a,b in combinations(W,2)]
  for l in L:
   if any(dot(l,u) for u in U):continue
   for d in L:
    if dot(l,d):yield l,d,i
if __name__=="__main__":
 tested=first=0
 for labels in combinations_with_replacement(range(7),5):
  O,R,U=model(labels)
  for l,d,i in candidates(R,U,15,0):
   tested+=1
   z=trycut(15,O,R,U,l,d,i)
   if not z:continue
   first+=1
   P,S,V=z
   for a,b,j in candidates(S,V,14,0):
    q=trycut(14,P,S,V,a,b,j)
    if not q:continue
    Q,T,W=q
    print("HIT",labels,l,d,a,b,[r.bit_count() for r in T],tested,first,flush=True)
    json.dump({'labels':labels,'cuts':[(l,d),(a,b)],'T':T,'W':W,'terms':[[t.j,t.left,t.right,t.out] for t in Q]},open("36ausser.json","w"))
    exit()
 print("candidate first cuts",tested,"passing first cuts",first,flush=True)
