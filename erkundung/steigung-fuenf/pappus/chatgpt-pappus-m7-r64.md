Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus M7 – Suche nach 64 Produkten für ⟨3,2,13⟩

**Gerechnet (Programm), 12.12.2026. Ergebnis negativ in der unten exakt abgegrenzten Klasse.** Alle 74 ersten Parametersätze über GF(4), GF(5), GF(7) und GF(8) wurden bearbeitet. 5.832 direkte Blockrangprüfungen in der Zielklasse D=17 liefern ausnahmslos Rang 38 statt 39. Es gibt kein neues JSON-Zertifikat.

## 1. Lesestand

Repo Justus42/matmul-rank-n2m, `main`, Commit [`c98f0a6471c9573ce3235fa9ea0a9af9a1d6a9ca`](https://github.com/Justus42/matmul-rank-n2m/commit/c98f0a6471c9573ce3235fa9ea0a9af9a1d6a9ca).

- [chatgpt-pappus-m7.md](https://github.com/Justus42/matmul-rank-n2m/blob/c98f0a6471c9573ce3235fa9ea0a9af9a1d6a9ca/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7.md), insbesondere §§3.1–3.2 und Suchcode.
- [fable-pappus-mechanismus.md](https://github.com/Justus42/matmul-rank-n2m/blob/c98f0a6471c9573ce3235fa9ea0a9af9a1d6a9ca/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md), §§1–2 und Familie aus Satz 3.

Keine Repo-Änderung. Körperarithmetik exakt (GF(4): x²+x+1, GF(8): x³+x+1, binäre Polynomkodierung; GF(5), GF(7): Restklassen).

## 2. Suchklasse

Zwei Pappus-Achttermer aus der Familie von Satz 3. Für **beide** Keime alle (t,v) ∈ (K\\{0,1})², alle sechs relativen Farbpermutationen und sämtliche relativen Projektivitäten mit mindestens zwei übereinstimmenden gefärbten Tripeln. Der erste Keim steht ohne Einschränkung in seiner angegebenen Normalform. Dedupliziert werden die zweiten Mengen exakt, nicht nach Isomorphie.

- Geometrischer Schnitt 2: beide gemeinsamen Terme werden identifiziert, ℓ=14.
- Geometrischer Schnitt 3: jede der drei Möglichkeiten, genau zwei gemeinsame Terme zu identifizieren und das dritte geometrisch gemeinsame Tripel mit zwei getrennten formalen rechten Zeilenpaaren zu führen, ℓ=14.
- Separat: alle drei gemeinsamen Terme identifizieren (ℓ=13) und einen frei wählbaren vierzehnten Term zulassen (§5).

Gewichtsträger sind die zwei jeweiligen Achttermer. Alle nichtverschwindenden Koeffizienten der beiden Gewichte werden bis auf Normierung durchlaufen. Bei zwei tatsächlich identifizierten Termen bleibt genau ein relatives Verhältnis r ∈ K*, bei drei identifizierten Termen bleiben zwei Verhältnisse (r,s) ∈ (K*)². Dies ist keine Beschränkung auf den Einsvektor.

### 2.1 Aufzählung der Projektivitäten

Für jedes geordnete Paar verschiedener Terme des ersten und des zweiten Keims wird ein projektiver Rahmen gebildet: erste Gerade mit Vertretern g,h,g+h; erster Punkt des zweiten Terms außerhalb der ersten Gerade als dritter Basisvektor; dessen Skalierung durch einen gemischten Koordinatenvektor des zweiten Terms festgelegt. Die normalisierten drei Koordinatentripel des zweiten Terms sind der Schlüssel. Gleiche Schlüssel liefern die eindeutige relative Projektivität, die beide gefärbten Tripel aufeinander abbildet. Alle 8·7 geordneten Paare werden berücksichtigt. Die Rahmenkonstruktion lief ohne Entartungsfehler. Dadurch müssen nicht alle PGL(3,K)-Elemente ohne Überlappung einzeln erzeugt werden.

Kontrolle: Die GF(4)-Anzahlen pro erstem Keim (225 bei Schnitt 2, 72 bei Schnitt 3, 8 bei Schnitt 7, 1 bei Schnitt 8) stimmen exakt mit der alten M7-Aufzählung überein. Schnitt 7 und 8 werden nur als Kontrollzahlen registriert, nicht als Zielklasse behandelt.

### 2.2 Skalierung und freie rechte Zeilen

Die Gewichtsmatrix hat in den ausschließlich ersten bzw. zweiten Termen die projektiven Spalten (1,0) bzw. (0,1). Durch individuelle gemeinsame Skalierung der beiden formalen rechten Zeilen eines Terms und Skalierung der Gewichte selbst können alle exklusiven Spalten wie angegeben normiert werden, und die erste gemeinsame Spalte kann (1,1) sein. Die zweite ist dann (1,r). Eine zusätzliche gemeinsame Skalierung des linken Rahmens g,h bei festem gefärbtem Tripel verändert die getesteten Spannräume nicht.

Für jeden Kandidaten werden die lokalen Einschränkungen dieser beiden Gewichte als erzwungene Fächerrelationen auf dem formalen 28-dimensionalen Zeilenraum erzeugt. Die tatsächlichen rechten Zeilen sind Bilder seiner Basisvektoren unter einer surjektiven Abbildung auf K¹³. Wenn die beiden Keimgewichte erhalten bleiben und der tatsächliche Gewichtsraum Dimension 2 haben soll, gilt für die erzwungenen Relationen Rang D_w−2: der Kern der Summenabbildung der lokalen Gewichtsrestriktionen injiziert nach der Dreipunkt-Identität in den tatsächlichen Gewichtsraum M und enthält die beiden vorgegebenen Gewichte. Dies ist die Dimensionsrechnung aus Satz 1, hier auf den erzwungenen Relationen angewandt.

Damit ist bei D_w=18 die maximal mögliche rechte Dimension 28−16=12. Bei D_w=17 ist der Quotient bereits 13-dimensional; jede freie Wahl der rechten Zeilen unter Erhalt der beiden Gewichte und voller rechter Dimension ist eine Basisänderung dieses Quotienten. Weitere Relationen würden die Dimension senken. Für die Kandidaten mit D_w=17 werden der Quotient und alle Ränge tatsächlich gerechnet, einschließlich tatsächlichem D und dim M. Es kommt kein Fall D_w<17 vor.

**Abgrenzung:** Freie rechte Zeilen werden in diesem Sinne vollständig erfasst, solange die zwei vorgegebenen Achttermer Gewichtsträger bleiben. Nicht erfasst sind beliebige andere Gewichtsbasen, die beide Keimgewichte verwerfen und neue Träger auf denselben Tripeln erzeugen, oder beliebige nicht aus der Pappus-Familie stammende Geometrien. Eine negative Aussage über solche Kerne wird nicht getroffen.

## 3. Vollständige Klassenliste der Hauptsuche

Anzahlen über alle ersten Parametersätze, jeweils nach exakter Deduplikation der zweiten Keimmenge. Die Spalten D=17 und D=18 zählen normierte Gewichtsfälle (einschließlich der drei möglichen Identifikationen bei geometrischem Schnitt 3), keine Isomorphieklassen. Bei D=18 zählt der Code alle r≠1 mit ihrer Multiplizität, weil die lokalen Ränge nur von der Gleichheit der projektiven Gewichtsspalten abhängen. Bei D=17 wird jedes einzelne Verhältnis separat einem direkten Rangtest unterzogen.

| Körper | erste (t,v) | Schnitt | zweite Mengen | D_w=17 | D_w=18 | Rang 39 |
|---|---:|---:|---:|---:|---:|---:|
| GF(4) | 4 | 2 | 900 | 12 | 2.688 | 0 |
| GF(4) | 4 | 3 | 288 | 24 | 2.568 | 0 |
| GF(5) | 9 | 2 | 6.696 | 108 | 26.676 | 0 |
| GF(5) | 9 | 3 | 1.296 | 108 | 15.444 | 0 |
| GF(7) | 25 | 2 | 66.600 | 1.200 | 398.400 | 0 |
| GF(7) | 25 | 3 | 7.200 | 600 | 129.000 | 0 |
| GF(8) | 36 | 2 | 146.340 | 2.700 | 1.021.680 | 0 |
| GF(8) | 36 | 3 | 12.960 | 1.080 | 271.080 | 0 |
| Summe | 74 | 2 | 220.536 | 4.020 | 1.449.444 | 0 |
| Summe | 74 | 3 | 21.744 | 1.812 | 418.092 | 0 |

Gesamt: 242.280 zweite Mengen mit Schnitt 2 oder 3, 1.873.368 normierte Gewichtsfälle; davon 5.832 direkte Rangprüfungen. Nicht alle dieser Gewichtsfälle sind paarweise nichtisomorph.

## 4. Rangbefund

Alle 5.832 Fälle D_w=17 besitzen dasselbe Rangprofil bis auf Farbpermutation:

| Größe | Wert |
|---|---:|
| ℓ | 14 |
| m | 13 |
| dim N | 15 |
| D_w / tatsächliches D | 17 / 17 |
| dim M | 2 |
| ε = (3ℓ−dim W)−(2ℓ−m) | 2 |
| Farbränge | 8, 8, 9 |
| dim W | 25 |
| formales σ = 3m−dim W−ℓ | 0 |
| dim(W+Q) | **38** |
| dim((W+Q)/W) | **13 statt 14** |
| dim U^⊥ | 1 |
| kleinster Rang eines rechten Zeilenpaares | 2 |

Der in der Rohausgabe als `sig` gespeicherte Wert 1 ist 3m−dim U, **nicht** das formale σ=0. Beide Zahlen fallen hier auseinander, gerade weil Q modulo W abhängig ist. Somit ist kein Kern zulässig. Keine Ergänzung zum 64-Produkte-Verfahren, keine Matrixeinheitenprüfung behauptet. Die Verifikationsroutine für einen eventuellen Treffer ist im Suchcode enthalten.

Die Rangtupel der Rohausgabe haben die Reihenfolge `(ell,m,D_w,D_ist,dimM,eps,3m-rankU,P1,P2,P3,W,U,minRterm)`.

## 5. Separater Test: alle drei gemeinsamen Terme identifizieren, einen freien Term ergänzen

Alle drei gemeinsamen Terme werden identifiziert; zunächst 13 Terme, 26 formale rechte Zeilen. Zwei relative Verhältnisse (r,s) werden erfasst. Der lokale Rang D_w hängt nur vom Gleichheitsmuster der drei Spaltenrichtungen (1,1), (1,r), (1,s) ab. Die möglichen Muster werden mit der exakten Anzahl ihrer Verhältnispaar-Realisierungen gezählt.

| Körper | D_w=17 | D_w=18 | maximale obere Schranke für dim U nach freiem Term |
|---|---:|---:|---:|
| GF(4) | 72 | 2.520 | 37 |
| GF(5) | 432 | 20.304 | 37 |
| GF(7) | 3.600 | 255.600 | 37 |
| GF(8) | 7.560 | 627.480 | 37 |
| Summe | 11.664 | 905.904 | 37 |

Bei dim M=2 haben die erzwungenen Relationen Rang mindestens D_w−2 (wie oben). Die 13 alten Terme können also höchstens 28−D_w rechte Dimensionen aufspannen. Ihr U hat höchstens Dimension 3(28−D_w). Der vierzehnte Term fügt höchstens vier Dimensionen hinzu. Das ergibt bei D_w=17 höchstens 37, bei D_w=18 höchstens 34. Das Skript kontrolliert diese numerische Schranke für jedes gezählte D. Keine Auswahl des vierzehnten Tripels oder der beiden neuen rechten Zeilen kann unter den angegebenen Voraussetzungen Rang 39 liefern. Der neue Term hat in beiden ursprünglichen Keimgewichten Koeffizient null. Kein separater Ranglauf über alle freien Zeilen nötig.

## 6. Abbruch / Reproduktion

Der abgegrenzte Suchraum ist vollständig durchlaufen. Es wurde vor 45 Minuten beendet, nicht 45 Minuten weitergerechnet. Mehrere anfängliche Läufe wurden wegen Werkzeug-Laufzeitlimits unterbrochen; die finalen vollständigen Abdeckungszahlen stammen aus der beschleunigten Implementierung. Die GF(8)-Hauptsuche ist auf zwei Rohausgaben verteilt: `fast8.txt` enthält die ersten 32 ersten Parameterpaare, `fast8_t7.txt` alle sechs Paare mit t=7 (zwei Wiederholungen). Die Zusammenfassung oben zählt jedes der 36 Paare genau einmal. Alle anderen finalen Läufe sind ununterbrochen. Die Ausgabe des ersten GF(4)-Laufs reproduziert die frühere M7-Klasse.

Reproduktion: Python 3, NumPy. Beide unten stehenden Skripte unter den angegebenen Namen in dasselbe Verzeichnis legen. Für GF(8) empfiehlt sich ein Lauf pro erstem t, um Werkzeuglimits zu umgehen:

```sh
for q in 4 5 7; do OPENBLAS_NUM_THREADS=1 python -u search64_fast.py "$q"; done
for t in 2 3 4 5 6 7; do OPENBLAS_NUM_THREADS=1 python -u search64_fast.py 8 "t=$t"; done
for q in 4 5 7 8; do OPENBLAS_NUM_THREADS=1 python -u full3_fast.py "$q"; done
```

**Messurteil:** Die Rang-38-Barriere ist nicht GF(4)-spezifisch. Der konkrete M7-Zweikeimweg einschließlich relativer Umskalierung, zulässiger freier Zeilen und geometrischer Dreifachüberlappung liefert über keinem der vier Körper die gesuchten 64 Produkte. Kein Ausschluss für andere Gewichtsträger oder andere Kernfamilien. Keine neue globale Untergrenze.

## 7. Ausgeführter Code

### search64_fast.py

```python
import itertools as it, collections as co, numpy as np, json, pathlib, hashlib, time, sys
OUT=pathlib.Path(__file__).parent
class Field:
 def __init__(self,q):
  self.q=q; self.binary=q in (4,8)
  self.add=np.array([[a^b if self.binary else (a+b)%q for b in range(q)] for a in range(q)],dtype=np.uint8)
  def mul(a,b):
   if not self.binary:return a*b%q
   c=0; poly={4:7,8:11}[q]
   while b:
    if b&1:c^=a
    b>>=1;a<<=1
    if a&q:a^=poly
   return c
  self.mul=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.uint8)
  self.neg=np.array([next(b for b in range(q) if self.add[a,b]==0) for a in range(q)])
  self.inv=np.array([0]+[next(b for b in range(1,q) if self.mul[a,b]==1) for a in range(1,q)])
 def sum(self,a,axis=0):return np.bitwise_xor.reduce(a,axis=axis) if self.binary else np.sum(a,axis=axis)%self.q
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
  v=np.asarray(v,dtype=np.uint8);return tuple(map(int,self.mul[v,self.inv[v[np.flatnonzero(v)[0]]]]))
 def quotient(self,N):
  R,p=self.rref(N); free=[i for i in range(N.shape[1]) if i not in p]; T=np.zeros((N.shape[1],len(free)),np.uint8);T[free]=np.eye(len(free),dtype=np.uint8)
  T[p]=self.neg[R[:len(p),free]];return T
 def kron(self,x,y):return self.mul[x[:,None],y[None,:]].ravel()
 def inverse(self,B):
  R,p=self.rref(np.concatenate([B,np.eye(len(B),dtype=np.uint8)],1));assert p==list(range(len(B)));return R[:,len(B):]

def geometry(F):
 q=F.q; P=sorted({F.norm(v) for v in it.product(range(q),repeat=3) if any(v)}); ix={v:i for i,v in enumerate(P)}; p=np.array(P,np.uint8)
 seeds=[]
 for t,v in it.product(range(2,q),repeat=2):
  A=[(1,0,0),(0,0,1),(v,F.add[F.add[t,v],F.neg[1]],1)]
  B=[(0,1,0),(1,t,1),(F.mul[t,v],F.mul[t,v],1)]
  C=[(1,1,0),(0,t,1),(v,F.mul[t,v],1)]
  abc=[[ix[F.norm(x)] for x in L] for L in (A,B,C)]
  S=tuple(sorted((abc[0][i],abc[1][j],abc[2][(i+j)%3]) for i,j in it.product(range(3),repeat=2) if (i,j)!=(2,2)))
  assert all(len(set(e))==3 and F.rank(p[list(e)])==2 for e in S)
  seeds.append((t,v,S))
 return p,ix,seeds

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
 N,D,mem=local(F,edges,W);T=F.quotient(N);ell=len(edges);m=T.shape[1];colors=[[],[],[]];Q=[];frames=[]
 for j,(a,b,c) in enumerate(edges):
  g=points[a];h=next(F.mul[points[b],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[points[b],s]])==tuple(points[c]));r,s=T[2*j:2*j+2]; z=F.add[g,h];d=F.add[r,F.neg[s]]
  frames.append((g,h,r,s));Q.append(F.kron(g,r))
  for i,(x,y) in enumerate(((g,s),(h,r),(z,d))):colors[i].append(F.kron(x,y))
 Q=np.array(Q);colors=list(map(np.array,colors));allw=np.concatenate(colors);U=np.concatenate([Q,allw]);rk=[F.rank(x) for x in colors];rw=F.rank(allw);ru=F.rank(U);eps=(3*ell-rw)-(2*ell-m);sig=3*m-ru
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
 ring={4:'GF(4), polynomial x^2+x+1, 2=x, 3=x+1',8:'GF(8), polynomial x^3+x+1, binary polynomial encoding'}.get(F.q,f'GF({F.q})')
 data={'format_version':1,'id':filename.stem,'n':3,'k':2,'m':m,'rank':len(products),'ring':ring,'origin':{'source':'search64.py','method':'overlapping Pappus supports','created':'2026-12-12','created_by':'ChatGPT'},'products':products}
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

# Normalize an ordered pair of distinct colored triples in a projective frame.
# If B is the resulting basis, the first triple is (e1,e2,e1+e2).
# The first point of the second triple outside that line fixes e3, and
# a mixed point fixes its scale relative to e1,e2. Equal keys iff projectively equivalent.
def pairframe(F,P,e,f):
 g=P[e[0]];h=next(F.mul[P[e[1]],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[P[e[1]],s]])==tuple(P[e[2]]))
 for x in f:
  B=np.stack([g,h,P[x]],1)
  if F.rank(B)==3:break
 else:raise ValueError('same line')
 inv=F.inverse(B); coords=F.mat(P[list(f)],inv.T)
 for a in coords:
  if a[2] and (a[0] or a[1]):
   scale=F.mul[a[2],F.inv[a[0] or a[1]]];break
 else:raise ValueError('no mixed point')
 B[:,2]=F.mul[B[:,2],scale]; inv[2]=F.mul[inv[2],F.inv[scale]]
 key=tuple(F.norm(a) for a in F.mat(P[list(f)],inv.T))
 return key,B,inv

def fastD(F,edges,weights):
 # Local columns are projective directions of 2-vector weights.
 dirs=list(zip(*weights))
 return sum(min(2,len(ss)) for i in range(3) for ss in groups(edges,dirs,i).values())
def groups(edges,dirs,i):
 d=co.defaultdict(set)
 for e,w in zip(edges,dirs):d[e[i]].add(w)
 return d

def cases(F,a,b):
 common=sorted(a&b);ov=len(common)
 # 2: identify both. 3: identify two and leave one geometrically coincident pair distinct.
 for shared in it.combinations(common,2):
  edges=sorted(a|b)+[x for x in common if x not in shared]
  # last copies belong exclusively to second seed
  w1=[int(x in a) for x in edges[:len(a|b)]]+[0]*(ov-2)
  w2=[int(x in b and (x not in a or x in shared)) for x in edges[:len(a|b)]]+[1]*(ov-2)
  for ratio in (1,2):
   w2a=w2.copy();w2a[edges.index(shared[1])]=ratio
   yield tuple(edges),(tuple(w1),tuple(w2a)),shared,ratio

def search(q):
 F=Field(q); P,ix,seeds=geometry(F);n=len(P); t0=time.monotonic();print('FIELD',q,'points',n,'seeds',len(seeds),flush=True)
 # Precompute all pair frames of all second seeds and color permutations.
 # Deduplicate EXACT normalized full 8-term sets in each key, so no PGL loop.
 index=co.defaultdict(set); cache={}
 def pf(e,f):
  if (e,f) not in cache:cache[e,f]=pairframe(F,P,e,f)
  return cache[e,f]
 def transform(S,B):
  z=F.mat(P[np.array(S).ravel()],B.T)
  nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
  return tuple(sorted(tuple(ix[tuple(v)] for v in z[j:j+3]) for j in range(0,24,3)))
 for t,v,S in seeds:
  for cp in it.permutations(range(3)):
   s=tuple(tuple(e[i] for i in cp) for e in S)
   for e,f in it.permutations(s,2):
    key,B,inv=pf(e,f); index[key].add(transform(s,inv))
 print('INDEX keys',len(index),'normalized sets',sum(map(len,index.values())),'pairframes',len(cache),'seconds',round(time.monotonic()-t0,3),flush=True)
 total=co.Counter()
 for t,v,S in seeds:
  if len(sys.argv)>2 and sys.argv[2].startswith("t=") and t!=int(sys.argv[2][2:]):continue
  a=set(S); images=set()
  for e,f in it.permutations(S,2):
   key,B,inv=pf(e,f)
   z=F.mat(P,B.T);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
   perm=[ix[tuple(v)] for v in z]
   for s in index[key]:images.add(tuple(sorted(tuple(perm[x] for x in e2) for e2 in s)))
  hist=co.Counter(); ds=co.Counter(); stats_hist=co.Counter();tested=set()
  for b in sorted(images):
   b=set(b);ov=len(a&b);hist[ov]+=1;assert ov>=2
   if ov not in (2,3):continue
   for edges,W,shared,ratio in cases(F,a,b):
    tag=(edges,W)
    if tag in tested:continue
    tested.add(tag);D=fastD(F,edges,W);ds[ov,D]+=1 if ratio==1 else q-2
    if D!=17:continue
    for rr in ([1] if ratio==1 else range(2,q)):
     w2=list(W[1]);w2[edges.index(shared[1])]=rr;WW=(W[0],tuple(w2))
     stats,frames,T,Q,colors=block(F,P,edges,WW);assert stats[2]==D;stats_hist[ov,stats]+=1
     if stats[:7]==(14,13,17,17,2,2,0) and sum(stats[7:10])==stats[10]==25 and stats[11]==39 and stats[12]==2:
      print('HIT',q,t,v,'edges',edges,'points',P.tolist(),'weights',WW,'stats',stats,flush=True)
      complete(F,stats,frames,Q,colors,OUT/f'3x2x13-r64-gf{q}.json');return True
  print('SEED',t,v,'overlap',sorted(hist.items()),'D',sorted(ds.items()),'ranks',sorted(stats_hist.items()),'seconds',round(time.monotonic()-t0,3),flush=True)
  total.update({('overlap',k):v for k,v in hist.items()});total.update({('D',k):v for k,v in ds.items()});total.update({('rank',k):v for k,v in stats_hist.items()})
 print('TOTAL',q,sorted(total.items()),'seconds',round(time.monotonic()-t0,3),flush=True);return False
if __name__=='__main__':
 for q in map(int,[x for x in sys.argv[1:] if not x.startswith('t=')] or ['4','5','7','8']):search(q)
```

### full3_fast.py

```python
# Additional test: identify all three common terms (13 terms), then allow a free 14th term.
import itertools as it, collections as co, numpy as np, sys, time
from search64_fast import Field,geometry,pairframe,fastD

def run(q,only=None):
 F=Field(q);P,ix,seeds=geometry(F);t0=time.monotonic();index=co.defaultdict(set);cache={}
 def pf(e,f):
  if (e,f) not in cache:cache[e,f]=pairframe(F,P,e,f)
  return cache[e,f]
 def transform(S,B):
  z=F.mat(P,B.T);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
  perm=[ix[tuple(v)] for v in z]
  return tuple(sorted(tuple(perm[x] for x in e) for e in S))
 for _,_,S in seeds:
  for cp in it.permutations(range(3)):
   s=tuple(tuple(e[i] for i in cp) for e in S)
   for e,f in it.permutations(s,2):
    key,B,inv=pf(e,f);index[key].add(transform(s,inv))
 # D depends only on equality pattern among three nonzero ratios.
 # enumerate all actual pairs, aggregate by equality partition and choose representative.
 pats={}
 for r,s in it.product(range(1,q),repeat=2):
  k=(r==1,s==1,r==s)
  if k not in pats:pats[k]=[r,s,0]
  pats[k][2]+=1
 print('FIELD',q,'ratio patterns',pats,flush=True)
 tot=co.Counter()
 for t,v,S in seeds:
  if only is not None and t!=only:continue
  a=set(S);images=set()
  for e,f in it.permutations(S,2):
   key,B,inv=pf(e,f)
   z=F.mat(P,B.T);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
   perm=[ix[tuple(v)] for v in z]
   for s in index[key]:
    b=tuple(sorted(tuple(perm[x] for x in e2) for e2 in s))
    if len(a.intersection(b))==3:images.add(b)
  h=co.Counter()
  for b in images:
   b=set(b);edges=sorted(a|b);shared=sorted(a&b);assert len(edges)==13
   w1=tuple(int(x in a) for x in edges);w2=[int(x in b) for x in edges]
   for r,s,mult in pats.values():
    w2[edges.index(shared[1])]=r;w2[edges.index(shared[2])]=s
    D=fastD(F,edges,(w1,w2));h[D]+=mult
  # For actual dim M=2, rank of forced local relations is at least D-2.
  # Existing rows span at most 26-(D-2); 13 terms U dimension <=3*that.
  # A further rank-two term adds at most 4 to U.
  assert all(3*(28-D)+4<39 for D in h)
  tot.update(h);print('SEED',t,v,'images',len(images),'D',sorted(h.items()),'upper_U',max(3*(28-D)+4 for D in h),flush=True)
 print('TOTAL',q,sorted(tot.items()),'seconds',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else None)
```

## 8. Unveränderte Rohausgaben der abschließenden Läufe

### fast4.txt

```text
FIELD 4 points 21 seeds 4
INDEX keys 7 normalized sets 112 pairframes 1260 seconds 0.265
SEED 2 2 overlap [(2, 225), (3, 72), (7, 8), (8, 1)] D [((2, 17), 3), ((2, 18), 672), ((3, 17), 6), ((3, 18), 642)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 2)] seconds 0.368
SEED 2 3 overlap [(2, 225), (3, 72), (7, 8), (8, 1)] D [((2, 17), 3), ((2, 18), 672), ((3, 17), 6), ((3, 18), 642)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 2)] seconds 0.432
SEED 3 2 overlap [(2, 225), (3, 72), (7, 8), (8, 1)] D [((2, 17), 3), ((2, 18), 672), ((3, 17), 6), ((3, 18), 642)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 2)] seconds 0.502
SEED 3 3 overlap [(2, 225), (3, 72), (7, 8), (8, 1)] D [((2, 17), 3), ((2, 18), 672), ((3, 17), 6), ((3, 18), 642)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 2)] seconds 0.57
TOTAL 4 [(('D', (2, 17)), 12), (('D', (2, 18)), 2688), (('D', (3, 17)), 24), (('D', (3, 18)), 2568), (('overlap', 2), 900), (('overlap', 3), 288), (('overlap', 7), 32), (('overlap', 8), 4), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 4), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 4), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 4), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 8), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 8), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 8)] seconds 0.57
```

### fast5.txt

```text
FIELD 5 points 31 seeds 9
INDEX keys 12 normalized sets 252 pairframes 2748 seconds 0.655
SEED 2 2 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 0.835
SEED 2 3 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 1.025
SEED 2 4 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 1.195
SEED 3 2 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 1.389
SEED 3 3 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 1.556
SEED 3 4 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 1.724
SEED 4 2 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 1.903
SEED 4 3 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 2.083
SEED 4 4 overlap [(2, 744), (3, 144), (7, 8), (8, 1)] D [((2, 17), 12), ((2, 18), 2964), ((3, 17), 12), ((3, 18), 1716)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 4)] seconds 2.255
TOTAL 5 [(('D', (2, 17)), 108), (('D', (2, 18)), 26676), (('D', (3, 17)), 108), (('D', (3, 18)), 15444), (('overlap', 2), 6696), (('overlap', 3), 1296), (('overlap', 7), 72), (('overlap', 8), 9), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 36), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 36), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 36), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 36), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 36), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 36)] seconds 2.255
```

### fast7.txt

```text
FIELD 7 points 57 seeds 25
INDEX keys 28 normalized sets 700 pairframes 7452 seconds 1.942
SEED 2 2 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 2.531
SEED 2 3 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 3.072
SEED 2 4 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 3.612
SEED 2 5 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 4.252
SEED 2 6 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 4.875
SEED 3 2 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 5.45
SEED 3 3 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 6.027
SEED 3 4 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 6.578
SEED 3 5 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 7.131
SEED 3 6 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 7.675
SEED 4 2 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 8.278
SEED 4 3 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 8.919
SEED 4 4 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 9.48
SEED 4 5 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 10.039
SEED 4 6 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 10.586
SEED 5 2 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 11.192
SEED 5 3 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 11.782
SEED 5 4 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 12.776
SEED 5 5 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 13.391
SEED 5 6 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 13.938
SEED 6 2 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 14.566
SEED 6 3 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 15.135
SEED 6 4 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 15.7
SEED 6 5 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 16.265
SEED 6 6 overlap [(2, 2664), (3, 288), (7, 8), (8, 1)] D [((2, 17), 48), ((2, 18), 15936), ((3, 17), 24), ((3, 18), 5160)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 8)] seconds 16.821
TOTAL 7 [(('D', (2, 17)), 1200), (('D', (2, 18)), 398400), (('D', (3, 17)), 600), (('D', (3, 18)), 129000), (('overlap', 2), 66600), (('overlap', 3), 7200), (('overlap', 7), 200), (('overlap', 8), 25), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 400), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 400), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 400), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 200), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 200), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 200)] seconds 16.821
```

### fast8.txt

```text
FIELD 8 points 73 seeds 36
INDEX keys 39 normalized sets 1008 pairframes 10668 seconds 2.441
SEED 2 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 3.348
SEED 2 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 4.733
SEED 2 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 5.996
SEED 2 5 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 7.133
SEED 2 6 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 8.012
SEED 2 7 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 8.808
SEED 3 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 9.702
SEED 3 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 10.516
SEED 3 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 11.326
SEED 3 5 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 12.176
SEED 3 6 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 12.994
SEED 3 7 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 13.76
SEED 4 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 14.553
SEED 4 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 15.367
SEED 4 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 16.146
SEED 4 5 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 16.913
SEED 4 6 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 17.821
SEED 4 7 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 18.651
SEED 5 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 19.518
SEED 5 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 20.366
SEED 5 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 21.247
SEED 5 5 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 22.067
SEED 5 6 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 22.874
SEED 5 7 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 23.817
SEED 6 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 24.949
SEED 6 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 25.775
SEED 6 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 26.54
SEED 6 5 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 27.52
SEED 6 6 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 28.831
SEED 6 7 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 30.194
SEED 7 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 31.584
SEED 7 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 32.534
SEED 7 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 33.357
```

### fast8_t7.txt

```text
FIELD 8 points 73 seeds 36
INDEX keys 39 normalized sets 1008 pairframes 10668 seconds 2.449
SEED 7 2 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 3.313
SEED 7 3 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 4.12
SEED 7 4 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 4.969
SEED 7 5 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 5.752
SEED 7 6 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 6.557
SEED 7 7 overlap [(2, 4065), (3, 360), (7, 8), (8, 1)] D [((2, 17), 75), ((2, 18), 28380), ((3, 17), 30), ((3, 18), 7530)] ranks [((2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 25), ((2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 25), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2)), 10), ((3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2)), 10)] seconds 7.415
TOTAL 8 [(('D', (2, 17)), 450), (('D', (2, 18)), 170280), (('D', (3, 17)), 180), (('D', (3, 18)), 45180), (('overlap', 2), 24390), (('overlap', 3), 2160), (('overlap', 7), 48), (('overlap', 8), 6), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 150), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 150), (('rank', (2, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 150), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 8, 9, 25, 38, 2))), 60), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 8, 9, 8, 25, 38, 2))), 60), (('rank', (3, (14, 13, 17, 17, 2, 2, 1, 9, 8, 8, 25, 38, 2))), 60)] seconds 7.415
```

### full3_fast4.txt

```text
FIELD 4 ratio patterns {(True, True, True): [1, 1, 1], (True, False, False): [1, 2, 2], (False, True, False): [2, 1, 2], (False, False, True): [2, 2, 2], (False, False, False): [2, 3, 2]}
SEED 2 2 images 72 D [(17, 18), (18, 630)] upper_U 37
SEED 2 3 images 72 D [(17, 18), (18, 630)] upper_U 37
SEED 3 2 images 72 D [(17, 18), (18, 630)] upper_U 37
SEED 3 3 images 72 D [(17, 18), (18, 630)] upper_U 37
TOTAL 4 [(17, 72), (18, 2520)] seconds 0.303
```

### full3_fast5.txt

```text
FIELD 5 ratio patterns {(True, True, True): [1, 1, 1], (True, False, False): [1, 2, 3], (False, True, False): [2, 1, 3], (False, False, True): [2, 2, 3], (False, False, False): [2, 3, 6]}
SEED 2 2 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 2 3 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 2 4 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 3 2 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 3 3 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 3 4 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 4 2 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 4 3 images 144 D [(17, 48), (18, 2256)] upper_U 37
SEED 4 4 images 144 D [(17, 48), (18, 2256)] upper_U 37
TOTAL 5 [(17, 432), (18, 20304)] seconds 1.017
```

### full3_fast7.txt

```text
FIELD 7 ratio patterns {(True, True, True): [1, 1, 1], (True, False, False): [1, 2, 5], (False, True, False): [2, 1, 5], (False, False, True): [2, 2, 5], (False, False, False): [2, 3, 20]}
SEED 2 2 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 2 3 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 2 4 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 2 5 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 2 6 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 3 2 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 3 3 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 3 4 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 3 5 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 3 6 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 4 2 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 4 3 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 4 4 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 4 5 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 4 6 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 5 2 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 5 3 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 5 4 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 5 5 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 5 6 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 6 2 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 6 3 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 6 4 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 6 5 images 288 D [(17, 144), (18, 10224)] upper_U 37
SEED 6 6 images 288 D [(17, 144), (18, 10224)] upper_U 37
TOTAL 7 [(17, 3600), (18, 255600)] seconds 3.003
```

### full3_fast8.txt

```text
FIELD 8 ratio patterns {(True, True, True): [1, 1, 1], (True, False, False): [1, 2, 6], (False, True, False): [2, 1, 6], (False, False, True): [2, 2, 6], (False, False, False): [2, 3, 30]}
SEED 2 2 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 2 3 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 2 4 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 2 5 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 2 6 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 2 7 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 3 2 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 3 3 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 3 4 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 3 5 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 3 6 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 3 7 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 4 2 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 4 3 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 4 4 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 4 5 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 4 6 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 4 7 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 5 2 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 5 3 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 5 4 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 5 5 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 5 6 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 5 7 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 6 2 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 6 3 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 6 4 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 6 5 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 6 6 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 6 7 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 7 2 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 7 3 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 7 4 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 7 5 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 7 6 images 360 D [(17, 210), (18, 17430)] upper_U 37
SEED 7 7 images 360 D [(17, 210), (18, 17430)] upper_U 37
TOTAL 8 [(17, 7560), (18, 627480)] seconds 6.102
```

