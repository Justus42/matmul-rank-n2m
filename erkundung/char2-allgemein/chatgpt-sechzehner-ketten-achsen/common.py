from base import *
from fast import *
from output_geometry import data
from transport_cut import get_transport
# reproduce scalar formula independent
def cross(a,b):return ((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1))|(((a&1)*(b>>2&1)^(a>>2&1)*(b&1))<<1)|(((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2)
def aform(p,psi):return sum(psi<<(2*i)for i in range(3)if p>>i&1)
def coord(U,x):
 D={}
 for i,y in enumerate(U):
  h=1<<i
  while y:
   j=y.bit_length()-1
   if j in D:z,k=D[j];y^=z;h^=k
   else:D[j]=y,h;break
 h=0
 while x:
  j=x.bit_length()-1
  if j not in D:return None
  y,k=D[j];x^=y;h^=k
 return h
