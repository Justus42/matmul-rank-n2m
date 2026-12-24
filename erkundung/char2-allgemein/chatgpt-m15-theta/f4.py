# Reimplementation of the universal rank-two test from chatgpt-14-8-bueschel §2.
import sys
def mul(a,b):
 return (a if b&1 else 0)^(((a<<1)^(7 if a&2 else 0)) if b&2 else 0)
def red(x,S):
 while x:
  i=x.bit_length()-1
  if i not in S:break
  x^=S[i]
 return x
def add(x,S):
 x=red(x,S)
 if x:S[x.bit_length()-1]=x
def ten(a,b):
 return sum(b<<(12*i) for i in range(6) if a>>i&1)
def tau(p,y):
 return ten(1<<p,y)^ten(1<<(p+3),y<<6)
for mode in (0,1):
 S={};cnt=0
 for a in range(1,64):
  l=[(a>>i&1)^((a>>(i+3)&1)<<1) for i in range(3)]
  x,y=(l[0],l[1]) if mode==0 else (mul(2,l[0])^l[1],l[2])
  zz=x if '--mutate-rank2' in sys.argv else x^y
  for b in range(1,4096):
   r=[mul(2,b>>(2*i)&3)^(b>>(6+2*i)&3) for i in range(3)]
   if mul(x,r[0])==mul(y,r[1])==mul(zz,r[2]):add(ten(a,b),S);cnt+=1
 vals=[v for v in range(64) if all(red(tau(p,v),S)==0 for p in range(3))]
 print(mode,cnt,len(S),vals)
 if '--mutate-rank2' not in sys.argv:assert (cnt,len(S),vals)==(27585,66,[0,21,42,63])
