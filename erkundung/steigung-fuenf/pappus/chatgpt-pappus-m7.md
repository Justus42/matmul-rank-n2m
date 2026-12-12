Außerhalb der Stufen, ungeprüft, kein Status.

# Messauftrag M7 — überlappende Gewichte: 69 Produkte bei m = 14

**gerechnet (Programm), 12.12.2026.** Zwei explizite Treffer, über GF(3) und GF(4). Beide liefern ein Verfahren für ⟨3,2,14⟩ mit 69 Produkten. Die vollständige Brent-Prüfung wurde je zweimal durchgeführt; sämtliche 7 056 skalaren Gleichungen und 168 Matrixeinheitenpaare stimmen. Dies ist ein positives M7-Ergebnis, keine globale Klassifikation und keine Literaturprioritätsaussage.

## 1. Lesestand

Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea`](https://github.com/Justus42/matmul-rank-n2m/commit/f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea). Die beiden gelesenen Dateien wurden nachträglich anhand ihrer Blob-SHA am fixierten Commit abgeglichen:

- [`fable-pappus-mechanismus.md`](https://github.com/Justus42/matmul-rank-n2m/blob/f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md), §§1–3, 5, 6/M7; Blob `5d4b50122a85e1905c5aba2d9499e49d3ded2b7c`.
- [`codex-pappus-koerper.md`](https://github.com/Justus42/matmul-rank-n2m/blob/f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea/erkundung/steigung-fuenf/pappus/codex-pappus-koerper.md); Blob `3217a8de9aeb09932e43c025eb750b8ba68958f2`.
- JSON-Kopf der Referenzen `3x2x15-r74-gf3.json` und `3x2x15-r74-gf4.json` abgeglichen, Blobs `88102ae1aea79efbdc39cbff0c668d3175b78c6d`, `dcf15787bd04cecfca6b787f457fa7b78ad1f7cf`. Keine Repo-Änderung. Das zunächst versuchte Lesen von `pappus/codex-schlupfsuche.py` ergab 404; die Ergänzung wurde deshalb eigenständig implementiert und direkt am Tensor geprüft.

## 2. Ergebnis und Zertifikate

| Größe | GF(3) | GF(4) |
|---|---:|---:|
| ℓ | 15 | 15 |
| m′ = dim R_Ω | 14 | 14 |
| dim N | 16 | 16 |
| D (vorgegeben / nachgerechnet) | 18 / 18 | 18 / 18 |
| dim M (nachgerechnet) | 2 | 2 |
| dim P₁, P₂, P₃ | 9, 9, 9 | 9, 9, 9 |
| dim W | 27 | 27 |
| dim(W+Q) | 42 | 42 |
| minimaler rechter Termrang | 2 | 2 |
| ε | 2 | 2 |
| σ | 0 | 0 |
| Teilmengen geprüft | 32 768 | 32 768 |
| Teilmengen mit σ < 0 | 0 | 0 |
| Teilmengen mit Q-Abhängigkeit modulo W | 0 | 0 |
| Teilmengen ohne Farbdirektheit | 0 | 0 |
| 6m′ − ℓ | 69 | 69 |
| Matrixeinheitenpaare / Fehler (je Prüfer) | 168 / 0 | 168 / 0 |
| Brent-Einträge / Fehler (je Prüfer) | 7 056 / 0 | 7 056 / 0 |

Die zwei Gewichte haben jeweils Trägergröße 8, Schnittgröße 1. Die Spalten des 2×15-Gewichtsgenerators haben die drei projektiven Richtungen (1,0), (0,1), (1,1) mit Anzahlen 7,7,1. Es handelt sich also tatsächlich um überlappende Gewichtsträger, nicht um `compact` mit 16 Termen und disjunkten Gewichten. Die drei Richtungen können durch einen Basiswechsel nicht in zwei Richtungen umgewandelt werden.

Die fertig ergänzten Verfahren sind separat in den Begleitdateien (JSON-Schema format_version=1, Koeffizienten als Strings) enthalten:

- `3x2x14-r69-gf3-m7.json`, SHA-256 `0c180987555a640aae8227fb4e1f58b1a9b9568a27750a64f0fa3fec106afff9`.
- `3x2x14-r69-gf4-m7.json`, SHA-256 `584fe6cb284cc51786b7d66ffef956f551fddf947e45b02a2dc4c76a852ff4f9`. GF(4)-Kodierung wie Codex: 2=X, 3=X+1, X²=X+1.

Die ausgegebenen rechten Koordinaten und die gefärbten linken Punkte stehen in den Ausgaben der Teilmengenprüfung unten. Die Ergänzung verwendet 15 Produkte mit Rang-zwei-Faktoren und 54 Produkte zu den 27 ausgewählten Eckfunktionalen. Keine Annahme aus Satz 3 oder 4 wird bei der Verifikation des fertigen Tensors vorausgesetzt.

## 3. Suchklasse und gemessene Klassenliste

**Suchentscheidung:** systematische Durchmusterung der Vereinigung zweier Pappus-Achttermer aus der Parameterfamilie in Fables Satz 3. Der erste Keim ist einer der (t,v)-Parametersätze mit t,v ∉ {0,1}. Für den zweiten Keim werden alle Parametersätze, alle sechs Farbpermutationen und sämtliche projektiven Transformationen durchlaufen (5 616 bzw. 60 480). Deduplikation der zweiten Keime nach der exakten Menge beschrifteter Tripel, nicht nach Isomorphie. Jeder gemeinsame gefärbte Term wird nur einmal in die Vereinigung aufgenommen. Die zwei Gewichte sind die Indikatorvektoren der beiden Keime. Die lokalen Relationen werden aus ihren Einschränkungen auf die jeweiligen Fächer erzeugt, N ist deren Spann; alle Dimensionen werden anschließend am tatsächlichen Quotienten gemessen.

Für die Rangstatistik ist die Tupelreihenfolge:

`(ell,m,D_soll,D_ist,dimM,eps,sigU,P1,P2,P3,W,U,minRterm)`.

Dabei ist `sigU = 3m − dim U`; nur bei Q-Unabhängigkeit modulo W wird dies als σ des zulässigen Kerns interpretiert. Ein Rangdefekt bei Q wird verworfen. `D` in den Zeilen `class ... 'D'` ist der kombinatorische Vorfilter und kein zweiter Ranglauf. Die Teilmengenprüfung berechnet separat für jede Teilmenge die Ränge von R, W, U und den drei Farben sowie σ = 3 dim R − dim W − |Ω′|.

### 3.1 Zahl der geprüften Paare und Blockrechnungen

| Körper | erster (t,v) | zweite Mengen | D=ℓ+3, Rangprüfung | erfolgreiche Blöcke |
|---|---|---:|---:|---:|
| GF(3) | (2,2) | 2 808 | 512 | 384 |
| GF(4) | (2,2) | 120 960 | 5 417 | 4 224 |
| GF(4) | (2,3) | 120 960 | 5 417 | 4 234 |
| GF(4) | (3,2) | 120 960 | 5 417 | 4 234 |
| GF(4) | (3,3) | 120 960 | 5 417 | 4 224 |
| Summe GF(4) | | 483 840 | 21 668 | 16 916 |

Die Zahlen sind Parameterpaar-Zählungen bei fixierten ersten Keimen. Sie zählen keine nichtisomorphen Kerne. Für jeden erfolgreichen Block ist Farbdirektheit und Q-Unabhängigkeit am Gesamtblock geprüft; diese Bedingungen vererben sich auf Teilmengen, weshalb auch σ dort nicht negativ sein kann. Eine explizite Durchmusterung aller 2^15 Teilmengen wurde zusätzlich für die **beiden ausgelieferten** Zertifikate ausgeführt, nicht für sämtliche 17 300 erfolgreichen Parameterpaare. Die zwei JSONs wurden vollständig geprüft, nicht alle erfolgreichen Parameterpaare zu JSONs ergänzt.

### 3.2 Kombinatorische Klassen (je erster Parametersatz)

| Körper | Schnittgröße | ℓ | D (Anzahl) | Weiter zum Rangtest? |
|---|---:|---:|---|---|
| GF(3) | 0 | 16 | 2 287 Paare | nein: außerhalb ℓ ≤ 15 |
| GF(3) | 1 | 15 | 18 (512) | ja |
| GF(3) | 7 | 9 | 14 (6), 15 (2) | nein |
| GF(3) | 8 | 8 | 1 Paar | nein: gleiche Träger |
| GF(4) | 0 | 16 | 115 240 Paare | nein: außerhalb ℓ ≤ 15 |
| GF(4) | 1 | 15 | 18 (5 414) | ja |
| GF(4) | 2 | 14 | 17 (3), 18 (222) | ja für D=17 |
| GF(4) | 3 | 13 | 17 (6), 18 (66) | nein |
| GF(4) | 7 | 9 | 14 (6), 15 (2) | nein |
| GF(4) | 8 | 8 | 1 Paar | nein: gleiche Träger |

Alle anderen Schnittgrößen treten in dieser Durchmusterung nicht auf. Bei GF(3) haben 128 der 512 Rangfälle nur Gesamtrang 41 statt 42. Bei GF(4) gibt es je Parametersatz 1 190 bzw. 1 180 Rangfälle mit ℓ=15 und Gesamtrang 41 statt 42. Die jeweils drei Fälle ℓ=14, m=13, D=17 haben Farbränge (8,8,9) bis auf Permutation, W-Rang 25 und Gesamtrang 38 statt 39. Sie scheitern alle an Q-Unabhängigkeit. Die genaue Klassenliste nach Rangtupeln ist in der unveränderten Ausgabe enthalten.

## 4. Abdeckung / Abbruch

Der gezielt gewählte Suchraum ist vollständig durchlaufen; das eine Auftragsziel ist positiv erfüllt. Die Rechnung wurde vor dem 45-Minuten-Limit beendet (GF(4)-Durchmusterung rund zwei Minuten, übrige Prüfungen Sekunden). Kein Anspruch auf Ausschöpfung des gesamten M7-Raums: nicht geprüft sind beliebige dreigefärbte Strukturen jenseits der zwei Keime, andere Trägergrößen, mehr als zwei unterschiedliche lokale Gewichtsrelationen (über die erzeugten Einschränkungen hinaus), beliebige Gewichtskoeffizienten bei mehreren gemeinsamen Termen, wiederholte identische gefärbte Tripel oder zusätzliche Nichtfächerrelationen. Auch wird keine Minimalität von m=14 behauptet. Insbesondere ist eine 64-Produkte-Konstruktion bei m=13 nicht ausgeschlossen.

**Messurteil:** M7 positiv. Fables Erwartung „keine außer compact“ ist bereits durch die zwei direkten Brent-Zertifikate widerlegt. Neue gemessene Steigungsobergrenze über GF(3) und GF(4): 69/14 = 4,928571… gegenüber 74/15 = 4,933333… . Keine Aussage zu anderen Körpern in diesem Lauf.

## 5. Reproduktion

Python 3.13.5, NumPy 2.3.5. Die folgenden drei Skripte in dasselbe Verzeichnis legen. Befehle (stdout und stderr unverändert in die angegebenen Dateien umgeleitet):

```sh
OPENBLAS_NUM_THREADS=1 python -u search.py 3 > raw3.txt 2>&1
OPENBLAS_NUM_THREADS=1 python -u search.py 4 > raw4.txt 2>&1
OPENBLAS_NUM_THREADS=1 python -u check.py 3 > check3.txt 2>&1
OPENBLAS_NUM_THREADS=1 python -u check.py 4 > check4.txt 2>&1
python finalize.py > final4.txt
OPENBLAS_NUM_THREADS=1 python -u check.py 4 > check4-final.txt
```

`search.py` schreibt den jeweils ersten Treffer eines ersten Parametersatzes in dieselbe feldspezifische JSON-Datei; bei GF(4) bleiben daher die Koeffizienten des letzten Parametersatzes (3,3) erhalten. `check.py` liest die letzte HIT-Zeile des jeweiligen Suchlaufs und prüft diesen Kern sowie die zugehörige Datei. Beim ursprünglichen GF(3)-Lauf wählte die Prüfdatei die erste HIT-Zeile; dies ist identisch, da es dort nur eine gibt. `finalize.py` ändert ausschließlich den GF(4)-Ring-Metadatentext auf die exakte Kodierungsbeschreibung der Codex-Datei, prüft erneut und erklärt den letzten geänderten SHA-256. Die endgültige GF(4)-Datei wurde danach auch mit dem zweiten Prüfer erneut geprüft.

### search.py

```python
import itertools as it, collections as co, numpy as np, json, pathlib, hashlib, time
OUT=pathlib.Path(__file__).parent
class Field:
 def __init__(self,q):
  self.q=q
  self.add=np.array([[a^b if q==4 else (a+b)%q for b in range(q)] for a in range(q)],dtype=np.uint8)
  def mul(a,b):
   if q==3:return a*b%3
   c=0
   for j in range(2):
    if b>>j&1:c^=a<<j
   return c^7 if c&4 else c
  self.mul=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.uint8)
  self.neg=np.array([next(b for b in range(q) if self.add[a,b]==0) for a in range(q)])
  self.inv=np.array([0]+[next(b for b in range(q) if self.mul[a,b]==1) for a in range(1,q)])
 def sum(self,a,axis=0):
  return np.bitwise_xor.reduce(a,axis=axis) if self.q==4 else np.sum(a,axis=axis)%3
 def mat(self,a,b):return self.sum(self.mul[a[:,:,None],b[None,:,:]],1).astype(np.uint8)
 def rref(self,a):
  a=np.array(a,dtype=np.uint8,copy=True); p=[]; r=0
  for j in range(a.shape[1]):
   hits=np.flatnonzero(a[r:,j]);
   if not len(hits):continue
   k=r+hits[0]; a[[r,k]]=a[[k,r]]; a[r]=self.mul[a[r],self.inv[a[r,j]]]
   fac=self.neg[a[:,j]].copy();fac[r]=0
   a=self.add[a,self.mul[fac[:,None],a[r][None,:]]];p.append(j);r+=1
   if r==len(a):break
  return a,p
 def rank(self,a):return len(self.rref(a)[1])
 def norm(self,v):
  v=np.asarray(v,dtype=np.uint8);return tuple(self.mul[v,self.inv[v[np.flatnonzero(v)[0]]]])
 def quotient(self,N):
  R,p=self.rref(N); free=[i for i in range(N.shape[1]) if i not in p]; T=np.zeros((N.shape[1],len(free)),np.uint8);T[free]=np.eye(len(free),dtype=np.uint8)
  T[p]=self.neg[R[:len(p),free]];return T
 def kron(self,x,y):return self.mul[x[:,None],y[None,:]].ravel()

