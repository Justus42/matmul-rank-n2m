from model import *
from planeprice import data
from pencil import rankfull
from collections import Counter
if __name__=='__main__':
 H=Counter()
 for l0 in open('h5.txt'):
  if not l0.startswith('H5 '):continue
  head,tail=l0.split(' witness ')
  k,c,l,delta,s,DN,cap,cnt=map(int,head.split()[1:])
  p,r,d,*L=map(int,tail.split())
  t=k+1
  val,why=local(t,d,L,c,p,r,25-3*k);assert val,why
  T,U,M,S,cc,jp=val
  q=data(U,d);assert q and q[0]==t and q[1]==l and q[2]==delta and q[4]==DN and q[5]==s
  assert cap==cc and S==27-3*k+l-delta and rankfull(L,d)
  H[k]+=1
 print('independent representative check',sorted(H.items()))
