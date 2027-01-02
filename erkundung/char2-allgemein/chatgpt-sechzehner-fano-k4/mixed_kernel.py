from mixed_circuits import *
def kernF(A,B,t):
 F=setup(A,B,t);m,T=get_terms(F,t);D,dp,k=prop(T,m);B0=basis(sum(D,[]));Q=[reduce_mod(ten(row[0][0],row[1][1],m),B0)for row in T];L=Bker(Q)
 for l in L:
  cv={}
  for i,(n,fr,a)in enumerate(F):
   if l>>i&1:cv[n,fr]=cv.get((n,fr),0)^a
  print('class null',[(n,fr,a)for (n,fr),a in cv.items()if a])
 return F,T,L
# use all 4-slot patterns satisfying conditions; assign rank-3 circuit with coefficients [1,2,4,7] arbitrarily
if __name__=='__main__':
 from exchange import reduce_mod
 for inds in itertools.combinations(range(8),4):
  A=[[]for _ in range(4)];B=[[]for _ in range(4)]
  for j,i in enumerate(inds):(A+B)[i].append([1,2,4,7][j])
  if not cond(A,B,3):continue
  # same side excluded here; mixed patterns representative by permute vertices/swap colors
  print('positions',inds);F,T,L=kernF(A,B,3);print('null dim',len(L))
