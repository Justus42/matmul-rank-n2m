"""Outer theta branches in profile 15.3, retaining local H data."""
import json
from itertools import combinations_with_replacement
from collections import Counter

with open('../../char2-allgemein/chatgpt-f2-architektur/architecture.json') as src:
    H = next(x['local'] for x in json.load(src)['15'] if x['id']=='15.3')
assert len(H)==18
C = Counter()
for kh,L,u,d,q,_ in H:
    for pi in range(1,4+2*q-u-d):
        packages = pi-1-q
        ys = 2*pi-u-d-q
        if packages<0 or ys<3*packages or pi<u:
            continue
        if pi-u==1 and ys>1:
            continue
        if packages==1 and pi-u==2 and ys>3:
            continue
        if packages==2 and pi-u<4:
            continue
        for a in combinations_with_replacement(range(packages,pi+1),3):
            if sum(a)!=ys:
                continue
            for k in combinations_with_replacement(range(pi+1),3):
                if any(i>j for i,j in zip(a,k)) or 2*pi-sum(k)<2:
                    continue
                C[pi,u,d,q,2*pi-sum(k),k]+=1
print('tree',sorted(C.items()))
