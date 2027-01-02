import json
from fractions import Fraction as F
from pathlib import Path
D=json.loads((Path(__file__).parent/'lp_witness.json').read_text());x=list(map(F,D['witness']));n=D['names'];R=D['rows'];get=lambda k:x[n.index(k)]
assert get('k')==1 and get('m')==F(882847,96696) and get('xi')==0
assert all(sum(a*b for a,b in zip(row,x))>=0 for row in R.values())
print('exact LP feasibility:',len(R),'inequalities; m/k =',get('m'),'r/m =',5-1/get('m'))
for k in ('theta','sig','xi','lam','ccls','UB','dp','dc','a','ac','beta'):
 print(k,get(k))
