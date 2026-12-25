"""Recompute the tight small-colour signatures used in the prose."""
from itertools import product

def sats(B,delta,H,J,cap,kind):
    # H: required 3(w+t)-beta after discarding reference scalars.
    # J: transverse cap (dim label quotient), kind F full comparison,
    # C collision, P full pure relation, N arbitrary.
    for w in range(1,B+1):
        for t in range(J+1):
            if 3*(w+t)-B<H:continue
            if kind in ('F','C') and t:continue
            if kind=='F' and (B+delta<11 or w>B-1):continue
            if kind=='P' and w>B-2:continue
            yield w,t

def cases(total,ds,H,types):
    out=[]
    for a in range(1,total-1):
        for b in range(1,total-a):
            B=(a,b,total-a-b)
            opt=[list(sats(B[i],ds[i],H[i],ds[i],None,types[i])) for i in range(3)]
            if not all(opt):continue
            for wt in product(*opt):
                out.append((B,tuple(w for w,t in wt),tuple(t for w,t in wt)))
    return out

# Ordered colours: full, cheap, other.
checks=[
 ("pi1 theta1 u0",26,(1,1,0),(16,16,15),("F","C","N")),
 ("pi1 theta1 u1",26,(1,1,0),(16,16,16),("F","C","N")),
 ("pi1 theta2",26,(1,1,1),(16,16,16),("F","C","C")),
 ("packet or three Y",25,(1,1,1),(16,16,16),("F","C","N")),
 ("pi2 two Y shared full",25,(1,1,1),(17,16,16),("F","C","N")),
 ("pi2 two Y shared cheap",25,(1,1,1),(16,17,16),("F","C","N")),
 ("pi2 two Y shared neither",25,(1,1,1),(16,16,17),("F","C","N")),
 ("pi2 u1 cheap missing Y",25,(1,1,1),(17,16,17),("F","C","N")),
 ("pi2 u2 parity",25,(1,1,1),(17,17,17),("F","C","N")),
 ("pi2 u1 pure carrier",25,(1,1,1),(17,16,17),("P","C","N")),
 ("packet pure carrier",25,(1,1,1),(16,16,16),("P","C","N")),
]
for name,total,d,H,k in checks:
    r=cases(total,d,H,k)
    print(name,sorted(set(r)))
# pi1 theta2 nontransverse and one fixed colour.
r=cases(26,(1,1,1),(16,16,16),("C","C","C"))
print("pi1 theta2 no transverse",sorted(r))
# One fixed/transverse colour, others each need at least 3 points,
# hence beta-w >=1.
assert not any(B[0]>=7 and B[1]>=10 and B[2]>=10
               for B in product(range(1,25),repeat=3) if sum(B)==26)
print("pi1 theta2 transverse impossible")
