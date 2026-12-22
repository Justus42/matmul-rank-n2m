from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pencil
from itertools import product
from collections import Counter
import json

def extra_check(F,T):
    A=pencil.allowed(F,T)
    pure=[pencil.tp(P,pencil.R(P,h),11) for P in A for h in A[P]]
    # Ordinary cases as before. On U-lines, let psi at U be any
    # multiple of the common projected direction; require eta at U
    # to be in the same line, no further constraint (relaxation).
    O=[pencil.tp(q,pencil.R(p,h),11) for p in range(1,8) for q in range(1,8) if q!=p for h in A[p]&A[q]&A[p^q]]
    for p,q in product(range(1,8),repeat=2):
      if p==q or 4 not in (p,q,p^q):continue
      L=(p,q,p^q);v=(p|q)&3 # common bar direction, OR works because one zero or equal
      c=L.index(4)
      for a in range(8):
        def eta(P,b):
            return pencil.xors(pencil.ev(F[i],P,3) for i in range(3) if a>>i&1)^pencil.ev(T,b,2)
        for d0,d1 in product(range(2),repeat=2):
            B=(v*d0,v*d1,v*(d0^d1))
            if any(eta(P,b) not in (0,v) for P,b in zip(L,B)):continue
            R0=pencil.tp(p,a,3)|(B[0]<<9)
            O.append(pencil.tp(q,R0,11))
    return pencil.rk(pure),pencil.rk(pure+O)
if __name__=="__main__":
    H=Counter();S=[]
    for F in product(range(0,64,2),repeat=3):
      for T in range(0,16,2):
        if not(any(F) or T):continue
        n=pencil.pure_formula(F,T)
        if n<21:continue
        a,r=extra_check(F,T);assert a==n;H[n,r]+=1
        if r==33:S.append((F,T))
    assert not S
    print("relaxed U-line pencil",sorted(H.items()),"full",len(S))
    with open("dirty-pencils.jsonl","w") as f:
        for x in S:print(json.dumps(x,separators=(",",":")),file=f)
