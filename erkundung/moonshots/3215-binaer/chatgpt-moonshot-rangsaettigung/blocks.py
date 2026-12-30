#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from check import *
def pair(B,C,b,c):
 A=[a for a in B if B[a][1]and C[a][2]]
 d1=sum(len(B[a][1])for a in A);d2=sum(len(C[a][2])for a in A)
 if rank([ten(a,x,b)for a in A for x in B[a][1]])==d1:return True
 if rank([ten(a,x,c)for a in A for x in C[a][2]])==d2:return True
 V=[ten(a,ten(x,y,c),b*c)for a in A for x in B[a][1]for y in C[a][2]]
 return rank(V)==len(V)
def blockcheck():
 S=spaces(4);S[5]={frozenset(a for a in range(64)if (a&b).bit_count()%2==0)for b in range(1,64)}
 C=json.load(open('certsmall.json'));C.update(json.load(open('cert5w.json')))
 CC=json.load(open('certcommon.json'));CC.update(json.load(open('certcommon5.json')));C.update(CC)
 T={f:load(f)for f in NAMES}
 groups=[('all-five',NAMES),('same-alpha-family',('s0','s3','s4','s5'))]
 for d in [2,3,4,5]:
  counts={g:Counter()for g,G in groups};rests={g:[]for g,G in groups}
  for F in sorted(S[d],key=lambda x:tuple(sorted(x))):
   L={f:[t for t in T[f]if t[0]in F]for f in NAMES}
   # literal blockwise test of a common full flatten.
   X={f:{z for z in (1,2)if easy(L[f],F,32,48,axes=(z,))}for f in NAMES}
   keys=[','.join(map(str,sorted(F)))]+[f+':'+','.join(map(str,sorted(F)))for f in ('s0','s2')]
   for g,G in groups:
    if set.intersection(*(X[f]for f in G)):counts[g]['common full flatten']+=1;continue
    ok=False
    for k in keys:
     if k not in C:continue
     try:B={f:cert(L[f],F,C[k],32,48,returnpins=True)for f in G}
     except AssertionError:continue
     if all(pair(B[f],B[h],32,48)for f,h in itertools.product(G,G)):
      counts[g]['common weighted certificate']+=1;ok=True;break
    if not ok:
     counts[g]['not certified']+=1;rests[g].append(tuple(sorted(basis(sorted(F)))))
  print('arbitrary ordered block multiplicities dimension',d,{g:sorted(x.items())for g,x in counts.items()},flush=True)
  if d>=4:print('open mixed bases',d,rests,flush=True)
def probes():
 # Two individually direct collections can have a non-direct cross collection.
 A={a:{1:[1],2:[1<<i]}for i,a in enumerate((1,2,3))}
 B={a:{1:[1<<i],2:[1]}for i,a in enumerate((1,2,3))}
 assert pair(A,A,3,3) and pair(B,B,3,3) and not pair(A,B,3,3)
 print('counterprobe diagonal directness not sufficient for mixed blocks')
 # Literal 158-term block model, using a genuinely rank-defective 3D window.
 def embed(x,n,i):
  return sum(((x>>(16*j))&65535)<<(32*j+16*i)for j in range(n))
 T0,T1=load('s0'),load('s2')
 T=[(a,embed(x,2,i),embed(y,3,i))for i,T in enumerate((T0,T1))for a,x,y in T]
 check_brent(T,32)
 C=json.load(open('certsmall.json'))
 for key,D in sorted(C.items()):
  f,U=key.split(':');F=set(map(int,U.split(',')))
  if len(F)!=8:continue
  try:
   cert([t for t in T0 if t[0]in F],F,D,32,48,returnpins=True)
   cert([t for t in T1 if t[0]in F],F,D,32,48,returnpins=True)
  except AssertionError:continue
  R=cert([t for t in T if t[0]in F],F,D,64,96,literal=True)
  if R[2]==0:
   print('actual mixed 158er, all 36864 Brent coefficients, common window',tuple(sorted(F)),R);break
 else:raise AssertionError('no mixed probe')
if __name__=='__main__':probes();blockcheck()
