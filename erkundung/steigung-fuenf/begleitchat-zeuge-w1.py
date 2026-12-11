"""Independent check of witness W1 from PR #962 (<3,2,3>, r = 15, over F2): Brent and Delta_A, Delta_B."""
W1=((2, 9, 159), (3, 1, 65), (4, 27, 178), (5, 2, 130), (6, 25, 154), (10, 16, 152), (12, 24, 8), (16, 4, 260), (17, 45, 132), (19, 41, 68), (32, 32, 352), (40, 63, 160), (44, 31, 32), (51, 40, 64), (57, 47, 128))
m=3
def bits(x,r,c): return [[(x>>(i*c+j))&1 for j in range(c)] for i in range(r)]
T=[(bits(a,3,2),bits(b,2,m),bits(c,3,m)) for a,b,c in W1]
ok=all(sum(A[i][a]*B[b][j]*C[k//m][k%m] for A,B,C in T)%2==((a==b and k==i*m+j)*1)
       for i in range(3) for a in range(2) for b in range(2) for j in range(m) for k in range(3*m))
print('Brent F2 (C as output coeffs):',ok)
def rk(M):
  M=[r[:] for r in M]; k=0
  for j in range(len(M[0])):
    p=next((i for i in range(k,len(M)) if M[i][j]),None)
    if p is None: continue
    M[k],M[p]=M[p],M[k]
    for i in range(len(M)):
      if i!=k and M[i][j]: M[i]=[x^y for x,y in zip(M[i],M[k])]
    k+=1
  return k
n={}
for A,B,C in T: n[(rk(A),rk(B))]=n.get((rk(A),rk(B)),0)+1
r=len(T); lA=sum(v for (a,b),v in n.items() if a==2); lB=sum(v for (a,b),v in n.items() if b==2)
print(n,'r=',r,'DeltaA=',r+lA-6*m,'DeltaB=',r+lB-6*m)
