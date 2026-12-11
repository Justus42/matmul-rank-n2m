"""Intersection graph of the Omega row spaces for the AlphaEvolve <4,2,5> scheme (r = 32), over F_101.
Checks Fable's fibre bound (F), classifies every intersection point (shared / triple / skew) and tests
hypothesis (U) for every term u and every subset of the other Omega terms.
Run from the repository root: python3 erkundung/steigung-fuenf/begleitchat-ae-schnittgraph.py
"""
import itertools
from pathlib import Path
SRC = Path("erkundung/steigung-fuenf/claudecode-reale-verfahren.py").read_text()
SRC = SRC.replace('HERE = Path(__file__).resolve().parent', 'HERE = Path("erkundung/steigung-fuenf")')
ns = {}
exec(compile(SRC.split('def main():')[0], 'claudecode-reale-verfahren', 'exec'), ns)
P=101
a,b,c=ns['alpha'](P); a,b,e,_=ns['brent']((a,b,c),P)
a=[[[int(x) for x in r] for r in t] for t in a]; b=[[[int(x) for x in r] for r in t] for t in b]; C=[[[int(x) for x in r] for r in t] for t in c%P]
n,m=4,5
def rref(rows):
  A=[[x%P for x in r] for r in rows];k=0;piv=[]
  for j in range(len(A[0]) if A else 0):
    p=next((i for i in range(k,len(A)) if A[i][j]),None)
    if p is None: continue
    A[k],A[p]=A[p],A[k];iv=pow(A[k][j],P-2,P);A[k]=[x*iv%P for x in A[k]]
    for i in range(len(A)):
      if i!=k and A[i][j]: t=A[i][j];A[i]=[(x-t*y)%P for x,y in zip(A[i],A[k])]
    piv.append(j);k+=1
  return A[:k],piv
rank=lambda r:len(rref(r)[0])
def null(rows,ncol):
  R,piv=rref(rows); free=[j for j in range(ncol) if j not in piv]; out=[]
  for f in free:
    v=[0]*ncol;v[f]=1
    for i,pj in enumerate(piv): v[pj]=(-R[i][f])%P
    out.append(v)
  return out
rkA=[rank(t) for t in a]; rkB=[rank(t) for t in b]
Om=[t for t in range(32) if rkA[t]==2 and rkB[t]==2]
print('Omega',len(Om))
def inter(t,u):  # basis of R_t ∩ R_u
  # solve x B_t = y B_u : null of [B_t; -B_u]^T
  M=[ [b[t][0][j],b[t][1][j],-b[u][0][j],-b[u][1][j]] for j in range(m)]
  ns_=null(M,4); return [[(v[0]*b[t][0][j]+v[1]*b[t][1][j])%P for j in range(m)] for v in ns_]
def leftfac(t,y):
  # phi with phi B_t = y; a with phi a=0; return A_t a
  M=[[b[t][0][j],b[t][1][j]] for j in range(m)]
  aug=[r+[y[j]] for j,r in enumerate(M)]
  R,piv=rref(aug); phi=[0,0]
  for i,pj in enumerate(piv): phi[pj]=R[i][2]
  av=[(-phi[1])%P,phi[0]]
  return [(a[t][i][0]*av[0]+a[t][i][1]*av[1])%P for i in range(n)]
pts=[]
for t,u in itertools.combinations(Om,2):
  I=inter(t,u)
  if I: pts.append((t,u,len(I),I[0]))
for t,u,d,y in pts:
  Oy=[v for v in Om if rank(b[v]+[y])==2]
  E=[[sum(y[j]*C[w][i][j] for j in range(m))%P for i in range(n)] for w in Om]  # y C_w : C_w is n x m output coeff; c_w(x⊗y)=sum x_i y_j C[w][i][j]
  dimX=n-rank(E)
  L=[leftfac(v,y) for v in Oy]
  print(f'pair {t},{u} dimRcap={d} |Om_y|={len(Oy)} dimX^y={dimX} F_ok={len(Oy)+dimX<=n} leftfactor-rank={rank(L)} terms={Oy}')

def Wt(t,A=None,B=None):
  A=a[t] if A is None else A; B=b[t] if B is None else B
  Ms=[[[0,1],[0,0]],[[0,0],[1,0]],[[1,0],[0,P-1]]]
  out=[]
  for M in Ms:
    AM=[[sum(A[i][k]*M[k][l] for k in range(2))%P for l in range(2)] for i in range(len(A))]
    out.append([sum(AM[i][l]*B[l][j] for l in range(2))%P for i in range(len(A)) for j in range(len(B[0]))])
  return out
W0=[v for t in Om for v in Wt(t)]
print('dim W0',rank(W0),'2l=',2*len(Om),'nm-l=',n*m-len(Om))
nb={t:[] for t in Om}
for t,u,d,y in pts:
  nb[t].append((u,y)); nb[u].append((t,y))
def kappa(t,y):
  x=leftfac(t,y); return [x[i]*y[j]%P for i in range(n) for j in range(m)]
for u in Om:
  others=[v for t in Om if t!=u for v in Wt(t)]
  capdim=rank(Wt(u))+rank(others)-rank(Wt(u)+others)
  shared=rank([kappa(u,y) for _,y in nb[u]]) if nb[u] else 0
  print(f'u={u} deg={len(nb[u])} dim(W_u ∩ sum others)={capdim} shared-span={shared} U_ok={capdim==shared}')

viol=0;tot=0
for u in Om:
  rest=[t for t in Om if t!=u]
  for k in range(1,len(rest)+1):
    for S in itertools.combinations(rest,k):
      others=[v for t in S for v in Wt(t)]
      capdim=rank(Wt(u))+rank(others)-rank(Wt(u)+others)
      sh=[kappa(u,y) for t,y in nb[u] if t in S]
      shared=rank(sh) if sh else 0
      tot+=1
      if capdim!=shared: viol+=1; ex=(u,S,capdim,shared)
print('U subset tests',tot,'violations',viol, ex if viol else '')