def geometry(F):
 q=F.q; P=sorted({F.norm(v) for v in it.product(range(q),repeat=3) if any(v)}); ix={v:i for i,v in enumerate(P)}; p=np.array(P,np.uint8); V=np.array([v for v in it.product(range(q),repeat=3) if any(v)],np.uint8)
 # all projectivities: columns a,b,c; a normalized; b outside <a>; c outside <a,b>
 mats=[]
 for a in p:
  for b in V:
   if F.norm(b)==tuple(a):continue
   span={tuple(F.add[F.mul[a,i],F.mul[b,j]]) for i in range(q) for j in range(q)}
   mats.extend(np.stack([a,b,c]) for c in V if tuple(c) not in span)
 mats=np.array(mats,np.uint8)
 # action on every point in batches
 perms=[]
 for batch in np.array_split(mats, max(1,len(mats)//2000)):
  z=F.sum(F.mul[p[None,:,:,None],batch[:,None,:,:]],2).astype(np.uint8)
  nz=np.argmax(z!=0,axis=2); scale=F.inv[np.take_along_axis(z,nz[:,:,None],axis=2)[:,:,0]]
  z=F.mul[z,scale[:,:,None]]
  lut=np.full(q**3,-1,int)
  for i,(a,b,c) in enumerate(P):lut[int(a)*q*q+int(b)*q+int(c)]=i
  perms.append(lut[z[:,:,0].astype(int)*q*q+z[:,:,1].astype(int)*q+z[:,:,2]])
 perms=np.concatenate(perms);assert len(np.unique(perms,axis=0))==len(mats)
 seeds=[]
 for t,v in it.product(range(2,q),repeat=2):
  A=[(1,0,0),(0,0,1),(v,F.add[F.add[t,v],F.neg[1]],1)]
  B=[(0,1,0),(1,t,1),(F.mul[t,v],F.mul[t,v],1)]
  C=[(1,1,0),(0,t,1),(v,F.mul[t,v],1)]
  abc=[[ix[F.norm(x)] for x in L] for L in (A,B,C)]
  S=tuple(sorted((abc[0][i],abc[1][j],abc[2][(i+j)%3]) for i,j in it.product(range(3),repeat=2) if (i,j)!=(2,2)))
  assert all(len(set(e))==3 and F.rank(p[list(e)])==2 for e in S)
  seeds.append((t,v,S))
 return p,perms,seeds

def local(F,edges,weights):
 ell=len(edges); W=np.array(weights,np.uint8); N=[];D=0; memberships={}
 for i in range(3):
  for x in sorted({e[i] for e in edges}):
   ids=[j for j,e in enumerate(edges) if e[i]==x]; memberships[i,x]=ids
   red,p=F.rref(W[:,ids]);D+=len(p)
   for rr in red[:len(p)]:
    a=np.zeros(2*ell,np.uint8)
    for j,c in zip(ids,rr):
     if i==0:a[2*j+1]=c
     elif i==1:a[2*j]=F.neg[c]
     else:a[2*j]=c;a[2*j+1]=F.neg[c]
    N.append(a)
 return np.array(N),D,memberships

def block(F,points,edges,W):
 N,D,mem=local(F,edges,W);T=F.quotient(N);ell=len(edges);m=T.shape[1]; colors=[[],[],[]];Q=[]; frames=[]
 for j,(a,b,c) in enumerate(edges):
  g=points[a];h=next(F.mul[points[b],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[points[b],s]])==tuple(points[c]));r,s=T[2*j:2*j+2]; z=F.add[g,h];d=F.add[r,F.neg[s]]
  frames.append((g,h,r,s));Q.append(F.kron(g,r))
  for i,(x,y) in enumerate(((g,s),(h,r),(z,d))):colors[i].append(F.kron(x,y))
 Q=np.array(Q);colors=list(map(np.array,colors));allw=np.concatenate(colors);U=np.concatenate([Q,allw]);rk=[F.rank(x) for x in colors];rw=F.rank(allw);ru=F.rank(U);eps=(3*ell-rw)-(2*ell-m);sig=3*m-ru
 # true local relation dimension and actual weight space, independent of input weights
 Mconstraints=[];Dactual=0
 for (i,x),ids in mem.items():
  Y=np.array([T[2*j+1] if i==0 else F.neg[T[2*j]] if i==1 else F.add[T[2*j],F.neg[T[2*j+1]]] for j in ids]);Dactual+=len(ids)-F.rank(Y)
  for col in Y.T:
   a=np.zeros(ell,np.uint8);a[ids]=col;Mconstraints.append(a)
 eactual=ell-F.rank(np.array(Mconstraints));minrr=min(F.rank(T[2*j:2*j+2]) for j in range(ell))
 stats=(ell,m,D,Dactual,eactual,eps,sig,*rk,rw,ru,minrr)
 return stats,frames,T,Q,colors

def complete(F,stats,frames,Q,colors,filename):
 ell,m=stats[:2]; basis=list(Q); selected=[]
 for i in range(3):
  for j,w in enumerate(colors[i]):
   if F.rank(np.array(basis+[w]))>len(basis):basis.append(w);selected.append((i,j))
 assert len(basis)==3*m
 B=np.array(basis); R,p=F.rref(np.concatenate([B,np.eye(3*m,dtype=np.uint8)],axis=1));assert p==list(range(3*m)); Binv=R[:,3*m:]; dual=Binv.T
 # Each corner basis coefficient of each corner vector, in its own color.
 coeff=[F.mat(c,Binv) for c in colors]; assert all(not np.any(c[:,:ell]) for c in coeff)
 products=[]
 def append(u,v,w):products.append({'u':np.array(u).astype(str).tolist(),'v':np.array(v).astype(str).tolist(),'w':np.array(w).reshape(3,m).astype(str).tolist()})
 for j,(g,h,r,s) in enumerate(frames):append(np.stack([g,h],axis=1),np.stack([r,s]),dual[j])
 for k,(i,j) in enumerate(selected,ell):
  g,h,r,s=frames[j]; x,y=((g,s),(h,r),(F.add[g,h],F.add[r,F.neg[s]]))[i]; zeroX=np.zeros(3,np.uint8);zeroY=np.zeros(m,np.uint8)
  correction=F.sum(F.mul[coeff[i][:,k,None],dual[:ell]],0).astype(np.uint8)
  if i==0:
   append(np.stack([x,F.neg[x]],1),np.stack([zeroY,y]),F.neg[F.add[dual[k],correction]])
   append(np.stack([x,zeroX],1),np.stack([y,y]),dual[k])
  elif i==1:
   append(np.stack([zeroX,x],1),np.stack([y,y]),F.add[dual[k],F.neg[correction]])
   append(np.stack([x,F.neg[x]],1),np.stack([y,zeroY]),dual[k])
  else:
   append(np.stack([zeroX,x],1),np.stack([zeroY,y]),F.add[dual[k],correction])
   append(np.stack([x,zeroX],1),np.stack([y,zeroY]),dual[k])
 data={'format_version':1,'id':filename.stem,'n':3,'k':2,'m':m,'rank':len(products),'ring':f'GF({F.q})','origin':{'source':'search.py M7','method':'overlapping Pappus supports','created':'2026-12-12','created_by':'ChatGPT'},'products':products}
 assert len(products)==6*m-ell
 filename.write_text(json.dumps(data,indent=2)+'\n');verify(F,filename)

def verify(F,filename):
 d=json.loads(filename.read_text());m=d['m'];u=np.array([p['u'] for p in d['products']],np.uint8).reshape(-1,6);v=np.array([p['v'] for p in d['products']],np.uint8).reshape(-1,2*m);w=np.array([p['w'] for p in d['products']],np.uint8).reshape(-1,3*m);err=pairs=0
 for a in range(6):
  for b in range(2*m):
   got=F.sum(F.mul[F.mul[u[:,a],v[:,b]][:,None],w],0); want=np.zeros(3*m,np.uint8)
   if a%2==b//m:want[(a//2)*m+b%m]=1
   ne=np.count_nonzero(got!=want);err+=ne;pairs+=bool(ne)
 print('JSON',filename.name,'sha256',hashlib.sha256(filename.read_bytes()).hexdigest(),'pairs',12*m,'failed_pairs',pairs,'Brent',36*m*m,'errors',err,flush=True);assert err==0

def search(q):
 F=Field(q);P,perms,seeds=geometry(F);n=len(P); print('FIELD',q,'points',n,'PGL',len(perms),'seeds',len(seeds),flush=True)
 # second seed: all color permutations, all projectivities, deduplicate exact labeled sets
 images=set()
 for t,v,S in seeds:
  for cp in it.permutations(range(3)):
   s=np.array(S)[:,cp]; a=perms[:,s]; codes=a[:,:,0]*n*n+a[:,:,1]*n+a[:,:,2];codes.sort(axis=1)
   images.update(map(tuple,np.unique(codes,axis=0).tolist()))
 images=sorted(images);print('second labeled sets',len(images),flush=True)
 def dec(k):return (k//(n*n),k//n%n,k%n)
 for t,v,S in seeds:
  a={x*n*n+y*n+z for x,y,z in S};hist=co.Counter();cand=co.Counter();good=0
  first_stats,*_=block(F,P,S,[[1]*8]);print('first seed',t,v,'block',first_stats,flush=True)
  for b in images:
   ov=len(a.intersection(b));hist[ov]+=1
   if ov==0 or ov==8:continue
   B=set(b);union=sorted(a|B);edges=[dec(k) for k in union];weights=[[int(k in a) for k in union],[int(k in B) for k in union]]
   # D = sum of ranks of binary membership types at vertices; 2 distinct nonzero types have rank 2.
   dd=0
   for i in range(3):
    loc=co.defaultdict(set)
    for j,e in enumerate(edges):loc[e[i]].add((weights[0][j],weights[1][j]))
    dd+=sum(min(2,len(ss)) for ss in loc.values())
   cand[ov,dd,'D']+=1
   if dd!=len(edges)+3:continue
   stats,frames,T,Q,colors=block(F,P,edges,weights);cand[ov,dd,stats]+=1
   if stats[1]<=14 and stats[2]==stats[3] and stats[4:7]==(2,2,0) and sum(stats[7:10])==stats[10] and stats[11]==stats[10]+len(edges) and stats[12]==2:
    good+=1
    if good==1:
     print('HIT',q,t,v,'edges',edges,'weights',weights,'stats',stats,flush=True)
     complete(F,stats,frames,Q,colors,OUT/f'3x2x{stats[1]}-r{6*stats[1]-stats[0]}-gf{q}-m7.json')
   # full block ranks reported for each class
  print('overlaps',t,v,sorted(hist.items()),flush=True)
  for key,val in sorted(cand.items(),key=str):print('class',t,v,key,val,flush=True)
  print('hits',q,t,v,good,flush=True)
if __name__=='__main__':
 import sys
 for q in map(int,sys.argv[1:] or ['3','4']):search(q)
```

### check.py

```python
import ast, collections as co, json, pathlib, sys, numpy as np
from search import Field,block,verify,OUT

def insert(F,B,v):
 v=v.copy()
 for p,row in B:
  if v[p]:v=F.add[v,F.mul[F.neg[v[p]],row]]
 if not np.any(v):return B
 p=int(np.flatnonzero(v)[0]);v=F.mul[v,F.inv[v[p]]]
 # pivot order matters: a newly inserted row has zeros at every existing pivot;
 # older rows need not vanish at the new pivot, so retain insertion order.
 return B+((p,v),)

def extend(F,B,vs):
 for v in vs:B=insert(F,B,v)
 return B

def check(q):
 F=Field(q);P=np.array(sorted({F.norm(v) for v in __import__('itertools').product(range(q),repeat=3) if any(v)}),np.uint8)
 raw=(OUT/f'raw{q}.txt').read_text();line=[l for l in raw.splitlines() if l.startswith('HIT ')][-1];es,rest=line.split(' edges ',1)[1].split(' weights ');ws,ss=rest.split(' stats ');edges=ast.literal_eval(es);weights=ast.literal_eval(ws)
 stats,frames,T,Q,colors=block(F,P,edges,weights);assert stats==ast.literal_eval(ss);ell,m=stats[:2]
 print('FIELD',q,'stats',stats,flush=True)
 print('points (zero-based projective representatives)',P.tolist(),flush=True)
 print('terms, left g h, right rho sigma',flush=True)
 for i,(g,h,r,s) in enumerate(frames):print(i,edges[i],g.tolist(),h.tolist(),r.tolist(),s.tolist(),flush=True)
 # Direct numerical enumeration of every subset of the witness. No subset
 # inherits a presumed dimension: compute ranks of R, W, U by elimination.
 hist=co.Counter();neg=badQ=badcolors=badR=0
 def dfs(j,R,W,U,C,k):
  nonlocal neg,badQ,badcolors,badR
  if j==ell:
   sig=3*len(R)-len(W)-k; eps=(3*k-len(W))-(2*k-len(R));hist[k,eps,sig]+=1
   neg+=sig<0;badQ+=len(U)!=len(W)+k;badcolors+=sum(map(len,C))!=len(W);badR+=3*len(R)<len(U)
   return
  dfs(j+1,R,W,U,C,k)
  r,s=frames[j][2:]; corners=[c[j] for c in colors];
  dfs(j+1,extend(F,R,[r,s]),extend(F,W,corners),extend(F,U,corners+[Q[j]]),[insert(F,c,v) for c,v in zip(C,corners)],k+1)
 dfs(0,(),(),(),[(),(),()],0)
 print('subsets',sum(hist.values()),'sigma_negative',neg,'Q_not_independent',badQ,'colors_not_direct',badcolors,'rank_impossible',badR,flush=True)
 print('subset histogram (size,eps,sigma):count',sorted(hist.items()),flush=True)
 assert sum(hist.values())==2**ell and neg==badQ==badcolors==badR==0
 # Second verifier, no Field arithmetic or vector operations. Expand each
 # nonzero product on matrix units in pure integer arithmetic.
 def add(a,b):return (a+b)%3 if q==3 else a^b
 def mul(a,b):
  if q==3:return a*b%3
  return [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]][a][b]
 file=OUT/f'3x2x{m}-r{6*m-ell}-gf{q}-m7.json';d=json.loads(file.read_text());total=fail=bad=0
 for i,j,k,l in __import__('itertools').product(range(3),range(2),range(2),range(m)):
  c=[[0]*m for _ in range(3)]
  for prod in d['products']:
   x=mul(int(prod['u'][i][j]),int(prod['v'][k][l]));
   if x:
    for a,b in __import__('itertools').product(range(3),range(m)):c[a][b]=add(c[a][b],mul(x,int(prod['w'][a][b])))
  errors=sum(c[a][b]!=int(j==k and a==i and b==l) for a,b in __import__('itertools').product(range(3),range(m)))
  total+=1;fail+=bool(errors);bad+=errors
 print('second verifier (pure integer) pairs',total,'failed',fail,'Brent',total*3*m,'errors',bad,flush=True);assert bad==0
if __name__=='__main__':check(int(sys.argv[1]))
```

### finalize.py

```python
import json
from search import OUT,Field,verify
p=OUT/'3x2x14-r69-gf4-m7.json'
d=json.loads(p.read_text());d['ring']='GF(4), 2 = X, 3 = X+1, X^2 = X+1'
p.write_text(json.dumps(d,indent=2)+'\n')
verify(Field(4),p)
```

## 6. Unveränderte Rohausgaben

### raw3.txt

```text
FIELD 3 points 13 PGL 5616 seeds 1
second labeled sets 2808
first seed 2 2 block (8, 8, 9, 9, 1, 1, 1, 5, 5, 5, 15, 23, 2)
HIT 3 2 2 edges [(0, 1, 2), (0, 1, 3), (0, 5, 4), (0, 8, 7), (0, 11, 12), (4, 1, 7), (4, 8, 12), (4, 11, 3), (6, 1, 12), (6, 11, 7), (7, 1, 4), (7, 5, 12), (7, 11, 2), (9, 1, 12), (9, 5, 2)] weights [[0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]] stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
JSON 3x2x14-r69-gf3-m7.json sha256 0c180987555a640aae8227fb4e1f58b1a9b9568a27750a64f0fa3fec106afff9 pairs 168 failed_pairs 0 Brent 7056 errors 0
overlaps 2 2 [(0, 2287), (1, 512), (7, 8), (8, 1)]
class 2 2 (1, 18, 'D') 512
class 2 2 (1, 18, (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)) 384
class 2 2 (1, 18, (15, 14, 18, 18, 2, 2, 1, 9, 9, 9, 27, 41, 2)) 128
class 2 2 (7, 14, 'D') 6
class 2 2 (7, 15, 'D') 2
hits 3 2 2 384
```

### raw4.txt

```text
FIELD 4 points 21 PGL 60480 seeds 4
second labeled sets 120960
first seed 2 2 block (8, 8, 9, 9, 1, 1, 1, 5, 5, 5, 15, 23, 2)
HIT 4 2 2 edges [(0, 1, 2), (0, 1, 4), (0, 5, 6), (0, 11, 9), (0, 13, 16), (0, 14, 16), (5, 1, 9), (5, 11, 16), (5, 14, 4), (18, 1, 6), (18, 5, 16), (20, 1, 16), (20, 5, 2), (20, 13, 6), (20, 14, 9)] weights [[0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1], [1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0]] stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
JSON 3x2x14-r69-gf4-m7.json sha256 d8e812c22551cdbc5d148d3f35d5d056138c38c030d2a6f41340c2d993dab56a pairs 168 failed_pairs 0 Brent 7056 errors 0
overlaps 2 2 [(0, 115240), (1, 5414), (2, 225), (3, 72), (7, 8), (8, 1)]
class 2 2 (1, 18, 'D') 5414
class 2 2 (1, 18, (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)) 4224
class 2 2 (1, 18, (15, 14, 18, 18, 2, 2, 1, 9, 9, 9, 27, 41, 2)) 1190
class 2 2 (2, 17, 'D') 3
class 2 2 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)) 1
class 2 2 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)) 1
class 2 2 (2, 17, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)) 1
class 2 2 (2, 18, 'D') 222
class 2 2 (3, 17, 'D') 6
class 2 2 (3, 18, 'D') 66
class 2 2 (7, 14, 'D') 6
class 2 2 (7, 15, 'D') 2
hits 4 2 2 4224
first seed 2 3 block (8, 8, 9, 9, 1, 1, 1, 5, 5, 5, 15, 23, 2)
HIT 4 2 3 edges [(0, 1, 2), (0, 1, 4), (0, 6, 5), (0, 10, 9), (0, 14, 15), (5, 1, 9), (5, 10, 15), (5, 14, 4), (7, 1, 15), (7, 14, 9), (17, 1, 5), (17, 6, 15), (17, 14, 2), (19, 1, 15), (19, 6, 2)] weights [[0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]] stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
JSON 3x2x14-r69-gf4-m7.json sha256 a3923db87c8b3730516eb615b74e17b332e736622c420dc79fda9719b8253f71 pairs 168 failed_pairs 0 Brent 7056 errors 0
overlaps 2 3 [(0, 115240), (1, 5414), (2, 225), (3, 72), (7, 8), (8, 1)]
class 2 3 (1, 18, 'D') 5414
class 2 3 (1, 18, (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)) 4234
class 2 3 (1, 18, (15, 14, 18, 18, 2, 2, 1, 9, 9, 9, 27, 41, 2)) 1180
class 2 3 (2, 17, 'D') 3
class 2 3 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)) 1
class 2 3 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)) 1
class 2 3 (2, 17, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)) 1
class 2 3 (2, 18, 'D') 222
class 2 3 (3, 17, 'D') 6
class 2 3 (3, 18, 'D') 66
class 2 3 (7, 14, 'D') 6
class 2 3 (7, 15, 'D') 2
hits 4 2 3 4234
first seed 3 2 block (8, 8, 9, 9, 1, 1, 1, 5, 5, 5, 15, 23, 2)
HIT 4 3 2 edges [(0, 1, 2), (0, 1, 3), (0, 6, 5), (0, 10, 9), (0, 18, 20), (5, 1, 9), (5, 10, 20), (5, 18, 3), (8, 1, 20), (8, 18, 9), (13, 1, 5), (13, 6, 20), (13, 18, 2), (16, 1, 20), (16, 6, 2)] weights [[0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]] stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
JSON 3x2x14-r69-gf4-m7.json sha256 dfd556f404490b49ee64109f6b31df1629d7d1b2358686d27e1c9bf28a07fb4b pairs 168 failed_pairs 0 Brent 7056 errors 0
overlaps 3 2 [(0, 115240), (1, 5414), (2, 225), (3, 72), (7, 8), (8, 1)]
class 3 2 (1, 18, 'D') 5414
class 3 2 (1, 18, (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)) 4234
class 3 2 (1, 18, (15, 14, 18, 18, 2, 2, 1, 9, 9, 9, 27, 41, 2)) 1180
class 3 2 (2, 17, 'D') 3
class 3 2 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)) 1
class 3 2 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)) 1
class 3 2 (2, 17, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)) 1
class 3 2 (2, 18, 'D') 222
class 3 2 (3, 17, 'D') 6
class 3 2 (3, 18, 'D') 66
class 3 2 (7, 14, 'D') 6
class 3 2 (7, 15, 'D') 2
hits 4 3 2 4234
first seed 3 3 block (8, 8, 9, 9, 1, 1, 1, 5, 5, 5, 15, 23, 2)
HIT 4 3 3 edges [(0, 1, 2), (0, 1, 3), (0, 5, 6), (0, 12, 9), (0, 17, 19), (0, 18, 19), (5, 1, 9), (5, 12, 19), (5, 18, 3), (14, 1, 6), (14, 5, 19), (15, 1, 19), (15, 5, 2), (15, 17, 6), (15, 18, 9)] weights [[0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1], [1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0]] stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
JSON 3x2x14-r69-gf4-m7.json sha256 e92f902e43f098b4d1691d88201cf8caff167354a3e31df5811f75704228cbbd pairs 168 failed_pairs 0 Brent 7056 errors 0
overlaps 3 3 [(0, 115240), (1, 5414), (2, 225), (3, 72), (7, 8), (8, 1)]
class 3 3 (1, 18, 'D') 5414
class 3 3 (1, 18, (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)) 4224
class 3 3 (1, 18, (15, 14, 18, 18, 2, 2, 1, 9, 9, 9, 27, 41, 2)) 1190
class 3 3 (2, 17, 'D') 3
class 3 3 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)) 1
class 3 3 (2, 17, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)) 1
class 3 3 (2, 17, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)) 1
class 3 3 (2, 18, 'D') 222
class 3 3 (3, 17, 'D') 6
class 3 3 (3, 18, 'D') 66
class 3 3 (7, 14, 'D') 6
class 3 3 (7, 15, 'D') 2
hits 4 3 3 4224
```

### check3.txt

```text
FIELD 3 stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
points (zero-based projective representatives) [[0, 0, 1], [0, 1, 0], [0, 1, 1], [0, 1, 2], [1, 0, 0], [1, 0, 1], [1, 0, 2], [1, 1, 0], [1, 1, 1], [1, 1, 2], [1, 2, 0], [1, 2, 1], [1, 2, 2]]
terms, left g h, right rho sigma
0 (0, 1, 2) [0, 0, 1] [0, 1, 0] [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0] [0, 0, 0, 0, 0, 0, 2, 0, 0, 1, 2, 2, 1, 2]
1 (0, 1, 3) [0, 0, 1] [0, 2, 0] [2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [2, 0, 2, 2, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0]
2 (0, 5, 4) [0, 0, 1] [2, 0, 2] [0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0] [0, 0, 0, 0, 0, 0, 1, 2, 1, 0, 1, 0, 2, 0]
3 (0, 8, 7) [0, 0, 1] [2, 2, 2] [0, 2, 0, 1, 0, 1, 0, 2, 1, 0, 0, 2, 0, 2] [1, 0, 1, 1, 1, 0, 0, 2, 1, 0, 0, 2, 0, 2]
4 (0, 11, 12) [0, 0, 1] [1, 2, 1] [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 0, 1, 0, 1]
5 (4, 1, 7) [1, 0, 0] [0, 1, 0] [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
6 (4, 8, 12) [1, 0, 0] [1, 1, 1] [0, 1, 0, 2, 0, 2, 0, 1, 2, 0, 0, 1, 0, 1] [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
7 (4, 11, 3) [1, 0, 0] [2, 1, 2] [0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0] [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
8 (6, 1, 12) [1, 0, 2] [0, 2, 0] [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0]
9 (6, 11, 7) [1, 0, 2] [1, 2, 1] [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]
10 (7, 1, 4) [1, 1, 0] [0, 2, 0] [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0]
11 (7, 5, 12) [1, 1, 0] [1, 0, 1] [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]
12 (7, 11, 2) [1, 1, 0] [2, 1, 2] [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]
13 (9, 1, 12) [1, 1, 2] [0, 1, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
14 (9, 5, 2) [1, 1, 2] [2, 0, 2] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
subsets 32768 sigma_negative 0 Q_not_independent 0 colors_not_direct 0 rank_impossible 0
subset histogram (size,eps,sigma):count [((0, 0, 0), 1), ((1, 0, 2), 15), ((2, 0, 2), 6), ((2, 0, 4), 99), ((3, 0, 4), 91), ((3, 0, 6), 364), ((4, 0, 4), 44), ((4, 0, 6), 537), ((4, 0, 8), 784), ((5, -2, 4), 4), ((5, -1, 5), 1), ((5, -1, 7), 4), ((5, 0, 4), 31), ((5, 0, 6), 477), ((5, 0, 8), 1535), ((5, 0, 10), 951), ((6, -2, 4), 2), ((6, -2, 6), 26), ((6, -1, 3), 14), ((6, -1, 5), 7), ((6, -1, 7), 16), ((6, -1, 9), 30), ((6, 0, 4), 50), ((6, 0, 6), 366), ((6, 0, 8), 1873), ((6, 0, 10), 2067), ((6, 0, 12), 554), ((7, -2, 6), 32), ((7, -2, 8), 56), ((7, -1, 3), 9), ((7, -1, 5), 91), ((7, -1, 7), 96), ((7, -1, 9), 69), ((7, -1, 11), 54), ((7, 0, 2), 16), ((7, 0, 4), 19), ((7, 0, 6), 487), ((7, 0, 8), 1631), ((7, 0, 10), 2811), ((7, 0, 12), 976), ((7, 0, 14), 88), ((8, -2, 6), 32), ((8, -2, 8), 99), ((8, -2, 10), 36), ((8, -1, 5), 133), ((8, -1, 7), 304), ((8, -1, 9), 237), ((8, -1, 11), 92), ((8, 0, 2), 8), ((8, 0, 4), 104), ((8, 0, 6), 435), ((8, 0, 8), 1645), ((8, 0, 10), 2440), ((8, 0, 12), 868), ((8, 1, 1), 2), ((9, -4, 6), 4), ((9, -2, 6), 40), ((9, -2, 8), 163), ((9, -1, 5), 128), ((9, -1, 7), 485), ((9, -1, 9), 424), ((9, 0, 4), 128), ((9, 0, 6), 532), ((9, 0, 8), 1489), ((9, 0, 10), 1598), ((9, 1, 1), 1), ((9, 1, 3), 13), ((10, -3, 5), 27), ((10, -2, 6), 130), ((10, -1, 5), 137), ((10, -1, 7), 682), ((10, 0, 4), 112), ((10, 0, 6), 615), ((10, 0, 8), 1258), ((10, 1, 3), 16), ((10, 1, 5), 26), ((11, -2, 4), 95), ((11, -1, 5), 349), ((11, 0, 4), 112), ((11, 0, 6), 739), ((11, 1, 3), 14), ((11, 1, 5), 44), ((11, 1, 7), 12), ((12, -1, 3), 130), ((12, 0, 4), 258), ((12, 1, 3), 14), ((12, 1, 5), 53), ((13, 0, 2), 74), ((13, 1, 3), 31), ((14, 1, 1), 15), ((15, 2, 0), 1)]
second verifier (pure integer) pairs 168 failed 0 Brent 7056 errors 0
```

### check4.txt

```text
FIELD 4 stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
points (zero-based projective representatives) [[0, 0, 1], [0, 1, 0], [0, 1, 1], [0, 1, 2], [0, 1, 3], [1, 0, 0], [1, 0, 1], [1, 0, 2], [1, 0, 3], [1, 1, 0], [1, 1, 1], [1, 1, 2], [1, 1, 3], [1, 2, 0], [1, 2, 1], [1, 2, 2], [1, 2, 3], [1, 3, 0], [1, 3, 1], [1, 3, 2], [1, 3, 3]]
terms, left g h, right rho sigma
0 (0, 1, 2) [0, 0, 1] [0, 1, 0] [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1]
1 (0, 1, 3) [0, 0, 1] [0, 3, 0] [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0] [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0]
2 (0, 5, 6) [0, 0, 1] [1, 0, 0] [0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0] [0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0]
3 (0, 12, 9) [0, 0, 1] [2, 2, 1] [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1]
4 (0, 17, 19) [0, 0, 1] [3, 2, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0] [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1]
5 (0, 18, 19) [0, 0, 1] [2, 1, 2] [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0] [0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1]
6 (5, 1, 9) [1, 0, 0] [0, 1, 0] [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
7 (5, 12, 19) [1, 0, 0] [2, 2, 1] [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
8 (5, 18, 3) [1, 0, 0] [1, 3, 1] [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
9 (14, 1, 6) [1, 2, 1] [0, 2, 0] [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
10 (14, 5, 19) [1, 2, 1] [2, 0, 0] [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
11 (15, 1, 19) [1, 2, 2] [0, 1, 0] [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
12 (15, 5, 2) [1, 2, 2] [1, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
13 (15, 17, 6) [1, 2, 2] [3, 2, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]
14 (15, 18, 9) [1, 2, 2] [2, 1, 2] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
subsets 32768 sigma_negative 0 Q_not_independent 0 colors_not_direct 0 rank_impossible 0
subset histogram (size,eps,sigma):count [((0, 0, 0), 1), ((1, 0, 2), 15), ((2, 0, 2), 6), ((2, 0, 4), 99), ((3, 0, 4), 91), ((3, 0, 6), 364), ((4, 0, 4), 44), ((4, 0, 6), 537), ((4, 0, 8), 784), ((5, -2, 4), 4), ((5, -1, 5), 1), ((5, -1, 7), 4), ((5, 0, 4), 31), ((5, 0, 6), 477), ((5, 0, 8), 1535), ((5, 0, 10), 951), ((6, -2, 4), 2), ((6, -2, 6), 26), ((6, -1, 3), 14), ((6, -1, 5), 7), ((6, -1, 7), 16), ((6, -1, 9), 30), ((6, 0, 4), 50), ((6, 0, 6), 366), ((6, 0, 8), 1873), ((6, 0, 10), 2067), ((6, 0, 12), 554), ((7, -2, 6), 32), ((7, -2, 8), 56), ((7, -1, 3), 9), ((7, -1, 5), 91), ((7, -1, 7), 96), ((7, -1, 9), 69), ((7, -1, 11), 54), ((7, 0, 2), 16), ((7, 0, 4), 19), ((7, 0, 6), 487), ((7, 0, 8), 1631), ((7, 0, 10), 2811), ((7, 0, 12), 976), ((7, 0, 14), 88), ((8, -2, 6), 32), ((8, -2, 8), 99), ((8, -2, 10), 36), ((8, -1, 5), 133), ((8, -1, 7), 304), ((8, -1, 9), 237), ((8, -1, 11), 92), ((8, 0, 2), 8), ((8, 0, 4), 104), ((8, 0, 6), 435), ((8, 0, 8), 1645), ((8, 0, 10), 2440), ((8, 0, 12), 868), ((8, 1, 1), 2), ((9, -4, 6), 4), ((9, -2, 6), 40), ((9, -2, 8), 163), ((9, -1, 5), 128), ((9, -1, 7), 485), ((9, -1, 9), 424), ((9, 0, 4), 128), ((9, 0, 6), 532), ((9, 0, 8), 1489), ((9, 0, 10), 1598), ((9, 1, 1), 1), ((9, 1, 3), 13), ((10, -3, 5), 27), ((10, -2, 6), 130), ((10, -1, 5), 137), ((10, -1, 7), 682), ((10, 0, 4), 112), ((10, 0, 6), 615), ((10, 0, 8), 1258), ((10, 1, 3), 16), ((10, 1, 5), 26), ((11, -2, 4), 95), ((11, -1, 5), 349), ((11, 0, 4), 112), ((11, 0, 6), 739), ((11, 1, 3), 14), ((11, 1, 5), 44), ((11, 1, 7), 12), ((12, -1, 3), 130), ((12, 0, 4), 258), ((12, 1, 3), 14), ((12, 1, 5), 53), ((13, 0, 2), 74), ((13, 1, 3), 31), ((14, 1, 1), 15), ((15, 2, 0), 1)]
second verifier (pure integer) pairs 168 failed 0 Brent 7056 errors 0
```

### final4.txt

```text
JSON 3x2x14-r69-gf4-m7.json sha256 584fe6cb284cc51786b7d66ffef956f551fddf947e45b02a2dc4c76a852ff4f9 pairs 168 failed_pairs 0 Brent 7056 errors 0
```

### check4-final.txt

```text
FIELD 4 stats (15, 14, 18, 18, 2, 2, 0, 9, 9, 9, 27, 42, 2)
points (zero-based projective representatives) [[0, 0, 1], [0, 1, 0], [0, 1, 1], [0, 1, 2], [0, 1, 3], [1, 0, 0], [1, 0, 1], [1, 0, 2], [1, 0, 3], [1, 1, 0], [1, 1, 1], [1, 1, 2], [1, 1, 3], [1, 2, 0], [1, 2, 1], [1, 2, 2], [1, 2, 3], [1, 3, 0], [1, 3, 1], [1, 3, 2], [1, 3, 3]]
terms, left g h, right rho sigma
0 (0, 1, 2) [0, 0, 1] [0, 1, 0] [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1]
1 (0, 1, 3) [0, 0, 1] [0, 3, 0] [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0] [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0]
2 (0, 5, 6) [0, 0, 1] [1, 0, 0] [0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0] [0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0]
3 (0, 12, 9) [0, 0, 1] [2, 2, 1] [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1]
4 (0, 17, 19) [0, 0, 1] [3, 2, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0] [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1]
5 (0, 18, 19) [0, 0, 1] [2, 1, 2] [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0] [0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1]
6 (5, 1, 9) [1, 0, 0] [0, 1, 0] [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
7 (5, 12, 19) [1, 0, 0] [2, 2, 1] [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
8 (5, 18, 3) [1, 0, 0] [1, 3, 1] [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
9 (14, 1, 6) [1, 2, 1] [0, 2, 0] [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
10 (14, 5, 19) [1, 2, 1] [2, 0, 0] [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
11 (15, 1, 19) [1, 2, 2] [0, 1, 0] [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
12 (15, 5, 2) [1, 2, 2] [1, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
13 (15, 17, 6) [1, 2, 2] [3, 2, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]
14 (15, 18, 9) [1, 2, 2] [2, 1, 2] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
subsets 32768 sigma_negative 0 Q_not_independent 0 colors_not_direct 0 rank_impossible 0
subset histogram (size,eps,sigma):count [((0, 0, 0), 1), ((1, 0, 2), 15), ((2, 0, 2), 6), ((2, 0, 4), 99), ((3, 0, 4), 91), ((3, 0, 6), 364), ((4, 0, 4), 44), ((4, 0, 6), 537), ((4, 0, 8), 784), ((5, -2, 4), 4), ((5, -1, 5), 1), ((5, -1, 7), 4), ((5, 0, 4), 31), ((5, 0, 6), 477), ((5, 0, 8), 1535), ((5, 0, 10), 951), ((6, -2, 4), 2), ((6, -2, 6), 26), ((6, -1, 3), 14), ((6, -1, 5), 7), ((6, -1, 7), 16), ((6, -1, 9), 30), ((6, 0, 4), 50), ((6, 0, 6), 366), ((6, 0, 8), 1873), ((6, 0, 10), 2067), ((6, 0, 12), 554), ((7, -2, 6), 32), ((7, -2, 8), 56), ((7, -1, 3), 9), ((7, -1, 5), 91), ((7, -1, 7), 96), ((7, -1, 9), 69), ((7, -1, 11), 54), ((7, 0, 2), 16), ((7, 0, 4), 19), ((7, 0, 6), 487), ((7, 0, 8), 1631), ((7, 0, 10), 2811), ((7, 0, 12), 976), ((7, 0, 14), 88), ((8, -2, 6), 32), ((8, -2, 8), 99), ((8, -2, 10), 36), ((8, -1, 5), 133), ((8, -1, 7), 304), ((8, -1, 9), 237), ((8, -1, 11), 92), ((8, 0, 2), 8), ((8, 0, 4), 104), ((8, 0, 6), 435), ((8, 0, 8), 1645), ((8, 0, 10), 2440), ((8, 0, 12), 868), ((8, 1, 1), 2), ((9, -4, 6), 4), ((9, -2, 6), 40), ((9, -2, 8), 163), ((9, -1, 5), 128), ((9, -1, 7), 485), ((9, -1, 9), 424), ((9, 0, 4), 128), ((9, 0, 6), 532), ((9, 0, 8), 1489), ((9, 0, 10), 1598), ((9, 1, 1), 1), ((9, 1, 3), 13), ((10, -3, 5), 27), ((10, -2, 6), 130), ((10, -1, 5), 137), ((10, -1, 7), 682), ((10, 0, 4), 112), ((10, 0, 6), 615), ((10, 0, 8), 1258), ((10, 1, 3), 16), ((10, 1, 5), 26), ((11, -2, 4), 95), ((11, -1, 5), 349), ((11, 0, 4), 112), ((11, 0, 6), 739), ((11, 1, 3), 14), ((11, 1, 5), 44), ((11, 1, 7), 12), ((12, -1, 3), 130), ((12, 0, 4), 258), ((12, 1, 3), 14), ((12, 1, 5), 53), ((13, 0, 2), 74), ((13, 1, 3), 31), ((14, 1, 1), 15), ((15, 2, 0), 1)]
second verifier (pure integer) pairs 168 failed 0 Brent 7056 errors 0
```
