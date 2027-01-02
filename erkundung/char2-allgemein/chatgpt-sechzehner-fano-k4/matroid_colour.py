from k4_orient import *
def components(D):
 n=len(D);pa=list(range(n));piv={}
 def root(x):
  while pa[x]!=x:pa[x]=pa[pa[x]];x=pa[x]
  return x
 def merge(a,b):pa[root(a)]=root(b)
 for i,v in enumerate(D):
  z=1<<i
  while v:
   k=v.bit_length()-1
   if k not in piv:piv[k]=v,z;break
   vv,zz=piv[k];v^=vv;z^=zz
  if not v:
   for j in range(i):
    if z>>j&1:merge(i,j)
 C={};return [C.setdefault(root(j),len(C))for j in range(n)]
def solve_col(terms,m):
 o=len(terms);D=[ten(p,x,m)for t in terms for p,x in t];a=components(D);Z=[a[i:i+3]for i in range(0,len(a),3)];n=max(a)+1;adj=[set()for i in range(n)]
 for trip in Z:
  if len(set(trip))!=3:return 'self-conflict',trip,Counter(a),Z
  for i,j in itertools.combinations(trip,2):adj[i].add(j);adj[j].add(i)
 def color(C):
  if len(C)==n:return C
  i=max((j for j in range(n)if j not in C),key=lambda j:(len(set(C[k]for k in adj[j]if k in C)),len(adj[j])))
  for c in set(range(3))-set(C[k]for k in adj[i]if k in C):
   R=color({**C,i:c})
   if R:return R
  return None
 C=color({});return ('colorable' if C else 'not-colorable'),C,Counter(a),Z
if __name__=='__main__':
 A=[[]]*4;B=[[1],[2],[4],[7]];t=3;s,r,F=univ(A,B,t);m,T=get_terms(F,t);print('matroid orientation result:',solve_col(T,m))
