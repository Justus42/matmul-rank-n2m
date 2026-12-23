import os,sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import importlib
m=importlib.import_module('pure_space')
seen=set(tuple(m.null(B,m.n)) for B in m.cells())
with open('cells.txt','w') as f:
 for S in sorted(seen,key=lambda x:(len(x),x)):
  f.write(str(len(S))+' '+' '.join(str(x) for x in S)+'\n')
with open('forms.txt','w') as f:
 for p in m.pts:
  for v in m.Vs[p]:
   for i in range(5):f.write(str(m.form(p,v,1<<i))+' ')
  f.write('\n')
print(len(seen))
