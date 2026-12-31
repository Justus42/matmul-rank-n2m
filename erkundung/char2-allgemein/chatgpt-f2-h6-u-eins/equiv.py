import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from card import *
def gl3():
 for a,b in permutations3():
  for c in range(1,8):
   if c not in (a,b,a^b):yield tuple(reduce(xor,(v for j,v in enumerate((a,b,c))if p>>j&1),0)for p in range(8))
def permutations3():
 for a in range(1,8):
  for b in range(1,8):
   if a!=b:yield a,b
def tr(w,G,M):
 return reduce(xor,(tensor(G[1<<a],M[(w>>(5*a))&31],5)for a in range(3)),0)
def maps(z,z2):
 k,U,K,yc,yp,yr,keys,M=z;k2,U2,K2,yc2,yp2,yr2,keys2,M2=z2
 if k!=k2:return
 for swap in (False,True):
  perm=(0,2,1) if swap else (0,1,2)
  if yc!=0 or yc2!=0:continue
  if tuple(K[c]for c in perm)!=K2:continue
  # The C-coordinate change reflects the permutation of the weighted keils.
  cc=(0,1,3,2) if swap else (0,1,2,3)
  # Fix the three additional coefficient coordinates. General U normal forms can
  # have shears, so failure of this tiny group is not an exclusion.
  N=tuple(cc[x&3]|(x&28)for x in range(32))
  for G in gl3():
   if G[yp]!=yp2 or basis(tr(w,G,N)for w in U)!=basis(U2):
    # basis() not canonical, compare membership instead
    if G[yp]!=yp2 or any(rem(tr(w,G,N),U2)for w in U):continue
   if any(tr(yr[perm[c]],G,N)^yr2[c] not in {tensor(yp2,v,5)for v in M2[yp2]}for c in (1,2)):continue
   target={(p,q,l,r):(x,y)for p,q,l,r,x,y in keys2};ok=True
   for p,q,l,r,x,y in keys:
    if swap:q=p^q;y=x^y
    p,q=G[p],G[q]
    if (p,q,l,r) not in target:ok=False;break
    x2,y2=target[p,q,l,r];dx=tr(x,G,N)^x2;dy=tr(y,G,N)^y2
    if not any(dx==tensor(p,v,5) and dy==tensor(q,v,5)for v in M2[p]&M2[q]):ok=False;break
   if ok and len(keys)==len(keys2):yield swap,G,N
if __name__=='__main__':
 W=sorted(set(l.strip()for f in sys.argv[1:]for l in Path(f).read_text().splitlines()if l.startswith('W ')))
 ids=list(range(100,112))
 for i in ids:
  for j in ids:
   m=next(maps(parse(W[i])[2],parse(W[j])[2]),None)
   if m:print(i,j,int(m[0]),m[1],m[2][:4])
