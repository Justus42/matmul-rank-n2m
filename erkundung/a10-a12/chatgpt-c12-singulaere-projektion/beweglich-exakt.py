"""Exact check of the six-frame relaxed normal-rank witness over F2[z]."""
from itertools import permutations
def mul(a,b):
    s=0
    while b:
        if b&1:s^=a
        a<<=1;b>>=1
    return s
frames=[(1,2,4),(1,4,2),(1,5,2),(2,4,1),(4,3,3),(6,1,6)]
A=[]
for a,b,n in frames:
    X=[(a>>i&1)^((b>>i&1)<<1) for i in range(3)]
    D,E,L=X[0],mul(2,X[2]),X[1]
    assert mul(mul(D,E),mul(D^E,L))==0
    A.append([((n>>i)&1)*q for q in (E,D) for i in range(3)])
print("Zeilen (Bitpolynome in z):",A)
det=0
for p in permutations(range(6)):
    z=1
    for i,j in enumerate(p):z=mul(z,A[i][j])
    det^=z
assert det
print("Determinante als Bitpolynom:",det)
print("Expliziter Rang-6-Zeuge fuer den reinen Normalentest; keine Brent-Daten.")

