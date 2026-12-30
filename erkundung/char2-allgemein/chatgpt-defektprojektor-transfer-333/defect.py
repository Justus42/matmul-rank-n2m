import json,itertools,collections
from pathlib import Path

def basis(rows):
 d={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i in d:x^=d[i]
   else:d[i]=x;break
 return d

def span(B):
 v=[0]
 for x in B:v += [y^x for y in v]
 return v

def dot(a,b):return (a&b).bit_count()&1

def null(rows,d):
 B=basis(rows);free=[i for i in range(d) if i not in B];out=[]
 for i in free:
  v=1<<i
  for j in sorted(B):
   if dot(B[j],v):v^=1<<j
  out.append(v)
 return out

def pack(v): return sum((x&1)<<i for i,x in enumerate(v))
def transpose(rows,n):return [pack(x>>i&1 for x in rows) for i in range(n)]
def matrix(r):return [[int(x)%2 for x in y] for y in r]
def cols(A):return [pack(x) for x in zip(*A)]
def bits(A):return pack(x for r in A for x in r)
def rank(A):return len(basis(pack(x) for x in A))
def factor(A):
 c=cols(A);L=[]
 for x in c:
  if x not in span(L):L.append(x)
 lookup={x:i for i,x in enumerate(span(L))};R=transpose([lookup[x] for x in c],len(L));return L,R

def matvec(columns,v):
 r=0
 for i,c in enumerate(columns):
  if v>>i&1:r^=c
 return r

def linear_solve(rows,rhs,d):
 B={}
 for r,b in zip(rows,rhs):
  while r:
   i=r.bit_length()-1
   if i in B:r^=B[i][0];b^=B[i][1]
   else:B[i]=(r,b);break
  if not r and b:return None
 v=0
 for j in sorted(B):
  r,b=B[j]
  if dot(r,v)^b:v|=1<<j
 return v

def setup(terms,m):
 H=[];blocks=[]
 for A,B,C in terms:
  L,R=factor(A);assert len(L) in (1,2)
  s=len(H);blocks.append((s,len(L),L,R))
  # target coordinate (inner row b, right col t, outer a)
  for l in L:H.append(pack(B[b][t]*(l>>a&1) for b in range(2) for t in range(m) for a in range(3)))
 return H,blocks

def Jrows(terms,m,blocks):
 # C stored as output 3xm, i.e. C^T in cyclic convention.
 J=[]
 for (A,B,C),(s,c,L,R) in zip(terms,blocks):
  for r in R:J.append(pack((r>>b&1)*C[a][t] for b in range(2) for t in range(m) for a in range(3)))
 return J

def reconstruct(H,blocks,m):
 N=6*m;S=len(H);HH=transpose(H,N);K=null(HH,S)
 if len(basis(H))!=N:return None
 categories=collections.Counter();fixed={};bad=[]
 for i,(s,c,L,R) in enumerate(blocks):
  Kloc=[(x>>s)&((1<<c)-1) for x in K];d=len(basis(Kloc));categories[c,d]+=1
  # all independent annihilator rows, unique dual solution
  for lam in null(Kloc,c):
   lamR=matvec(R,lam);assert lamR
   phi=linear_solve(H,[(lam<<s)>>j&1 for j in range(S)],N);assert phi is not None
   block=[(phi>>(b*3*m))&((1<<(3*m))-1) for b in range(2)]
   C=next(block[b] for b in range(2) if lamR>>b&1)
   if block != [C if lamR>>b&1 else 0 for b in range(2)] or (i in fixed and fixed[i]!=C):bad.append((i,lam));continue
   fixed[i]=C
 return K,categories,fixed,bad

def data():
 j=json.load(open('pappus79.json'));return [(matrix(t['u']),matrix(t['v']),matrix(t['w'])) for t in j['summanden']]

def check(terms,m):
 H,blocks=setup(terms,m);J=Jrows(terms,m,blocks);N=6*m;S=len(H);HH=transpose(H,N)
 assert len(J)==S
 # HJ in target coordinates: multiply H by J's columns.
 assert all(matvec(H,col)==1<<i for i,col in enumerate(transpose(J,N)))
 delta=[(1<<j)^pack(dot(r,h) for r in J) for j,h in enumerate(H)]
 assert len(basis(delta))==S-N;assert all(matvec(delta,d)==d for d in delta)
 K,cats,fixed,bad=reconstruct(H,blocks,m);assert not bad
 assert len(K)==S-N and len(basis(K+delta))==len(K)
 for i,v in fixed.items():assert v==pack(terms[i][2][a][t] for t in range(m) for a in range(3))
 return H,blocks,K,cats,fixed,delta

def main():
 terms=data();m=16;H,blocks,K,cats,fixed,delta=check(terms,m)
 print('79 widths',len(H),'target',6*m,'defect',len(K),'types',sorted(cats.items()),'reconstructed',len(fixed));
 # Real positive examples of rank-one/two defect by splitting two rank-one
 # terms, without changing the product tensor. Keep all nonzero input terms.
 def split(t,i):
  A,B,C=t[i];pos=[(b,u) for b in range(2) for u in range(m) if B[b][u]];assert len(pos)>1
  v=[[0]*m for _ in range(2)];v[pos[0][0]][pos[0][1]]=1
  w=[[B[b][u]^v[b][u] for u in range(m)] for b in range(2)]
  return t[:i]+[(A,v,C),(A,w,C)]+t[i+1:]
 t=terms
 for d in (1,2):
  i=next(i for i,(A,B,C) in enumerate(t) if rank(A)==1 and sum(map(sum,B))>1)
  t=split(t,i);hh,bb,kk,cc,ff,DD=check(t,m);assert len(kk)==d
  V=span(kk);ix={x:i for i,x in enumerate(V)};U=[ix[x] for x in DD];assert all(matvec(U,v)==1<<i for i,v in enumerate(kk))
  print('SPLIT',d,'terms',len(t),'types',sorted(cc.items()),'reconstructed',len(ff))
 # A nontrivial projection: the identical algorithm gives multiplication on
 # any selected right columns, after dropping zero inputs and outputs.
 for w in (15,14,13):
  tt=[(A,[row[:w] for row in B],[row[:w] for row in C]) for A,B,C in terms];tt=[(A,B,C) for A,B,C in tt if bits(B) and bits(C)]
  hh,bb,kk,cc,ff,DD=check(tt,w);print('PROJECT',w,'terms',len(tt),'defect',len(kk),'types',sorted(cc.items()),'reconstructed',len(ff))
 # rank factorization via actual ker H, not arbitrary defect; all subsets.
 B=span(K);index={x:i for i,x in enumerate(B)};U=[index[x] for x in delta];assert all(matvec(K,x)==d for x,d in zip(U,delta));assert all(matvec(U,v)==1<<i for i,v in enumerate(K))
 # exact mutant: mutate one right coordinate of a single valid input,
 # preserve H full rank; slot compatibility detects failures.
 found=0
 for i,(A,B,C) in enumerate(terms):
  for b,t in itertools.product(range(2),range(m)):
   v=[list(z) for z in B];v[b][t]^=1;tt=terms[:i]+[(A,v,C)]+terms[i+1:]
   HH,bb=setup(tt,m)
   if len(basis(HH))!=6*m:continue
   K2,cc,ff,bad=reconstruct(HH,bb,m)
   if bad:
    print('INPUT MUTANT',i,b,t,'rank',len(basis(HH)),'defect',len(K2),'bad',len(bad),'first',bad[0]);found=1;break
  if found:break
 assert found
 # destructive output alteration: unchanged H and ker, derived C_i contradicts mutant.
 i=min(fixed);C=[list(z) for z in terms[i][2]];C[0][0]^=1
 assert fixed[i]!=pack(C[a][t] for t in range(m) for a in range(3));print('OUTPUT MUTANT',i,'unique reconstructed C differs')
 # All abstract idempotents of rank 2 not necessarily satisfy slot condition.
 # Example: H = [I|e0|e1], split first two slots as one rank-two term
 # with R=I, other slots split into singletons. Full rank alone cannot give
 # dual compatibility; choose a different basis/permutation of H in target.
if __name__=='__main__':main()
