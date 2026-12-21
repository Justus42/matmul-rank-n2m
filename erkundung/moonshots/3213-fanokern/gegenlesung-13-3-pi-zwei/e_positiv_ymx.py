#!/usr/bin/env python3
"""Stichprobe zum Auswertungsfilter bei u = 2: Die Zeilen mit e > 0 aus
zwischen.tsv (chatgpt-13-3-pi-zwei/budgets.py) werden mit der Kapazitaets-
funktion poss aus capacity.py einmal mit ymx = 0 (kein aktives Y, wie im
Bericht) und einmal mit ymx = 3 gerechnet. Aufruf aus chatgpt-13-3-pi-zwei:
python3 ../gegenlesung-13-3-pi-zwei/e_positiv_ymx.py ZWISCHEN.TSV"""
import sys,re
from ast import literal_eval
from itertools import product
src=open('capacity.py').read().split('def parts')[0]
exec(src)
def parts(n):
    for a in range(n+1):
      for b in range(n+1-a):
        yield (a,b,n-a-b)
for l in open(sys.argv[1]):
 k,j=map(int,l.split()[:2])
 r,e,b,ws=literal_eval('('+re.sub(r'\) \(', '), (', re.sub(r'\) (\d) \(',r'), \1, (',l.split(' ',2)[2].strip()))+')')
 if not any(e): continue
 for ymx in (0,3):
  keep=[]
  for w in ws:
   for more in parts(23-sum(r)):
    beta=tuple(x+y for x,y in zip(r,more))
    for ww in product(*(range(v,v+c+1) for v,c in zip(w,more))):
      if sum(ww)<13 or any(x>13 for x in ww):continue
      if poss(beta,ww,ymx,18-k):keep.append((w,beta,ww))
  print(k,j,r,e,b,'ymx',ymx,'->',len(keep),keep[:3])
