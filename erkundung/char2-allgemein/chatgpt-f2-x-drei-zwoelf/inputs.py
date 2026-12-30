import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairgap import *
import re,ast
def readrest():
 for l in open('rest.txt'):
  if not l.startswith('REST'):continue
  m=re.match(r"REST (\d+) (\(.*?\)) (\(.*?\)) (\(.*\))$",l.strip())
  assert m
  i=int(m[1]);z,ks,choices=map(ast.literal_eval,m.groups()[1:])
  yield i,z,ks,choices
def byform():
 D=defaultdict(list)
 Z=dict()
 for i,z,ks,ch in readrest():D[i].append((ks,ch));Z[i]=z
 return [(i,Z[i],a)for i,a in sorted(D.items(),key=lambda x:(-Z[x[0]][1],x[0]))]
