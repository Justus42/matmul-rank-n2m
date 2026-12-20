from scipy.optimize import milp,Bounds,LinearConstraint
import numpy as np
from pathlib import Path
import sys,json
for f in sys.argv[1:]:
 p=Path(f);rows=[list(map(int,l.split())) for l in p.read_text().splitlines()];r,n=rows[0]
 A=np.array([[1]*31]+[[(I>>i)&1 for i in range(31)] for I,b in rows[1:]],dtype=np.int64)
 B=np.array([r]+[b for I,b in rows[1:]],dtype=np.int64)
 ans=milp(np.zeros(31),integrality=np.ones(31),bounds=Bounds(0,r),constraints=LinearConstraint(A,B,[r]+[np.inf]*n),options={'time_limit':2.0})
 if ans.x is not None:
  y=np.rint(ans.x).astype(np.int64)
  assert y.sum()==r and min(y)>=0 and min(A@y-B)>=0
  print(f,'vector',flush=True)
  json.dump(y.tolist(),open(f+'.sample','w'))
 else:print(f,'no vector returned',flush=True)
