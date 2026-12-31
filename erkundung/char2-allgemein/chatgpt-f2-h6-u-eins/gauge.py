import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scalar import *
def auts(J):
 jb=basis(v for v in range(32)if J>>v&1);cb=[]
 for v in (1,2,4,8,16):
  if rem(v,basis((*jb,*cb))):cb.append(v)
 # match old makeaut greedy increasing, not descending echelon
 jb=[]
 for v in range(1,32):
  if J>>v&1 and rem(v,basis(jb)):jb.append(v)
 cb=[]
 for v in (1,2,4,8,16):
  if rem(v,basis((*jb,*cb))):cb.append(v)
 C=coords((*jb,*cb))
 def rec(L):
  if len(L)==len(jb):
   W=(*L,*cb)
   A=tuple(reduce(xor,(v for j,v in enumerate(W)if C[x]>>j&1),0)for x in range(32))
   if A[1]==1 and A[2]==2:yield A
   return
  for x in range(1,32):
   if J>>x&1 and rem(x,basis(L)):yield from rec((*L,x))
 return tuple(rec(()))
def audit(fn,out):
 i,j,k,n,b,g,MP,F,EC,Y,A,t,mu,B=read(fn)
 J=reduce(lambda x,y:x&y,MP)
 # All coefficients are compared simultaneously, not merely pointwise spans.
 funcs=[]
 for c in F:
  for P in c:funcs.extend(P)
 for c in mu:funcs.extend(c)
 for row in Y:funcs.extend(row[a:a+5]for a in range(2,len(row),5))
 for row in A:funcs.extend(row[a:a+5]for a in range(3,len(row),5))
 for w in EC:funcs.extend(w[a:a+5]for a in range(0,45,5))
 for c in B:
  for col in c:
   for w in col:funcs.extend(w[a:a+5]for a in range(0,15,5))
 Z=[v for f in funcs for v in f];C=sum((x&1)<<j for j,x in enumerate(Z));V=basis(sum((x>>a&1)<<j for j,x in enumerate(Z))for a in range(1,n+1))
 bit=sum(1<<(5*a)for a in range(len(funcs)))
 def apply(x,M):
  R=0
  for j in range(5):
   q=(x>>j)&bit
   for a in range(5):
    if M[1<<j]>>a&1:R^=q<<a
  return R
 group=auts(J);fail=0
 for M in group:
  if any(any(bool(m>>v&1)!=bool(m>>M[v]&1)for v in range(32))for m in MP):fail+=1;continue
  if rem(apply(C,M)^C,V) or any(rem(apply(v,M),V)for v in V):fail+=1
 if not fail:
  # Rewrite only the Jmask line, preserve all other fields.
  lines=Path(fn).read_text().splitlines();assert lines[-n-1]=='1 1'
  lines[-n-1]=f'{J} 1';Path(out).write_text('\n'.join(lines)+'\n')
 print(Path(fn).stem,len(group),len(V),len(funcs),fail,flush=True)
 return not fail
if __name__=='__main__':
 os.makedirs(sys.argv[1],exist_ok=True)
 for fn in sys.argv[2:]:audit(fn,Path(sys.argv[1])/Path(fn).name)
