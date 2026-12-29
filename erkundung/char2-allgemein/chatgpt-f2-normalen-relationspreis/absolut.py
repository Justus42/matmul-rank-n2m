"""Absolute rank bound, allowing arbitrary coupling of the seven quotients."""
from itertools import product
from collections import Counter
import glue
def solve(d,P,Q,c1,c2,target,stats):
 choices=[]
 for n in glue.P:
  if not d[n-1]:continue
  oo=glue.option(n,d[n-1],False,P,Q,c1,c2)
  if not oo:return False
  choices.append((n,oo))
 choices.sort(key=lambda t:len(t[1]))
 def rec(i,mask,ev,used):
  stats['nodes']+=1
  if mask.bit_count()<target:return False
  rr=glue.rank(ev[k] for k in glue.inds(mask))
  if rr+sum(d[n-1] for n,_ in choices[i:])<target:return False
  # projected rank at each processed normal must be full; no assumption on correlations
  sh=0
  for n,_ in choices[:i]:
   dd=d[n-1]
   if glue.rank((ev[k]>>sh)&((1<<dd)-1) for k in glue.inds(mask))<dd:return False
   sh+=dd
  if i==len(choices):
   stats['leaves']+=1
   return rr>=target
  n,oo=choices[i];dd=d[n-1]
  for ma,xv,*_ in oo:
   mm=mask&ma
   if mm and rec(i+1,mm,tuple(ev[k]|(xv[k]<<used) for k in range(126)),used+dd):return True
  return False
 return rec(0,glue.ALL,(0,)*126,0)
def main():
 H=Counter();S=[]
 for P,Q in [(1,1),(1,2)]:
  hi=[glue.dot(n,P)+glue.dot(n,Q) for n in glue.P]
  for d in product(*(range(h+1) for h in hi)):
   if sum(d)<7:continue
   for c1,c2 in product(range(3),repeat=2):
    H[P==Q,sum(d),'all']+=1
    C=Counter()
    ok=solve(d,P,Q,c1,c2,7,C)
    H[P==Q,sum(d),'nodes']+=C['nodes']
    if ok:H[P==Q,sum(d),'pass']+=1;S.append((d,P,Q,c1,c2))
 print([(b,[(s,H[b,s,'all'],H[b,s,'pass'],H[b,s,'nodes'])for s in (7,8)])for b in (True,False)])
 print('survivors',S[:10])
if __name__=='__main__':main()
