#!/usr/bin/env python3
"""Intersect two independent final necessary filters."""
import re
from ast import literal_eval
from collections import Counter
def get(path):
 D={}
 for line in open(path):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();key=(typ,int(price),int(a),tuple(literal_eval(maps)))
    assert key not in D
    D[key]=set(literal_eval(us))
 return D
def main():
 A=get('exterior-final-survivors.txt');B=get('exterior-sat-survivors.txt')
 D={key:A[key]&B[key]for key in A.keys()&B.keys()};D={k:v for k,v in D.items()if v}
 print('remaining',len(D),'u-patterns',sorted(Counter(tuple(sorted(v))for v in D.values()).items()))
 print('conditional u<=2 remaining',sum(bool(v&{1,2})for v in D.values()))
 with open('merged-survivors.txt','w')as f:
    for (typ,price,a,maps),us in sorted(D.items()):print(typ,price,a,sorted(us),list(maps),file=f)
if __name__=='__main__':main()
