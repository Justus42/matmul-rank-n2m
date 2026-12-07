Außerhalb der Stufen, ungeprüft, kein Status.

# Zwischenbericht: Kompression mit Zusammenlegen und gemeinsame biorthogonale Ergänzung

**übernommen (Quelle)** — Auftrag `erkundung/auftrag-chatgpt-ergaenzung-kompression.md`, `Justus42/matmul-rank-n2m`, `main`, festgehaltener Commit [`78affc854e57b7366518b53153a748ec116d9998`](https://github.com/Justus42/matmul-rank-n2m/commit/78affc854e57b7366518b53153a748ec116d9998). Auftrag nach der Rückfrage von Justus als Zwischenbericht abgeliefert. Keine Repo-Änderung.

**hergeleitet (Prosa)** — Urteil A: Das körperunabhängige Gruppenkriterium ist hergeleitet; sämtliche vier Ausgangstensoren sowie die vollständige Koordinatensuche für k=1,2 mit Gruppierung nach proportionalem ersten Faktor sind exakt nachgerechnet. Die Maxima in diesem eingeschränkten Suchraum sind 4 bzw. 9. Der früher gemeldete 35-Term-Zeuge ist noch nicht reproduziert. Keine JSON-Datei als vermeintlicher Kompressionszeuge.

**hergeleitet (Prosa)** — Urteil B: Die Positivkontrolle HK5 (Defekt null) liefert eine vollständige biorthogonale Basis aus den vorhandenen Faktoren. Ein neuer linearer notwendiger Test für die gemeinsame Ergänzung ist formuliert. **offen:** Seine Auswertung am ausgewählten F5-Kern und damit das verlangte Ausschlusszertifikat bzw. ein gemeinsamer Zeuge fehlen. Die frühere Nullmessung wird nicht als Ausschluss gewertet.

## A. Exakter Gewinn

**hergeleitet (Prosa)** — Sei T = Σ_i a_i ⊗ b_i ⊗ c_i eine Zerlegung mit r nichtverschwindenden Summanden und sei (J,Q) eine formatgetreue Restriktion mit A fest, also Q(A⊗I)J = A⊗I für alle A. Setze b'_i=b_i J, c'_i=Q c_i. D={i : b'_i=0 oder c'_i=0} ist die Menge unmittelbar entfallender Produkte. Sei ℘ eine Partition der übrigen Indizes, wobei jeder Block entweder einelementig ist oder in einem gewählten Slot eine gemeinsame projektive Faktorlinie besitzt. Beispielsweise a_i=λ_i a_G für i∈G. Dann ist der gesamte Gruppenanteil a_G ⊗ M_G mit M_G=Σ_{i∈G} λ_i b'_i ⊗ c'_i. Als Matrix über K hat M_G Rang h_G. Eine Rangfaktorisierung liefert genau h_G einfache Tensoren mit a_G als gemeinsamem Faktor, und weniger sind nicht möglich (Matrixabflachung). Das gilt in jeder Charakteristik, ebenso bei gemeinsamem zweiten oder dritten Faktor, nach entsprechender Permutation. Somit lautet die exakt erzielte Einsparung

$$g(J,Q,\mathcal P)=|D|+\sum_{G\in\mathcal P}(|G|-h_G)=r-\sum_{G\in\mathcal P}h_G.$$

**hergeleitet (Prosa)** — Disjunktheit ist entscheidend: derselbe Term darf nicht in zwei Einsparungen auftauchen. Mehrere nacheinander angewandte Gruppenschritte sind möglich, aber dann sind neue Faktoren, Gruppen und Indizes zu verwenden. Der reine Löschwert von (C) ergibt sich bei einelementigen Gruppen. Für die einfache gemeinsame Spaltenrestriktion genügt die Konstruktion aus (C), um eine Löschmenge zu realisieren; sie fixiert jedoch nicht notwendigerweise den Wert der Gruppenränge. Der Rang hängt von der konkreten Wahl der Restriktion ab, nicht nur von ihren gelöschten Indizes. Für eine gemeinsame Faktorfläche der Dimension >1 gilt die Ersetzung durch den Rang einer einzigen Matrix im Allgemeinen nicht. Eine stets gültige obere Schranke für die Kosten ist die Summe der Matrixränge der Slices bezüglich einer gewählten Basis dieser Fläche; man kann über die Basis minimieren. Exakte Kosten bei allgemeinen Gruppen sind ihr Tensorrang, nicht ihr Abflachungsrang. Das ist eine begriffliche Grenze der vorgeschlagenen Erweiterung.

**hergeleitet (Prosa)** — Ist die Eingabe ganzzahlig und sind die Restriktionen ganzzahlig, so ist der resultierende Gruppentensor ganzzahlig. Eine ganzzahlige Matrix kann mittels Smith-Normalform mit genau ihrem rationalen Rang in ganzzahlige äußere Produkte zerlegt werden (unimodulare Links- und Rechtsumformung und ganzzahlige Diagonale). Dafür ist zunächst eine primitive ganzzahlige gemeinsame Faktorlinie zu wählen; dann sind die Skalare der ganzzahligen Faktoren ganzzahlig. Die Identität gilt danach über jedem Körper. Der optimale Gewinn über einem gegebenen Körper kann sich durch Rangabfall oder zusätzliche projektive Gleichheiten ändern.

## A1/A3. Rechenstand

**hergeleitet (Prosa)** — Vier JSON-Dateien vom festen Commit vollständig als strukturierte Daten abgerufen. Für die lokale Rechnung wurden die Koeffizienten verlustfrei in eine kompakte Textdarstellung übertragen; die nachstehende Brent-Prüfung prüft sämtliche Koeffizienten dieser Arbeitskopien. Die unabhängige byteweise Reproduktion aus den Originaldateien bleibt der Gegenlese vorbehalten. Die Ausgabe des tatsächlich ausgeführten Programms steht unten.

| m | k | Maximum über sämtliche Koordinatenrestriktionen und gemeinsame u-Linien (Q) | Gewinn − 5k |
|---:|---:|---:|---:|
| 5 | 1 | 4 | −1 |
| 5 | 2 | 9 | −1 |
| 6 | 1 | 4 | −1 |
| 6 | 2 | 9 | −1 |
| 7 | 1 | 4 | −1 |
| 7 | 2 | 9 | −1 |
| 8 | 1 | 4 | −1 |
| 8 | 2 | 9 | −1 |

**hergeleitet (Prosa)** — Das ist eine vollständige Aufzählung aller binom(m,k) Standardkoordinatenmengen für genau die angegebene Gruppierungsregel, nicht aller formatgetreuen J,Q. Die gemeinsamen u-Linien sind eine Partition; Aufteilen eines Blocks kann dessen Matrixrangkosten nicht senken (Subadditivität des Matrixrangs). Deshalb ist innerhalb dieser festen Regel keine bessere Unterpartition zu übersehen. Für m=8,k=1 wurde zusätzlich eine feste Folge aller drei Slots an allen acht Koordinatenrestriktionen geprüft, ohne Zusatzgewinn. Eine orientierende Suche nach gleichförmigen Restriktionen mit h,l aus den Linien e_i und e_i±e_j sowie h·l=±1 brachte ebenfalls keinen Kandidaten mit Gewinn ≥5 und Gruppierung nach u. Diese Zusatzsuche nutzte numerische Ränge als Filter und ist kein exaktes Ausschlusszertifikat.

**offen** — A1: Der konkrete 35-Term-Zeuge aus der früheren Chatmeldung samt seiner Restriktion, vier entfernten und drei umgruppierten Termen ist nicht rekonstruiert. Die gemeldete frühere Rechnung darf nicht als neue Verifikation übernommen werden. Der hier erhaltene erste 36-Term-Kandidat hat bei Entfernen der ersten Spalte die Produkte 1,2,18,38 verloren. Die gesuchte weitere Reduktion fehlt. Das vorhandene 35-Term-Verfahren für m=7 ist nicht der gesuchte abgeleitete Zeuge und wird nicht als solcher ausgegeben.

**offen** — A3: Gesamtmaxima für freie formatgetreue Restriktionen (insbesondere die nichtspalteneinheitlichen Normalformen des Spaltenlemmas und gemischte Fälle bei k=2) und freie Gruppierungen in allen Slots wurden nicht ermittelt. Es ist nicht entschieden, ob Rate 5 bei m=5,6,7 erreichbar ist. Die Frage „Warum nicht bei m=5?“ kann derzeit nur für den eingeschränkten Koordinatentest beantwortet werden: keine der 5 bzw. 10 Restriktionen liefert die notwendige Gruppeneinsparung. Ein körperunabhängiger Ausschluss wäre ein neuer Satz und folgt daraus nicht.

## A4. P(c)

**hergeleitet (Prosa)** — Die erweiterte Aussage P*(c) verlangt für jedes minimale kurze Gegenverfahren geeignete formatgetreue J,Q der Kodimension 1≤k≤m−3 und eine disjunkte Partition mit g≥ck. P(c) aus §6 des Kompressionsberichts impliziert P*(c) durch einelementige Gruppen. Umgekehrt ist diese Implikation nicht hergeleitet. Ist r<cm−C und g≥ck, so ist r−g<c(m−k)−C; man erhält ein kürzeres Verfahren derselben verbotenen Klasse, was der Minimalität der Breite widerspricht. Für c=5 und kleinste Gegenverfahren funktioniert derselbe Schluss ohne C. Wichtig: Ist die neue Zerlegung nicht minimal in ihrer Breite, kann man sie durch eine minimale ersetzen, was die Ungleichung nur verbessert.

**offen** — Das Hindernis verschiebt sich auf die gemeinsame Existenz einer guten Restriktion und hinreichend vieler rangdefizitärer disjunkter Gruppen. Die bisherigen strukturellen Daten zu den Trägerräumen allein liefern keine Kontrolle über die Gruppenränge. Die schwächere Zielbedingung P*(c) ist mathematisch leichter zu erfüllen; eine quantitative Aussage darüber, wie viel leichter sie im Defizitregime ist, fehlt. Insbesondere gibt ein 35-Term-Zeuge, sobald er reproduziert ist, noch keine allgemeine Steigung.

## B. Gemeinsame biorthogonale Ergänzung

**übernommen (Quelle)** — `antigravity-ergaenzung.md`, §§1, 4.7, 5: Beim ausgewählten F5-Kern m=4, ell=6, Δ_A=1 sind beide Ergänzungsräume 13-dimensional; die ausgewählten Basen besitzen 82 nichtverschwindende Kreuzblöcke. Der F10007-Test besitzt 78 solche Blöcke. Das sind keine Ausschlüsse einer alternativen Basiswahl.

**hergeleitet (Prosa)** — Sei L0 die augmentierte 25×12-Matrix der Kernspalten und R0 die 12×25-Matrix der zugehörigen Dualzeilen. R0 L0=I_12. Setze E=ker R0, F=ker L0^T (als Zeilen aufgefasst), P=I_25−L0 R0. Dann ist P der Projektor auf E mit Kern im L0. Die gesuchte gemeinsame Ergänzung ist äquivalent zu

$$P=\sum_{i=1}^{13} c_i d_i,$$

wobei c_i∈E zulässige augmentierte Rang-eins-Spalten und d_i∈F zulässige augmentierte Dualzeilen (in der Notation des Quellberichts) sind. Denn aus dieser Gleichung, Rang P=13 und genau 13 äußeren Produkten folgen unabhängige Spalten und Zeilen. Für C=(c_i), D=(d_i) folgt P C=C, also C D C=C; Injektivität von C gibt D C=I. Umgekehrt folgt die Projektoridentität aus einer solchen biorthogonalen Basis. Die Diagonale muss nicht separat normalisiert werden. Für die Notwendigkeit genügt es, die Zulässigkeit zunächst wegzulassen und nur die gemischten Orthogonalitäten zu fordern.

**hergeleitet (Prosa)** — Hieraus folgt ein neuer linearer Ausschlusstest, der mehr Information als die beiden separaten Spanns benutzt: Für jeden projektiven x∈P²(K) definiere E_x⊆E als linearen Raum der augmentierten Spalten mit physischem Anteil x⊗B, einschließlich B=0. Analog F_y⊆F für y∈P¹(K), physischer Anteil y⊗C. Für jedes x,y und Basisvektoren e∈E_x,f∈F_y bilde die 625-Koordinaten-Vektorisierung von ef. Sei H deren Spann. Jede gemeinsame Ergänzung erzwingt vec(P)∈H. Ein lineares Funktional auf den 625 Koordinaten, welches alle ef annulliert, aber P nicht, ist ein exaktes Ausschlusszertifikat. Man darf die Räume auch um physische Nullanteile erweitern: dadurch wird der Test schwächer, aber ein Ausschluss bleibt gültig. Über F5 gibt es genau 31 x- und 6 y-Linien. Jede Basis ist durch gewöhnliche modulare Gauß-Elimination berechenbar. Die volle Enumeration dieser 186 Paare ist klein. Bei vollem H bzw. P∈H bleibt die Aufgabe offen, denn die Länge 13 ist in dieser Relaxation nicht erzwungen. Alternativ kann man die faktorisierte Gleichung als polynomielles System über F5 mit Feldgleichungen z^5−z=0 und einem geeigneten Nichtnullfilter kodieren; die Gröbnerbasis {1} wäre ein Ausschluss für F5, nicht automatisch für Erweiterungskörper.

**offen** — B5: Der tatsächliche Test für den exakt gleichen Kern (Auswahl über `sample_best`, Seeds s·29+101, t=s_param=2) ist nicht ausgeführt. Eine weitere Nullmessung wird ausdrücklich nicht präsentiert. Auch F10007 ist offen. Der Projektortest ist ein Vorschlag, kein Zertifikat.

## B6. Positivkontrolle

**hergeleitet (Prosa)** — Am 25-Term-HK-Verfahren m=5 wurden die ersten Faktoren A_i exakt über Q als X_i Y_i rangfaktorisiert und daraus L,R in der gemeinsamen, bereits permutierten Koordinatenordnung (i,b,k) aufgebaut: L[(i,b,k),(t,z)]=X_t[i,z] B_t[b,k], R[(t,z),(i,b,k)]=Y_t[z,b] G_t[i,k]. Die Rechnung liefert N=30, ell=5, Δ_A=0; beide Produkte LR und RL sind I_30. Dies liefert einen vollständigen impliziten Zeugen: Die 20 Rang-eins-Spalten und gleichindizierten Dualzeilen aus diesem Aufbau sind die gemeinsame Ergänzung der fünf Rang-zwei-Blöcke. Ihre Kreuzblöcke sind null und ihre Diagonaleinträge eins. Alle verwendeten Koeffizienten sind rational und in diesem Fall ganzzahlig (Rang-eins-Faktoren aus primitiven A-Spalten). Die Auswertung unten verwendet Q exakt. Die vollständige gemeinsame Ergänzungssuche für B5 ist damit nicht ausgeführt; die Positivkontrolle verifiziert die Projektorcharakterisierung anhand einer bekannten Basis und testet nicht eine Suchimplementation.

## Leseprotokoll und Grenzen

**übernommen (Quelle)** — Auftragsdatei; `CLAUDE.md`; `verfahren/README.md` (Format); alle vier HK-Dateien; `erkundung/chatgpt-kompression.md`; `erkundung/spaltenlemma/chatgpt-spaltenlemma.md`; `erkundung/abflachung-bloecke/antwort.md`; `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md`. Aus den Skripten `suche_delta1.py` insbesondere Konstruktion und Seed-Auswahl, `span_engine.py` Funktionsübersicht, `zeugen.py` Anfang. Aufgrund der gekürzten Connector-Ausgaben wurde die vollständige Leseliste nicht im Detail abgearbeitet: `versuche/README.md`, die erlaubte Lesenotiz `pruefung-chatgpt-spaltenlemma.md`, die weiteren Skripte und einzelne lange Quellpassagen sind nicht vollständig nachgelesen. Keine gesperrte Datei gezielt geöffnet. Die Leseliste bleibt ein offener Kontrollpunkt. Keine Lean-Ausführung. Dieser Bericht beansprucht keine Abnahme.

## Anhang: reproduzierbarer Kern des Koordinatentests und Positivkontrolle

**hergeleitet (Prosa)** — Das tatsächlich ausgeführte Programm verwendete die kompakten Arbeitskopien; der nachfolgende Einleser ersetzt diesen Zwischenschritt durch das direkte Laden der vier Original-JSONs aus dem angegebenen Checkout. Die Rechenfunktionen entsprechen der ausgeführten Rechnung. Python mit SymPy; keine numerischen Ränge im Koordinatentest. Aufruf aus Repo-Wurzel. Die unabhängige Ausführung der folgenden zusammengefügten Fassung mit Originaldateien steht aus.

```python
import itertools as it
import sympy as s
import json
from pathlib import Path

def load(m):
    p=Path(f'verfahren/3x2x{m}-r{5*m}-hk71.json')
    d=json.loads(p.read_text())
    return [tuple(s.Matrix([[int(x) for x in row] for row in t[k]])
                  for k in ('u','v','w')) for t in d['products']]
def flat(a):return list(a)
def check(P,m):
 n=0
 for i,j,b,l,h,g in it.product(range(3),range(2),range(2),range(m),range(3),range(m)):
  assert sum(int(u[i,j])*int(v[b,l])*int(w[h,g]) for u,v,w in P)==int(i==h and j==b and l==g),(i,j,b,l,h,g)
  n+=1
 return n
def compress(P,keep):
 R=[(i,u,v[:,keep],w[:,keep]) for i,(u,v,w) in enumerate(P,1)]
 deleted=[i for i,u,v,w in R if not any(v) or not any(w)]
 R=[(i,u,v,w) for i,u,v,w in R if i not in deleted]
 groups={}
 for i,u,v,w in R:
  a=next(x for x in u if x); key=tuple(u/a);groups.setdefault(key,[]).append((i,u/a,v*a,w))
 out=[]; merges=[]
 for G in groups.values():
  u=G[0][1]
  if len(G)==1:out.append(tuple(G[0][1:]));continue
  M=sum((s.Matrix(flat(v))*s.Matrix(flat(w)).T for i,u,v,w in G),s.zeros(2*len(keep),3*len(keep)))
  C,F=M.rank_decomposition(); r=C.cols
  if r<len(G):
   merges.append(([g[0] for g in G],r));out.extend((u,s.Matrix(2,len(keep),list(C[:,i])),s.Matrix(3,len(keep),list(F[i,:]))) for i in range(r))
  else:out.extend(tuple(g[1:]) for g in G)
 return out,deleted,merges
for m in [5,6,7,8]:
    P=load(m)
    print('m',m,'Brent',check(P,m))
    for k in [1,2]:
        best=-1
        for drop in it.combinations(range(m),k):
            keep=[j for j in range(m) if j not in drop]
            out,d,g=compress(P,keep)
            gain=len(P)-len(out)
            if gain>best: best=gain; win=(drop,out,d,g)
        drop,out,d,g=win
        print(m,k,best,'drop',drop,'deleted',d,'groups',g)
P=load(5); L=[]; R=[]; rho=[]
for A,B,G in P:
 X,Y=A.rank_decomposition();rho.append(X.cols)
 for z in range(X.cols):
  L.append([X[i,z]*B[b,k] for i,b,k in it.product(range(3),range(2),range(5))])
  R.append([Y[z,b]*G[i,k] for i,b,k in it.product(range(3),range(2),range(5))])
L=s.Matrix(L).T; R=s.Matrix(R); N=sum(rho)
assert N==30 and L*R==s.eye(N) and R*L==s.eye(N)
print('HK5 positive control: ranks',rho,'N',N,'ell',rho.count(2),'rank-one',rho.count(1),'both products identity; cross blocks 0; diagonal all 1')

```

**hergeleitet (Prosa)** — Rohausgabe der tatsächlichen lokalen Läufe:

```text
m 5 Brent 900
5 1 4 drop (0,) deleted [1, 2, 12, 23] groups []
5 2 9 drop (0, 1) deleted [1, 2, 3, 4, 11, 12, 13, 15, 23] groups []
m 6 Brent 1296
6 1 4 drop (0,) deleted [1, 2, 8, 13] groups []
6 2 9 drop (0, 1) deleted [1, 2, 3, 4, 7, 8, 9, 11, 13] groups []
m 7 Brent 1764
7 1 4 drop (0,) deleted [1, 2, 17, 35] groups []
7 2 9 drop (0, 1) deleted [1, 2, 3, 4, 15, 16, 17, 18, 35] groups []
m 8 Brent 2304
8 1 4 drop (0,) deleted [1, 2, 18, 38] groups []
8 2 9 drop (0, 1) deleted [1, 2, 3, 4, 17, 18, 19, 21, 38] groups []
HK5 positive control: ranks [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 2, 1, 1, 2] N 30 ell 5 rank-one 20 both products identity; cross blocks 0; diagonal all 1
```

**offen** — Abgabestand: A1 nicht abgeschlossen; A2 hergeleitet; A3 nur eingeschränkter exakter Suchraum; A4 hergeleitete Einordnung; B5 offen; B6 direkte Positivkontrolle ausgeführt; B7 kein Zertifikat behauptet. Keine 35-Term-JSON abgeleitet.
