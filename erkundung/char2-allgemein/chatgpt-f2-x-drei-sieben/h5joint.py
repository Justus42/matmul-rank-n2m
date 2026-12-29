"""Joint core-normal closure on newly appearing k2=2 image shapes (not physical factors)."""
from joint import *
from collections import Counter
import ast
def main():
 H=Counter()
 for l0 in open('h5.txt'):
  if not l0.startswith('MODEL 2 '):continue
  k,c,p,r,d,l,delta,s,DN,cap,bU,*L=map(int,l0.split()[1:])
  L=tuple(sorted(L,reverse=True));t=k+1
  val,why=local(t,d,L,c,p,r,25-3*k)
  assert val, (l0,why)
  Tterms,U,M,S,cap0,jp=val;assert S==bU and cap0==cap
  Z,P,Y,ma,cap,S=known_data(t,d,c,p,r,L)
  bounds=tuple(dot(n,p)+dot(n,r)for n in range(1,8));base=tuple(map(len,Z))
  assert sum(base)==DN
  # all a possible: enforce small normal cost for all actual active choices.
  hst=[];wits=[]
  for a in range(25-bU,3*k+1):
   gap=bU-(25-a);resmax=3*k-a
   for need in range(5,min(cap,12)+1):
    stats=Counter();cnt=0;mx=0;witness=None
    for dims in product(*(range(v,w+1)for v,w in zip(base,bounds))):
     if sum(dims)>6:continue
     # each visible normal deficiency at most gap; nonvisible costs require rank
     # of n restricted to K_2. For resmax<=1, at most one dimension of extra.
     excess=tuple(max(0,x-y-gap)for x,y in zip(dims,base))
     if resmax==0 and any(excess):continue
     if resmax==1 and sum(excess)>1:continue
     # general safe normal cost bound: rank >= max e_n, and >= rank of supported normals.
     if max(excess,default=0)>resmax or rank(n for n,v in enumerate(excess,1)if v)>resmax:continue
     R=solve2(dims,p,r,c,Z,P,Y,ma,need,Tterms,U,stats)
     if R:
      cnt+=1;mx=max(mx,sum(dims))
      if not witness or sum(dims)>sum(witness[0]):witness=(dims,R)
    hst.append((a,need,cnt,mx));wits.append((a,need,witness))
  H[k,c,l,delta,s]+=1
  print('JOINT',l0.strip(),'counts',hst,'witnesses',wits,flush=True)
 print('hist',sorted(H.items()))
if __name__=='__main__':main()
