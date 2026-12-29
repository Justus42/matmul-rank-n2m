from itertools import product
from functools import lru_cache
from core import span
@lru_cache(None)
def parts(r,lo=(1,1)):
 if r==0:return ((),)
 out=[]
 for a in range(1,8):
  for b in range(1,8):
   if (a,b)<lo or a+b-1>r:continue
   for tail in parts(r-a-b+1,(a,b)):out.append(((a,b),)+tail)
 return tuple(out)
def upperzero(a,b):
 if not a or not b:return 0
 return min(3,a*b,2 if min(a,b)==1 else 3)
def shapes(d,k=1,chi=2):
 A=[]
 for a in range(d+1):
  for b in range(d-a+1):
   for C in parts(d-a-b):
    if a+sum(x for x,y in C)>d or b+sum(y for x,y in C)>d:continue
    skew=upperzero(a,b)+sum(min(3,(x-1)*(y-1))for x,y in C)
    if skew<3:continue
    s0=14+2*(a+b)+a*b+sum(x*y for x,y in C)
    required=15+2*d+k+chi
    if s0<required:continue
    A.append((a,b,C,s0,required,s0-required))
 return A
if __name__=='__main__':
 for d in range(6):
  print('d',d, shapes(d))
 # counterprobe: omit the two already lifted relations
 print('without chi=2 at d5',shapes(5,chi=0))
