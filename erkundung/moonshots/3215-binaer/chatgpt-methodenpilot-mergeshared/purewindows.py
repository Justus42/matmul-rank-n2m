#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rigidity import *

def lift(a,x,w):return sum(x<<(i*w) for i in range(6) if a>>i&1)
def rows(v,w):return [(v>>(i*w))&((1<<w)-1) for i in range(6)]
def quotient(v,a,w):
 R=rows(v,w);j=(a&-a).bit_length()-1
 return sum((x^(R[j] if a>>i&1 else 0))<<(i*w) for i,x in enumerate(R))
def fullwindow(T,F,m):
 ix=[i for i,t in enumerate(T) if t[0] in F];terms=[T[i] for i in ix];n=len(terms)
 if rk([b for a,b,c in terms])==n:z=2;w=3*m
 elif rk([c for a,b,c in terms])==n:z=1;w=2*m
 else:return None
 V=[lift(t[0],t[z],w) for t in terms];assert rk(V)==n
 K={a:ker([quotient(v,a,w) for v in V]) for a in sorted(F-{0})}
 s=sum(map(len,K.values()));assert s>=n
 return ix,terms,z,w,V,K,s-n

def locality(T,S,m):
 for d in (3,4):
  H=Counter();examples=[]
  for F in sorted(S[d],key=lambda x:tuple(sorted(x))):
   R=fullwindow(T,F,m)
   if R is None:H['both defect']+=1
   elif R[-1]==0:H['rigid']+=1
   else:H['mutable']+=1;examples.append((tuple(sorted(F)),len(R[1]),R[2],R[-1]))
  print('pure window',d,sorted(H.items()),'mutable examples',examples if d==3 else examples[:3])

def changes(T,F,m):
 R=fullwindow(T,F,m);assert R is not None
 ix,terms,z,w,V,K,ex=R;n=len(terms);out=[]
 if ex==0:return out
 # Every new pure product x in P has unique coefficient vector mask q.
 # Replacing any old basis vector i with q_i=1 is an elementary basis
 # change. Update the independent other-factor coefficient list exactly.
 for a,H in K.items():
  for q in bitspan(H):
   if q==0:continue
   vv=combvec(V,q);x=rows(vv,w)[(a&-a).bit_length()-1]
   if any(vv==v for v in V):continue
   # Skip basis changes that only combine existing factors of same color.
   orig={terms[i][0] for i in range(n) if q>>i&1}
   if orig=={a}:continue
   for i in range(n):
    if not q>>i&1:continue
    U=list(T);j0=3-z;v=terms[i][j0];t=[0,0,0];t[0]=a;t[z]=x;t[j0]=v;U[ix[i]]=tuple(t)
    for j in range(n):
     if j!=i and q>>j&1:
      t=list(U[ix[j]]);t[j0]^=v;U[ix[j]]=tuple(t)
    # Full flatten guarantees no zeros, no rank loss, valid grouping.
    assert all(all(t) for t in U);U=merge_axis(U);assert len(U)==len(T)
    out.append((a,q,i,U))
 return out

def search():
 S=subspaces()
 for f in NAMES:
  T=load(f);print('input',f);locality(T,S,16)
  H=Counter();n=0;seen=set();best=None;bd=0
  for F in sorted(S[3],key=lambda x:tuple(sorted(x))):
   R=fullwindow(T,F,16)
   if R is None or R[-1]==0:continue
   for a,q,i,U in changes(T,F,16):
    key=tuple(sorted(U));
    if key in seen:continue
    seen.add(key);verify(U,16);n+=1
    r,arg,s=nextbest(U,16);H[r]+=1
    if r>bd:bd=r;best=(tuple(sorted(F)),a,q,i,arg)
    if r>=5:
     V=check_cut(U,16,*arg,79-r);print('NEW',f,tuple(sorted(F)),a,q,i,arg,'r',len(V),flush=True);json.dump({'m':15,'terms':V,'input':f,'window':tuple(sorted(F)),'a':a,'q':q,'i':i,'cut':arg},open('purehit.json','w'));raise SystemExit
  print('mutable 3D pure elementary neighbors',n,'cut loss',sorted(H.items()),'best',best,flush=True)
if __name__=='__main__':search()
