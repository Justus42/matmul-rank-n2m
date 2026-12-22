# Negative control: ordinary projected right 2-space, with one pure triangle,
# two packets, no Hasse equation. Find a model with full projected output.
from itertools import product

def rank(xs):
 p={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in p:x^=p[k]
   else:p[k]=x;break
 return len(p)
def t(p,x):return sum(x<<(2*i) for i in range(3) if p>>i&1)
def main():
 B=[t(1,1),t(2,2),t(3,3)]
 for P,Q in product(range(1,8),repeat=2):
  for a in product(range(4),repeat=3):
   for b in product(range(4),repeat=3):
    E=B+[t(P,a[0]^a[1]^a[2]),t(Q,b[0]^b[1]^b[2])]
    if rank(E)==6:raise AssertionError('E_Y dimension <=5')
    # coset set for each label and color
    opts=[[[z^w for w in (0,B[c])] for z in (0,t(P,a[c]),t(Q,b[c]),t(P,a[c])^t(Q,b[c]))] for c in range(3)]
    # Add every projected Omega, regardless of original active count.
    pool=E[:];count=0
    for p,q in product(range(1,8),repeat=2):
     if p==q:continue
     for x,y in product(range(4),repeat=2):
      if not x and not y:continue
      z0,z1,z2=t(p,x),t(q,y),t(p^q,x^y)
      for t0 in range(4):
       if z0 not in opts[0][t0]:continue
       for t1 in range(4):
        if z1 not in opts[1][t1] or z2 not in opts[2][t0^t1]:continue
        count+=1
        Z=t(q,x)^(t(P,a[0]) if t1&1 else 0)^(t(Q,b[0]) if t1&2 else 0)
        pool.append(Z)
    if rank(pool)==6:
      print('Without Hasse equations, projected output rank 6 reachable; P,Q,packet rights:',P,Q,a,b,'Y output rank',rank(E),'Omega label representatives',count);return
 assert False
if __name__=='__main__':main()
