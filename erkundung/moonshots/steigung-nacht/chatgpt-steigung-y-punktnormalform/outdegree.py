from check import *
import sys
from framebase import gadget
import json
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def run(T,m,tag):
 assert brent(T,m);r=len(T);C=[sum(((c>>j)&1)<<i for i,(a,b,c) in enumerate(T))for j in range(3*m)];C=basis(C);P=[[sum(((a>>(2*j+c))&1)<<i for i,(a,b,z)in enumerate(T))for j in range(3)] for c in range(2)];Cperp=null(C,r)
 O=sum(1<<j for j,(a,b,c)in enumerate(T)if cross(sum((a>>(2*i)&1)<<i for i in range(3)),sum((a>>(2*i+1)&1)<<i for i in range(3))))
 A=[a&b for a in P[0]for b in Cperp];B=[a&b for a in P[1]for b in Cperp];D=[];DY=[]
 for d in range(5):
  # rows convolution
  R=[(a<<(r*t)if t<=d else 0)|(b<<(r*(t-1)) if 0<t<=d+1 else 0)for a,b in zip(A,B)for t in range(d+2)];rr=rank(R);dims=(d+1)*r-rr;Y=[j for j in range(r)if not(O>>j&1)];dY=(d+1)*(len(Y))- (rank(R+[1<<(i*r+j)for i in range(d+1)for j in range(r)if O>>j&1])-(d+1)*O.bit_count());D.append(dims);DY.append(dY)
 print(tag,'r,m,O',r,m,O.bit_count(),'Wpoly',D,'Ypoly',DY,'indices', [D[i]-(D[i-1]if i else 0) for i in range(len(D))], 'Yinc', [DY[i]-(DY[i-1]if i else 0)for i in range(len(DY))])
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];run(T,16,'actual79');run(gadget(T,16),16,'gadget86');TT,mm=moving();run(TT,mm,'nonminimal121');from transpose_lift9 import build,M;run(build(M,6),6,'exotic46');run(json.load(open('twist_counter.json')),8,'counter77')
 run(json.load(open("q_example12.json")),16,"q_example")
