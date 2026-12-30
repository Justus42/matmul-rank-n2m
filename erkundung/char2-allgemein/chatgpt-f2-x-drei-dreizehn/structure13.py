import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
import hashlib
manifest={path:h for h,path in (line.split()for line in open('repo-xii.sha'))}
for a,b in [('repo-cards.sha256','./ref/cards.sha256'),('repo-summary12.txt','./ref/summary12.txt')]:
 assert hashlib.sha256(Path(a).read_bytes()).hexdigest()==manifest[b]
print('pinned XII certificate handoff hashes match')
R=set()
for line in open('summary13.txt'):
 if line.startswith('FORM '):
  a=line.split()
  if int(a[-2]):R.update(a[-1].split(','))
H=Counter();allj=Counter()
for f in open('remaining.txt').read().split():
 z=read('data/'+f);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
 J=set.intersection(*({v for v in range(32)if m>>v&1}for m in MP));d=len(J).bit_length()-1
 allj[d,f in R]+=1
 if f not in R:continue
 assert d==4
 L=[P for P in range(1,8)if MP[P-1].bit_count()==32]
 assert len(L)==3 and L[0]^L[1]==L[2]
 assert all(MP[P-1]==sum(1<<v for v in J)for P in range(1,8)if P not in L)
 yp=[p or q for (p,q),_,_ in YY];assert all(P not in L for P in yp) and yp[0]^yp[1] in L
 nulls=[next(c for c,t in enumerate((p,q,p^q))if not t)for (p,q),_,_ in YY]
 H[('same' if nulls[0]==nulls[1]else 'distinct',b,g,td,len(VV))]+=1
print('J dimension, remains, count',sorted(allj.items()))
for key,v in sorted(H.items()):print('STRUCTURE',key,v)
