from normal_exchange import *
# Local exact projector: e = span B, B_t represented by coordinates in E.
# For each t, C_t restricted to L has pairings with two inner copies of E.
# Set P_{t,j,i,e} = eval(C_{t,i}, row_j(B_e)); each unknown scalar.
# impose P_n|L⊗E = I, and C relations U localized to n.
def linear_consistency(rows,n):
 return rank([a for a,b in rows]),rank([a|(b<<n)for a,b in rows])
def projector(R,U=None):
 B,d,A,S=prodcols(R); assert len(B)==6
 def ix(t,j,i,e):return (((t*2+j)*2+i)*d+e)
 rows=[]
 for i in range(2):
  for e in range(d):
   for out in range(2):
    for eo in range(d):
     eq=0
     for t,(p,q) in enumerate(frames):
      if B[t]>>eo&1:
       if p>>out&1:eq^=1<<ix(t,0,i,e)
       if q>>out&1:eq^=1<<ix(t,1,i,e)
     rows.append((eq,int(i==out and e==eo)))
 if U:
  for u in basis(U):
   for i in range(2):
    for j in range(2):
     for e in range(d):
      rows.append((sum(1<<ix(t,j,i,e)for t in range(6)if u>>t&1),0))
 return linear_consistency(rows,6*4*d)
if __name__=='__main__':
 R0=(3,13,14);U0=(15,38,41)
 print('old XV',projector(R0),projector(R0,U0))
 survivors=[R for R in subs0 if any(pure(R))and pure_rank1(R)==0]
 pairs=[(R,U)for R in survivors for U in subs0 if pair(R,U)]
 from collections import Counter
 print('local projector with C relations',Counter(projector(R,U)for R,U in pairs))
 print('local projector without C relations',Counter(projector(R)for R,U in pairs))
