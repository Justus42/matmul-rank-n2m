from check import *
from model import rank as brank
from framebase import gadget
import json
from random import Random
def profile(T,m,tag,maxD=5):
 assert brent(T,m)
 rows=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  rows.append([ten(p,x,m),ten(p,y,m)^ten(q,x,m),ten(q,y,m)])
 common=3*m-brank(sum(rows,[]));dims=[]
 for D in range(maxD+1):
  R=[sum(row[k]<<(3*m*(t-k))for k in range(3)if 0<=t-k<=D)for row in rows for t in range(D+3)]
  dd=(D+1)*(3*m-common)-brank(R)
  assert dd>=0;dims.append(dd)
 # ranks of polynomial moving kernel, minimal indices from 2nd differences
 dif=[dims[0]]+[dims[i]-dims[i-1]for i in range(1,len(dims))]
 counts=[dif[0]]+[dif[i]-dif[i-1]for i in range(1,len(dif))]
 assert min(counts)>=0
 print(tag,'r,m,common',len(T),m,common,'moving dims',dims,'minimal index counts',counts)
T=[tuple(mask(t[k]) for k in ('u','v','w'))for t in json.load(open('s0.json'))]
profile(T,16,'actual79')
profile(gadget(T,16),16,'gadget86')
TT,m=moving();profile(TT,m,'nonminimal121')
rng=Random(72)
for i in range(5):
 a=rng.randrange(1,64);b=rng.randrange(1,1<<32)
 profile(T+[(a,b,1),(a,b,1)],16,'cancel pair '+str(i))
from transpose_lift9 import build,M
X=build(M,6);profile(X,6,'exotic46')
S=[(8,3725225662,1),(55,733556941,1),(40,1213497573,1),(9,900969141,1)]
profile(T+S+S,16,'moving index2 counter')
