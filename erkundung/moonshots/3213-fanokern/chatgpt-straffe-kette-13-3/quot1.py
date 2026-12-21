import sys,ast
from collections import Counter
import complete as co
import grau as g
def q_options(f,cpass):
 U=g.pure(f,cpass,1)
 B=g.flat(U,1)
 RAW=g.raw(1)
 for w in range(1,1<<9):
  if co.rem(B,w)!=w:continue
  # all active A in the original span remain active in the quotient.
  W=co.basis([*B.values(),w])
  n=g.prodrank(W,1,RAW)
  if n!=6:continue
  d={a:[(i,j) for i in range(2) for j in range(2)
        if co.rem(B,g.path(a,i,j,1))==w] for a in g.L}
  d={a:x for a,x in d.items() if x}
  if len(d)>=4:yield w,d
if __name__=='__main__':
 C=Counter()
 for f in g.L:
  if not f[0] or not f[1] or f[0]==f[1]:continue
  F=(f[0],f[1],f[0]^f[1])
  for c in range(3):
   for w,d in q_options(F,c):
    om=sum(bool(a and b and a!=b) for a,b in d)
    Y=[sum(a==0 for a,b in d),sum(b==0 for a,b in d),sum(a==b for a,b in d)]
    ok=om>=4 or om>=3 and len(d)>om or om>=2 and max(Y)>=2
    C[c,len(d),sum(map(len,d.values())),om,tuple(Y),ok]+=1
 print(sorted(C.items()))
