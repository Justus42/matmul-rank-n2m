"""Full generic transporter rank: symbolic tiny minors, no field specialization."""
from core import *
from itertools import permutations
def pmul(a,b):
 z=0
 while b:
  if b&1:z^=a
  a<<=1;b>>=1
 return z
def det(rows):
 z=0;n=len(rows)
 for s in permutations(range(n)):
  a=1
  for i,j in enumerate(s):a=pmul(a,rows[i][j])
  z^=a
 return z
def rankfull(L,d):
 k=len(L);rows=[[(z>>(d*a))&3 for a in range(3)]for z in L]
 return any(det([[r[a]for a in J]for r in rows])for J in combinations(range(3),k))
if __name__=='__main__':
 from collections import Counter
 H=Counter();wit={}
 for l0 in open('h5.txt'):
  if not l0.startswith('MODEL '):continue
  k,c,p,r,d,l,delta,s,DN,cap,bU,*L=map(int,l0.split()[1:])
  z=rankfull(L,d)
  H[k,c,l,delta,s,DN,cap,z]+=1
  if z:wit.setdefault((k,c,l,delta,s,DN,cap),l0.strip())
 print('generic rank hist',sorted(H.items()))
 for k,v in sorted(wit.items()):print('KEEP',v)
 # False replacement by binary evaluation at z=0 alone: generic rank2, rank drops there
 assert rankfull((1,8),2)
 print('generic minor example',det([[1,0],[0,2]]))
