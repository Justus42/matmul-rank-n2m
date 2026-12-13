Außerhalb der Stufen, ungeprüft, kein Status.

# F108 über GF(3): vollständige Rahmenbarriere am festen A-Flip-Ausschnitt

## Ergebnis (exakt gerechnet)

Der gemeinsame Bildrang aller 624 unabhängigen linken Rahmen im Restquotienten GF(3)^297/U ist **0**. Die drei fehlenden Richtungen sind bei festgehaltenen tatsächlichen 106 Außentermen und Farbräumen nicht erreichbar. Dies schließt jede Drei-Term-Ersetzung der zwei entfernten Terme unter diesen Bedingungen aus, nicht nur die frühere additive Regel.

## Lesestand und Daten

Fortsetzung von `chatgpt-f108-lokaler-kopplungstest.md`, insbesondere §§2–4.1. Übernommener Repo-Lesestand `17a6452607da5ddbbd0b7dea0221414554f65017`; in diesem Durchgang keine erneute Repo-Abfrage. Der Code rekonstruiert exakt dieselbe GF(3)-Realisierung, Rahmenskalierung, Sternmarkierung, Termreihenfolge und kanonische rechte Basis wie der vorige Bericht. Keine weiteren Ausschnitte. Das entfernte Paar ist `('p',0,0,13)`, Termnummern 3 und 81 (nullbasiert). Die exakte Ausgangsbilanz wird erneut geprüft:

| Größe | F108 | Außen |
|---|---:|---:|
| Terme | 108 | 106 |
| Rechte Breite | 99 | 99 |
| Farbränge | (63,63,63) | (62,63,63) |
| Gemeinsamer Farbspann W | 189 | 188 |
| Gemeinsamer Spann U | 297 | 294 |
| Restdimension | 0 | 3 |

## Herleitung des Tests

Für jeden geordneten Rahmen (g,h) mit rang(g,h)=2 seien A_g und B_h Spaltenbasen der Nullräume von D_A(g)^T und D_B(h)^T aus §4.1 des vorigen Berichts. Dann sind die ersten beiden Blockgleichungen von M genau äquivalent zu s=A_g y und rho=B_h x. Die dritte lautet

```
[D_C(g+h)^T B_h | -D_C(g+h)^T A_g] (x,y)^T = 0.
```

Das ist Gaußelimination des ursprünglichen Gleichungssystems, keine Einschränkung der Lösungsmenge. Beide Basismatrizen sind injektiv auf ihren Koeffizientenräumen. Das Zurückheben der Nullraumbasis liefert daher eine Basis K des gesamten ursprünglichen ker M. Der Code prüft zusätzlich sämtliche drei ursprünglichen Blockgleichungen für jede Basis. Es wird kein rechtes Vektorpaar enumeriert. Die Bilder sind die Zeilen von `K[:99].T @ D_U(g)` modulo 3. Ihr gemeinsamer Spann wird inkrementell exakt berechnet. Die 26 möglichen g und jeweils 24 h außerhalb span(g) ergeben 624 Rahmen, einschließlich sämtlicher relativer Skalierungen.

## Geprüfte Rechnung

| dim ker M | Bildrang | Anzahl Rahmen |
|---:|---:|---:|
| 0 | 0 | 552 |
| 1 | 0 | 4 |
| 2 | 0 | 50 |
| 6 | 0 | 18 |
| Summe | | 624 |

Gemeinsamer Bildrang 0; leere Bildbasis; alle drei unabhängigen Quotientenkoordinaten verschwinden. Die Annihilatorbasis des Bildes ist die 3×3-Einheitsmatrix. Die Rohausgabe gibt zusätzlich den Annihilator von U in den 297 Tensor-Koordinaten an.

## Folgerung (hergeleitet)

Jeder Ersatzterm, dessen drei Eckbeiträge in den festen Außenfarbräumen liegen, hat Q in U. Auch entartete linke Rahmen ändern daran nichts: Bei g=0 ist Q=0; bei h=cg mit c ungleich null ist Q=c^(-1) W²; bei h=0 gilt Q=W¹+W³. Daher bleibt der gemeinsame Rang bei beliebig vielen solchen Ersatztermen 294. Für drei Ersatzterme und 109 Terme insgesamt kann Satz A/A′ bei unveränderten Farben (188) nicht erfüllt werden: notwendig wäre gemeinsamer Rang 297. Das Ergebnis gilt unabhängig von lokalen Sternmarken und rechten Relationsänderungen, solange die tatsächlichen Außenvektoren fest bleiben.

## Offen und Reichweite

