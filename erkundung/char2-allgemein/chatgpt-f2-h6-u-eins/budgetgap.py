"""Small audit of the inherited AG2 budget upper class for theta=2, u=1."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'upstream/opus-14-3-h6-budget/src'))
from budget import *
from collections import Counter
H=Counter()
for K,ds,th,ys in types(1):
 if th!=2:continue
 js=tuple(sum(a in K[c] for a in ys)for c in range(3))
 opts={(c,B):list(options(B,K[c],18,1,js[c])) for c in range(3)for B in range(1,25)}
 G=set()
 for a in range(1,24):
  for b in range(1,25-a):
   B=(a,b,25-a-b)
   for V in product(*(opts[c,B[c]] for c in range(3))):
    if sum(v[0]for v in V)<14:continue
    g=tuple(sorted(B[c]-V[c][0]for c in range(3)))
    G.add(g)
 assert all(sum(x//2 for x in g)<=1 for g in G)
 H[tuple(sorted(G))]+=1
print('theta2 upper relation classes; sorted gaps:',sorted(H.items()))
