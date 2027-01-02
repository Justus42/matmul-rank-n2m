from synthetic_prev import *
from collections import Counter
def univ(A,B,t):
 Qs=[4,5,6,7];Bxs={p:[] for p in range(1,8)}
 S={}
 for p in [1,2,3]:S[p,0]=basis(range(1,1<<t));S[p,1]=S[p,2]=[]
 for i,p in enumerate(Qs):S[p,0]=[];S[p,1]=null(A[i],t);S[p,2]=null(B[i],t)
 F=[]
 for n,fr in FR:
  U=null([v for c,p in enumerate(fr)for v in null(S[p,c],t)],t)
  for a in U:F.append((n,fr,a))
 return sum(map(len,S.values())),calc(F,t),F
if __name__=='__main__':
 for A,B,t in [([[]]*4,[[1],[2],[4],[7]],3),([[]]*4,[[1],[2],[3],[]],2),([[]]*4,[[1],[2],[],[]],2)]:
  print('deficits',A,B,t,'model',univ(A,B,t)[:2])
