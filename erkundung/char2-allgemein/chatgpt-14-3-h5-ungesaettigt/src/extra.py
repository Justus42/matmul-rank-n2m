import sys,itertools,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scalar import upper
from check import ckrow,keys
from defect import defect
from rest import *
from functools import lru_cache
@lru_cache(None)
def patterns(P,Q,SS,B):
 kap=17-len(SS);opt=tuple((c,p)for c in range(3)for p in range(1,8));mn=tuple(max(0,b-kap)for b in B);res=[]
 def ok(A):return all(sum(v[0]==c for v in A)>=mn[c]for c in range(3))
 if kap==9:
  for n in (1,2,3):
   for A in itertools.combinations(opt,n):
    if ok(A) and all(upper(P,Q,SS,xy)for xy in itertools.combinations(A,2)):res.append(A)
 elif kap==8:
  for n in (2,3):
   for A in itertools.combinations_with_replacement(opt,n):
    if ok(A) and (n==2 or upper(P,Q,SS,A)):res.append(A)
 return tuple(res)
@lru_cache(maxsize=400000)
def extras_possible(PG,h,k,E):
 # drop whole groups with allowed missing slots. All other observed pure directions belong to G_in.
 # If projected rank defect still >k, no actual raw lift can remove it.
 for A in E:
  mask=set(A);pp=tuple(tuple((p,v)for p,v in G if (c,p)not in mask)for c,G in enumerate(PG))
  if len(defect(pp,h))<=k:return True
 return False
