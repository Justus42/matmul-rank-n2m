Außerhalb der Stufen, ungeprüft, kein Status.

# Vier Pappus-Keime: Suche nach 133 Produkten bei m = 27

**Gerechnet, 12.12.2026. Kein Treffer.** Der beste Block über jedem der drei Körper hat (ℓ,m,D,e,ε)=(29,27,35,4,4), formalen Schlupf 0 und Q-Rangdefekt 1. Es fehlt genau ein Rangschritt: dim(W+Q)=80 statt 81. Die drei besten Blöcke sind unabhängig per skalarer Elimination nachgerechnet. Kein JSON-Verfahren, keine behauptete Matrixeinheitenprüfung.

## 1. Lesestand

Repo Justus42/matmul-rank-n2m, main, Commit [`1f70c57416761029d34a83b50acaeb0560bab826`](https://github.com/Justus42/matmul-rank-n2m/commit/1f70c57416761029d34a83b50acaeb0560bab826), Merge PR #992. Lesebasis am fixierten Commit:

- [chatgpt-pappus-m7.md](https://github.com/Justus42/matmul-rank-n2m/blob/1f70c57416761029d34a83b50acaeb0560bab826/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7.md): Konstruktion, Feldarithmetik, Quotient und Ergänzung zum Algorithmus.
- [chatgpt-pappus-m7-r64.md](https://github.com/Justus42/matmul-rank-n2m/blob/1f70c57416761029d34a83b50acaeb0560bab826/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7-r64.md): Rang-38-Barriere, Normierung gemeinsamer Gewichte, Paarrahmen-Aufzählung.
- [claude/fable-pappus-mechanismus.md](https://github.com/Justus42/matmul-rank-n2m/blob/1f70c57416761029d34a83b50acaeb0560bab826/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md), §§1–2, insbesondere Sätze 1–3 und Parameterfamilie.

Keine Repo-Änderung. GF(4) mit x²+x+1, 2=x, 3=x+1; GF(5), GF(7) mit Restklassen.

## 2. Ergebnis / kleinster Abstand

| Größe | Ziel | GF(4) | GF(5) | GF(7) |
|---|---:|---:|---:|---:|
| ℓ | 29 | 29 | 29 | 29 |
| m | 27 | 27 | 27 | 27 |
| D erzeugt / tatsächlich | 35/35 | 35/35 | 35/35 | 35/35 |
| dim M | 4 | 4 | 4 | 4 |
| ε | 4 | 4 | 4 | 4 |
| dim P₁,P₂,P₃ | Summe 52 | 18,17,17 | 17,17,18 | 17,17,18 |
| dim W | 52 | 52 | 52 | 52 |
| σ_formal = 3m − dim W − ℓ | 0 | 0 | 0 | 0 |
| dim U = dim(W+Q) | 81 | 80 | 80 | 80 |
| σ_U = 3m − dim U | 0 | 1 | 1 | 1 |
| Q-Defekt = ℓ − (dim U − dim W) | 0 | 1 | 1 | 1 |
| minimaler rechter Termrang | 2 | 2 | 2 | 2 |

**Abstand (D−35, σ_formal, Q-Defekt) = (0,0,1)**, alternativ mit σ als tatsächlicher U-Kodimension (0,1,1). Die beiden Schlupfbegriffe dürfen bei abhängigen Q nicht verwechselt werden. Der formale Wert 133 für 6m−ℓ ist kein Algorithmus.

Unabhängige skalare Ränge: dim N=31, dim R=27, dim W=52, dim U=80 in allen drei Fällen. Die exakten W- und Q-Koeffizienten einer Abhängigkeit stehen in check_best.txt. Für jede der drei festen besten Geometrien wurden zusätzlich sämtliche (q−1)^3 relativen Koeffizientenfüllungen auf den gemeinsamen Termen getestet:

| Körper | Füllungen | D=35 | davon Q-Defekt 1 | D=36 |
|---|---:|---:|---:|---:|
| GF(4) | 27 | 9 | 9 | 18 |
| GF(5) | 64 | 16 | 16 | 48 |
| GF(7) | 216 | 36 | 36 | 180 |

Die besten Geometrien samt Gewichtsmatrix und vier Ausgangskeimen sind in den unveränderten BEST_FINAL-Zeilen enthalten. Die Punktnummerierung ist die lexikographische Liste aller normierten projektiven Punkte, erzeugt von geometry(F). Best-Dateien sind Kernbeschreibungen, keine Tensorzertifikate.

## 3. Suche A: geometrisch eingebettete Vier-Keim-Stichprobe

Vier Achterkeime aus Satz 3, alle zulässigen Parameter in der Auswahlpopulation, alle sechs relativen Farbpermutationen, zufällige Projektivitäten unter vorgegebenem gemeinsamen Term. Je Körper und Modus 2.000 Ziehungen, fester Zufallsseed 7412026+q. Modus path, star, random_tree, two_pairs, triangle, cycle_bias, cycle_forced, pairs_forced. Bei cycle_forced bis zu 24 zusätzliche Versuche für den Ringschluss; bei pairs_forced analog für mindestens zwei geometrisch gemeinsame Tripel in jedem Paar. Fehlversuche werden nicht gelöscht, sondern gezählt. Bei two_pairs und triangle wird der jeweilige weitere Keim frei projektiv eingebettet. Volle Identifikation aller geometrisch gleichen Tripel, zusätzlich jede Variante, bei der ein gemeinsames Tripel ganz aufgespalten wird und ℓ=29 entsteht. Mehrere verschiedene Vorkommen mit gleicher Geometrie sind damit ausdrücklich zulässig.

Die vier Einsgewicht-Restriktionen liefern lokale Relationen; D_w wird aus ihren Rängen gemessen. Direkter Blockrangtest für ℓ≤29, D_w≤ℓ+6 und unabhängige Indikatorgewichte, sowohl für Indikatoren als auch für eine zufällige nichtverschwindende Füllung der weiteren Gewichtskoeffizienten je gemeinsamer Spalte. Die eigentliche Rangkonstruktion misst D, dim M, ε, Farbdirektheit, tatsächliche U-Kodimension und Q-Defekt neu; keine bloße Formelprüfung. Die zweite Gewichtsprobe kann D verändern. Stichprobencharakter: nicht alle relativen Projektivitäten, alle Teilidentifikationen oder alle Gewichtsfälle der allgemeinen vierfachen Überlappung sind in A durchlaufen. Insbesondere können andere Koeffizienten einen nicht mit Indikatoren vorgefilterten Fall verändern.

| Körper | Ziehungen | Varianten | D-Vorfilter | abhängige Indikatorgewichte | Blockrangtests | genau Zielgeometrie/Rangtests | Q-Defekt 1 | Q-Defekt 2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GF(4) | 16.000 | 29.988 | 212 | 96 | 232 | 153 | 86 | 67 |
| GF(5) | 16.000 | 28.363 | 179 | 32 | 294 | 179 | 107 | 72 |
| GF(7) | 16.000 | 21.687 | 119 | 5 | 228 | 135 | 100 | 35 |
| Summe | 48.000 | 80.038 | 510 | 133 | 754 | 467 | 293 | 174 |

Zielgeometrie in der Tabelle bedeutet die ersten sieben Rangtupelwerte (29,27,35,35,4,4,0). Die drei Felder haben 116,147,114 Indikatorvarianten (ℓ,D_w)=(29,35); die Rangtestzahlen zählen zusätzlich die zweite Koeffizientenprobe und sind nicht Isomorphieklassen. Closure_found: 1.487,904,282 von je 2.000 im erzwungenen Kreis. Double_found: 3.824,3.315,1.943 von je 4.000 Paar-Anheftungen im erzwungenen Doppelmodus. Keine Rangtests mit zulässigem Zielkern.

Das vollständige Klassenregister je Modus ist in final4.txt, final5.txt, final7.txt enthalten. Tupelreihenfolge sämtlicher Programme (außer der separat bezeichneten Kontrollausgabe):

`(ell,m,D_w,D_ist,dimM,eps,sigma_formal,3m-rankU,Qdef,P1,P2,P3,W,U,minRterm)`.

## 4. Suche B: zwei erfolgreiche M7-Paare, vollständiger relativer Lauf für feste Repräsentanten

Für jeden Körper zwei durch vollständige Blockränge als erfolgreich bestätigte M7-Paare ausgewählt (je ℓ=15,m=14,D=18,e=2,σ=0,Q-Defekt=0). Erstes Paar fixiert. Zweites Paar mit allen sechs Farbpermutationen und allen relativen Projektivitäten mit mindestens einem gemeinsamen gefärbten Tripel. Dafür alle 15×15 Ankerpaare und die q²(q−1) Projektivitäten, die ein Tripel punktweise fixieren. Deduplikation der **geordneten** zweiten Keimmengen. Alle anderen Parameterpaare werden in B nicht durchlaufen; es sind zwei feste M7-Paare pro Körper.

| Körper | Ankerfälle (= mögliche einzelne Identifikationen über deduplizierte Bilder) | verschiedene geordnete Paarbilder | genau eine geometrische Überschneidung | ≥2 geometrische Überschneidungen |
|---|---:|---:|---:|---:|
| GF(4) | 64.800 | 55.541 | 48.289 | 7.252 |
| GF(5) | 135.000 | 125.150 | 116.709 | 8.441 |
| GF(7) | 396.900 | 387.278 | 378.287 | 8.991 |
| Summe | 596.700 | 567.969 | 543.285 | 24.684 |

**Eine einzelne tatsächliche Identifikation:** Die lokalen Gewichtsräume beider M7-Paare enthalten kein Gewicht-1-Wort (je Paar 45 Rangtests nach Weglassen einer Spalte, null Rangabfälle). Daher können sich ihre lokalen Relationsräume nach genau einer Termidentifikation nicht schneiden; D_w=36 statt 35. Für alle 596.700 Wahlfälle gilt ℓ=29,m=26, σ_formal=−2 bei Fächerreinheit, also mindestens zwei Q-Fehlränge in der fächerreinen Lage. Keine einzelnen Blockrangtests für diese durch das lokale Kriterium erledigte Klasse.

**Volle Identifikation:** Für sämtliche Bilder mit ≥2 gemeinsamen Tripeln wird D_w direkt berechnet. Die einzigen Fälle D_w≤ℓ+6 haben abhängige Indikatorgewichte: GF(4) 12, GF(5) 4, GF(7) 1. Kein zusätzlicher Vier-Gewichte-Rangtest nötig innerhalb der Indikatorklasse. Beliebige Umskalierungen bei voller Mehrfachidentifikation werden in B nicht behauptet.

**Gemeinsamer Punkt, kein gemeinsamer Term:** Je Körper ein direkter Positivkontrollblock mit 3,4,2 gemeinsamen farbigen Punkten. Jeweils ℓ=30,m=28,D=36,e=4,σ=0,Q unabhängig, U-Rang 84. Das ist nur die Summe zweier M7-Verfahren (138/28=69/14), kein Gewinn. Bei einem bloßen gemeinsamen Punkt bleiben in dieser Konstruktion die beiden formalen rechten Träger getrennt.

Vollständige Überschneidungs- und D-Klassen in pairs4.txt, pairs5.txt, pairs7.txt.

## 5. Suche C: vollständige abstrakte Aufzählung bei höchstens einem tatsächlich gemeinsamen Term je Keimpaar

Zusätzlicher kombinatorischer Rangvorfilter, keine geometrische Realisierbarkeit vorausgesetzt. Ein geteilter Term wird durch die Menge der ihn tragenden Gewichte aus {0,1,2,3} beschrieben. Jeder Keim hat acht beschriftete Zellen des L8. Durchlaufen werden alle Teilmengen der 11 möglichen Mehrfachträger (sechs Zweier-, vier Dreier-, ein Viererträger), in denen jedes Keimpaar höchstens einmal gemeinsam vorkommt; mindestens drei Identifikationen nötig für ℓ≤29. Für jeden Keim alle injektiven Zuweisungen seiner gemeinsamen Termplätze auf die acht Zellen. Kompression nach den Signaturen vollständiger Fächer: an einer Farbe kann bei höchstens drei geteilten Termen nur ein ganzer Fächer (Grad 2 oder 3) vollständig geteilt sein. Die Anzahlen in der Ausgabe zählen alle beschrifteten Zuweisungen mit Multiplizität, keine geometrisch realisierbaren Isomorphieklassen.

Rangvorfilter: Jede der vier Gewichtsrestriktionsfamilien hat neun lokale Zeilen, insgesamt 36. Eine Zeile mit einem exklusiven Term kann in keiner lokalen Abhängigkeit vorkommen. Für die verbleibenden Zeilen wird je Farbe ein möglicher Rangverlust durch exakte Elimination über alle nichtverschwindenden Füllungen (nach Zeilen-/Spaltennormierung am Spannwald) maximiert. Die Summe der drei Maxima ist eine **obere Schranke** auf den gemeinsamen Rangverlust; die unabhängige Maximierung pro Farbe darf mehr Fälle zulassen als tatsächlich existieren. Zusätzliche Punktgleichheiten ohne Termgleichheit können keine Abhängigkeit zwischen Zeilen mit disjunkten Spaltenträgern schaffen. Der Test umfasst beliebige nichtverschwindende Gewichtsfaktoren, nicht nur Indikatorgewichte.

| ℓ | Anzahl Zusammenhangskomponenten des Term-Überlappungsgraphen | Muster | benötigter Verlust 36−(ℓ+6) | maximaler Verlust, alle drei Körper |
|---:|---:|---:|---:|---:|
| 26 | 1 | 1 | 4 | 1 |
| 27 | 1 | 10 | 3 | 1 |
| 28 | 1 | 27 | 2 | 1 |
| 29 | 1 | 29 | 1 | 0 |
| 29 | 2 | 4 | 1 | 1 |

71 Muster insgesamt. Nur die letzte Zeile lässt D_w≤ℓ+6 zu: ein Dreieck aus drei Keimen mit paarweise genau einem gemeinsamen Term am selben Grad-2-Fächer einer Farbe, vierter Keim isoliert. Pro Körper 12 Signaturen bzw. 96 beschriftete Zuweisungen erreichen die obere Schranke. Das sind keine 96 geometrischen Treffer. In diesem Fall D_w≥35. Beim geforderten D=35 müssen die vorgegebenen Gewichtseinschränkungen bereits den vollständigen lokalen Relationsraum erzeugen (Gleichheit der Ränge); es gibt keine zusätzlichen lokalen Relationen. Der rechte Quotient zerfällt dann nach den disjunkten Termträgerkomponenten. Der isolierte Pappus-Keim trägt U-Kodimension 1 bei. Dieser Wert wurde für **alle** 24,54,150 Kombinationen aus (t,v) und Farbpermutation im Programm exact29.py direkt gemessen. Gemeinsame geometrische Punkte ohne gemeinsame formale Terme ändern die Zerlegung nicht. Folglich kein σ_U=0 in dieser Restklasse.

Die vollständig gezählte Klasse mit höchstens einem tatsächlichen gemeinsamen Term pro Keimpaar ist damit im Modell der vier Keimgewichte und Fächerreinheit für ℓ≤29 ausgeschlossen. Dies ist eine Abdeckungsaussage zur Rechnung, keine globale Untergrenze für Tensorrang. Rohdaten: simple_patterns.txt (mit Signatur- und beschrifteten Zuweisungszahlen, Feldfüllungen und Maximalmustern).

## 6. Suche D: genau ℓ=29, einschließlich mehrfacher Überlappungen desselben Paars

Bei ℓ=29 werden genau drei der 32 Termvorkommen durch Identifikation eingespart. Daher lassen sich hier **alle** abstrakten Mehrfachträgermuster als Multimengen von Zweier-, Dreier- oder Vierergruppen mit Summe (|Gruppe|−1)=3 aufzählen. Wiederholte Gruppen sind erlaubt, Gruppenplätze beschriftet. Jeder Keim hat weiterhin höchstens drei gemeinsame Termvorkommen, derselbe Signaturtest wie in C gilt. Die vollständige Enumeration ergibt:

| maximaler tatsächlicher Paarschnitt | Komponenten | Muster | maximaler lokaler Rangverlust | Anzahl beschrifteter Zuweisungen mit möglichem Verlust 1 |
|---:|---:|---:|---:|---:|
| 1 | 1 | 29 | 0 | 0 |
| 1 | 2 | 4 | 1 | 96 |
| 2 | 2 | 42 | 1 | 19.584 |
| 3 | 3 | 6 | 1 | 10.368 |

81 Muster, gleiche Zahlen in allen drei Körpern. Keine verbundene Überlappungsstruktur erreicht D_w=35. In jeder möglichen Reststruktur mit einem isolierten Keim gilt das direkte Schlupfhindernis aus C. Für die übrigen Reststrukturen mit Komponenten 2+2 gibt es ein Paar mit zwei tatsächlichen Termidentifikationen und ein Paar mit einer Identifikation. Der Rangvorfilter bestätigt in **jeder** möglichen Signatur mit Paarschnitt 2 und Verlust 1, dass die beiden gemeinsamen Terme einen vollständigen Grad-2-Fächer derselben Farbe in beiden Keimen bilden. D_w=35 kann nur bei Verlust 1 erreicht werden, und D_ist=35 lässt keine zusätzlichen Fächerrelationen zu.

**Zusätzliche geometrische Rechnung für genau diese Doppelfächer (double_fan.py):** beide (t,v) vollständig, sechs relative Farbpermutationen, alle drei Fächerfarben, beide Ankerreihenfolgen. Die eindeutige Paarrahmen-Normierung aus R64 deckt alle relativen Projektivitäten mit diesem gemeinsamen Fächer ab. Genau zwei Terme tatsächlich identifiziert, alle übrigen geometrisch identischen Tripel bewusst getrennt geführt, auch bei geometrischer Übereinstimmung der beiden ganzen Keimmengen. Alle normierten relativen Verhältnisse r∈K* auf den beiden gemeinsamen Termen. Die ursprüngliche R64-Suche umfasste geometrischen Schnitt 2 und 3; hier kommt auch der wichtige Fall geometrischer Schnitt 8 hinzu.

| Körper | geometrischer Schnitt | D_w=17, direkte Rangtests | D_w=18, nur Vorfilter |
|---|---:|---:|---:|
| GF(4) | 2 | 12 | 24 |
| GF(4) | 3 | 24 | 48 |
| GF(4) | 8 | 12 | 24 |
| GF(5) | 2 | 108 | 324 |
| GF(5) | 3 | 108 | 324 |
| GF(5) | 8 | 27 | 81 |
| GF(7) | 2 | 1.200 | 6.000 |
| GF(7) | 3 | 600 | 3.000 |
| GF(7) | 8 | 75 | 375 |
| Summe | | 2.166 | 10.200 |

Alle 2.166 direkten Ränge D_w=17: ℓ=14, m=13, D_ist=17, e=ε=2, W-Rang 25, U-Rang 38, formaler Schlupf 0, Q-Defekt 1, minimale rechte Termdimension 2. Kein Q-unabhängiger Doppelfächer. Die zwei Komponenten 2+2 im Zielkern haben disjunkte formale Termträger; ihre lokalen erzeugten Relationen zerfallen nach Komponenten. Die Q-Abhängigkeit dieses Paares bleibt in der Summe bestehen, unabhängig von gemeinsamen geometrischen Punkten.

**Abdeckungsurteil D:** Genau ℓ=29 ist damit innerhalb des angesetzten Modells (vier unabhängige Gewichte, jedes mit einem Achterkeim als genauem Träger, alle 29 Terme von diesen Gewichten überdeckt, tatsächliches D=35, m=27) vollständig negativ. Der Ausschluss kombiniert die vollständige abstrakte Enumeration mit den direkt gemessenen isolierten Keimen und Doppelfächern. Die anderen Fälle ℓ<29 mit einem tatsächlichen Paarschnitt ≥2 und mehr als drei eingesparten Termvorkommen sind nicht vollständig aufgezählt; A und B liefern dort nur Teilabdeckung. Keine Aussage über andere Gewichtsträger, zusätzliche Nullgewichtsterme, größere Keime oder andere Kernfamilien.

## 7. Abbruch, Reproduktion, Status

Kein Treffer, kein neues Brent-Zertifikat. Die tatsächlich abgeschlossenen Rechenläufe dauerten zusammen deutlich weniger als 45 Minuten; kein 45-Minuten-Lauf wird behauptet. Ein kleiner Pilotlauf und ein anfänglich durch ein Werkzeugzeitlimit unterbrochener 10.000-Ziehungen-Lauf wurden durch die abgeschlossenen Läufe mit optimiertem Projektivitäten-Cache ersetzt. Ausschließlich abgeschlossene Läufe gehen in obige Zahlen ein. Die folgenden ungekürzten Ausgaben stammen aus diesen endgültigen Läufen; Zeitmessungen sind unverändert. Kein Claim über vollständige Suche im allgemeinen Vier-Keim-Raum.

Reproduktion: Python 3, NumPy 2.3.5, alle sechs Skripte in dasselbe Verzeichnis. Die drei best*.json-Kernbeschreibungen erzeugt search.py; check_best.py liest sie. Befehle:

```sh
for q in 4 5 7; do OPENBLAS_NUM_THREADS=1 python -u search.py "$q" 2000 > final$q.txt 2>&1; done
for q in 4 5 7; do OPENBLAS_NUM_THREADS=1 python -u pairs.py "$q" > pairs$q.txt 2>&1; done
OPENBLAS_NUM_THREADS=1 python -u simple_patterns.py > simple_patterns.txt 2>&1
OPENBLAS_NUM_THREADS=1 python -u exact29.py > exact29.txt 2>&1
for q in 4 5 7; do OPENBLAS_NUM_THREADS=1 python -u double_fan.py "$q" > double$q.txt 2>&1; done
OPENBLAS_NUM_THREADS=1 python -u check_best.py > check_best.txt 2>&1
```

**Messurteil:** Die vorgeschlagene Steigung 133/27 wird nicht erreicht. Die geometrische Zielzahl D=35 ist erreichbar, aber stets mit wenigstens einem fehlenden Rang im genau gezählten Zielmodell. Der offene numerische Bereich für einen weiter verdichteten Vier-Achterkeimkern ist ℓ<29 mit mindestens einer Mehrfachüberlappung eines Keimpaars; dafür liegt kein vollständiger Ausschluss vor.

## 8. Vollständiger ausgeführter Code

### search.py

```python
import numpy as np, itertools as it, collections as co, random, json, pathlib, sys, time, hashlib
OUT=pathlib.Path(__file__).parent
class Field:
 def __init__(self,q):
  self.q=q
  self.add=np.array([[a^b if q==4 else (a+b)%q for b in range(q)] for a in range(q)],dtype=np.uint8)
  def mul(a,b):
   if q!=4:return a*b%q
   c=0
   for j in range(2):
    if b>>j&1:c^=a<<j
   return c^7 if c&4 else c
  self.mul=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.uint8)
  self.neg=np.array([next(b for b in range(q) if self.add[a,b]==0) for a in range(q)])
  self.inv=np.array([0]+[next(b for b in range(q) if self.mul[a,b]==1) for a in range(1,q)])
 def sum(self,a,axis=0):
  return np.bitwise_xor.reduce(a,axis=axis) if self.q==4 else np.sum(a,axis=axis)%self.q
 def mat(self,a,b):return self.sum(self.mul[a[:,:,None],b[None,:,:]],1).astype(np.uint8)
 def rref(self,a):
  a=np.array(a,dtype=np.uint8,copy=True);p=[];r=0
  for j in range(a.shape[1]):
   if r==len(a):break
   hits=np.flatnonzero(a[r:,j]);
   if not len(hits):continue
   k=r+hits[0];a[[r,k]]=a[[k,r]];a[r]=self.mul[a[r],self.inv[a[r,j]]]
   fac=self.neg[a[:,j]].copy();fac[r]=0
   a=self.add[a,self.mul[fac[:,None],a[r][None,:]]];p.append(j);r+=1
  return a,p
 def rank(self,a):return len(self.rref(a)[1])
 def norm(self,v):
  v=np.asarray(v,dtype=np.uint8);return tuple(self.mul[v,self.inv[v[np.flatnonzero(v)[0]]]])
 def quotient(self,N):
  R,p=self.rref(N);free=[i for i in range(N.shape[1]) if i not in p];T=np.zeros((N.shape[1],len(free)),np.uint8);T[free]=np.eye(len(free),dtype=np.uint8);T[p]=self.neg[R[:len(p),free]];return T
 def kron(self,x,y):return self.mul[x[:,None],y[None,:]].ravel()
 def inverse(self,A):
  n=len(A);R,p=self.rref(np.concatenate([A,np.eye(n,dtype=np.uint8)],1));assert p==list(range(n));return R[:,n:]

def geometry(F):
 q=F.q;P=sorted({F.norm(v) for v in it.product(range(q),repeat=3) if any(v)});ix={v:i for i,v in enumerate(P)};p=np.array(P,np.uint8);V=np.array([v for v in it.product(range(q),repeat=3) if any(v)],np.uint8)
 seeds=[]
 for t,v in it.product(range(2,q),repeat=2):
  A=[(1,0,0),(0,0,1),(v,F.add[F.add[t,v],F.neg[1]],1)]
  B=[(0,1,0),(1,t,1),(F.mul[t,v],F.mul[t,v],1)]
  C=[(1,1,0),(0,t,1),(v,F.mul[t,v],1)]
  abc=[[ix[F.norm(x)] for x in L] for L in (A,B,C)]
  S=tuple(sorted((abc[0][i],abc[1][j],abc[2][(i+j)%3]) for i,j in it.product(range(3),repeat=2) if (i,j)!=(2,2)))
  assert all(len(set(e))==3 and F.rank(p[list(e)])==2 for e in S)
  seeds.append((t,v,S))
 return p,ix,V,seeds

def local(F,edges,weights):
 ell=len(edges);W=np.array(weights,np.uint8);N=[];D=0;memberships={}
 for i in range(3):
  for x in sorted({e[i] for e in edges}):
   ids=[j for j,e in enumerate(edges) if e[i]==x];memberships[i,x]=ids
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
  g=points[a];h=next(F.mul[points[b],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[points[b],s]])==tuple(points[c]));r,s=T[2*j:2*j+2];z=F.add[g,h];d=F.add[r,F.neg[s]]
  frames.append((g,h,r,s));Q.append(F.kron(g,r))
  for i,(x,y) in enumerate(((g,s),(h,r),(z,d))):colors[i].append(F.kron(x,y))
 Q=np.array(Q);colors=list(map(np.array,colors));allw=np.concatenate(colors);U=np.concatenate([Q,allw]);rk=[F.rank(x) for x in colors];rw=F.rank(allw);ru=F.rank(U);eps=(3*ell-rw)-(2*ell-m)
 Mconstraints=[];Dactual=0
 for (i,x),ids in mem.items():
  Y=np.array([T[2*j+1] if i==0 else F.neg[T[2*j]] if i==1 else F.add[T[2*j],F.neg[T[2*j+1]]] for j in ids]);Dactual+=len(ids)-F.rank(Y)
  for col in Y.T:
   a=np.zeros(ell,np.uint8);a[ids]=col;Mconstraints.append(a)
 eactual=ell-F.rank(np.array(Mconstraints));minrr=min(F.rank(T[2*j:2*j+2]) for j in range(ell))
 stats=(ell,m,D,Dactual,eactual,eps,3*m-rw-ell,3*m-ru,ell-(ru-rw),*rk,rw,ru,minrr)
 return stats,frames,T,Q,colors

def complete(F,stats,frames,Q,colors,filename):
 ell,m=stats[:2];basis=list(Q);selected=[]
 for i in range(3):
  for j,w in enumerate(colors[i]):
   if F.rank(np.array(basis+[w]))>len(basis):basis.append(w);selected.append((i,j))
 assert len(basis)==3*m
 B=np.array(basis);Binv=F.inverse(B);dual=Binv.T;coeff=[F.mat(c,Binv) for c in colors];assert all(not np.any(c[:,:ell]) for c in coeff)
 products=[]
 def append(u,v,w):products.append({'u':np.array(u).astype(str).tolist(),'v':np.array(v).astype(str).tolist(),'w':np.array(w).reshape(3,m).astype(str).tolist()})
 for j,(g,h,r,s) in enumerate(frames):append(np.stack([g,h],axis=1),np.stack([r,s]),dual[j])
 for k,(i,j) in enumerate(selected,ell):
  g,h,r,s=frames[j];x,y=((g,s),(h,r),(F.add[g,h],F.add[r,F.neg[s]]))[i];zeroX=np.zeros(3,np.uint8);zeroY=np.zeros(m,np.uint8)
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
 data={'format_version':1,'id':filename.stem,'n':3,'k':2,'m':m,'rank':len(products),'ring':'GF(4), 2=X, 3=X+1, X^2=X+1' if F.q==4 else f'GF({F.q})','origin':{'source':'search.py','method':'four overlapping Pappus seeds','created':'2026-12-12','created_by':'ChatGPT'},'products':products}
 assert len(products)==6*m-ell
 filename.write_text(json.dumps(data,indent=2)+'\n');verify(F,filename)

def verify(F,filename):
 d=json.loads(filename.read_text());m=d['m'];u=np.array([p['u'] for p in d['products']],np.uint8).reshape(-1,6);v=np.array([p['v'] for p in d['products']],np.uint8).reshape(-1,2*m);w=np.array([p['w'] for p in d['products']],np.uint8).reshape(-1,3*m);err=pairs=0
 for a in range(6):
  for b in range(2*m):
   got=F.sum(F.mul[F.mul[u[:,a],v[:,b]][:,None],w],0);want=np.zeros(3*m,np.uint8)
   if a%2==b//m:want[(a//2)*m+b%m]=1
   ne=np.count_nonzero(got!=want);err+=ne;pairs+=bool(ne)
 print('JSON',filename.name,'sha256',hashlib.sha256(filename.read_bytes()).hexdigest(),'pairs',12*m,'failed_pairs',pairs,'Brent',36*m*m,'errors',err,flush=True);assert err==0

class Sampler:
 def __init__(self,F):
  self.F=F;self.P,self.ix,self.V,self.seeds=geometry(F);self.q=F.q;self.cp=list(it.permutations(range(3)));self.n=len(self.P)
  self.lut=np.full(F.q**3,-1,int)
  for i,(a,b,c) in enumerate(self.P):self.lut[int(a)*F.q**2+int(b)*F.q+int(c)]=i
  self.frames={}; self.normal=[]
  for t,v,S in self.seeds:
   for cp in self.cp:
    E=np.array(S)[:,cp]
    for j,e in enumerate(E):
     A=self.frame(tuple(e));normalized=self.map_points(E,F.inverse(A));self.normal.append((t,v,cp,j,normalized))
  self.stabilizers=[]
  for v in self.V:
   if v[2]:
    A=np.eye(3,dtype=np.uint8);A[2]=v;self.stabilizers.append(A)
  # For each target triple the exact set of stabilizer maps on normalized points.
  self.maps={}; self.point_maps={}
  self.stabmaps=np.array([self.map_points(np.arange(self.n),A) for A in self.stabilizers])
 def frame(self,e):
  if e not in self.frames:
   F=self.F;g=self.P[e[0]];h=next(F.mul[self.P[e[1]],s] for s in range(1,self.q) if F.norm(F.add[g,F.mul[self.P[e[1]],s]])==tuple(self.P[e[2]]))
   k=next(v for v in np.eye(3,dtype=np.uint8) if F.rank(np.array([g,h,v]))==3);self.frames[e]=np.array([g,h,k])
  return self.frames[e]
 def map_points(self,E,A):
  F=self.F; z=F.mat(self.P[np.asarray(E).ravel()],A);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
  return self.lut[z[:,0].astype(int)*self.q**2+z[:,1].astype(int)*self.q+z[:,2]].reshape(np.asarray(E).shape)
 def target_map(self,e):
  if e not in self.maps:self.maps[e]=self.map_points(np.arange(self.n),self.frame(e))
  return self.maps[e]
 def attached(self,rng,e):
  _,_,_,_,E=rng.choice(self.normal);mp=rng.choice(self.stabmaps);return frozenset(map(tuple,self.target_map(e)[mp[E]].tolist()))
 def unattached(self,rng):
  # Random projectivity (uniform on GL by rejection), random family and color permutation.
  F=self.F;_,_,S=rng.choice(self.seeds);E=np.array(S)[:,rng.choice(self.cp)]
  while True:
   A=np.array(rng.choices(range(self.q),k=9),np.uint8).reshape(3,3)
   if F.rank(A)==3:break
  return frozenset(map(tuple,self.map_points(E,A).tolist()))

# Exact rank of the local membership matrices, cached by the set of column masks.
class Dcalc:
 def __init__(self,F):self.F=F;self.cache={0:0};self.bits=np.array([[int(bool(m&(1<<i))) for i in range(4)] for m in range(16)],np.uint8)
 def rank(self,mask):
  if mask not in self.cache:self.cache[mask]=self.F.rank(self.bits[[j for j in range(1,16) if mask>>j&1]])
  return self.cache[mask]
 def compute(self,edges,masks):
  fs={}
  for e,b in zip(edges,masks):
   for i,x in enumerate(e):fs[i,x]=fs.get((i,x),0)|(1<<b)
  return sum(self.rank(m) for m in fs.values())

def union(S,split=()):
 # split is a set of triples whose occurrences remain distinct.
 by={}
 for i,s in enumerate(S):
  for e in sorted(s):
   k=(e,i if e in split else -1);by[k]=by.get(k,0)|(1<<i)
 keys=sorted(by);return [k[0] for k in keys],[by[k] for k in keys]

def score(s):
 # closeness to requested exact ell=29,D=35,sigma=0; prefer genuine four-weight, pure cases
 l,m,d,da,e,ep,sig,cod,qd,*rest=s
 return (abs(l-29)+abs(d-35),abs(sig),qd,abs(e-4)+abs(ep-4)+abs(d-da),cod)

def search(q,ntrial):
 F=Field(q);S=Sampler(F);dc=Dcalc(F);rng=random.Random(7412026+q);counts=co.Counter();hist=co.Counter();rh=co.Counter();best={};checked=set();t0=time.monotonic()
 print('FIELD',q,'seeds',len(S.seeds),'normalized anchor options',len(S.normal),'stabilizers',len(S.stabilizers),'trials per mode',ntrial,flush=True)
 # Positive control: single seed and two disjoint formal copies (same geometry allowed).
 first=frozenset(S.seeds[0][2]);es,ms=union([first]);st,*_=block(F,S.P,es,[[1]*8]);print('CONTROL single',st,flush=True);assert st==(8,8,9,9,1,1,1,1,0,5,5,5,15,23,2)
 for mode in ('path','star','random_tree','two_pairs','triangle','cycle_bias','cycle_forced','pairs_forced'):
  for trial in range(ntrial):
   _,_,s=rng.choice(S.seeds);seeds=[frozenset(s)]
   # For cycle_bias attach via an edge containing a previously shared colored point when available.
   for j in range(1,4):
    if mode in ('two_pairs','pairs_forced') and j==2:seeds.append(S.unattached(rng));continue
    if mode=='triangle' and j==3:seeds.append(S.unattached(rng));continue
    par=(j-1 if mode in ('path','two_pairs','cycle_bias','cycle_forced','pairs_forced') else 0 if mode=='star' else rng.randrange(j))
    opts=sorted(seeds[par]);
    if mode in ('triangle','cycle_bias','cycle_forced') and j>=2:
     common=set().union(*(seeds[par]&s for k,s in enumerate(seeds) if k!=par))
     pts={(i,x) for e in common for i,x in enumerate(e)}
     pref=[e for e in opts if e not in common and any((i,x) in pts for i,x in enumerate(e))]
     if pref:opts=pref
    e=rng.choice(opts);new=S.attached(rng,e)
    if mode=='cycle_forced' and j==3:
     for _ in range(24):
      if new&seeds[0]:break
      new=S.attached(rng,rng.choice(opts))
     counts[mode,'closure_found' if new&seeds[0] else 'closure_missed']+=1
    if mode=='pairs_forced' and j in (1,3):
     for _ in range(24):
      if len(new&seeds[par])>=2:break
      new=S.attached(rng,rng.choice(opts))
     counts[mode,'double_found' if len(new&seeds[par])>=2 else 'double_missed']+=1
    seeds.append(new)
   counts[mode,'draws']+=1
   all_es,all_ms=union(seeds);overlaps=[sum(e in s for s in seeds) for e in all_es];shared=[e for e,b in zip(all_es,all_ms) if b.bit_count()>1]
   # Full identification, plus every choice of leaving one shared triple unmerged if it gives ell=29.
   variants=[(all_es,all_ms,'full')]
   for x in shared:
    if len(all_es)+sum(x in s for s in seeds)-1==29:
     ee,mm=union(seeds,[x]);variants.append((ee,mm,'split1'))
   for edges,masks,variant in variants:
    ell=len(edges);D=dc.compute(edges,masks);hist[mode,variant,ell,D]+=1;counts[mode,'variants']+=1
    if not (ell<=29 and D<=ell+6):continue
    counts[mode,'prefilter']+=1
    key=tuple(zip(edges,masks))
    if key in checked:counts[mode,'duplicate']+=1;continue
    checked.add(key)
    weights=dc.bits[masks].T.copy();
    if F.rank(weights)!=4:counts[mode,'dependent_weights']+=1;continue
    # Indicators + one independent random nonzero coefficient at each shared membership.
    # The second trial is only made for all-ones candidates passing the D prefilter.
    for wmode in ('ones','random_shared'):
     W=weights.copy()
     if wmode=='random_shared':
      for j,b in enumerate(masks):
       if b.bit_count()>1:
        inds=[i for i in range(4) if b>>i&1]
        for i in inds[1:]:W[i,j]=rng.randrange(1,q)
     st,fr,T,Q,colors=block(F,S.P,edges,W);rh[mode,wmode,st]+=1;counts[mode,'rank_calls']+=1
     if st[4]==4 and st[-1]==2 and st[0]==29 and st[2]==35 and st[3]==35:
      k='exact_geometry'
     else:k='other'
     if k not in best or score(st)<score(best[k]['stats']):
      best[k]={'stats':st,'edges':edges,'weights':W.tolist(),'seeds':[sorted(s) for s in seeds],'mode':mode,'wmode':wmode}
      print('BEST',k,json.dumps(best[k]),flush=True)
     l,m,d,da,e,ep,sig,cod,qd,p1,p2,p3,rw,ru,minrr=st
     if e==ep==4 and sig==cod==qd==0 and d==da==l+6 and p1+p2+p3==rw and 3*l-rw==da and minrr==2:
      print('HIT',json.dumps({'stats':st,'edges':edges,'weights':W.tolist(),'seeds':[sorted(s) for s in seeds],'mode':mode,'wmode':wmode}),flush=True);complete(F,st,fr,Q,colors,OUT/f'3x2x{m}-r{6*m-l}-gf{q}-pappus4.json')
   if (trial+1)%max(1,ntrial//2)==0:print('PROGRESS',mode,trial+1,'seconds',round(time.monotonic()-t0,3),flush=True)
  print('MODE_DONE',mode,sorted((k[1],v) for k,v in counts.items() if k[0]==mode),flush=True)
 print('COUNTS',sorted(counts.items()),flush=True)
 for k,v in sorted(hist.items()):print('DCLASS',k,v)
 for k,v in sorted(rh.items()):print('RCLASS',k,v)
 print('BEST_FINAL',json.dumps(best),flush=True);print('SECONDS',round(time.monotonic()-t0,3),flush=True)
 (OUT/f'best{q}.json').write_text(json.dumps(best,indent=2)+'\n')
if __name__=='__main__':search(int(sys.argv[1]),int(sys.argv[2]))
```

### pairs.py

```python
from search import *

def find_pair(F,S,rng):
 for attempts in range(1,10001):
  _,_,s=rng.choice(S.seeds);a=frozenset(s);b=S.attached(rng,rng.choice(sorted(a)))
  if len(a&b)!=1:continue
  es,ms=union([a,b]);W=np.array([[int(bool(m&(1<<i))) for m in ms] for i in range(2)],np.uint8)
  st,*_=block(F,S.P,es,W)
  if st==(15,14,18,18,2,2,0,0,0,9,9,9,27,42,2):return a,b,attempts,st
 raise RuntimeError('no pair')

def main(q):
 t0=time.monotonic();F=Field(q);S=Sampler(F);dc=Dcalc(F);rng=random.Random(141412+q)
 a,b,tries,st=find_pair(F,S,rng);c,d,tries2,st2=find_pair(F,S,rng);A=sorted(a|b);B=sorted(c|d);n=S.n
 code=lambda e:e[0]*n*n+e[1]*n+e[2]
 decode=lambda k:(int(k)//(n*n),int(k)//n%n,int(k)%n)
 print('FIELD',q,'M7_PAIR_1',tries,st,sorted(a),sorted(b),flush=True);print('M7_PAIR_2',tries2,st2,sorted(c),sorted(d),flush=True)
 # Test disjoint right supports, with exactly the original geometry: overlapping points don't add relations.
 # Find a pair image with common colored point but no common triple.
 C=np.array(sorted(c));D=np.array(sorted(d));AA=set(A);pointsA={(i,x) for e in A for i,x in enumerate(e)}
 for attempt in range(1,1001):
  M=np.array(rng.choices(range(q),k=9),np.uint8).reshape(3,3)
  if F.rank(M)!=3:continue
  cc=frozenset(map(tuple,S.map_points(C,M).tolist()));dd=frozenset(map(tuple,S.map_points(D,M).tolist()))
  if AA&(cc|dd):continue
  commonpts=pointsA&{(i,x) for e in cc|dd for i,x in enumerate(e)}
  if not commonpts:continue
  ee,mm=union([a,b,cc,dd]);st0,*_=block(F,S.P,ee,dc.bits[mm].T);print('POINT_ONLY_CONTROL',len(commonpts),st0,flush=True);assert st0==(30,28,36,36,4,4,0,0,0,18,18,18,54,84,2);break
 else:raise RuntimeError('point only control not found')
 # Exhaustive relative projectivities with a matched triple. Each image represented by ordered pair of sorted edge lists.
 rows=[];anchor_count=0
 for cp in S.cp:
  cc=C[:,cp];dd=D[:,cp];bb=sorted(set(map(tuple,cc.tolist()))|set(map(tuple,dd.tolist())))
  for anchor in bb:
   inv=F.inverse(S.frame(anchor));E=S.map_points(np.concatenate([cc,dd]),inv)
   norms=S.stabmaps[:,E]
   for target in A:
    Z=S.target_map(target)[norms];cs=Z[:,:,0]*n*n+Z[:,:,1]*n+Z[:,:,2];cs[:,:8].sort(1);cs[:,8:].sort(1);rows.append(cs.astype(np.int32));anchor_count+=len(cs)
 imgs=np.unique(np.concatenate(rows),axis=0);del rows
 acodes=np.array([code(e) for e in A]);table=np.zeros(n**3,bool);table[acodes]=True
 # Every ordered pair image has exactly one duplicate inside its 16 columns.
 # Count distinct common edges rather than occurrences.
 count=np.zeros(len(imgs),int)
 for i in range(16):
  count+=table[imgs[:,i]] & (np.all(imgs[:,:i]!=imgs[:,i,None],axis=1) if i else True)
 print('ANCHOR_COUNT',anchor_count,'DISTINCT_ORDERED_IMAGES',len(imgs),'CROSS_OVERLAP',sorted(co.Counter(count).items()),flush=True);assert np.all(count>=1)
 # Test exactly-one identification for ALL relative images by testing the local restriction matrices
 # of both fixed M7 pairs for presence of weight-one vectors. Color changes/projectivity permute fans.
 # If none exists, local spans of the two pairs have trivial intersection after identifying just one term.
 for label,pair in [('A',[a,b]),('B',[c,d])]:
  ee,mm=union(pair);W=np.array([[int(bool(m&(1<<i))) for m in mm] for i in range(2)],np.uint8);_,D0,mem=local(F,ee,W)
  ntests=0;bad=0
  for ids in mem.values():
   X=W[:,ids];rr=F.rank(X)
   for j in range(len(ids)):
    ntests+=1;bad+=F.rank(np.delete(X,j,1))<rr
  print('LOCAL_SINGLETON_TEST',label,'D',D0,'tests',ntests,'bad',bad,flush=True);assert D0==18 and bad==0
 # Number of choices of one actual term identification across the pairs, regardless of other geometric coincidences.
 print('SINGLE_IDENTIFICATION_ALL',int(count.sum()),'ell',29,'D',36,'m',26,'formal_sigma',-2,'Qdef_lower_bound',2,flush=True)
 # Full identification: all distinct geometrically shared edges are identified, for every image.
 # With cross overlap 1 the previous exact local rank check covers D; all overlap>=2 tested here.
 hist=co.Counter();rh=co.Counter();best=None;tests=0
 for row,k in zip(imgs,count):
  if k==1:continue
  cc=frozenset(decode(x) for x in row[:8]);dd=frozenset(decode(x) for x in row[8:]);ee,mm=union([a,b,cc,dd]);l=len(ee);assert l==30-k
  D0=dc.compute(ee,mm);hist[k,l,D0]+=1
  if D0>l+6:continue
  W=dc.bits[mm].T.copy()
  if F.rank(W)!=4:rh[k,l,D0,'dependent']+=1;continue
  # indicators, actual quotient. No random ratios in this exhaustive image class.
  st,fr,T,Q,colors=block(F,S.P,ee,W);rh[k,l,D0,st]+=1;tests+=1
  if best is None or score(st)<score(best['stats']):best={'stats':st,'edges':ee,'weights':W.tolist(),'seeds':[sorted(x) for x in [a,b,cc,dd]]}
  l,m,d0,da,e,ep,sig,cod,qd,p1,p2,p3,rw,ru,minrr=st
  if e==ep==4 and sig==cod==qd==0 and d0==da==l+6 and p1+p2+p3==rw and 3*l-rw==da and minrr==2:
   print('HIT',json.dumps({'stats':st,'edges':ee,'weights':W.tolist(),'seeds':[sorted(x) for x in [a,b,cc,dd]]}),flush=True);complete(F,st,fr,Q,colors,OUT/f'3x2x{m}-r{6*m-l}-gf{q}-pairs.json')
 for k,v in sorted(hist.items()):print('DCLASS',k,v)
 for k,v in sorted(rh.items(),key=str):print('RCLASS',k,v)
 print('RANK_TESTS',tests,'BEST',json.dumps(best),flush=True);print('SECONDS',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
```

### simple_patterns.py

```python
"""Exhaustive abstract support patterns with any two keim weights sharing <=1 actual term.
All geometric realizations are included in this overapproximation. No geometry inferred.
"""
from search import Field
import itertools as it, collections as co, functools as ft, math, sys, time, numpy as np
L=[(i,j,(i+j)%3) for i in range(3) for j in range(3) if (i,j)!=(2,2)]
GROUPS=[s for k in range(2,5) for s in it.combinations(range(4),k)]

def hypergraphs():
 for z in range(1<<len(GROUPS)):
  H=[g for j,g in enumerate(GROUPS) if z>>j&1];pairs=[p for g in H for p in it.combinations(g,2)]
  if len(set(pairs))!=len(pairs):continue
  merges=sum(len(g)-1 for g in H)
  if merges<3:continue
  yield H,merges

def components(H):
 cc=[{i} for i in range(4)]
 for g in H:
  u=set(g);hit=[x for x in cc if x&u];cc=[x for x in cc if not x&u]+[set.union(u,*hit)]
 return len(cc)

@ft.lru_cache(None)
def signatures(s):
 c=co.Counter()
 for seq in it.permutations(range(8),s):
  sig=[]
  for color in range(3):
   f=[tuple(i for i,e in enumerate(seq) if L[e][color]==x) for x in range(3)]
   full=[z for x,z in enumerate(f) if len(z)==sum(e[color]==x for e in L)]
   assert len(full)<=1
   sig.append(full[0] if full else ())
  c[tuple(sig)]+=1
 return c

def canonical(rows):
 # Delete forced-zero rows from any dependency. Repeat until fixed.
 rows=list(rows)
 while rows:
  counts=co.Counter(j for r in rows for j in r);keep=[r for r in rows if all(counts[j]>1 for j in r)]
  if len(keep)==len(rows):break
  rows=keep
 if not rows:return ()
 cols=sorted(set().union(*map(set,rows)));ix={j:i for i,j in enumerate(cols)}
 return tuple(sorted(tuple(ix[j] for j in r) for r in rows))

class MaxDef:
 def __init__(self,q):self.F=Field(q);self.q=q;self.calls=0;self.cache={():0};self.assignments=0
 def get(self,rows):
  key=canonical(rows)
  if key in self.cache:return self.cache[key]
  self.calls+=1;R=len(key);C=1+max(max(r) for r in key);A=np.zeros((R,C),np.uint8);par=list(range(R+C))
  def find(i):
   while par[i]!=i:i=par[i]
   return i
  free=[]
  for i,r in enumerate(key):
   for j in r:
    A[i,j]=1;a,b=find(i),find(R+j)
    if a==b:free.append((i,j))
    else:par[a]=b
  # Every nonzero filling can be row/column normalized to ones on the chosen forest.
  best=0
  for values in it.product(range(1,self.q),repeat=len(free)):
   for (i,j),v in zip(free,values):A[i,j]=v
   self.assignments+=1;best=max(best,R-self.F.rank(A))
  self.cache[key]=best;return best

def main():
 t0=time.monotonic();qs=[4,5,7];md={q:MaxDef(q) for q in qs};agg=co.Counter();eligible=co.Counter();nh=co.Counter();maxima={};hcount=0
 for H,g in hypergraphs():
  hcount+=1;ell=32-g;cc=components(H);required=36-(ell+6);nh[ell,cc]+=1
  inc=[[j for j,h in enumerate(H) if i in h] for i in range(4)];sigsets=[list(signatures(len(ii)).items()) for ii in inc];local=co.Counter()
  for vals in it.product(*sigsets):
   sigs=[x[0] for x in vals];mult=math.prod(x[1] for x in vals)
   masks=[[] for _ in range(3)]
   for i,ss in enumerate(sigs):
    for c,fan in enumerate(ss):
     if fan:masks[c].append(tuple(inc[i][j] for j in fan))
   for q in qs:
    # Independent optimization per color gives an upper bound even when coefficients must agree across colors.
    loss=sum(md[q].get(rows) for rows in masks);agg[q,ell,cc,loss,'signatures']+=1;agg[q,ell,cc,loss,'assignments']+=mult;local[q,loss]+=mult
    if loss>=required:eligible[q,ell,cc,'signatures']+=1;eligible[q,ell,cc,'assignments']+=mult
    key=(q,ell,cc)
    if key not in maxima or loss>maxima[key][0]:maxima[key]=(loss,H,sigs)
  print('HYPERGRAPH',H,'ell',ell,'components',cc,'required_loss',required,'signatures',math.prod(len(x) for x in sigsets),'assignments',math.prod(sum(v for _,v in x) for x in sigsets),'max_loss_by_q',[(q,max(loss for (qq,loss) in local if qq==q)) for q in qs],flush=True)
 print('HYPERGRAPH_COUNTS',hcount,sorted(nh.items()))
 for k,v in sorted(agg.items()):print('CLASS',k,v)
 for k,v in sorted(eligible.items()):print('ELIGIBLE_BOUND',k,v)
 for k,v in sorted(maxima.items()):print('MAX',k,v)
 for q in qs:print('MATRIX_CACHE',q,'patterns',md[q].calls,'nonzero_fillings',md[q].assignments)
 print('SECONDS',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':main()
```

### exact29.py

```python
"""Abstract exact ell=29 patterns, allowing repeated overlap pairs.
Group slots are labeled (repeated group types are not divided by factorials).
Uses the same overapproximation as simple_patterns.py.
"""
from simple_patterns import *
from search import geometry, block

def graphs29():
 for n in range(1,4):
  for H in it.combinations_with_replacement(GROUPS,n):
   if sum(len(g)-1 for g in H)==3:yield H

def main():
 t0=time.monotonic();qs=[4,5,7];md={q:MaxDef(q) for q in qs};agg=co.Counter();witness={};hh=co.Counter()
 # All isolated seed shapes and color permutations measured directly.
 for q in qs:
  F=Field(q);P,ix,V,seeds=geometry(F);r=co.Counter()
  for t,v,S in seeds:
   for cp in it.permutations(range(3)):
    E=np.array(S)[:,cp].tolist();st,*_=block(F,P,E,[[1]*8]);r[st]+=1
  print('SINGLE_SEED_CONTROLS',q,sorted(r.items()),flush=True);assert list(r)==[(8,8,9,9,1,1,1,1,0,5,5,5,15,23,2)]
 for H in graphs29():
  pc=co.Counter(p for g in H for p in it.combinations(g,2));ov=max(pc.values());cc=components(H);hh[ov,cc]+=1
  inc=[[j for j,h in enumerate(H) if i in h] for i in range(4)];sigsets=[list(signatures(len(ii)).items()) for ii in inc]
  local=co.Counter()
  for vals in it.product(*sigsets):
   sigs=[x[0] for x in vals];mult=math.prod(x[1] for x in vals);masks=[[] for _ in range(3)]
   for i,ss in enumerate(sigs):
    for c,fan in enumerate(ss):
     if fan:masks[c].append(tuple(inc[i][j] for j in fan))
   for q in qs:
    loss=sum(md[q].get(rows) for rows in masks);agg[q,ov,cc,loss,'signatures']+=1;agg[q,ov,cc,loss,'assignments']+=mult;local[q,loss]+=mult
    if loss>=1:
     # Check that every connected eligible pattern with repeated pair has
     # a degree-2 full fan in both members of the repeated pair at one color.
     repeated=[p for p,n in pc.items() if n==2]
     matching=any(any(sigs[i][c] and sigs[j][c] and tuple(inc[i][h] for h in sigs[i][c])==tuple(inc[j][h] for h in sigs[j][c]) and len(sigs[i][c])==2 for c in range(3)) for i,j in repeated)
     # Stronger: whenever exactly two shared actual terms are present in a pair
     # and local rank can fall, the loss must come from this same fan.
     if ov==2:assert matching
     if ov==1:assert cc==2
     if ov==3:assert cc==3
     witness[q,ov,cc]=max(loss,witness.get((q,ov,cc),0))
  print('HYPERGRAPH',H,'max_pair_overlap',ov,'components',cc,'max_loss',[(q,max(loss for (qq,loss) in local if qq==q)) for q in qs],flush=True)
 print('HYPERGRAPH_COUNTS',sorted(hh.items()))
 for k,v in sorted(agg.items()):print('CLASS',k,v)
 print('ELIGIBLE_SIGNATURE_CHECKS',sorted(witness.items()))
 print('SECONDS',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':main()
```

### double_fan.py

```python
"""Exhaustive two-actual-term identification with a full degree-2 fan on both sides.
All geometric intersection sizes included, other coincident triples kept distinct.
"""
from search import *

def pairframe(F,P,e,f):
 # Adapted from search64_fast.py in the repository's chatgpt-pappus-m7-r64.md.
 g=P[e[0]];h=next(F.mul[P[e[1]],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[P[e[1]],s]])==tuple(P[e[2]]))
 for x in f:
  B=np.stack([g,h,P[x]],1)
  if F.rank(B)==3:break
 else:raise ValueError('same line')
 inv=F.inverse(B);coords=F.mat(P[list(f)],inv.T)
 for a in coords:
  if a[2] and (a[0] or a[1]):scale=F.mul[a[2],F.inv[a[0] or a[1]]];break
 else:raise ValueError('no mixed point')
 B[:,2]=F.mul[B[:,2],scale];inv[2]=F.mul[inv[2],F.inv[scale]]
 key=tuple(F.norm(a) for a in F.mat(P[list(f)],inv.T));return key,B,inv

def fan(S,i):
 c=co.Counter(e[i] for e in S);p=[x for x,v in c.items() if v==2];assert len(p)==1;return tuple(sorted(e for e in S if e[i]==p[0]))

def main(q):
 t0=time.monotonic();F=Field(q);S=Sampler(F);P=S.P;index=co.defaultdict(set);n=0
 for t,v,A in S.seeds:
  for cp in S.cp:
   E=tuple(tuple(e[i] for i in cp) for e in A)
   for i in range(3):
    for a,b in it.permutations(fan(E,i)):
     key,B,inv=pairframe(F,P,a,b);norm=tuple(sorted(map(tuple,S.map_points(np.array(E),inv.T).tolist())));index[i,key].add(norm);n+=1
 print('FIELD',q,'source_fan_orderings',n,'distinct_normalized_images',sum(map(len,index.values())),flush=True)
 hist=co.Counter();counts=co.Counter()
 for t,v,A in S.seeds:
  a=set(A);tested=set();h=co.Counter()
  for i in range(3):
   x,y=fan(A,i);key,B,inv=pairframe(F,P,x,y);shared={x,y};perm=S.map_points(np.arange(S.n),B.T)
   for norm in sorted(index[i,key]):
    b=set(tuple(perm[j] for j in e) for e in norm);assert set(fan(b,i))==shared
    tag=(tuple(sorted(b)),tuple(sorted(shared)))
    if tag in tested:continue
    tested.add(tag);ov=len(a&b);es=sorted(a|b)+sorted((a&b)-shared)
    W=[[int(e in a) for e in es[:len(a|b)]]+[0]*(ov-2),[int(e in b and (e not in a or e in shared)) for e in es[:len(a|b)]]+[1]*(ov-2)]
    # Any weight pattern on a pair with exactly two shared terms normalizes to a
    # single ratio. Rank drops from 18 to 17 iff the ratio is one (same fan).
    for ratio in range(1,q):
     WW=np.array(W,np.uint8);WW[1,es.index(y)]=ratio
     _,dd,_=local(F,es,WW);counts[ov,dd]+=1
     if dd!=17:continue
     st,*_=block(F,P,es,WW);h[ov,st]+=1;hist[ov,st]+=1
     if st[8]==0:print('Q_INDEPENDENT',t,v,i,ov,st,es,WW.tolist(),flush=True)
  print('SEED',t,v,'cases',len(tested),'RANKS',sorted(h.items()),flush=True)
 print('DCOUNTS',sorted(counts.items()));print('RANK_COUNTS',sorted(hist.items()));print('SECONDS',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
```

### check_best.py

```python
from search import *

# Independent scalar elimination for the final rank check.
def rank_scalar(q,rows):
 def add(a,b):return a^b if q==4 else (a+b)%q
 def neg(a):return a if q==4 else (-a)%q
 def mul(a,b):
  if q!=4:return a*b%q
  c=0
  while b:
   if b&1:c^=a
   b>>=1;a<<=1
   if a&4:a^=7
  return c
 bas={}
 for row in rows:
  v=list(map(int,row))
  for i,b in sorted(bas.items()):
   if v[i]:v=[add(x,mul(neg(v[i]),y)) for x,y in zip(v,b)]
  if not any(v):continue
  i=next(i for i,x in enumerate(v) if x);inv=next(x for x in range(1,q) if mul(v[i],x)==1);bas[i]=[mul(inv,x) for x in v]
 return len(bas)

def main(q):
 F=Field(q);P,*_=geometry(F);b=json.loads((OUT/f'best{q}.json').read_text())['exact_geometry'];edges=b['edges'];W=np.array(b['weights'],np.uint8);st,fr,T,Q,colors=block(F,P,edges,W)
 N,D,_=local(F,edges,W);allw=np.concatenate(colors);U=np.concatenate([allw,Q]);assert not np.any(F.mat(N,T))
 checks=(rank_scalar(q,N),rank_scalar(q,T),*(rank_scalar(q,c) for c in colors),rank_scalar(q,allw),rank_scalar(q,U));print('INDEPENDENT_RANKS',q,checks,'N,T,P1,P2,P3,W,U',flush=True);assert checks==(31,27,*st[9:14])
 # A nonzero Q projection of a relation among the displayed 3ell+ell rows.
 K=F.quotient(U.T);j=next(j for j in range(K.shape[1]) if np.any(K[3*len(Q):,j]));rel=K[:,j];assert not np.any(F.mat(rel[None,:],U));print('Q_RELATION',q,'W_coeffs',rel[:3*len(Q)].tolist(),'Q_coeffs',rel[3*len(Q):].tolist(),flush=True)
 # Exhaustive coefficient ratios on this particular fixed geometry; first
 # membership normalized to 1 at each term, no quotient by row scalings.
 choices=[]
 for j in range(len(edges)):
  ids=np.flatnonzero(W[:,j]);W[ids,j]=1;choices.extend((i,j) for i in ids[1:])
 assert len(choices)==3;hist=co.Counter()
 for vs in it.product(range(1,q),repeat=len(choices)):
  WW=W.copy()
  for (i,j),v in zip(choices,vs):WW[i,j]=v
  _,dd,_=local(F,edges,WW)
  if dd!=35:hist[dd,'not_target']+=1;continue
  st2,*_=block(F,P,edges,WW);hist[dd,st2]+=1;assert st2[8]>0
 print('ALL_FIXED_GEOMETRY_RATIOS',q,'choices',len(choices),'tests',(q-1)**len(choices),'classes',sorted(hist.items(),key=str),flush=True)
if __name__=='__main__':
 for q in (4,5,7):main(q)
```

## 9. Unveränderte Rohausgaben der endgültigen Läufe

### final4.txt

```text
FIELD 4 seeds 4 normalized anchor options 192 stabilizers 48 trials per mode 2000
CONTROL single (8, 8, 9, 9, 1, 1, 1, 1, 0, 5, 5, 5, 15, 23, 2)
BEST exact_geometry {"stats": [29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2], "edges": [[0, 1, 3], [0, 12, 9], [0, 18, 19], [4, 1, 3], [4, 5, 12], [4, 9, 15], [5, 1, 9], [5, 12, 19], [5, 18, 3], [11, 1, 15], [11, 5, 3], [13, 1, 9], [13, 3, 19], [13, 18, 12], [14, 1, 18], [14, 5, 19], [14, 9, 20], [15, 1, 19], [15, 9, 18], [15, 18, 9], [16, 1, 20], [16, 5, 18], [16, 9, 19], [20, 1, 12], [20, 1, 12], [20, 3, 9], [20, 5, 15], [20, 9, 3], [20, 18, 19]], "weights": [[1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1], [0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0]], "seeds": [[[0, 1, 3], [0, 12, 9], [0, 18, 19], [5, 1, 9], [5, 12, 19], [5, 18, 3], [15, 1, 19], [15, 18, 9]], [[14, 1, 18], [14, 5, 19], [14, 9, 20], [15, 1, 19], [15, 9, 18], [16, 1, 20], [16, 5, 18], [16, 9, 19]], [[13, 1, 9], [13, 3, 19], [13, 18, 12], [15, 1, 19], [15, 18, 9], [20, 1, 12], [20, 3, 9], [20, 18, 19]], [[4, 1, 3], [4, 5, 12], [4, 9, 15], [11, 1, 15], [11, 5, 3], [20, 1, 12], [20, 5, 15], [20, 9, 3]]], "mode": "path", "wmode": "ones"}
BEST exact_geometry {"stats": [29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2], "edges": [[0, 1, 3], [0, 12, 9], [0, 18, 19], [4, 3, 1], [4, 6, 11], [4, 10, 7], [4, 14, 19], [4, 14, 19], [4, 17, 16], [5, 1, 9], [5, 12, 19], [5, 18, 3], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7], [13, 1, 9], [13, 3, 19], [13, 14, 16], [13, 18, 12], [15, 1, 19], [15, 18, 9], [18, 3, 16], [18, 14, 1], [18, 17, 19], [20, 1, 12], [20, 3, 9], [20, 18, 19]], "weights": [[1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1], [0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 3], [0, 12, 9], [0, 18, 19], [5, 1, 9], [5, 12, 19], [5, 18, 3], [15, 1, 19], [15, 18, 9]], [[13, 1, 9], [13, 3, 19], [13, 18, 12], [15, 1, 19], [15, 18, 9], [20, 1, 12], [20, 3, 9], [20, 18, 19]], [[4, 3, 1], [4, 14, 19], [4, 17, 16], [13, 3, 19], [13, 14, 16], [18, 3, 16], [18, 14, 1], [18, 17, 19]], [[4, 6, 11], [4, 10, 7], [4, 14, 19], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7]]], "mode": "path", "wmode": "ones"}
BEST other {"stats": [29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1], "edges": [[0, 1, 3], [0, 12, 9], [0, 18, 19], [4, 3, 1], [4, 6, 11], [4, 10, 7], [4, 14, 19], [4, 17, 16], [5, 1, 9], [5, 12, 19], [5, 18, 3], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7], [13, 1, 9], [13, 3, 19], [13, 3, 19], [13, 14, 16], [13, 18, 12], [15, 1, 19], [15, 18, 9], [18, 3, 16], [18, 14, 1], [18, 17, 19], [20, 1, 12], [20, 3, 9], [20, 18, 19]], "weights": [[1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 2, 1, 0, 0, 0, 1, 1, 1], [0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 3], [0, 12, 9], [0, 18, 19], [5, 1, 9], [5, 12, 19], [5, 18, 3], [15, 1, 19], [15, 18, 9]], [[13, 1, 9], [13, 3, 19], [13, 18, 12], [15, 1, 19], [15, 18, 9], [20, 1, 12], [20, 3, 9], [20, 18, 19]], [[4, 3, 1], [4, 14, 19], [4, 17, 16], [13, 3, 19], [13, 14, 16], [18, 3, 16], [18, 14, 1], [18, 17, 19]], [[4, 6, 11], [4, 10, 7], [4, 14, 19], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7]]], "mode": "path", "wmode": "random_shared"}
PROGRESS path 1000 seconds 0.445
PROGRESS path 2000 seconds 0.787
MODE_DONE path [('dependent_weights', 3), ('draws', 2000), ('prefilter', 9), ('rank_calls', 12), ('variants', 3630)]
PROGRESS star 1000 seconds 1.207
PROGRESS star 2000 seconds 1.554
MODE_DONE star [('dependent_weights', 6), ('draws', 2000), ('prefilter', 15), ('rank_calls', 18), ('variants', 3719)]
PROGRESS random_tree 1000 seconds 2.111
PROGRESS random_tree 2000 seconds 2.411
MODE_DONE random_tree [('dependent_weights', 7), ('draws', 2000), ('prefilter', 17), ('rank_calls', 20), ('variants', 3549)]
PROGRESS two_pairs 1000 seconds 3.098
PROGRESS two_pairs 2000 seconds 4.317
MODE_DONE two_pairs [('dependent_weights', 5), ('draws', 2000), ('prefilter', 27), ('rank_calls', 44), ('variants', 2553)]
PROGRESS triangle 1000 seconds 4.675
PROGRESS triangle 2000 seconds 5.703
MODE_DONE triangle [('dependent_weights', 8), ('draws', 2000), ('prefilter', 23), ('rank_calls', 30), ('variants', 2649)]
PROGRESS cycle_bias 1000 seconds 6.028
PROGRESS cycle_bias 2000 seconds 6.415
MODE_DONE cycle_bias [('dependent_weights', 7), ('draws', 2000), ('prefilter', 14), ('rank_calls', 14), ('variants', 3849)]
PROGRESS cycle_forced 1000 seconds 6.69
PROGRESS cycle_forced 2000 seconds 7.051
MODE_DONE cycle_forced [('closure_found', 1487), ('closure_missed', 513), ('dependent_weights', 7), ('draws', 2000), ('prefilter', 10), ('rank_calls', 6), ('variants', 5408)]
PROGRESS pairs_forced 1000 seconds 9.482
PROGRESS pairs_forced 2000 seconds 10.555
MODE_DONE pairs_forced [('dependent_weights', 53), ('double_found', 3824), ('double_missed', 176), ('draws', 2000), ('prefilter', 97), ('rank_calls', 88), ('variants', 4631)]
COUNTS [(('cycle_bias', 'dependent_weights'), 7), (('cycle_bias', 'draws'), 2000), (('cycle_bias', 'prefilter'), 14), (('cycle_bias', 'rank_calls'), 14), (('cycle_bias', 'variants'), 3849), (('cycle_forced', 'closure_found'), 1487), (('cycle_forced', 'closure_missed'), 513), (('cycle_forced', 'dependent_weights'), 7), (('cycle_forced', 'draws'), 2000), (('cycle_forced', 'prefilter'), 10), (('cycle_forced', 'rank_calls'), 6), (('cycle_forced', 'variants'), 5408), (('pairs_forced', 'dependent_weights'), 53), (('pairs_forced', 'double_found'), 3824), (('pairs_forced', 'double_missed'), 176), (('pairs_forced', 'draws'), 2000), (('pairs_forced', 'prefilter'), 97), (('pairs_forced', 'rank_calls'), 88), (('pairs_forced', 'variants'), 4631), (('path', 'dependent_weights'), 3), (('path', 'draws'), 2000), (('path', 'prefilter'), 9), (('path', 'rank_calls'), 12), (('path', 'variants'), 3630), (('random_tree', 'dependent_weights'), 7), (('random_tree', 'draws'), 2000), (('random_tree', 'prefilter'), 17), (('random_tree', 'rank_calls'), 20), (('random_tree', 'variants'), 3549), (('star', 'dependent_weights'), 6), (('star', 'draws'), 2000), (('star', 'prefilter'), 15), (('star', 'rank_calls'), 18), (('star', 'variants'), 3719), (('triangle', 'dependent_weights'), 8), (('triangle', 'draws'), 2000), (('triangle', 'prefilter'), 23), (('triangle', 'rank_calls'), 30), (('triangle', 'variants'), 2649), (('two_pairs', 'dependent_weights'), 5), (('two_pairs', 'draws'), 2000), (('two_pairs', 'prefilter'), 27), (('two_pairs', 'rank_calls'), 44), (('two_pairs', 'variants'), 2553)]
DCLASS ('cycle_bias', 'full', 16, 27) 1
DCLASS ('cycle_bias', 'full', 17, 28) 1
DCLASS ('cycle_bias', 'full', 20, 27) 1
DCLASS ('cycle_bias', 'full', 21, 27) 1
DCLASS ('cycle_bias', 'full', 21, 31) 1
DCLASS ('cycle_bias', 'full', 21, 32) 1
DCLASS ('cycle_bias', 'full', 21, 33) 1
DCLASS ('cycle_bias', 'full', 22, 27) 6
DCLASS ('cycle_bias', 'full', 22, 32) 2
DCLASS ('cycle_bias', 'full', 22, 33) 3
DCLASS ('cycle_bias', 'full', 23, 32) 18
DCLASS ('cycle_bias', 'full', 23, 33) 9
DCLASS ('cycle_bias', 'full', 24, 35) 1
DCLASS ('cycle_bias', 'full', 24, 36) 3
DCLASS ('cycle_bias', 'full', 25, 35) 4
DCLASS ('cycle_bias', 'full', 25, 36) 22
DCLASS ('cycle_bias', 'full', 26, 35) 7
DCLASS ('cycle_bias', 'full', 26, 36) 50
DCLASS ('cycle_bias', 'full', 27, 35) 9
DCLASS ('cycle_bias', 'full', 27, 36) 191
DCLASS ('cycle_bias', 'full', 28, 35) 4
DCLASS ('cycle_bias', 'full', 28, 36) 472
DCLASS ('cycle_bias', 'full', 29, 36) 1192
DCLASS ('cycle_bias', 'split1', 29, 35) 7
DCLASS ('cycle_bias', 'split1', 29, 36) 1842
DCLASS ('cycle_forced', 'full', 15, 27) 1
DCLASS ('cycle_forced', 'full', 16, 25) 1
DCLASS ('cycle_forced', 'full', 16, 27) 1
DCLASS ('cycle_forced', 'full', 18, 27) 1
DCLASS ('cycle_forced', 'full', 19, 27) 1
DCLASS ('cycle_forced', 'full', 19, 32) 3
DCLASS ('cycle_forced', 'full', 20, 32) 6
DCLASS ('cycle_forced', 'full', 21, 27) 4
DCLASS ('cycle_forced', 'full', 21, 32) 5
DCLASS ('cycle_forced', 'full', 22, 27) 3
DCLASS ('cycle_forced', 'full', 22, 31) 2
DCLASS ('cycle_forced', 'full', 22, 32) 17
DCLASS ('cycle_forced', 'full', 22, 33) 7
DCLASS ('cycle_forced', 'full', 23, 32) 4
DCLASS ('cycle_forced', 'full', 23, 33) 5
DCLASS ('cycle_forced', 'full', 23, 35) 1
DCLASS ('cycle_forced', 'full', 23, 36) 4
DCLASS ('cycle_forced', 'full', 24, 35) 1
DCLASS ('cycle_forced', 'full', 24, 36) 17
DCLASS ('cycle_forced', 'full', 25, 35) 8
DCLASS ('cycle_forced', 'full', 25, 36) 47
DCLASS ('cycle_forced', 'full', 26, 35) 10
DCLASS ('cycle_forced', 'full', 26, 36) 186
DCLASS ('cycle_forced', 'full', 27, 35) 9
DCLASS ('cycle_forced', 'full', 27, 36) 392
DCLASS ('cycle_forced', 'full', 28, 35) 1
DCLASS ('cycle_forced', 'full', 28, 36) 915
DCLASS ('cycle_forced', 'full', 29, 36) 348
DCLASS ('cycle_forced', 'split1', 29, 35) 3
DCLASS ('cycle_forced', 'split1', 29, 36) 3405
DCLASS ('pairs_forced', 'full', 17, 28) 1
DCLASS ('pairs_forced', 'full', 18, 28) 2
DCLASS ('pairs_forced', 'full', 18, 29) 8
DCLASS ('pairs_forced', 'full', 18, 30) 1
DCLASS ('pairs_forced', 'full', 20, 27) 1
DCLASS ('pairs_forced', 'full', 20, 33) 1
DCLASS ('pairs_forced', 'full', 21, 26) 1
DCLASS ('pairs_forced', 'full', 21, 27) 22
DCLASS ('pairs_forced', 'full', 21, 32) 4
DCLASS ('pairs_forced', 'full', 21, 33) 1
DCLASS ('pairs_forced', 'full', 22, 27) 29
DCLASS ('pairs_forced', 'full', 22, 31) 4
DCLASS ('pairs_forced', 'full', 22, 32) 55
DCLASS ('pairs_forced', 'full', 22, 33) 21
DCLASS ('pairs_forced', 'full', 23, 27) 1
DCLASS ('pairs_forced', 'full', 23, 32) 113
DCLASS ('pairs_forced', 'full', 23, 33) 40
DCLASS ('pairs_forced', 'full', 24, 32) 9
DCLASS ('pairs_forced', 'full', 24, 33) 3
DCLASS ('pairs_forced', 'full', 24, 34) 1
DCLASS ('pairs_forced', 'full', 24, 35) 4
DCLASS ('pairs_forced', 'full', 24, 36) 4
DCLASS ('pairs_forced', 'full', 25, 35) 6
DCLASS ('pairs_forced', 'full', 25, 36) 15
DCLASS ('pairs_forced', 'full', 26, 34) 1
DCLASS ('pairs_forced', 'full', 26, 35) 29
DCLASS ('pairs_forced', 'full', 26, 36) 212
DCLASS ('pairs_forced', 'full', 27, 35) 60
DCLASS ('pairs_forced', 'full', 27, 36) 607
DCLASS ('pairs_forced', 'full', 28, 35) 21
DCLASS ('pairs_forced', 'full', 28, 36) 632
DCLASS ('pairs_forced', 'full', 29, 35) 1
DCLASS ('pairs_forced', 'full', 29, 36) 88
DCLASS ('pairs_forced', 'full', 30, 36) 2
DCLASS ('pairs_forced', 'split1', 29, 35) 43
DCLASS ('pairs_forced', 'split1', 29, 36) 2588
DCLASS ('path', 'full', 20, 27) 1
DCLASS ('path', 'full', 20, 33) 1
DCLASS ('path', 'full', 21, 27) 1
DCLASS ('path', 'full', 21, 32) 1
DCLASS ('path', 'full', 22, 27) 2
DCLASS ('path', 'full', 22, 32) 5
DCLASS ('path', 'full', 22, 33) 1
DCLASS ('path', 'full', 23, 32) 29
DCLASS ('path', 'full', 23, 33) 18
DCLASS ('path', 'full', 24, 36) 2
DCLASS ('path', 'full', 25, 35) 7
DCLASS ('path', 'full', 25, 36) 16
DCLASS ('path', 'full', 26, 35) 1
DCLASS ('path', 'full', 26, 36) 53
DCLASS ('path', 'full', 27, 35) 11
DCLASS ('path', 'full', 27, 36) 247
DCLASS ('path', 'full', 28, 35) 4
DCLASS ('path', 'full', 28, 36) 450
DCLASS ('path', 'full', 29, 36) 1150
DCLASS ('path', 'split1', 29, 35) 6
DCLASS ('path', 'split1', 29, 36) 1624
DCLASS ('random_tree', 'full', 16, 27) 1
DCLASS ('random_tree', 'full', 19, 26) 1
DCLASS ('random_tree', 'full', 20, 27) 2
DCLASS ('random_tree', 'full', 20, 32) 1
DCLASS ('random_tree', 'full', 21, 32) 1
DCLASS ('random_tree', 'full', 21, 33) 1
DCLASS ('random_tree', 'full', 22, 27) 7
DCLASS ('random_tree', 'full', 22, 31) 1
DCLASS ('random_tree', 'full', 22, 32) 12
DCLASS ('random_tree', 'full', 22, 33) 2
DCLASS ('random_tree', 'full', 23, 32) 32
DCLASS ('random_tree', 'full', 23, 33) 12
DCLASS ('random_tree', 'full', 23, 35) 1
DCLASS ('random_tree', 'full', 24, 36) 3
DCLASS ('random_tree', 'full', 25, 34) 1
DCLASS ('random_tree', 'full', 25, 36) 9
DCLASS ('random_tree', 'full', 26, 35) 5
DCLASS ('random_tree', 'full', 26, 36) 59
DCLASS ('random_tree', 'full', 27, 35) 13
DCLASS ('random_tree', 'full', 27, 36) 208
DCLASS ('random_tree', 'full', 28, 35) 6
DCLASS ('random_tree', 'full', 28, 36) 456
DCLASS ('random_tree', 'full', 29, 36) 1166
DCLASS ('random_tree', 'split1', 29, 35) 10
DCLASS ('random_tree', 'split1', 29, 36) 1539
DCLASS ('star', 'full', 16, 27) 1
DCLASS ('star', 'full', 20, 32) 1
DCLASS ('star', 'full', 21, 27) 4
DCLASS ('star', 'full', 21, 32) 1
DCLASS ('star', 'full', 22, 27) 2
DCLASS ('star', 'full', 22, 32) 7
DCLASS ('star', 'full', 22, 33) 3
DCLASS ('star', 'full', 23, 32) 33
DCLASS ('star', 'full', 23, 33) 9
DCLASS ('star', 'full', 23, 35) 1
DCLASS ('star', 'full', 24, 36) 4
DCLASS ('star', 'full', 25, 35) 4
DCLASS ('star', 'full', 25, 36) 15
DCLASS ('star', 'full', 26, 35) 9
DCLASS ('star', 'full', 26, 36) 50
DCLASS ('star', 'full', 27, 35) 21
DCLASS ('star', 'full', 27, 36) 210
DCLASS ('star', 'full', 28, 35) 3
DCLASS ('star', 'full', 28, 36) 500
DCLASS ('star', 'full', 29, 36) 1122
DCLASS ('star', 'split1', 29, 35) 9
DCLASS ('star', 'split1', 29, 36) 1710
DCLASS ('triangle', 'full', 21, 27) 1
DCLASS ('triangle', 'full', 22, 27) 2
DCLASS ('triangle', 'full', 22, 33) 1
DCLASS ('triangle', 'full', 23, 27) 5
DCLASS ('triangle', 'full', 23, 31) 1
DCLASS ('triangle', 'full', 23, 32) 2
DCLASS ('triangle', 'full', 23, 33) 3
DCLASS ('triangle', 'full', 24, 32) 25
DCLASS ('triangle', 'full', 24, 33) 8
DCLASS ('triangle', 'full', 24, 36) 2
DCLASS ('triangle', 'full', 25, 36) 1
DCLASS ('triangle', 'full', 26, 35) 1
DCLASS ('triangle', 'full', 26, 36) 7
DCLASS ('triangle', 'full', 27, 35) 2
DCLASS ('triangle', 'full', 27, 36) 32
DCLASS ('triangle', 'full', 28, 35) 7
DCLASS ('triangle', 'full', 28, 36) 168
DCLASS ('triangle', 'full', 29, 35) 2
DCLASS ('triangle', 'full', 29, 36) 470
DCLASS ('triangle', 'full', 30, 36) 1260
DCLASS ('triangle', 'split1', 29, 35) 13
DCLASS ('triangle', 'split1', 29, 36) 636
DCLASS ('two_pairs', 'full', 21, 27) 1
DCLASS ('two_pairs', 'full', 21, 33) 1
DCLASS ('two_pairs', 'full', 22, 32) 2
DCLASS ('two_pairs', 'full', 22, 33) 2
DCLASS ('two_pairs', 'full', 23, 27) 4
DCLASS ('two_pairs', 'full', 23, 32) 4
DCLASS ('two_pairs', 'full', 23, 33) 1
DCLASS ('two_pairs', 'full', 24, 32) 25
DCLASS ('two_pairs', 'full', 24, 33) 7
DCLASS ('two_pairs', 'full', 26, 35) 1
DCLASS ('two_pairs', 'full', 26, 36) 5
DCLASS ('two_pairs', 'full', 27, 35) 3
DCLASS ('two_pairs', 'full', 27, 36) 30
DCLASS ('two_pairs', 'full', 28, 35) 9
DCLASS ('two_pairs', 'full', 28, 36) 135
DCLASS ('two_pairs', 'full', 29, 35) 4
DCLASS ('two_pairs', 'full', 29, 36) 436
DCLASS ('two_pairs', 'full', 30, 36) 1330
DCLASS ('two_pairs', 'split1', 29, 35) 18
DCLASS ('two_pairs', 'split1', 29, 36) 535
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 3
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 2
RCLASS ('cycle_bias', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 3
RCLASS ('cycle_bias', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('cycle_bias', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 3
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('cycle_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('cycle_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 2
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 7
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 16
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 4
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 6
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 7
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 4
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 24
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 8
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 2
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 1
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 3
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 3
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 3
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('path', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('path', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 3
RCLASS ('path', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('path', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 4
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 3
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 2
RCLASS ('random_tree', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('random_tree', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 4
RCLASS ('random_tree', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 3
RCLASS ('random_tree', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('random_tree', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 4
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 2
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 2
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('star', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 6
RCLASS ('star', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 2
RCLASS ('star', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 4
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 3
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 3
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 2
RCLASS ('triangle', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('triangle', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 8
RCLASS ('triangle', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 2
RCLASS ('triangle', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 2
RCLASS ('triangle', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 2
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 5
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 4
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 3
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 7
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 2
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 7
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 1
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 5
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 3
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 2
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
BEST_FINAL {"exact_geometry": {"stats": [29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2], "edges": [[0, 1, 3], [0, 12, 9], [0, 18, 19], [4, 3, 1], [4, 6, 11], [4, 10, 7], [4, 14, 19], [4, 14, 19], [4, 17, 16], [5, 1, 9], [5, 12, 19], [5, 18, 3], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7], [13, 1, 9], [13, 3, 19], [13, 14, 16], [13, 18, 12], [15, 1, 19], [15, 18, 9], [18, 3, 16], [18, 14, 1], [18, 17, 19], [20, 1, 12], [20, 3, 9], [20, 18, 19]], "weights": [[1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1], [0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 3], [0, 12, 9], [0, 18, 19], [5, 1, 9], [5, 12, 19], [5, 18, 3], [15, 1, 19], [15, 18, 9]], [[13, 1, 9], [13, 3, 19], [13, 18, 12], [15, 1, 19], [15, 18, 9], [20, 1, 12], [20, 3, 9], [20, 18, 19]], [[4, 3, 1], [4, 14, 19], [4, 17, 16], [13, 3, 19], [13, 14, 16], [18, 3, 16], [18, 14, 1], [18, 17, 19]], [[4, 6, 11], [4, 10, 7], [4, 14, 19], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7]]], "mode": "path", "wmode": "ones"}, "other": {"stats": [29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1], "edges": [[0, 1, 3], [0, 12, 9], [0, 18, 19], [4, 3, 1], [4, 6, 11], [4, 10, 7], [4, 14, 19], [4, 17, 16], [5, 1, 9], [5, 12, 19], [5, 18, 3], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7], [13, 1, 9], [13, 3, 19], [13, 3, 19], [13, 14, 16], [13, 18, 12], [15, 1, 19], [15, 18, 9], [18, 3, 16], [18, 14, 1], [18, 17, 19], [20, 1, 12], [20, 3, 9], [20, 18, 19]], "weights": [[1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 2, 1, 0, 0, 0, 1, 1, 1], [0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 3], [0, 12, 9], [0, 18, 19], [5, 1, 9], [5, 12, 19], [5, 18, 3], [15, 1, 19], [15, 18, 9]], [[13, 1, 9], [13, 3, 19], [13, 18, 12], [15, 1, 19], [15, 18, 9], [20, 1, 12], [20, 3, 9], [20, 18, 19]], [[4, 3, 1], [4, 14, 19], [4, 17, 16], [13, 3, 19], [13, 14, 16], [18, 3, 16], [18, 14, 1], [18, 17, 19]], [[4, 6, 11], [4, 10, 7], [4, 14, 19], [8, 6, 7], [8, 10, 19], [8, 14, 11], [9, 6, 19], [9, 14, 7]]], "mode": "path", "wmode": "random_shared"}}
SECONDS 10.558
```

### final5.txt

```text
FIELD 5 seeds 9 normalized anchor options 432 stabilizers 100 trials per mode 2000
CONTROL single (8, 8, 9, 9, 1, 1, 1, 1, 0, 5, 5, 5, 15, 23, 2)
BEST exact_geometry {"stats": [29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2], "edges": [[0, 1, 5], [0, 7, 8], [0, 11, 12], [0, 13, 11], [0, 16, 18], [0, 18, 20], [0, 27, 29], [0, 27, 29], [0, 27, 29], [0, 30, 29], [2, 11, 29], [2, 18, 12], [6, 1, 11], [6, 13, 29], [6, 16, 11], [6, 27, 5], [6, 30, 18], [7, 11, 20], [7, 18, 29], [7, 27, 12], [8, 16, 29], [8, 30, 11], [9, 1, 29], [9, 27, 11], [18, 7, 29], [18, 27, 11], [20, 7, 11], [20, 13, 29], [20, 27, 8]], "weights": [[1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1], [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 5], [0, 13, 11], [0, 27, 29], [6, 1, 11], [6, 13, 29], [6, 27, 5], [9, 1, 29], [9, 27, 11]], [[0, 13, 11], [0, 16, 18], [0, 30, 29], [6, 13, 29], [6, 16, 11], [6, 30, 18], [8, 16, 29], [8, 30, 11]], [[0, 7, 8], [0, 13, 11], [0, 27, 29], [18, 7, 29], [18, 27, 11], [20, 7, 11], [20, 13, 29], [20, 27, 8]], [[0, 11, 12], [0, 18, 20], [0, 27, 29], [2, 11, 29], [2, 18, 12], [7, 11, 20], [7, 18, 29], [7, 27, 12]]], "mode": "path", "wmode": "ones"}
BEST other {"stats": [29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1], "edges": [[0, 1, 5], [0, 7, 8], [0, 11, 12], [0, 13, 11], [0, 16, 18], [0, 18, 20], [0, 27, 29], [0, 27, 29], [0, 27, 29], [0, 30, 29], [2, 11, 29], [2, 18, 12], [6, 1, 11], [6, 13, 29], [6, 16, 11], [6, 27, 5], [6, 30, 18], [7, 11, 20], [7, 18, 29], [7, 27, 12], [8, 16, 29], [8, 30, 11], [9, 1, 29], [9, 27, 11], [18, 7, 29], [18, 27, 11], [20, 7, 11], [20, 13, 29], [20, 27, 8]], "weights": [[1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0], [0, 0, 0, 4, 1, 0, 0, 0, 0, 1, 0, 0, 0, 3, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 2, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1], [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 5], [0, 13, 11], [0, 27, 29], [6, 1, 11], [6, 13, 29], [6, 27, 5], [9, 1, 29], [9, 27, 11]], [[0, 13, 11], [0, 16, 18], [0, 30, 29], [6, 13, 29], [6, 16, 11], [6, 30, 18], [8, 16, 29], [8, 30, 11]], [[0, 7, 8], [0, 13, 11], [0, 27, 29], [18, 7, 29], [18, 27, 11], [20, 7, 11], [20, 13, 29], [20, 27, 8]], [[0, 11, 12], [0, 18, 20], [0, 27, 29], [2, 11, 29], [2, 18, 12], [7, 11, 20], [7, 18, 29], [7, 27, 12]]], "mode": "path", "wmode": "random_shared"}
BEST exact_geometry {"stats": [29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2], "edges": [[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 18, 30], [6, 27, 5], [8, 4, 11], [8, 5, 12], [8, 5, 16], [8, 18, 23], [8, 22, 11], [20, 1, 30], [20, 5, 11], [20, 18, 16], [20, 18, 17], [20, 28, 11], [24, 5, 11], [24, 18, 12], [25, 1, 30], [25, 27, 11], [27, 1, 17], [27, 4, 16], [27, 5, 23], [27, 18, 11], [27, 18, 11], [27, 18, 11], [27, 22, 12], [27, 28, 30]], "weights": [[1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0]], "seeds": [[[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 27, 5], [25, 1, 30], [25, 27, 11]], [[6, 1, 11], [6, 18, 30], [20, 1, 30], [20, 18, 17], [20, 28, 11], [27, 1, 17], [27, 18, 11], [27, 28, 30]], [[8, 4, 11], [8, 5, 16], [8, 18, 23], [20, 5, 11], [20, 18, 16], [27, 4, 16], [27, 5, 23], [27, 18, 11]], [[8, 5, 12], [8, 18, 23], [8, 22, 11], [24, 5, 11], [24, 18, 12], [27, 5, 23], [27, 18, 11], [27, 22, 12]]], "mode": "path", "wmode": "ones"}
BEST other {"stats": [29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1], "edges": [[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 18, 30], [6, 27, 5], [8, 4, 11], [8, 5, 12], [8, 5, 16], [8, 18, 23], [8, 22, 11], [20, 1, 30], [20, 5, 11], [20, 18, 16], [20, 18, 17], [20, 28, 11], [24, 5, 11], [24, 18, 12], [25, 1, 30], [25, 27, 11], [27, 1, 17], [27, 4, 16], [27, 5, 23], [27, 18, 11], [27, 18, 11], [27, 18, 11], [27, 22, 12], [27, 28, 30]], "weights": [[1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 3, 0, 0, 1, 1, 0]], "seeds": [[[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 27, 5], [25, 1, 30], [25, 27, 11]], [[6, 1, 11], [6, 18, 30], [20, 1, 30], [20, 18, 17], [20, 28, 11], [27, 1, 17], [27, 18, 11], [27, 28, 30]], [[8, 4, 11], [8, 5, 16], [8, 18, 23], [20, 5, 11], [20, 18, 16], [27, 4, 16], [27, 5, 23], [27, 18, 11]], [[8, 5, 12], [8, 18, 23], [8, 22, 11], [24, 5, 11], [24, 18, 12], [27, 5, 23], [27, 18, 11], [27, 22, 12]]], "mode": "path", "wmode": "random_shared"}
PROGRESS path 1000 seconds 0.484
PROGRESS path 2000 seconds 1.347
MODE_DONE path [('dependent_weights', 3), ('draws', 2000), ('prefilter', 17), ('rank_calls', 28), ('variants', 3271)]
PROGRESS star 1000 seconds 1.517
PROGRESS star 2000 seconds 1.855
MODE_DONE star [('dependent_weights', 1), ('draws', 2000), ('prefilter', 6), ('rank_calls', 10), ('variants', 3142)]
PROGRESS random_tree 1000 seconds 2.291
PROGRESS random_tree 2000 seconds 2.557
MODE_DONE random_tree [('dependent_weights', 1), ('draws', 2000), ('prefilter', 8), ('rank_calls', 14), ('variants', 3281)]
PROGRESS two_pairs 1000 seconds 3.429
PROGRESS two_pairs 2000 seconds 3.992
MODE_DONE two_pairs [('dependent_weights', 1), ('draws', 2000), ('prefilter', 15), ('rank_calls', 28), ('variants', 2252)]
PROGRESS triangle 1000 seconds 4.46
PROGRESS triangle 2000 seconds 4.999
MODE_DONE triangle [('dependent_weights', 4), ('draws', 2000), ('prefilter', 12), ('rank_calls', 16), ('variants', 2304)]
PROGRESS cycle_bias 1000 seconds 5.527
PROGRESS cycle_bias 2000 seconds 5.944
MODE_DONE cycle_bias [('dependent_weights', 3), ('draws', 2000), ('prefilter', 13), ('rank_calls', 20), ('variants', 3482)]
PROGRESS cycle_forced 1000 seconds 6.219
PROGRESS cycle_forced 2000 seconds 6.596
MODE_DONE cycle_forced [('closure_found', 904), ('closure_missed', 1096), ('dependent_weights', 1), ('draws', 2000), ('prefilter', 3), ('rank_calls', 4), ('variants', 5080)]
PROGRESS pairs_forced 1000 seconds 9.291
PROGRESS pairs_forced 2000 seconds 12.658
MODE_DONE pairs_forced [('dependent_weights', 18), ('double_found', 3315), ('double_missed', 685), ('draws', 2000), ('prefilter', 105), ('rank_calls', 174), ('variants', 5551)]
COUNTS [(('cycle_bias', 'dependent_weights'), 3), (('cycle_bias', 'draws'), 2000), (('cycle_bias', 'prefilter'), 13), (('cycle_bias', 'rank_calls'), 20), (('cycle_bias', 'variants'), 3482), (('cycle_forced', 'closure_found'), 904), (('cycle_forced', 'closure_missed'), 1096), (('cycle_forced', 'dependent_weights'), 1), (('cycle_forced', 'draws'), 2000), (('cycle_forced', 'prefilter'), 3), (('cycle_forced', 'rank_calls'), 4), (('cycle_forced', 'variants'), 5080), (('pairs_forced', 'dependent_weights'), 18), (('pairs_forced', 'double_found'), 3315), (('pairs_forced', 'double_missed'), 685), (('pairs_forced', 'draws'), 2000), (('pairs_forced', 'prefilter'), 105), (('pairs_forced', 'rank_calls'), 174), (('pairs_forced', 'variants'), 5551), (('path', 'dependent_weights'), 3), (('path', 'draws'), 2000), (('path', 'prefilter'), 17), (('path', 'rank_calls'), 28), (('path', 'variants'), 3271), (('random_tree', 'dependent_weights'), 1), (('random_tree', 'draws'), 2000), (('random_tree', 'prefilter'), 8), (('random_tree', 'rank_calls'), 14), (('random_tree', 'variants'), 3281), (('star', 'dependent_weights'), 1), (('star', 'draws'), 2000), (('star', 'prefilter'), 6), (('star', 'rank_calls'), 10), (('star', 'variants'), 3142), (('triangle', 'dependent_weights'), 4), (('triangle', 'draws'), 2000), (('triangle', 'prefilter'), 12), (('triangle', 'rank_calls'), 16), (('triangle', 'variants'), 2304), (('two_pairs', 'dependent_weights'), 1), (('two_pairs', 'draws'), 2000), (('two_pairs', 'prefilter'), 15), (('two_pairs', 'rank_calls'), 28), (('two_pairs', 'variants'), 2252)]
DCLASS ('cycle_bias', 'full', 22, 27) 3
DCLASS ('cycle_bias', 'full', 23, 32) 7
DCLASS ('cycle_bias', 'full', 23, 33) 1
DCLASS ('cycle_bias', 'full', 25, 35) 1
DCLASS ('cycle_bias', 'full', 25, 36) 4
DCLASS ('cycle_bias', 'full', 26, 35) 2
DCLASS ('cycle_bias', 'full', 26, 36) 16
DCLASS ('cycle_bias', 'full', 27, 35) 6
DCLASS ('cycle_bias', 'full', 27, 36) 110
DCLASS ('cycle_bias', 'full', 28, 35) 5
DCLASS ('cycle_bias', 'full', 28, 36) 375
DCLASS ('cycle_bias', 'full', 29, 36) 1470
DCLASS ('cycle_bias', 'split1', 29, 35) 10
DCLASS ('cycle_bias', 'split1', 29, 36) 1472
DCLASS ('cycle_forced', 'full', 21, 27) 1
DCLASS ('cycle_forced', 'full', 21, 32) 1
DCLASS ('cycle_forced', 'full', 21, 33) 1
DCLASS ('cycle_forced', 'full', 22, 32) 4
DCLASS ('cycle_forced', 'full', 23, 32) 4
DCLASS ('cycle_forced', 'full', 24, 35) 1
DCLASS ('cycle_forced', 'full', 25, 35) 1
DCLASS ('cycle_forced', 'full', 25, 36) 10
DCLASS ('cycle_forced', 'full', 26, 35) 7
DCLASS ('cycle_forced', 'full', 26, 36) 63
DCLASS ('cycle_forced', 'full', 27, 35) 4
DCLASS ('cycle_forced', 'full', 27, 36) 217
DCLASS ('cycle_forced', 'full', 28, 35) 1
DCLASS ('cycle_forced', 'full', 28, 36) 835
DCLASS ('cycle_forced', 'full', 29, 36) 850
DCLASS ('cycle_forced', 'split1', 29, 35) 2
DCLASS ('cycle_forced', 'split1', 29, 36) 3078
DCLASS ('pairs_forced', 'full', 17, 24) 1
DCLASS ('pairs_forced', 'full', 18, 30) 1
DCLASS ('pairs_forced', 'full', 21, 27) 4
DCLASS ('pairs_forced', 'full', 22, 27) 11
DCLASS ('pairs_forced', 'full', 22, 31) 1
DCLASS ('pairs_forced', 'full', 22, 32) 16
DCLASS ('pairs_forced', 'full', 22, 33) 1
DCLASS ('pairs_forced', 'full', 23, 27) 3
DCLASS ('pairs_forced', 'full', 23, 31) 1
DCLASS ('pairs_forced', 'full', 23, 32) 35
DCLASS ('pairs_forced', 'full', 23, 33) 16
DCLASS ('pairs_forced', 'full', 24, 32) 10
DCLASS ('pairs_forced', 'full', 24, 33) 2
DCLASS ('pairs_forced', 'full', 25, 36) 2
DCLASS ('pairs_forced', 'full', 26, 35) 15
DCLASS ('pairs_forced', 'full', 26, 36) 77
DCLASS ('pairs_forced', 'full', 27, 34) 1
DCLASS ('pairs_forced', 'full', 27, 35) 38
DCLASS ('pairs_forced', 'full', 27, 36) 417
DCLASS ('pairs_forced', 'full', 28, 35) 38
DCLASS ('pairs_forced', 'full', 28, 36) 850
DCLASS ('pairs_forced', 'full', 29, 35) 11
DCLASS ('pairs_forced', 'full', 29, 36) 400
DCLASS ('pairs_forced', 'full', 30, 36) 49
DCLASS ('pairs_forced', 'split1', 29, 35) 76
DCLASS ('pairs_forced', 'split1', 29, 36) 3475
DCLASS ('path', 'full', 21, 27) 1
DCLASS ('path', 'full', 22, 27) 2
DCLASS ('path', 'full', 22, 32) 1
DCLASS ('path', 'full', 22, 33) 2
DCLASS ('path', 'full', 23, 32) 7
DCLASS ('path', 'full', 23, 33) 3
DCLASS ('path', 'full', 25, 36) 5
DCLASS ('path', 'full', 26, 36) 13
DCLASS ('path', 'full', 27, 35) 13
DCLASS ('path', 'full', 27, 36) 106
DCLASS ('path', 'full', 28, 35) 5
DCLASS ('path', 'full', 28, 36) 377
DCLASS ('path', 'full', 29, 36) 1465
DCLASS ('path', 'split1', 29, 35) 14
DCLASS ('path', 'split1', 29, 36) 1257
DCLASS ('random_tree', 'full', 21, 27) 1
DCLASS ('random_tree', 'full', 21, 33) 1
DCLASS ('random_tree', 'full', 22, 32) 2
DCLASS ('random_tree', 'full', 22, 33) 1
DCLASS ('random_tree', 'full', 23, 32) 14
DCLASS ('random_tree', 'full', 23, 33) 1
DCLASS ('random_tree', 'full', 25, 36) 2
DCLASS ('random_tree', 'full', 26, 35) 2
DCLASS ('random_tree', 'full', 26, 36) 17
DCLASS ('random_tree', 'full', 27, 35) 17
DCLASS ('random_tree', 'full', 27, 36) 121
DCLASS ('random_tree', 'full', 28, 35) 4
DCLASS ('random_tree', 'full', 28, 36) 382
DCLASS ('random_tree', 'full', 29, 36) 1435
DCLASS ('random_tree', 'split1', 29, 35) 7
DCLASS ('random_tree', 'split1', 29, 36) 1274
DCLASS ('star', 'full', 21, 27) 1
DCLASS ('star', 'full', 22, 33) 1
DCLASS ('star', 'full', 23, 32) 9
DCLASS ('star', 'full', 23, 33) 5
DCLASS ('star', 'full', 25, 36) 4
DCLASS ('star', 'full', 26, 36) 18
DCLASS ('star', 'full', 27, 35) 3
DCLASS ('star', 'full', 27, 36) 117
DCLASS ('star', 'full', 28, 35) 4
DCLASS ('star', 'full', 28, 36) 361
DCLASS ('star', 'full', 29, 36) 1477
DCLASS ('star', 'split1', 29, 35) 5
DCLASS ('star', 'split1', 29, 36) 1137
DCLASS ('triangle', 'full', 23, 27) 4
DCLASS ('triangle', 'full', 24, 32) 6
DCLASS ('triangle', 'full', 24, 33) 5
DCLASS ('triangle', 'full', 27, 35) 1
DCLASS ('triangle', 'full', 27, 36) 5
DCLASS ('triangle', 'full', 28, 35) 3
DCLASS ('triangle', 'full', 28, 36) 79
DCLASS ('triangle', 'full', 29, 35) 2
DCLASS ('triangle', 'full', 29, 36) 238
DCLASS ('triangle', 'full', 30, 36) 1657
DCLASS ('triangle', 'split1', 29, 35) 6
DCLASS ('triangle', 'split1', 29, 36) 298
DCLASS ('two_pairs', 'full', 23, 27) 1
DCLASS ('two_pairs', 'full', 23, 32) 1
DCLASS ('two_pairs', 'full', 23, 33) 2
DCLASS ('two_pairs', 'full', 24, 32) 5
DCLASS ('two_pairs', 'full', 24, 33) 1
DCLASS ('two_pairs', 'full', 26, 36) 1
DCLASS ('two_pairs', 'full', 27, 36) 7
DCLASS ('two_pairs', 'full', 28, 35) 6
DCLASS ('two_pairs', 'full', 28, 36) 57
DCLASS ('two_pairs', 'full', 29, 35) 2
DCLASS ('two_pairs', 'full', 29, 36) 285
DCLASS ('two_pairs', 'full', 30, 36) 1632
DCLASS ('two_pairs', 'split1', 29, 35) 12
DCLASS ('two_pairs', 'split1', 29, 36) 240
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 2
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 3
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('cycle_bias', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('cycle_bias', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 2
RCLASS ('cycle_bias', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 7
RCLASS ('cycle_bias', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 2
RCLASS ('cycle_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 1
RCLASS ('cycle_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 21
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 14
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 16
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 11
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 12
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 13
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 41
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 22
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 5
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 3
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 5
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 5
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 4
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 5
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 3
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 2
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 3
RCLASS ('path', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 3
RCLASS ('path', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 7
RCLASS ('path', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 2
RCLASS ('path', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('path', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 6
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('random_tree', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('random_tree', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 6
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 1
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 2
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('star', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 4
RCLASS ('star', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 1
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 2
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 2
RCLASS ('triangle', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 5
RCLASS ('triangle', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 1
RCLASS ('triangle', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('triangle', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 4
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 6
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 4
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 2
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 4
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 2
BEST_FINAL {"exact_geometry": {"stats": [29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2], "edges": [[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 18, 30], [6, 27, 5], [8, 4, 11], [8, 5, 12], [8, 5, 16], [8, 18, 23], [8, 22, 11], [20, 1, 30], [20, 5, 11], [20, 18, 16], [20, 18, 17], [20, 28, 11], [24, 5, 11], [24, 18, 12], [25, 1, 30], [25, 27, 11], [27, 1, 17], [27, 4, 16], [27, 5, 23], [27, 18, 11], [27, 18, 11], [27, 18, 11], [27, 22, 12], [27, 28, 30]], "weights": [[1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0]], "seeds": [[[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 27, 5], [25, 1, 30], [25, 27, 11]], [[6, 1, 11], [6, 18, 30], [20, 1, 30], [20, 18, 17], [20, 28, 11], [27, 1, 17], [27, 18, 11], [27, 28, 30]], [[8, 4, 11], [8, 5, 16], [8, 18, 23], [20, 5, 11], [20, 18, 16], [27, 4, 16], [27, 5, 23], [27, 18, 11]], [[8, 5, 12], [8, 18, 23], [8, 22, 11], [24, 5, 11], [24, 18, 12], [27, 5, 23], [27, 18, 11], [27, 22, 12]]], "mode": "path", "wmode": "ones"}, "other": {"stats": [29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1], "edges": [[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 18, 30], [6, 27, 5], [8, 4, 11], [8, 5, 12], [8, 5, 16], [8, 18, 23], [8, 22, 11], [20, 1, 30], [20, 5, 11], [20, 18, 16], [20, 18, 17], [20, 28, 11], [24, 5, 11], [24, 18, 12], [25, 1, 30], [25, 27, 11], [27, 1, 17], [27, 4, 16], [27, 5, 23], [27, 18, 11], [27, 18, 11], [27, 18, 11], [27, 22, 12], [27, 28, 30]], "weights": [[1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 3, 0, 0, 1, 1, 0]], "seeds": [[[0, 1, 5], [0, 12, 11], [0, 27, 30], [6, 1, 11], [6, 12, 30], [6, 27, 5], [25, 1, 30], [25, 27, 11]], [[6, 1, 11], [6, 18, 30], [20, 1, 30], [20, 18, 17], [20, 28, 11], [27, 1, 17], [27, 18, 11], [27, 28, 30]], [[8, 4, 11], [8, 5, 16], [8, 18, 23], [20, 5, 11], [20, 18, 16], [27, 4, 16], [27, 5, 23], [27, 18, 11]], [[8, 5, 12], [8, 18, 23], [8, 22, 11], [24, 5, 11], [24, 18, 12], [27, 5, 23], [27, 18, 11], [27, 22, 12]]], "mode": "path", "wmode": "random_shared"}}
SECONDS 12.661
```

### final7.txt

```text
FIELD 7 seeds 25 normalized anchor options 1200 stabilizers 294 trials per mode 2000
CONTROL single (8, 8, 9, 9, 1, 1, 1, 1, 0, 5, 5, 5, 15, 23, 2)
BEST exact_geometry {"stats": [29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2], "edges": [[0, 1, 7], [0, 17, 15], [0, 51, 55], [8, 1, 15], [8, 17, 55], [8, 51, 7], [12, 9, 0], [12, 34, 6], [12, 34, 22], [12, 40, 47], [12, 49, 36], [28, 34, 15], [28, 51, 36], [31, 34, 0], [31, 49, 22], [37, 34, 47], [37, 49, 6], [45, 9, 22], [45, 26, 15], [45, 34, 36], [45, 40, 6], [45, 49, 0], [45, 49, 47], [45, 51, 27], [48, 1, 55], [48, 26, 36], [48, 34, 27], [48, 51, 15], [48, 51, 15]], "weights": [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1], [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 7], [0, 17, 15], [0, 51, 55], [8, 1, 15], [8, 17, 55], [8, 51, 7], [48, 1, 55], [48, 51, 15]], [[28, 34, 15], [28, 51, 36], [45, 26, 15], [45, 34, 36], [45, 51, 27], [48, 26, 36], [48, 34, 27], [48, 51, 15]], [[12, 9, 0], [12, 34, 22], [12, 49, 36], [31, 34, 0], [31, 49, 22], [45, 9, 22], [45, 34, 36], [45, 49, 0]], [[12, 34, 6], [12, 40, 47], [12, 49, 36], [37, 34, 47], [37, 49, 6], [45, 34, 36], [45, 40, 6], [45, 49, 47]]], "mode": "path", "wmode": "ones"}
BEST other {"stats": [29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1], "edges": [[0, 1, 7], [0, 17, 15], [0, 51, 55], [8, 1, 15], [8, 17, 55], [8, 51, 7], [12, 9, 0], [12, 34, 6], [12, 34, 22], [12, 40, 47], [12, 49, 36], [28, 34, 15], [28, 51, 36], [31, 34, 0], [31, 49, 22], [37, 34, 47], [37, 49, 6], [45, 9, 22], [45, 26, 15], [45, 34, 36], [45, 40, 6], [45, 49, 0], [45, 49, 47], [45, 51, 27], [48, 1, 55], [48, 26, 36], [48, 34, 27], [48, 51, 15], [48, 51, 15]], "weights": [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1], [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 4, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 6, 0, 0, 0, 0, 1, 1, 0, 0, 4, 1, 0, 1, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 7], [0, 17, 15], [0, 51, 55], [8, 1, 15], [8, 17, 55], [8, 51, 7], [48, 1, 55], [48, 51, 15]], [[28, 34, 15], [28, 51, 36], [45, 26, 15], [45, 34, 36], [45, 51, 27], [48, 26, 36], [48, 34, 27], [48, 51, 15]], [[12, 9, 0], [12, 34, 22], [12, 49, 36], [31, 34, 0], [31, 49, 22], [45, 9, 22], [45, 34, 36], [45, 49, 0]], [[12, 34, 6], [12, 40, 47], [12, 49, 36], [37, 34, 47], [37, 49, 6], [45, 34, 36], [45, 40, 6], [45, 49, 47]]], "mode": "path", "wmode": "random_shared"}
PROGRESS path 1000 seconds 0.417
PROGRESS path 2000 seconds 0.902
MODE_DONE path [('dependent_weights', 1), ('draws', 2000), ('prefilter', 5), ('rank_calls', 8), ('variants', 2579)]
BEST other {"stats": [29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1], "edges": [[0, 1, 5], [0, 1, 5], [0, 1, 5], [0, 16, 15], [0, 23, 24], [0, 26, 23], [0, 41, 39], [0, 55, 50], [8, 1, 15], [8, 16, 24], [8, 23, 5], [8, 27, 33], [15, 1, 50], [15, 26, 5], [15, 41, 5], [15, 55, 23], [15, 55, 39], [25, 1, 39], [25, 16, 34], [25, 27, 24], [25, 49, 33], [25, 55, 5], [31, 1, 24], [31, 23, 15], [44, 1, 23], [44, 55, 5], [55, 16, 33], [55, 27, 34], [55, 49, 24]], "weights": [[1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1]], "seeds": [[[0, 1, 5], [0, 16, 15], [0, 23, 24], [8, 1, 15], [8, 16, 24], [8, 23, 5], [31, 1, 24], [31, 23, 15]], [[0, 1, 5], [0, 26, 23], [0, 55, 50], [15, 1, 50], [15, 26, 5], [15, 55, 23], [44, 1, 23], [44, 55, 5]], [[0, 1, 5], [0, 41, 39], [0, 55, 50], [15, 1, 50], [15, 41, 5], [15, 55, 39], [25, 1, 39], [25, 55, 5]], [[8, 16, 24], [8, 27, 33], [25, 16, 34], [25, 27, 24], [25, 49, 33], [55, 16, 33], [55, 27, 34], [55, 49, 24]]], "mode": "star", "wmode": "random_shared"}
PROGRESS star 1000 seconds 1.072
PROGRESS star 2000 seconds 1.278
MODE_DONE star [('dependent_weights', 1), ('draws', 2000), ('prefilter', 4), ('rank_calls', 6), ('variants', 2563)]
PROGRESS random_tree 1000 seconds 1.906
PROGRESS random_tree 2000 seconds 2.466
MODE_DONE random_tree [('draws', 2000), ('prefilter', 12), ('rank_calls', 24), ('variants', 2482)]
PROGRESS two_pairs 1000 seconds 2.795
PROGRESS two_pairs 2000 seconds 3.292
MODE_DONE two_pairs [('draws', 2000), ('prefilter', 3), ('rank_calls', 6), ('variants', 2053)]
PROGRESS triangle 1000 seconds 3.596
PROGRESS triangle 2000 seconds 4.114
MODE_DONE triangle [('draws', 2000), ('prefilter', 4), ('rank_calls', 8), ('variants', 2057)]
PROGRESS cycle_bias 1000 seconds 4.361
PROGRESS cycle_bias 2000 seconds 4.634
MODE_DONE cycle_bias [('draws', 2000), ('variants', 2613)]
PROGRESS cycle_forced 1000 seconds 5.678
PROGRESS cycle_forced 2000 seconds 6.368
MODE_DONE cycle_forced [('closure_found', 282), ('closure_missed', 1718), ('draws', 2000), ('prefilter', 7), ('rank_calls', 14), ('variants', 3372)]
PROGRESS pairs_forced 1000 seconds 9.708
PROGRESS pairs_forced 2000 seconds 12.823
MODE_DONE pairs_forced [('dependent_weights', 3), ('double_found', 1943), ('double_missed', 2057), ('draws', 2000), ('prefilter', 84), ('rank_calls', 162), ('variants', 3968)]
COUNTS [(('cycle_bias', 'draws'), 2000), (('cycle_bias', 'variants'), 2613), (('cycle_forced', 'closure_found'), 282), (('cycle_forced', 'closure_missed'), 1718), (('cycle_forced', 'draws'), 2000), (('cycle_forced', 'prefilter'), 7), (('cycle_forced', 'rank_calls'), 14), (('cycle_forced', 'variants'), 3372), (('pairs_forced', 'dependent_weights'), 3), (('pairs_forced', 'double_found'), 1943), (('pairs_forced', 'double_missed'), 2057), (('pairs_forced', 'draws'), 2000), (('pairs_forced', 'prefilter'), 84), (('pairs_forced', 'rank_calls'), 162), (('pairs_forced', 'variants'), 3968), (('path', 'dependent_weights'), 1), (('path', 'draws'), 2000), (('path', 'prefilter'), 5), (('path', 'rank_calls'), 8), (('path', 'variants'), 2579), (('random_tree', 'draws'), 2000), (('random_tree', 'prefilter'), 12), (('random_tree', 'rank_calls'), 24), (('random_tree', 'variants'), 2482), (('star', 'dependent_weights'), 1), (('star', 'draws'), 2000), (('star', 'prefilter'), 4), (('star', 'rank_calls'), 6), (('star', 'variants'), 2563), (('triangle', 'draws'), 2000), (('triangle', 'prefilter'), 4), (('triangle', 'rank_calls'), 8), (('triangle', 'variants'), 2057), (('two_pairs', 'draws'), 2000), (('two_pairs', 'prefilter'), 3), (('two_pairs', 'rank_calls'), 6), (('two_pairs', 'variants'), 2053)]
DCLASS ('cycle_bias', 'full', 23, 32) 1
DCLASS ('cycle_bias', 'full', 26, 36) 1
DCLASS ('cycle_bias', 'full', 27, 35) 3
DCLASS ('cycle_bias', 'full', 27, 36) 19
DCLASS ('cycle_bias', 'full', 28, 36) 162
DCLASS ('cycle_bias', 'full', 29, 36) 1814
DCLASS ('cycle_bias', 'split1', 29, 36) 613
DCLASS ('cycle_forced', 'full', 23, 32) 2
DCLASS ('cycle_forced', 'full', 25, 36) 1
DCLASS ('cycle_forced', 'full', 26, 36) 3
DCLASS ('cycle_forced', 'full', 27, 35) 2
DCLASS ('cycle_forced', 'full', 27, 36) 44
DCLASS ('cycle_forced', 'full', 28, 35) 3
DCLASS ('cycle_forced', 'full', 28, 36) 377
DCLASS ('cycle_forced', 'full', 29, 36) 1568
DCLASS ('cycle_forced', 'split1', 29, 35) 7
DCLASS ('cycle_forced', 'split1', 29, 36) 1365
DCLASS ('pairs_forced', 'full', 21, 27) 1
DCLASS ('pairs_forced', 'full', 22, 33) 1
DCLASS ('pairs_forced', 'full', 23, 27) 2
DCLASS ('pairs_forced', 'full', 23, 32) 8
DCLASS ('pairs_forced', 'full', 24, 32) 8
DCLASS ('pairs_forced', 'full', 24, 33) 2
DCLASS ('pairs_forced', 'full', 25, 36) 1
DCLASS ('pairs_forced', 'full', 26, 35) 2
DCLASS ('pairs_forced', 'full', 26, 36) 8
DCLASS ('pairs_forced', 'full', 27, 35) 9
DCLASS ('pairs_forced', 'full', 27, 36) 92
DCLASS ('pairs_forced', 'full', 28, 35) 30
DCLASS ('pairs_forced', 'full', 28, 36) 462
DCLASS ('pairs_forced', 'full', 29, 35) 21
DCLASS ('pairs_forced', 'full', 29, 36) 819
DCLASS ('pairs_forced', 'full', 30, 36) 534
DCLASS ('pairs_forced', 'split1', 29, 35) 60
DCLASS ('pairs_forced', 'split1', 29, 36) 1908
DCLASS ('path', 'full', 22, 27) 1
DCLASS ('path', 'full', 23, 32) 2
DCLASS ('path', 'full', 25, 36) 1
DCLASS ('path', 'full', 26, 35) 1
DCLASS ('path', 'full', 27, 35) 2
DCLASS ('path', 'full', 27, 36) 28
DCLASS ('path', 'full', 28, 35) 4
DCLASS ('path', 'full', 28, 36) 173
DCLASS ('path', 'full', 29, 36) 1788
DCLASS ('path', 'split1', 29, 35) 4
DCLASS ('path', 'split1', 29, 36) 575
DCLASS ('random_tree', 'full', 23, 32) 1
DCLASS ('random_tree', 'full', 23, 33) 1
DCLASS ('random_tree', 'full', 26, 36) 2
DCLASS ('random_tree', 'full', 27, 35) 1
DCLASS ('random_tree', 'full', 27, 36) 13
DCLASS ('random_tree', 'full', 28, 35) 6
DCLASS ('random_tree', 'full', 28, 36) 148
DCLASS ('random_tree', 'full', 29, 36) 1828
DCLASS ('random_tree', 'split1', 29, 35) 12
DCLASS ('random_tree', 'split1', 29, 36) 470
DCLASS ('star', 'full', 22, 27) 1
DCLASS ('star', 'full', 23, 32) 2
DCLASS ('star', 'full', 26, 36) 1
DCLASS ('star', 'full', 27, 35) 2
DCLASS ('star', 'full', 27, 36) 23
DCLASS ('star', 'full', 28, 35) 1
DCLASS ('star', 'full', 28, 36) 186
DCLASS ('star', 'full', 29, 36) 1784
DCLASS ('star', 'split1', 29, 35) 3
DCLASS ('star', 'split1', 29, 36) 560
DCLASS ('triangle', 'full', 27, 36) 2
DCLASS ('triangle', 'full', 28, 35) 1
DCLASS ('triangle', 'full', 28, 36) 14
DCLASS ('triangle', 'full', 29, 35) 3
DCLASS ('triangle', 'full', 29, 36) 113
DCLASS ('triangle', 'full', 30, 36) 1867
DCLASS ('triangle', 'split1', 29, 35) 1
DCLASS ('triangle', 'split1', 29, 36) 56
DCLASS ('two_pairs', 'full', 23, 32) 1
DCLASS ('two_pairs', 'full', 24, 32) 1
DCLASS ('two_pairs', 'full', 27, 36) 1
DCLASS ('two_pairs', 'full', 28, 35) 1
DCLASS ('two_pairs', 'full', 28, 36) 12
DCLASS ('two_pairs', 'full', 29, 35) 1
DCLASS ('two_pairs', 'full', 29, 36) 89
DCLASS ('two_pairs', 'full', 30, 36) 1894
DCLASS ('two_pairs', 'split1', 29, 35) 2
DCLASS ('two_pairs', 'split1', 29, 36) 51
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 2
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 2
RCLASS ('cycle_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('cycle_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('cycle_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 4
RCLASS ('cycle_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('cycle_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 19
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 18
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 23
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 9
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 8
RCLASS ('pairs_forced', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 4
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 51
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 9
RCLASS ('pairs_forced', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 7
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 5
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 4
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 2
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 2
RCLASS ('pairs_forced', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 1
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 2
RCLASS ('path', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('path', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 3
RCLASS ('path', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 5
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 2
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 2
RCLASS ('random_tree', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('random_tree', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('random_tree', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 8
RCLASS ('random_tree', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('random_tree', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('random_tree', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 18, 17, 52, 79, 2)) 1
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 2
RCLASS ('star', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 17, 17, 18, 52, 79, 2)) 1
RCLASS ('star', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 1
RCLASS ('star', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 2
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)) 2
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('triangle', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('triangle', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 1, 3, 17, 17, 17, 51, 77, 1)) 3
RCLASS ('triangle', 'random_shared', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 18, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)) 1
RCLASS ('two_pairs', 'ones', (29, 27, 35, 35, 4, 4, 0, 2, 2, 18, 17, 17, 52, 79, 2)) 1
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1)) 2
RCLASS ('two_pairs', 'random_shared', (29, 26, 36, 36, 4, 4, -2, 2, 4, 17, 17, 17, 51, 76, 1)) 1
BEST_FINAL {"exact_geometry": {"stats": [29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2], "edges": [[0, 1, 7], [0, 17, 15], [0, 51, 55], [8, 1, 15], [8, 17, 55], [8, 51, 7], [12, 9, 0], [12, 34, 6], [12, 34, 22], [12, 40, 47], [12, 49, 36], [28, 34, 15], [28, 51, 36], [31, 34, 0], [31, 49, 22], [37, 34, 47], [37, 49, 6], [45, 9, 22], [45, 26, 15], [45, 34, 36], [45, 40, 6], [45, 49, 0], [45, 49, 47], [45, 51, 27], [48, 1, 55], [48, 26, 36], [48, 34, 27], [48, 51, 15], [48, 51, 15]], "weights": [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1], [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0]], "seeds": [[[0, 1, 7], [0, 17, 15], [0, 51, 55], [8, 1, 15], [8, 17, 55], [8, 51, 7], [48, 1, 55], [48, 51, 15]], [[28, 34, 15], [28, 51, 36], [45, 26, 15], [45, 34, 36], [45, 51, 27], [48, 26, 36], [48, 34, 27], [48, 51, 15]], [[12, 9, 0], [12, 34, 22], [12, 49, 36], [31, 34, 0], [31, 49, 22], [45, 9, 22], [45, 34, 36], [45, 49, 0]], [[12, 34, 6], [12, 40, 47], [12, 49, 36], [37, 34, 47], [37, 49, 6], [45, 34, 36], [45, 40, 6], [45, 49, 47]]], "mode": "path", "wmode": "ones"}, "other": {"stats": [29, 26, 36, 36, 4, 4, -2, 0, 2, 17, 17, 17, 51, 78, 1], "edges": [[0, 1, 5], [0, 1, 5], [0, 1, 5], [0, 16, 15], [0, 23, 24], [0, 26, 23], [0, 41, 39], [0, 55, 50], [8, 1, 15], [8, 16, 24], [8, 23, 5], [8, 27, 33], [15, 1, 50], [15, 26, 5], [15, 41, 5], [15, 55, 23], [15, 55, 39], [25, 1, 39], [25, 16, 34], [25, 27, 24], [25, 49, 33], [25, 55, 5], [31, 1, 24], [31, 23, 15], [44, 1, 23], [44, 55, 5], [55, 16, 33], [55, 27, 34], [55, 49, 24]], "weights": [[1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1]], "seeds": [[[0, 1, 5], [0, 16, 15], [0, 23, 24], [8, 1, 15], [8, 16, 24], [8, 23, 5], [31, 1, 24], [31, 23, 15]], [[0, 1, 5], [0, 26, 23], [0, 55, 50], [15, 1, 50], [15, 26, 5], [15, 55, 23], [44, 1, 23], [44, 55, 5]], [[0, 1, 5], [0, 41, 39], [0, 55, 50], [15, 1, 50], [15, 41, 5], [15, 55, 39], [25, 1, 39], [25, 55, 5]], [[8, 16, 24], [8, 27, 33], [25, 16, 34], [25, 27, 24], [25, 49, 33], [55, 16, 33], [55, 27, 34], [55, 49, 24]]], "mode": "star", "wmode": "random_shared"}}
SECONDS 12.824
```

### pairs4.txt

```text
FIELD 4 M7_PAIR_1 1 (15, 14, 18, 18, 2, 2, 0, 0, 0, 9, 9, 9, 27, 42, 2) [(0, 1, 3), (0, 10, 9), (0, 18, 20), (5, 1, 9), (5, 10, 20), (5, 18, 3), (8, 1, 20), (8, 18, 9)] [(0, 10, 9), (0, 14, 16), (3, 5, 16), (3, 10, 8), (3, 14, 9), (17, 5, 9), (17, 10, 16), (17, 14, 8)]
M7_PAIR_2 2 (15, 14, 18, 18, 2, 2, 0, 0, 0, 9, 9, 9, 27, 42, 2) [(0, 1, 3), (0, 10, 9), (0, 18, 20), (5, 1, 9), (5, 10, 20), (5, 18, 3), (8, 1, 20), (8, 18, 9)] [(0, 2, 1), (0, 9, 11), (0, 18, 20), (5, 2, 20), (5, 9, 1), (5, 18, 11), (14, 2, 11), (14, 18, 1)]
POINT_ONLY_CONTROL 3 (30, 28, 36, 36, 4, 4, 0, 0, 0, 18, 18, 18, 54, 84, 2)
ANCHOR_COUNT 64800 DISTINCT_ORDERED_IMAGES 55541 CROSS_OVERLAP [(np.int64(1), 48289), (np.int64(2), 5824), (np.int64(3), 1222), (np.int64(4), 69), (np.int64(5), 27), (np.int64(6), 2), (np.int64(7), 92), (np.int64(8), 14), (np.int64(9), 2)]
LOCAL_SINGLETON_TEST A D 18 tests 45 bad 0
LOCAL_SINGLETON_TEST B D 18 tests 45 bad 0
SINGLE_IDENTIFICATION_ALL 64800 ell 29 D 36 m 26 formal_sigma -2 Qdef_lower_bound 2
DCLASS (np.int64(2), 28, 35) 28
DCLASS (np.int64(2), 28, 36) 5796
DCLASS (np.int64(3), 27, 35) 70
DCLASS (np.int64(3), 27, 36) 1152
DCLASS (np.int64(4), 26, 35) 4
DCLASS (np.int64(4), 26, 36) 65
DCLASS (np.int64(5), 25, 35) 6
DCLASS (np.int64(5), 25, 36) 21
DCLASS (np.int64(6), 24, 36) 2
DCLASS (np.int64(7), 23, 32) 70
DCLASS (np.int64(7), 23, 33) 22
DCLASS (np.int64(8), 22, 27) 10
DCLASS (np.int64(8), 22, 32) 2
DCLASS (np.int64(8), 22, 33) 2
DCLASS (np.int64(9), 21, 27) 2
RCLASS (np.int64(8), 22, 27, 'dependent') 10
RCLASS (np.int64(9), 21, 27, 'dependent') 2
RANK_TESTS 0 BEST null
SECONDS 0.712
```

### pairs5.txt

```text
FIELD 5 M7_PAIR_1 1 (15, 14, 18, 18, 2, 2, 0, 0, 0, 9, 9, 9, 27, 42, 2) [(0, 1, 3), (0, 14, 11), (0, 22, 25), (6, 1, 11), (6, 14, 25), (6, 22, 3), (30, 1, 25), (30, 22, 11)] [(6, 10, 9), (6, 22, 3), (6, 30, 24), (16, 10, 24), (16, 22, 9), (16, 30, 3), (21, 10, 3), (21, 30, 9)]
M7_PAIR_2 2 (15, 14, 18, 18, 2, 2, 0, 0, 0, 9, 9, 9, 27, 42, 2) [(0, 1, 3), (0, 12, 11), (0, 22, 24), (6, 1, 11), (6, 12, 24), (6, 22, 3), (19, 1, 24), (19, 22, 11)] [(0, 11, 14), (0, 16, 17), (0, 22, 24), (7, 11, 24), (7, 16, 14), (10, 11, 17), (10, 16, 24), (10, 22, 14)]
POINT_ONLY_CONTROL 4 (30, 28, 36, 36, 4, 4, 0, 0, 0, 18, 18, 18, 54, 84, 2)
ANCHOR_COUNT 135000 DISTINCT_ORDERED_IMAGES 125150 CROSS_OVERLAP [(np.int64(1), 116709), (np.int64(2), 7285), (np.int64(3), 1055), (np.int64(4), 52), (np.int64(5), 1), (np.int64(7), 42), (np.int64(8), 5), (np.int64(9), 1)]
LOCAL_SINGLETON_TEST A D 18 tests 45 bad 0
LOCAL_SINGLETON_TEST B D 18 tests 45 bad 0
SINGLE_IDENTIFICATION_ALL 135000 ell 29 D 36 m 26 formal_sigma -2 Qdef_lower_bound 2
DCLASS (np.int64(2), 28, 35) 43
DCLASS (np.int64(2), 28, 36) 7242
DCLASS (np.int64(3), 27, 35) 82
DCLASS (np.int64(3), 27, 36) 973
DCLASS (np.int64(4), 26, 35) 6
DCLASS (np.int64(4), 26, 36) 46
DCLASS (np.int64(5), 25, 35) 1
DCLASS (np.int64(7), 23, 32) 34
DCLASS (np.int64(7), 23, 33) 8
DCLASS (np.int64(8), 22, 27) 3
DCLASS (np.int64(8), 22, 32) 2
DCLASS (np.int64(9), 21, 27) 1
RCLASS (np.int64(8), 22, 27, 'dependent') 3
RCLASS (np.int64(9), 21, 27, 'dependent') 1
RANK_TESTS 0 BEST null
SECONDS 0.979
```

### pairs7.txt

```text
FIELD 7 M7_PAIR_1 1 (15, 14, 18, 18, 2, 2, 0, 0, 0, 9, 9, 9, 27, 42, 2) [(0, 1, 4), (0, 21, 15), (0, 44, 45), (8, 1, 15), (8, 21, 45), (8, 44, 4), (24, 1, 45), (24, 44, 15)] [(8, 12, 13), (8, 21, 45), (8, 43, 50), (37, 21, 50), (37, 43, 13), (46, 12, 50), (46, 21, 13), (46, 43, 45)]
M7_PAIR_2 1 (15, 14, 18, 18, 2, 2, 0, 0, 0, 9, 9, 9, 27, 42, 2) [(0, 1, 3), (0, 20, 15), (0, 37, 42), (8, 1, 15), (8, 20, 42), (8, 37, 3), (49, 1, 42), (49, 37, 15)] [(8, 1, 15), (8, 24, 32), (8, 47, 20), (13, 24, 15), (13, 47, 32), (39, 1, 32), (39, 24, 20), (39, 47, 15)]
POINT_ONLY_CONTROL 2 (30, 28, 36, 36, 4, 4, 0, 0, 0, 18, 18, 18, 54, 84, 2)
ANCHOR_COUNT 396900 DISTINCT_ORDERED_IMAGES 387278 CROSS_OVERLAP [(np.int64(1), 378287), (np.int64(2), 8409), (np.int64(3), 561), (np.int64(4), 12), (np.int64(7), 8), (np.int64(8), 1)]
LOCAL_SINGLETON_TEST A D 18 tests 45 bad 0
LOCAL_SINGLETON_TEST B D 18 tests 45 bad 0
SINGLE_IDENTIFICATION_ALL 396900 ell 29 D 36 m 26 formal_sigma -2 Qdef_lower_bound 2
DCLASS (np.int64(2), 28, 35) 101
DCLASS (np.int64(2), 28, 36) 8308
DCLASS (np.int64(3), 27, 35) 39
DCLASS (np.int64(3), 27, 36) 522
DCLASS (np.int64(4), 26, 35) 1
DCLASS (np.int64(4), 26, 36) 11
DCLASS (np.int64(7), 23, 32) 6
DCLASS (np.int64(7), 23, 33) 2
DCLASS (np.int64(8), 22, 27) 1
RCLASS (np.int64(8), 22, 27, 'dependent') 1
RANK_TESTS 0 BEST null
SECONDS 1.804
```

### simple_patterns.txt

```text
HYPERGRAPH [(0, 1), (0, 2), (0, 3)] ell 29 components 1 required_loss 1 signatures 13 assignments 172032 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (1, 2)] ell 29 components 2 required_loss 1 signatures 64 assignments 175616 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 3), (1, 2)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (0, 3), (1, 2)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 2)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (1, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 3), (1, 3)] ell 29 components 2 required_loss 1 signatures 64 assignments 175616 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 3), (1, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (1, 2), (1, 3)] ell 29 components 1 required_loss 1 signatures 13 assignments 172032 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (1, 2), (1, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (1, 2), (1, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (1, 2), (1, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 3), (1, 2), (1, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 3), (1, 2), (1, 3)] ell 28 components 1 required_loss 2 signatures 256 assignments 9834496 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)] ell 27 components 1 required_loss 3 signatures 2704 assignments 354041856 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (2, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 3), (2, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (0, 3), (2, 3)] ell 29 components 2 required_loss 1 signatures 64 assignments 175616 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (1, 2), (2, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (1, 2), (2, 3)] ell 29 components 1 required_loss 1 signatures 13 assignments 172032 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (1, 2), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (1, 2), (2, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 3), (1, 2), (2, 3)] ell 28 components 1 required_loss 2 signatures 256 assignments 9834496 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 3), (1, 2), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)] ell 27 components 1 required_loss 3 signatures 2704 assignments 354041856 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (1, 3), (2, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (1, 3), (2, 3)] ell 29 components 1 required_loss 1 signatures 16 assignments 200704 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (1, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 256 assignments 9834496 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (1, 3), (2, 3)] ell 29 components 1 required_loss 1 signatures 13 assignments 172032 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 3), (1, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 3), (1, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 3), (2, 3)] ell 27 components 1 required_loss 3 signatures 2704 assignments 354041856 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(1, 2), (1, 3), (2, 3)] ell 29 components 2 required_loss 1 signatures 64 assignments 175616 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (1, 2), (1, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (1, 2), (1, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)] ell 27 components 1 required_loss 3 signatures 2704 assignments 354041856 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (1, 2), (1, 3), (2, 3)] ell 28 components 1 required_loss 2 signatures 208 assignments 8429568 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 3), (1, 2), (1, 3), (2, 3)] ell 27 components 1 required_loss 3 signatures 2704 assignments 354041856 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)] ell 27 components 1 required_loss 3 signatures 2704 assignments 354041856 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)] ell 26 components 1 required_loss 4 signatures 28561 assignments 12745506816 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (0, 1, 2)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(1, 3), (0, 1, 2)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 3), (1, 3), (0, 1, 2)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(2, 3), (0, 1, 2)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 3), (2, 3), (0, 1, 2)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(1, 3), (2, 3), (0, 1, 2)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (1, 3), (2, 3), (0, 1, 2)] ell 27 components 1 required_loss 3 signatures 832 assignments 59006976 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 1, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(1, 2), (0, 1, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (1, 2), (0, 1, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(2, 3), (0, 1, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (2, 3), (0, 1, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(1, 2), (2, 3), (0, 1, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (1, 2), (2, 3), (0, 1, 3)] ell 27 components 1 required_loss 3 signatures 832 assignments 59006976 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(1, 2), (0, 2, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (1, 2), (0, 2, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(1, 3), (0, 2, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (1, 3), (0, 2, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(1, 2), (1, 3), (0, 2, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (1, 2), (1, 3), (0, 2, 3)] ell 27 components 1 required_loss 3 signatures 832 assignments 59006976 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (1, 2, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 2), (1, 2, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 2), (1, 2, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 3), (1, 2, 3)] ell 29 components 1 required_loss 1 signatures 4 assignments 28672 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH [(0, 1), (0, 3), (1, 2, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 2), (0, 3), (1, 2, 3)] ell 28 components 1 required_loss 2 signatures 64 assignments 1404928 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1), (0, 2), (0, 3), (1, 2, 3)] ell 27 components 1 required_loss 3 signatures 832 assignments 59006976 max_loss_by_q [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH [(0, 1, 2, 3)] ell 29 components 1 required_loss 1 signatures 1 assignments 4096 max_loss_by_q [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH_COUNTS 71 [((26, 1), 1), ((27, 1), 10), ((28, 1), 27), ((29, 1), 29), ((29, 2), 4)]
CLASS (4, 26, 1, 0, 'assignments') 12737917440
CLASS (4, 26, 1, 0, 'signatures') 28375
CLASS (4, 26, 1, 1, 'assignments') 7589376
CLASS (4, 26, 1, 1, 'signatures') 186
CLASS (4, 27, 1, 0, 'assignments') 2359579776
CLASS (4, 27, 1, 0, 'signatures') 19216
CLASS (4, 27, 1, 1, 'assignments') 699264
CLASS (4, 27, 1, 1, 'signatures') 336
CLASS (4, 28, 1, 0, 'assignments') 147501168
CLASS (4, 28, 1, 0, 'signatures') 3951
CLASS (4, 28, 1, 1, 'assignments') 16272
CLASS (4, 28, 1, 1, 'signatures') 81
CLASS (4, 29, 1, 0, 'assignments') 3444736
CLASS (4, 29, 1, 0, 'signatures') 293
CLASS (4, 29, 2, 0, 'assignments') 702368
CLASS (4, 29, 2, 0, 'signatures') 244
CLASS (4, 29, 2, 1, 'assignments') 96
CLASS (4, 29, 2, 1, 'signatures') 12
CLASS (5, 26, 1, 0, 'assignments') 12737917440
CLASS (5, 26, 1, 0, 'signatures') 28375
CLASS (5, 26, 1, 1, 'assignments') 7589376
CLASS (5, 26, 1, 1, 'signatures') 186
CLASS (5, 27, 1, 0, 'assignments') 2359579776
CLASS (5, 27, 1, 0, 'signatures') 19216
CLASS (5, 27, 1, 1, 'assignments') 699264
CLASS (5, 27, 1, 1, 'signatures') 336
CLASS (5, 28, 1, 0, 'assignments') 147501168
CLASS (5, 28, 1, 0, 'signatures') 3951
CLASS (5, 28, 1, 1, 'assignments') 16272
CLASS (5, 28, 1, 1, 'signatures') 81
CLASS (5, 29, 1, 0, 'assignments') 3444736
CLASS (5, 29, 1, 0, 'signatures') 293
CLASS (5, 29, 2, 0, 'assignments') 702368
CLASS (5, 29, 2, 0, 'signatures') 244
CLASS (5, 29, 2, 1, 'assignments') 96
CLASS (5, 29, 2, 1, 'signatures') 12
CLASS (7, 26, 1, 0, 'assignments') 12737917440
CLASS (7, 26, 1, 0, 'signatures') 28375
CLASS (7, 26, 1, 1, 'assignments') 7589376
CLASS (7, 26, 1, 1, 'signatures') 186
CLASS (7, 27, 1, 0, 'assignments') 2359579776
CLASS (7, 27, 1, 0, 'signatures') 19216
CLASS (7, 27, 1, 1, 'assignments') 699264
CLASS (7, 27, 1, 1, 'signatures') 336
CLASS (7, 28, 1, 0, 'assignments') 147501168
CLASS (7, 28, 1, 0, 'signatures') 3951
CLASS (7, 28, 1, 1, 'assignments') 16272
CLASS (7, 28, 1, 1, 'signatures') 81
CLASS (7, 29, 1, 0, 'assignments') 3444736
CLASS (7, 29, 1, 0, 'signatures') 293
CLASS (7, 29, 2, 0, 'assignments') 702368
CLASS (7, 29, 2, 0, 'signatures') 244
CLASS (7, 29, 2, 1, 'assignments') 96
CLASS (7, 29, 2, 1, 'signatures') 12
ELIGIBLE_BOUND (4, 29, 2, 'assignments') 96
ELIGIBLE_BOUND (4, 29, 2, 'signatures') 12
ELIGIBLE_BOUND (5, 29, 2, 'assignments') 96
ELIGIBLE_BOUND (5, 29, 2, 'signatures') 12
ELIGIBLE_BOUND (7, 29, 2, 'assignments') 96
ELIGIBLE_BOUND (7, 29, 2, 'signatures') 12
MAX (4, 26, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1, 2), (), ())])
MAX (4, 27, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], [((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1), (), ()), ((0, 1), (), ())])
MAX (4, 28, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2)], [((), (), (0, 1)), ((), (), (0, 1)), ((), (), (0, 1)), ((), (), ())])
MAX (4, 29, 1) (0, [(0, 1), (0, 2), (0, 3)], [((0, 1, 2), (), ()), ((), (), ()), ((), (), ()), ((), (), ())])
MAX (4, 29, 2) (1, [(0, 1), (0, 2), (1, 2)], [((), (), (0, 1)), ((), (), (0, 1)), ((), (), (0, 1)), ((), (), ())])
MAX (5, 26, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1, 2), (), ())])
MAX (5, 27, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], [((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1), (), ()), ((0, 1), (), ())])
MAX (5, 28, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2)], [((), (), (0, 1)), ((), (), (0, 1)), ((), (), (0, 1)), ((), (), ())])
MAX (5, 29, 1) (0, [(0, 1), (0, 2), (0, 3)], [((0, 1, 2), (), ()), ((), (), ()), ((), (), ()), ((), (), ())])
MAX (5, 29, 2) (1, [(0, 1), (0, 2), (1, 2)], [((), (), (0, 1)), ((), (), (0, 1)), ((), (), (0, 1)), ((), (), ())])
MAX (7, 26, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1, 2), (), ())])
MAX (7, 27, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], [((0, 1, 2), (), ()), ((0, 1, 2), (), ()), ((0, 1), (), ()), ((0, 1), (), ())])
MAX (7, 28, 1) (1, [(0, 1), (0, 2), (0, 3), (1, 2)], [((), (), (0, 1)), ((), (), (0, 1)), ((), (), (0, 1)), ((), (), ())])
MAX (7, 29, 1) (0, [(0, 1), (0, 2), (0, 3)], [((0, 1, 2), (), ()), ((), (), ()), ((), (), ()), ((), (), ())])
MAX (7, 29, 2) (1, [(0, 1), (0, 2), (1, 2)], [((), (), (0, 1)), ((), (), (0, 1)), ((), (), (0, 1)), ((), (), ())])
MATRIX_CACHE 4 patterns 10 nonzero_fillings 96
MATRIX_CACHE 5 patterns 10 nonzero_fillings 184
MATRIX_CACHE 7 patterns 10 nonzero_fillings 480
SECONDS 1.376
```

### exact29.txt

```text
SINGLE_SEED_CONTROLS 4 [((8, 8, 9, 9, 1, 1, 1, 1, 0, 5, 5, 5, 15, 23, 2), 24)]
SINGLE_SEED_CONTROLS 5 [((8, 8, 9, 9, 1, 1, 1, 1, 0, 5, 5, 5, 15, 23, 2), 54)]
SINGLE_SEED_CONTROLS 7 [((8, 8, 9, 9, 1, 1, 1, 1, 0, 5, 5, 5, 15, 23, 2), 150)]
HYPERGRAPH ((0, 1, 2, 3),) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (0, 1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (1, 2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (0, 1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (0, 2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (1, 2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 3), (0, 1, 2)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 3), (0, 1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (0, 2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (1, 2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((1, 2), (0, 1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (0, 1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((1, 2), (0, 2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((1, 2), (1, 2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 3), (0, 1, 2)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((1, 3), (0, 1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 3), (0, 2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((1, 3), (1, 2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((2, 3), (0, 1, 2)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((2, 3), (0, 1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((2, 3), (0, 2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((2, 3), (1, 2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1), (0, 1)) max_pair_overlap 3 components 3 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1), (0, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1), (0, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1), (1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 1), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 2), (0, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 2), (0, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (0, 2), (1, 2)) max_pair_overlap 1 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 2), (1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (0, 2), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (0, 3), (0, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 3), (1, 2)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (0, 3), (1, 3)) max_pair_overlap 1 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (0, 3), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (1, 2), (1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (1, 2), (1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (1, 2), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (1, 3), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 1), (1, 3), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 1), (2, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 2), (0, 2)) max_pair_overlap 3 components 3 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 2), (0, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 2), (1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 2), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 2), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 3), (0, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (0, 3), (1, 2)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (0, 3), (1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (0, 3), (2, 3)) max_pair_overlap 1 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (1, 2), (1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (1, 2), (1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (1, 2), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (1, 3), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 2), (1, 3), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 2), (2, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (0, 3), (0, 3)) max_pair_overlap 3 components 3 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (0, 3), (1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (0, 3), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (0, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (1, 2), (1, 2)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (1, 2), (1, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 3), (1, 2), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 3), (1, 3), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((0, 3), (1, 3), (2, 3)) max_pair_overlap 1 components 1 max_loss [(4, 0), (5, 0), (7, 0)]
HYPERGRAPH ((0, 3), (2, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (1, 2), (1, 2)) max_pair_overlap 3 components 3 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (1, 2), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (1, 2), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (1, 3), (1, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (1, 3), (2, 3)) max_pair_overlap 1 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 2), (2, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 3), (1, 3), (1, 3)) max_pair_overlap 3 components 3 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 3), (1, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((1, 3), (2, 3), (2, 3)) max_pair_overlap 2 components 2 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH ((2, 3), (2, 3), (2, 3)) max_pair_overlap 3 components 3 max_loss [(4, 1), (5, 1), (7, 1)]
HYPERGRAPH_COUNTS [((1, 1), 29), ((1, 2), 4), ((2, 2), 42), ((3, 3), 6)]
CLASS (4, 1, 1, 0, 'assignments') 3444736
CLASS (4, 1, 1, 0, 'signatures') 293
CLASS (4, 1, 2, 0, 'assignments') 702368
CLASS (4, 1, 2, 0, 'signatures') 244
CLASS (4, 1, 2, 1, 'assignments') 96
CLASS (4, 1, 2, 1, 'signatures') 12
CLASS (4, 2, 2, 0, 'assignments') 5098368
CLASS (4, 2, 2, 0, 'signatures') 1410
CLASS (4, 2, 2, 1, 'assignments') 19584
CLASS (4, 2, 2, 1, 'signatures') 126
CLASS (4, 3, 3, 0, 'assignments') 667008
CLASS (4, 3, 3, 0, 'signatures') 942
CLASS (4, 3, 3, 1, 'assignments') 10368
CLASS (4, 3, 3, 1, 'signatures') 72
CLASS (5, 1, 1, 0, 'assignments') 3444736
CLASS (5, 1, 1, 0, 'signatures') 293
CLASS (5, 1, 2, 0, 'assignments') 702368
CLASS (5, 1, 2, 0, 'signatures') 244
CLASS (5, 1, 2, 1, 'assignments') 96
CLASS (5, 1, 2, 1, 'signatures') 12
CLASS (5, 2, 2, 0, 'assignments') 5098368
CLASS (5, 2, 2, 0, 'signatures') 1410
CLASS (5, 2, 2, 1, 'assignments') 19584
CLASS (5, 2, 2, 1, 'signatures') 126
CLASS (5, 3, 3, 0, 'assignments') 667008
CLASS (5, 3, 3, 0, 'signatures') 942
CLASS (5, 3, 3, 1, 'assignments') 10368
CLASS (5, 3, 3, 1, 'signatures') 72
CLASS (7, 1, 1, 0, 'assignments') 3444736
CLASS (7, 1, 1, 0, 'signatures') 293
CLASS (7, 1, 2, 0, 'assignments') 702368
CLASS (7, 1, 2, 0, 'signatures') 244
CLASS (7, 1, 2, 1, 'assignments') 96
CLASS (7, 1, 2, 1, 'signatures') 12
CLASS (7, 2, 2, 0, 'assignments') 5098368
CLASS (7, 2, 2, 0, 'signatures') 1410
CLASS (7, 2, 2, 1, 'assignments') 19584
CLASS (7, 2, 2, 1, 'signatures') 126
CLASS (7, 3, 3, 0, 'assignments') 667008
CLASS (7, 3, 3, 0, 'signatures') 942
CLASS (7, 3, 3, 1, 'assignments') 10368
CLASS (7, 3, 3, 1, 'signatures') 72
ELIGIBLE_SIGNATURE_CHECKS [((4, 1, 2), 1), ((4, 2, 2), 1), ((4, 3, 3), 1), ((5, 1, 2), 1), ((5, 2, 2), 1), ((5, 3, 3), 1), ((7, 1, 2), 1), ((7, 2, 2), 1), ((7, 3, 3), 1)]
SECONDS 0.863
```

### double4.txt

```text
FIELD 4 source_fan_orderings 144 distinct_normalized_images 12
SEED 2 2 cases 12 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 2), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 3 cases 12 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 2), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 2 cases 12 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 2), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 3 cases 12 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 2), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 2), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
DCOUNTS [((2, 17), 12), ((2, 18), 24), ((3, 17), 24), ((3, 18), 48), ((8, 17), 12), ((8, 18), 24)]
RANK_COUNTS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4)]
SECONDS 0.448
```

### double5.txt

```text
FIELD 5 source_fan_orderings 324 distinct_normalized_images 27
SEED 2 2 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 3 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 4 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 2 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 3 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 4 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 2 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 3 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 4 cases 27 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 4), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 4), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
DCOUNTS [((2, 17), 108), ((2, 18), 324), ((3, 17), 108), ((3, 18), 324), ((8, 17), 27), ((8, 18), 81)]
RANK_COUNTS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 36), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 36), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 36), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 36), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 36), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 36), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 9), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 9), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 9)]
SECONDS 2.183
```

### double7.txt

```text
FIELD 7 source_fan_orderings 900 distinct_normalized_images 75
SEED 2 2 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 3 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 4 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 5 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 2 6 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 2 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 3 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 4 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 5 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 3 6 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 2 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 3 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 4 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 5 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 4 6 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 5 2 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 5 3 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 5 4 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 5 5 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 5 6 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 6 2 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 6 3 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 6 4 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 6 5 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
SEED 6 6 cases 75 RANKS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 16), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 16), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 8), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 8), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 1), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 1)]
DCOUNTS [((2, 17), 1200), ((2, 18), 6000), ((3, 17), 600), ((3, 18), 3000), ((8, 17), 75), ((8, 18), 375)]
RANK_COUNTS [((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 400), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 400), ((2, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 400), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 200), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 200), ((3, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 200), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 8, 9, 25, 38, 2)), 25), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 8, 9, 8, 25, 38, 2)), 25), ((8, (14, 13, 17, 17, 2, 2, 0, 1, 1, 9, 8, 8, 25, 38, 2)), 25)]
SECONDS 18.209
```

### check_best.txt

```text
INDEPENDENT_RANKS 4 (31, 27, 18, 17, 17, 52, 80) N,T,P1,P2,P3,W,U
Q_RELATION 4 W_coeffs [3, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 3, 0, 2, 0, 0, 0, 0, 0, 2, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 2, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0] Q_coeffs [1, 2, 3, 0, 0, 0, 0, 0, 0, 3, 2, 1, 0, 0, 0, 0, 0, 2, 3, 0, 1, 0, 0, 0, 0, 0, 3, 2, 1]
ALL_FIXED_GEOMETRY_RATIOS 4 choices 3 tests 27 classes [((35, (29, 27, 35, 35, 4, 4, 0, 1, 1, 18, 17, 17, 52, 80, 2)), 9), ((36, 'not_target'), 18)]
INDEPENDENT_RANKS 5 (31, 27, 17, 17, 18, 52, 80) N,T,P1,P2,P3,W,U
Q_RELATION 5 W_coeffs [0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 1, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 4, 0, 3, 0, 1, 1, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 2, 0, 3, 4, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] Q_coeffs [0, 0, 0, 0, 0, 0, 0, 3, 2, 2, 0, 3, 0, 4, 1, 0, 0, 1, 4, 0, 0, 0, 4, 0, 0, 1, 4, 1, 0]
ALL_FIXED_GEOMETRY_RATIOS 5 choices 3 tests 64 classes [((35, (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)), 16), ((36, 'not_target'), 48)]
INDEPENDENT_RANKS 7 (31, 27, 17, 17, 18, 52, 80) N,T,P1,P2,P3,W,U
Q_RELATION 7 W_coeffs [0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 2, 0, 1, 0, 4, 0, 5, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 4, 2, 3, 0, 0, 0, 1, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 5, 6, 4, 0, 0, 0, 3, 5, 4, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] Q_coeffs [0, 0, 0, 0, 0, 0, 1, 4, 6, 3, 0, 0, 0, 5, 2, 6, 1, 3, 0, 0, 6, 4, 1, 0, 0, 0, 0, 0, 0]
ALL_FIXED_GEOMETRY_RATIOS 7 choices 3 tests 216 classes [((35, (29, 27, 35, 35, 4, 4, 0, 1, 1, 17, 17, 18, 52, 80, 2)), 36), ((36, 'not_target'), 180)]
```