Keine Tensorrang-Untergrenze für ⟨3,2,99⟩. Ein größerer Ausschnitt, andere Außendaten, eine andere Ergänzungsmethode oder eine Kopplung mit Änderung tatsächlicher Außenvektoren sind nicht untersucht. Kein anderes Paar, keine Suche über rechte Paare, kein Lean, kein Brent-Zertifikat, kein PR, keine Repo-Änderung. Die Rechnung ist noch nicht unabhängig gegengelesen.

## Reproduzierbarer Zeuge (Python 3 + NumPy)

Die nachstehende eigenständige Rekonstruktion benutzt ausschließlich ganzzahlige modulare Gaußelimination; die reduzierte Lösung ist exakt äquivalent zum vollen System aus §4.1. Alle Assertions sind bestanden.

```python
import numpy as np
from itertools import product
from collections import defaultdict
p=3
P=lambda k,v:np.array([1,k,v if k!=2 else -v])%3
# indices 0..2, j=k-i; affine points with C=-k would require? A+B+C? on line at x2: 2*j-i=-j-i=-k yes.
L={(i,k):(i,(k-i)%3,k) for i,k in product(range(3),repeat=2)}
pts=lambda l:[P(c,v) for c,v in enumerate(L[l])]
normal=lambda l:np.cross(*pts(l)[:2])%3
assert all(normal(l)@pts(l)[2]%3==0 for l in L)
assert all((normal(l)@P(c,v)%3==0)==(L[l][c]==v) for l in L for c,v in product(range(3),repeat=2))
tri=[z for z in product(range(3),repeat=3) if z not in L.values()]; E=np.eye(18,dtype=int)
def redline(z,c):return next(l for l in L if L[l][c]==z[c] and sum(a==b for a,b in zip(L[l],z))==1)
def flip(z,c):return next(w for w in tri if w!=z and all(z[k]==w[k] for k in range(3) if k!=c))
def frame(P):return next((a*P[0]%3,b*P[1]%3) for a,b,d in product([1,2],repeat=3) if np.all((a*P[0]+b*P[1]-d*P[2])%3==0))
T=[]
for i,z in enumerate(tri):
 for l in L:
  if all(a!=b for a,b in zip(z,L[l])):T.append((frame(pts(l)),E[i],tuple(('n',c,v) for c,v in enumerate(L[l])),(i,l,-1)))
 for c in range(3):
  j=tri.index(flip(z,c)); l=redline(z,c); l2=redline(tri[j],c); assert all(a!=b for a,b in zip(L[l],L[l2])); assert all(a!=b for a,b in zip(z,L[l2])); assert all(a!=b for a,b in zip(tri[j],L[l]))
  P0=pts(l); P0[c]=np.cross(normal(l),normal(l2))%3; marks=[('n',k,v) for k,v in enumerate(L[l])]; marks[c]=('p',c,min(i,j),max(i,j)); T.append((frame(P0),E[i]+E[j],tuple(marks),(i,l,c)))
def rr(A,n):
 A=np.asarray(A,dtype=np.int64).reshape(-1,n).copy()%3;i=0;piv=[]
 for j in range(n):
  idx=np.flatnonzero(A[i:,j]);
  if not len(idx):continue
  k=i+idx[0];A[[i,k]]=A[[k,i]];A[i]=A[i]*A[i,j]%3
  fac=A[:,j].copy();fac[i]=0;A=(A-fac[:,None]*A[i])%3;i+=1;piv.append(j)
 return A[:i],piv
def rank(A,n):return len(rr(A,n)[1])
def null(A,n):
 B,p=rr(A,n);f=[i for i in range(n) if i not in p];C=np.eye(n,dtype=int)[:,f];C[p]=-B[:,f]%3;return C
F=np.eye(216,dtype=int).reshape(108,2,216); fs=[F[:,1],-F[:,0],F[:,0]-F[:,1]];stars=defaultdict(list)
for i,(_,a,marks,_) in enumerate(T):
 for c,k in enumerate(marks):stars[k].append((a,fs[c][i]))
R=np.vstack([np.asarray([a for a,f in ts]).T@np.asarray([f for a,f in ts])%3 for ts in stars.values()]);D=sum(rank(np.asarray([a for a,f in ts]),18) for ts in stars.values())
V=null(R,216); G,H=np.array([t[0] for t in T]).transpose(1,0,2)
def tensors(G,H,V):
 r,s=V[::2],V[1::2]; return [np.einsum('ti,tj->tij',x,y).reshape(len(G),-1)%3 for x,y in [(G,r),(G,s),(H,r),(G+H,r-s)]]
Q,*C=tensors(G,H,V)
def stats(I):
 pp=[c[I] for c in C]; W=np.vstack(pp); U=np.vstack([Q[I],W]);return [rank(x,297) for x in pp],rank(W,297),rank(U,297),rank(V.reshape(108,2,99)[I].reshape(-1,99),99)
key=next(k for k in stars if k[0]=='p'); J=[i for i,t in enumerate(T) if key in t[2]]; I=[i for i in range(108) if i not in J]
assert D==135 and rank(R,216)==117 and V.shape==(216,99) and not np.any(R@V%3)
assert stats(list(range(108)))==([63,63,63],189,297,99)
assert J==[3,81] and stats(I)==([62,63,63],188,294,99)
print('D, R, V, stats',D,rank(R,216),V.shape,stats(list(range(108))))
print('pair',key,J,[(T[i][3],G[i],H[i]) for i in J]);print('outside',stats(I))
print('outside right null',null(V.reshape(108,2,99)[I].reshape(-1,99),99).shape)
W=np.vstack([c[I] for c in C]); U=np.vstack([Q[I],W]); NA,NB,NC=[null(c[I],297).reshape(3,99,-1) for c in C]; NU=null(U,297); NU3=NU.reshape(3,99,-1)
def contract(v,N):return np.einsum('i,ijk->jk',v,N)%3
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def con(k,v):
 return contract(np.array(v), (NA,NB,NC)[k]).T
@lru_cache(None)
def right(k,v):
 return null(con(k,v),99)
# Eliminate A and B first, then solve the remaining C-equations in the smaller space.
# z=(rho,s)=(B*x,A*y); D_C^T(B*x-A*y)=0.
vecs=[v for v in product(range(3),repeat=3) if any(v)]
counts=Counter(); im=[]; witnesses=[]; nonzero=[]
for gv in vecs:
 for hv in vecs:
  g,h=np.array(gv),np.array(hv)
  if not np.any(np.cross(g,h)%3):continue
  A=right(0,gv); B=right(1,hv); c=con(2,tuple((g+h)%3))
  Mred=np.hstack([c@B,-c@A])%3; d=B.shape[1]+A.shape[1]
  if d:
   Z=null(Mred,d); K=np.vstack([B@Z[:B.shape[1]],A@Z[B.shape[1]:]])%3
  else: K=np.zeros((198,0),dtype=int)
  Y=K[:99].T@contract(g,NU3)%3
  ir=rank(Y,3); counts[(K.shape[1],ir)]+=1
  assert not np.any(con(0,gv)@K[99:]%3) and not np.any(con(1,hv)@K[:99]%3) and not np.any(c@(K[:99]-K[99:])%3)
  if ir: nonzero.append((gv,hv,rr(Y,3)[0].tolist()))
  for z,y in zip(K.T,Y):
   if rank(im+[y],3)>len(im):
    im.append(y); witnesses.append((gv,hv,[(int(i),int(z[i])) for i in np.flatnonzero(z)],y.tolist()))
print('hist',sorted(counts.items()),'total',sum(counts.values()))
print('image rank',rank(im,3),'basis',rr(im,3)[0].tolist(),'witnesses',witnesses,'nonzero frames',nonzero)
print('annihilator',null(im,3).T.tolist())
print('U annihilator',[(np.flatnonzero(c).tolist(),c[np.flatnonzero(c)].tolist()) for c in NU.T]);
assert sum(counts.values())==624

assert counts==Counter({(0,0):552,(1,0):4,(2,0):50,(6,0):18})
assert rank(im,3)==0 and not nonzero

```

### Rohausgabe

```text
D, R, V, stats 135 117 (216, 99) ([63, 63, 63], 189, 297, 99)
pair ('p', 0, 0, 13) [3, 81] [((0, (0, 2), 0), array([0, 1, 2]), array([1, 1, 2])), ((13, (2, 0), 0), array([0, 2, 1]), array([2, 2, 2]))]
outside ([62, 63, 63], 188, 294, 99)
outside right null (99, 0)
hist [((0, 0), 552), ((1, 0), 4), ((2, 0), 50), ((6, 0), 18)] total 624
image rank 0 basis [] witnesses [] nonzero frames []
annihilator [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
U annihilator [([64, 164, 262], [2, 1, 1]), ([65, 164, 263], [2, 2, 1]), ([0, 2, 19, 64, 65, 99, 118, 160, 163, 165, 166, 198, 200, 217, 259, 264, 265, 266], [1, 1, 1, 1, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1])]
```
