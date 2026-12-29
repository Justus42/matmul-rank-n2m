"""Apply the universal plane mask to the rank-three relation-code signatures.
No ambient 15-dimensional lift asserted."""
import closure as c
from itertools import product
from collections import Counter
import sys
def main(fn):
 H=Counter();S=Counter()
 mask=sum(1<<i for i,(p,q,t) in enumerate(c.KEYS) if p<4 and q<4)
 for l in open(fn):
  if not l.startswith('SIG '):continue
  _,s,ds,N=l.split();s=int(s);d=tuple(map(int,ds));N=int(N)
  H[s,'all']+=N;S[s,'patterns']+=1
  if sum(d)>4:H[s,'sum']+=N;continue
  ok=0
  for c1,c2 in product(range(3),repeat=2):
   if c.solve(d,1,1+s,c1,c2,Counter(),initial=mask):
    ok+=1
  H[s,'colored_total']+=9*N
  H[s,'colored_pass']+=ok*N
  if not ok:H[s,'allcolors']+=N;S[s,'patterns_extra']+=1
  else:H[s,'pass']+=N;S[s,'patterns_pass']+=1
 print('m15 kernel signatures after exact normal-plane relaxation')
 for s in (0,1):print(s,[(k,H[s,k])for k in ('all','sum','allcolors','pass','colored_total','colored_pass')],[(k,S[s,k])for k in ('patterns','patterns_extra','patterns_pass')])
if __name__=='__main__':main(sys.argv[1])
