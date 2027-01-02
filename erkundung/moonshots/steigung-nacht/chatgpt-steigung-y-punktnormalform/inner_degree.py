from check import *
import sys
from framebase import gadget
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def run(T,m,tag):
 assert brent(T,m);D=[[],[],[]];O=[];r=len(T)
 for i,(a,b,c) in enumerate(T):
  p=sum((a>>(2*j)&1)<<j for j in range(3));q=sum((a>>(2*j+1)&1)<<j for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];
  for j,(P,X0)in enumerate(row):D[j].append(ten(P,X0,m))
  if cross(p,q):O.append(i)
 def transpose(L,n):return [sum(((v>>i)&1)<<j for j,v in enumerate(L))for i in range(n)]
 S=[basis(transpose(d,3*m))for d in D];I=null([v for s in S for v in null(s,r)],r);theta=sum(map(len,S))-rank(sum(S,[]));xi=sum(rank(d)for d in D)-rank(sum(D,[]));print(tag,'I',len(I),'theta',theta,'xi',xi,'eps',len(O)-(m+(5*m-r)))
 # 1-degree moving kernel modulo common
 rows=[[D[0][i],D[0][i]^D[1][i]^D[2][i],D[1][i]]for i in range(r)];C=rank(sum(rows,[]));K=[sum(row[k]<<(3*m*(t-k))for k in range(3)if 0<=t-k<=1)for row in rows for t in range(4)];l1=2*C-rank(K);assert l1>=theta-2*xi
 # normalized from F4 inner, but remove outer normalization in K; pair (f,w) with w=b0f on Y.
 kC=null([sum(((c>>j)&1)<<i for i,(a,b,c)in enumerate(T))for j in range(3*m)],r);Omask=sum(1<<i for i in O);U=null([v for v in null(kC,r)]+[1<<i for i in range(r)if i not in O],r)
 assert all(v&Omask==v for v in I);assert rank(kC+I)==len(kC)
 eps=len(O)-(m+5*m-r);sig1=len(O)-(3*m-C);sig3=2*eps-xi-sig1
 assert len(I)>=len(U)-sig3-2*xi,(tag,len(I),len(U),sig3,xi)
 print(' l1',l1,'U',len(U),'sig3',sig3,'sigma1',sig1,'I-lower',len(U)-sig3-2*xi)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];run(T,16,'actual79');run(gadget(T,16),16,'gadget86');TT,mm=moving();run(TT,mm,'nonminimal121');from transpose_lift9 import build,M;run(build(M,6),6,'exotic46');run(json.load(open('twist_counter.json')),8,'counter77');
 for i,(a,b,c)in enumerate([(8,3725225662,1),(55,733556941,1),(40,1213497573,1),(9,900969141,1)]):T=T+[(a,b,c),(a,b,c)]
 run(T,16,'index2')
 run(json.load(open("q_example12.json")),16,"q_example")
