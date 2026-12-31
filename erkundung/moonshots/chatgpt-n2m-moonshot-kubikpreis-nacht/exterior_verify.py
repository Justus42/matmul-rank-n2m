#!/usr/bin/env python3
"""Independent linear certificate of the forced exterior relation and rank-three support."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exterior import *
def dual_e(R):
 m,F,P,dy,da,dt,(Y,O,Oo)=qdata(R)
 n=12*m;mask=(1<<n)-1
 V=[];vals=[]
 for v in Y:V.append(v&mask);vals.append(0)
 for a,L in O.items():
    for v,e in zip(L,Oo[a]):V.append(v&mask);vals.append(a if e else 0)
 # On a basis of allowed ordinary products, six weighted values must define a linear map.
 piv={}
 for v,e in zip(V,vals):
    while v:
        j=v.bit_length()-1
        if j in piv:
            x,y=piv[j];v^=x;e^=y
        else:piv[j]=(v,e);break
    else:assert not e
 def fun(v):
    a=0
    for j in sorted(piv,reverse=True):
        if (v>>j)&1:x,y=piv[j];v^=x;a^=y
    assert not v
    return a
 result=[fun(target(1<<j,m))for j in range(3*m)]
 # exact rank of the target-only ordinary span and exact exterior moment rank
 assert rank(result)==6
 Z=Y[:]
 for a,L in O.items():Z += [lin(L,v)for v in kernel(Oo[a])]
 zp=pivot([x&mask for x in Z])
 shortage=rank([reduce(target(1<<j,m),zp)for j in range(3*m)])
 assert shortage>0
 return result,shortage
def main():
 H=Counter()
 for line in open('spectrum-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);P,s=dual_e(R)
    _,_,_,Hom,Part,_=exterior_data(R);assert not Hom and Part==P
    H[s]+=1
 print('420 dual exterior certificates agree; target-only quotient shortage',sorted(H.items()))
 # Independent low-rank check for two input coordinates, three outputs.
 def alt(x,y,z,m,n):
    return [y[i]<<(n*2)^x[i]<<n for i in range(m)]+[z[i]<<(2*n)^x[i] for i in range(m)]+[y[i]^z[i]<<n for i in range(m)]
 hist=Counter()
 for v in range(1<<18):
    S=[[((v>>(6*j+3*i))&7)for i in range(2)]for j in range(3)]
    Q=basis(alt(*S,2,3))
    if len(Q)>4:continue
    a=max(rank([(q>>(3*j))&7 for j in range(3)])for q in span(Q));hist[len(Q),a]+=1
    assert a<3
 print('all alternating 2-input / 3-output maps of rank <=4',sorted(hist.items()))
 # Sharp counterprobe at rank5: an image of outer rank3.
 S=[[4,6],[7,5],[0,2]]
 Q=basis(alt(*S,2,3));assert len(Q)==5
 assert max(rank([(q>>(3*j))&7 for j in range(3)])for q in span(Q))==3
 print('rank5 counterprobe',S, 'outer rank3')
if __name__=='__main__':main()
