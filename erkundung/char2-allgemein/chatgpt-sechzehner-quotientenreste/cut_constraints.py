from cut_opt import *
from collections import defaultdict
def constraints(T,m,v):
 n,U,K,C,G=get(T,m,v);h=len(K);D=[defaultdict(int)for s in range(1<<h)];base=0
 for a,X in G.items():
  F=basis(xor(c for j,(k,c,b)in enumerate(X)if w>>j&1)for w in fk([k for k,c,b in X]))
  Kb=basis(k for k,c,b in X)
  base+=len(F)+len(Kb)
  for s in range(1,1<<h):
   u=coord([k for k,c,b in X],s)
   if u is None:continue
   c=xor(c0 for j,(k,c0,b)in enumerate(X)if u>>j&1)
   for t in range(1<<len(F)):D[s][c^xor(z for j,z in enumerate(F)if t>>j&1)]|=1<<(a-1)
 return h,base,D
if __name__=='__main__':
 m,T=load('s0.json')
 for v in [int(s.split()[1])for s in open('local2.log')if s.startswith('promising')]:
  h,base,D=constraints(T,m,v);print(v,h,base,[(i,len(d),max((x.bit_count()for x in d.values()),default=0))for i,d in enumerate(D)if d])
