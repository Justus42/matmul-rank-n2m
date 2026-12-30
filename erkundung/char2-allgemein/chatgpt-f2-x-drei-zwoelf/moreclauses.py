import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from normalclauses import *
def direct_clauses(z):
 i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
 out=set();num=0
 for c in range(3):
  if g[c]:continue
  # The full binary sum of forced-generator vectors across all seven point
  # groups. Within a slot a relation may be zero: forbid only relations
  # in the physical right space with some *nonzero slot component*.
  lists=[]
  for P in range(1,8):
   FF=F[c][P-1]
   L={tuple(reduce(xor,(FF[j][h]for j in range(len(FF))if t>>j&1),0)for h in range(5))for t in range(1<<len(FF))}
   lists.append(tuple(sorted(L)))
  prodsize=1
  for L in lists:prodsize*=len(L)
  assert prodsize<=1<<18
  for X in product(*lists):
   if sum(any(x)for x in X)<2:continue
   rel=tuple(reduce(xor,(x[j]for P,x in enumerate(X,1)if P>>a&1),0)for a in range(3)for j in range(5))
   eq=basis(rel)
   if 1 in eq:continue # impossible relation
   # Only a basis of potentially surviving slot components needed.
   expr=basis(rem(x,eq)for v in X for x in v)
   for x in expr:
    if x==0:continue
    Cla=canonical_clause((*eq,x^1))
    if Cla is not None:out.add(Cla)
   num+=1
 return tuple(sorted(out,key=lambda a:(len(a),a))),num
if __name__=='__main__':
 H=Counter()
 # all rows still open after tree and normals, but all 240 explicitly represented in prior output
 keep=set()
 for l in open('tree50.txt'):
  a=l.split()
  if a[4]=='k=0'and a[5]=='pass=1':keep.add('_'.join(a[1:4])+'.txt')
 for l in open('normalclauses.txt'):
  a=l.split()
  if a[0]!='totals'and a[6]=='False':keep.discard(a[0])
 for f,u in (l.split()for l in open('jobs.txt')):
  if f not in keep:continue
  z=read('data/'+f)
  C,r=clauses(z);D,t=direct_clauses(z);v,n=search(tuple(sorted(set(C)|set(D),key=lambda a:(len(a),a))),z[4],1000);H[str(v)]+=1
  print(f,'clauses',len(C),'direct',len(D),'source relations',t,'result',v,'nodes',n,flush=True)
 print('totals',sorted(H.items()))
