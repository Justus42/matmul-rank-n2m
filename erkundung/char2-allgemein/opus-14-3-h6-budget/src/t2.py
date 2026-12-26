"""T2: UC1 for n = 1 with Delta_f from the budget selections (monotone: only the
inclusion-maximal selections are tested).

Usage: t2.py U
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from budget import *
from kmc import vvis_refs, delta_vectors, rank, reduce_basis
from uc1 import uc1_ok
u=int(sys.argv[1]);O=17+u
res=Counter();pat=Counter();cache={}
def maximal(sets):
    sets=sorted(set(sets),key=len,reverse=True);out=[]
    for s in sets:
        if not any(s<=t for t in out):out.append(s)
    return out
def key_of(vv,D,Df):
    return (tuple(reduce_basis(vv)),tuple(reduce_basis(D)),tuple(tuple(reduce_basis(Df[f])) for f in range(1,8)))
for K, ds, th, ys in types(u):
    prof=profiles(u,K,ys)
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in subspaces(B):
            if len(S)!=2 or common_normal(S): continue
            ks=allowed(S,K); Sb=basis_of(S)
            vv=vvis_refs(Sb,refs,1)
            sels=set()
            for pr in prof:
                for fs in selections(K,refs,ks,pr[0],O-pr[1]): sels.add(fs)
            mx=maximal(sels)
            alive=False; pats=set()
            for fs in mx:
                D,Df=delta_vectors(Sb,sorted(fs),1)
                kk=key_of(vv,D,Df)
                if kk not in cache: cache[kk]=uc1_ok(u,vv,D,Df)
                r=cache[kk]
                if r: alive=True; pats|=set(r)
            res[(th,ds,pl,alive)]+=1
            for x in pats: pat[x]+=1
for k,v in sorted(res.items()):print('T2',u,k,v)
for k,v in sorted(pat.items()):print('pattern',k,v)
