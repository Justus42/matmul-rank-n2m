#!/usr/bin/env python3
"""Outside-target Ω products force a nonzero actual output relation detected by a quadratic moment."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from quotient import *
def exterior_data(R):
    m,F0,P0,dy,da,dt,(Y,O,Oo)=qdata(R)
    n=12*m
    # Oo[a] is evaluation of exterior functional, common one-dimensional nonzero vector
    A=list(Y)
    for a,L in O.items():
        for v,e in zip(L,Oo[a]):
            A.append(v^((a if e else 0)<<(2*n)))
    HA,SA,RA=split(basis(A),n)
    P=[SA(target(1<<j,m))for j in range(3*m)];assert None not in P
    Hom=basis([x>>n for x in HA]);Part=[reduce(x>>n,pivot(Hom))for x in P]
    # Hom and Part describe possible 6-bit moments alone
    return (len(HA),len(Hom),rank(Part),Hom,Part,(HA,P))
def main():
 H=Counter();examples={}
 for line in open('spectrum-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();us=literal_eval(us);maps=literal_eval(maps)
    r=exterior_data(maps_rel(maps))
    k=r[:3]
    H[(tuple(us),k)]+=1;examples.setdefault((tuple(us),k),maps)
 print('exterior moment dimensions',sorted(H.items(),key=str))
 print('examples',sorted(examples.items(),key=str))
if __name__=='__main__':main()
