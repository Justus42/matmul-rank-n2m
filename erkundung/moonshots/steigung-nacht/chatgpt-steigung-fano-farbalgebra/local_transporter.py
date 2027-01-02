from check import *
from model import basis as bs,rank as brank,null
import json
from framebase import gadget
def test(T,m,tag):
 assert brent(T,m);D=[];Om=[];vals=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  vals.extend([(p,x),(q,y),(p^q,x^y)])
  if cross(p,q):Om.append((p,q,x,y))
 def dot(a,b):return (a&b).bit_count()%2
 def row(P,x,w):
  return sum(x<<(m*i)for i in range(3)if cross(P,1<<i)&w and dot(cross(P,1<<i),w))
 G=null([row(P,x,w)for P,x in vals for w in (1,2,4)],3*m);h=len(G)
 R=[]
 for n in range(1,8):
  C=null([row(P,x,w)for P,x in vals for w in range(1,8)if not dot(n,w)],3*m)
  def f(g):return Blin([g>>(m*j)&((1<<m)-1)for j in range(3)],n)
  a=brank(f(g)for g in C);b=brank(f(g)for g in G)
  assert b==h
  R.append((len(C)-h,a-h))
 print(tag,'localized extra transporter dimensions, extra normal rows',R)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
test(T,16,'actual79')
test(gadget(T,16),16,'gadget86')
TT,m=moving();test(TT,m,'nonminimal121')
# a real cancel-pair extension: local relaxation is not always exact.
from random import Random
r=Random(72);p,q=1,2
a=sum(((p>>j&1)<<(2*j))|((q>>j&1)<<(2*j+1))for j in range(3))
b=(r.randrange(1,1<<16)<<16)|r.randrange(1,1<<16)
test(T+[(a,b,1),(a,b,1)],16,'cancel pair counter')
