#!/usr/bin/env python3
"""Necessary numerical 13.3 rows at pi'=2, k<=10; not Brent realizability."""
from itertools import combinations_with_replacement as cwr, product
from collections import Counter
import sys
def f(j): return {0:0,11:20,12:22}.get(j,2*j-1)

def rows(k):
    for j in range(0 if k==0 else 2,min(13,2*k)+1):
      for r in cwr(range((k+1)//2,k+1),3):
        R=sum(r)
        if R>min(23,3*j-k,f(j)):continue
        if R+13-j>23:continue
        if j in (10,11,12) and R==f(j):continue
        for e in product(*(range(1+min(k-a,int((2*a-k)//3>=2))) for a in r)):
          if any(r[i]==r[i+1] and e[i]>e[i+1] for i in range(2)): continue
          D=R+sum(e)
          for b in range(3*k+1):
            if b<k+j-D or 7*b>3*k-D or 6*b>2*k-j:continue
            if b and (k<9 or any(e) or any(t+v>k-3 for t,v in zip(r,e))):continue
            if b and j>k:continue # marked9/10 audit below, valid here only for k=9,10
            widths=[]
            for w in product(*(range((k+t+2)//3,t-2*e0+1) for t,e0 in zip(r,e))):
              if min(w[0]+w[1],w[0]+w[2],w[1]+w[2])<j or max(w)>j:continue
              if not j and any(w):continue
              if any(t>f(w0) for t,w0 in zip(r,w)):continue
              if sum(e)==1:
                i,l=[c for c in range(3) if not e[c]]
                I=w[i]+w[l]-j
                if I==0 or (I==1 and w[i]==r[i] and w[l]==r[l]):continue
              widths.append(w)
            if widths:yield j,r,e,b,tuple(widths)
D=Counter()
out=open(sys.argv[1],'w') if len(sys.argv)>1 else None
for k in range(11):
    L=list(rows(k))
    print(k,len(L),sum(b==1 for j,r,e,b,w in L),sum(any(e) for j,r,e,b,w in L),
          [(j,sum(x[0]==j for x in L)) for j in sorted({x[0] for x in L})])
    if out:
      for row in L:print(k,*row,file=out)
    if k>=9:
      for row in L:
        if row[3]:print(' b=1',row)

