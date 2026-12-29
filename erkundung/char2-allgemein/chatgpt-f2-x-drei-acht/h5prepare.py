from duals import *
from collections import Counter
import sys
cnt=Counter()
for c in (0,1):
 for L,I,G in local_spaces(0,c):
  if len(L) not in (2,3):continue
  print(0,c,0,len(L),len(G),*L,*G)
  cnt[c,len(L),len(G)]+=1
print('input',sorted(cnt.items()),file=sys.stderr)
