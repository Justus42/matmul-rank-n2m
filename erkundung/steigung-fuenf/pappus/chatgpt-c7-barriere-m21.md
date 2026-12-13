Außerhalb der Stufen, ungeprüft, kein Status.

# Barriere für drei gleich orientierte C7‑1-Kopien bei m=21

## 1. Ergebnis, Reichweite und Prüfstatus

**hergeleitet (Prosa)** — Über K=GF(3) seien drei unveränderte, gleich orientierte C7-1-Kopien mit den ursprünglichen farbigen Sternmarken gegeben. Ihr rechter Zwischenraum E=(K⁸)³ wird durch einen beliebigen dreidimensionalen Unterraum H quotientiert. Die 24 Kernterme bleiben unverändert bis auf die rechte Quotientenabbildung; m=21. Dann gelten

```
s(H) ≤ 5,
s(H)+t(H) ≤ 5,
t(H)>0  ⇒  s(H)+t(H) ≤ 4.
```

Dabei ist s die Summe der neun Sternschnittdimensionen mit H, t die Summe der drei innerfarbigen Dreifachschnittdimensionen nach dem Quotienten. Die erste Schranke schließt die gesättigte SQ-Gleichheit aus. Die zweite schließt auch die direkte Ergänzungsbilanz (Z1)/(Z2) aus Satz A′ bzw. (A1)/(A2) aus Satz A für diese Kerne aus. Denn die erforderliche Bilanz 81 bleibt höchstens 80 (bei t>0 höchstens 79). Die allgemeine numerische Ergänzungsabschätzung aus Satz A kann in dieser Klasse nicht unter 104 liegen (bei t>0 nicht unter 106).

**offen** — Das sind Grenzen einer konkreten Konstruktion, **keine Tensorrang-Untergrenzen** und kein Ausschluss von 102 Produkten allgemein. Andere Seeds, zusätzliche Terme, andere Ergänzungsmethoden und (für die stärkere A′-Barriere) getrennte linke Umorientierungen sind nicht erfasst. Ob die Bilanz 80 tatsächlich erreichbar ist, bleibt offen. Der alte Kontrollzeuge liefert die Bilanz 79 und die Abschätzung 106. Keine neue Konstruktion oder neue Lean-Formalisation; keine Repo-Änderung. Die Einreichung bleibt unabhängig. Die Prosa ist noch nicht durch ein anderes Modell gegengelesen.

**gerechnet (Programm)** — Die zwei vollständigen Seedrechnungen aus den Vorberichten wurden bei der Bündelung erneut ausgeführt und bestätigten alle unten genannten Maxima, Häufigkeiten und die direkte Rangkontrolle. Sie stehen vollständig in Anhang A und B. Die Enumeration betrifft ausschließlich den Achterraum eines Seeds; die globale Übertragung ist Prosa, nicht eine Stichprobe in Dimension 24.

## 2. Quellen und fester Seed

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, nur gelesen. Fixierter Lesestand der zuletzt zugrunde liegenden Untersuchung: [`8c3ebbf8e236946a063429f37b76d507c1042d48`](https://github.com/Justus42/matmul-rank-n2m/commit/8c3ebbf8e236946a063429f37b76d507c1042d48). Die Bündelung benutzt die vorhandenen privaten Originalberichte, keine neue Abfrage von main.

- [`erkundung/steigung-fuenf/codex-epsilon.md`](https://github.com/Justus42/matmul-rank-n2m/blob/8c3ebbf8e236946a063429f37b76d507c1042d48/erkundung/steigung-fuenf/codex-epsilon.md), zweiter HIT F 3, Blob `d7a5ea4a13b36e7ab9a369c25f690804210363e8`.
- [`erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md`](https://github.com/Justus42/matmul-rank-n2m/blob/8c3ebbf8e236946a063429f37b76d507c1042d48/erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md), §§1–3, Blob `bed50b8d472186f323745cd1b12d01a5c58afd79`.
- [`erkundung/steigung-fuenf/pappus/chatgpt-kernsatz-sternquotient.md`](https://github.com/Justus42/matmul-rank-n2m/blob/2b2abca965cfcfa39b98aaaa98af55bb8d2fb4a6/erkundung/steigung-fuenf/pappus/chatgpt-kernsatz-sternquotient.md), §§2.1–2.3, Blob `726e08075c1e192c2975c95017d24f53f285033d`.

**übernommen (Quelle)** — Private Vorberichte, deren Ablage einzeln nicht erforderlich ist:

| Bericht | damaliger Lesestand main |
|---|---|
| `chatgpt-c7-dreier-sternquotient.md` | `e8f991882af75ced4856c0e9c3636f758e0e5333` |
| `chatgpt-c7-mehrstern-verklebung.md` | `4e35cf219b2cfe7eed3e1b351eae1dc73dc74ae7` |
| `chatgpt-c7-dreifachquotient-barriere.md` | `2b2abca965cfcfa39b98aaaa98af55bb8d2fb4a6` |
| `chatgpt-c7-satz-a-dreifachschnitt.md` | `8c3ebbf8e236946a063429f37b76d507c1042d48` |

**übernommen (Quelle)** — Die acht Seedterme (g,h,ρ,s), in der Originalbasis und einbasierter Termreihenfolge:

```text
100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010
```

Setze E₀=K⁸, L=K³. Die drei linken Eckrichtungen sind g,h,g+h; die rechten Sternvektoren sind s,−ρ,ρ−s. Der Stern c ist Farbe plus projektiv normierte linke Ecke (erster Nichtnulleintrag 1). S_c⊆E₀ ist der Spann seiner rechten Sternvektoren. In E=E₀³ ist W_c=S_c⊕S_c⊕S_c. Kopie i umfasst die Terme 8(i−1)+1 bis 8i.

**gerechnet (Programm)** — Neun Sternbilder mit insgesamt 27 projektiven Richtungen; alle 36 paarweisen Schnitte sind null. Die Richtungsmenge enthält alle acht Koordinatenachsen, spannt also E₀ auf. Je Farbe sind die drei rechten Sternräume sogar gemeinsam direkt und ihre Dimensionssumme ist 5.

| Stern | Seedterme | dim S_c | Projektive Richtungen (Originalbasis) |
|---|---|---:|---|
| A:001 | 4,5,6 | 2 | `00010000`, `01000000`, `01010000`, `01020000` |
| A:100 | 1,2,3 | 2 | `01102120`, `10022122`, `11121212`, `12220002` |
| A:102 | 7,8 | 1 | `00000010` |
| B:010 | 1,4,7 | 2 | `00000100`, `10000000`, `10000100`, `10000200` |
| B:111 | 3,6 | 1 | `00001000` |
| B:121 | 2,5,8 | 2 | `00000001`, `00100000`, `00100001`, `00100002` |
| C:012 | 2,4 | 1 | `12020000` |
| C:110 | 1,6,8 | 2 | `00000011`, `00011000`, `00011011`, `00011022` |
| C:122 | 3,5,7 | 2 | `00000120`, `01100000`, `01100120`, `01100210` |

## 3. Seed-Maxima und Vollständigkeit der Sättigungsrechnung

**hergeleitet (Prosa)** — Setze f(P)=Σ_c dim(P∩S_c) für P≤E₀. Sei ℒ die Menge der 27 Richtungsvertreter. Zur Maximierung von f über sämtliche k-dimensionalen P genügt es, die von k unabhängigen Elementen aus ℒ erzeugten Räume zu betrachten: M=Σ_c(P∩S_c) ist von Richtungen aus ℒ erzeugt und liegt in P. Wähle eine solche Basis von M und ergänze sie, falls nötig, mit weiteren Elementen aus ℒ bis zur Dimension k. Dies geht, weil ℒ den gesamten Achterraum aufspannt. Der so erhaltene Raum P′ enthält M, also alle ursprünglichen Schnitte; somit f(P′)≥f(P). Die Ergänzung muss nicht in P liegen. Die umgekehrte Maximalungleichung folgt durch Inklusion der Kandidatenklasse.

**gerechnet (Programm)** — Vollständig alle k-elementigen Teilmengen von ℒ getestet, abhängige verworfen, durch die vollständige projektive Punktmenge dedupliziert. Jeder gezählte Schnitt zusätzlich durch die Rangformel dim(P∩S_c)=k+dim S_c−dim(P+S_c) kontrolliert. Anhang A.

| k | Teilmengen | unabhängig | verschiedene Räume | Häufigkeiten f | Maximum |
|---:|---:|---:|---:|---|---:|
| 1 | 27 | 27 | 27 | 1:27 | 1 |
| 2 | 351 | 351 | 305 | 2:297, 3:8 | 3 |
| 3 | 2925 | 2893 | 1858 | 3:1711, 4:144, 5:3 | 5 |

Maximalzeugen (e_i = i-te Koordinatenachse): Ke₈, span(e₇,e₈), span(e₆,e₇,e₈). Der letzte schneidet genau A:102, B:010, B:121, C:110, C:122 je in einer Geraden. Die fünf Schnittgeraden sind nicht gemeinsam unabhängig; gezählt wird die Summe der Schnittdimensionen.

## 4. Globale Sättigungsbarriere und SQ

**hergeleitet (Prosa)** — Für H≤E der Dimension 3 sei s(H)=Σ_c dim(H∩W_c). Die W_c schneiden sich paarweise trivial. Wähle eine Kopienprojektion π mit maximalem Rang r auf H, setze P=πH und J=ker(π|_H). Für jeden Stern liefert der Rangsatz

```
dim(H∩W_c) = dim π(H∩W_c) + dim(J∩W_c),
π(H∩W_c) ⊆ P∩S_c.
```

- r=3: J=0, also s(H)≤f(P)≤5.
- r=2: J ist eine Gerade und liegt wegen der paarweisen trivialen Schnitte in höchstens einem W_c; damit s(H)≤3+1=4.
- r=1: H⊆π₁H⊕π₂H⊕π₃H, und die rechte Seite hat Dimension höchstens 3. Also sind alle drei Bildräume Geraden und H ist genau deren direkte Summe in den Kopien. Damit s(H)≤1+1+1=3.

r=0 ist unmöglich. Die Schranke s(H)≤5 ist scharf, etwa bei H=span(e₆,e₇,e₈)⊕0⊕0. Das sagt noch nichts über den Schlupfrang dieses Zeugen.

**hergeleitet (Prosa)** — Für den formalen Raum V=K⁴⁸ mit Einheitskoordinaten r_t,s_t definiere q₀:V→E durch die rechten Seedzeilen in den jeweiligen Kopien. Er ist surjektiv. Die ursprünglichen 27 Fächersummen (eine je Stern und Kopie) erzeugen N₀=ker q₀ vom Rang 24; ihre mit den tatsächlichen Normalen g_t×h_t angehobene Matrix hat Rang 45 (Kontrolle in Anhang B). F_c ist der Spann der formalen Eckvektoren s_t, −r_t oder r_t−s_t des Sterns. Dann q₀(F_c)=W_c und dim(F_c∩N₀)=3 je Stern (|T_c|−dim W_c). Für N=q₀⁻¹(H) gilt dim N=d=27 und m=48−27=21. Die Einschränkung q₀:F_c∩N→W_c∩H ist surjektiv mit Kern F_c∩N₀. Folglich

```
D_sat = Σ_c dim(F_c∩N) = 27+s(H) ≤ 32.
```

Sei p der Rang der Schlupfmatrix, deren Zeilen aus jeder formalen Relationszeile v in N durch Multiplikation jeder Termkoordinate mit den drei Komponenten der tatsächlichen Normale entstehen. Sie besitzt 48 Spalten, also p≤48. Die SQ-Gleichheit verlangt p+D_sat=3d=81. Tatsächlich ist p+D_sat≤80. Auch D_loc≤D_sat kann die Lücke nicht ausgleichen. Diese notwendige numerische Schranke gilt selbst für nicht sternlokal erzeugbare H; für solche H wird nicht behauptet, dass sie die Eingabedaten von SQ erfüllen. Damit ist der gesättigte SQ-Test für alle H ausgeschlossen, noch nicht allein die Rangbilanz A′.

## 5. Exakte Farbraumformel und A′-Schwelle

**gerechnet (Programm)** — Jede Farbe hat drei paarweise unabhängige linke Richtungen von gemeinsamem Rang 2. In der Reihenfolge der obigen Sterne sind ihre Abhängigkeitskoeffizienten (bis auf Skalar): A (1,2,1), B (2,2,1), C (2,2,1). Alle Koeffizienten sind nichtnullig. Rechte Sternräume vor dem Quotienten je Farbe gemeinsam direkt (Seed-Rang 5; über drei Kopien Rang 15).

**hergeleitet (Prosa)** — Schreibe q:E→E/H, V_c=q(W_c) und b_c für den normierten linken Sternrepräsentanten. Für jede Farbe k mit ihren drei Sternen definiere

```
P_k = Σ_{c in k} b_c⊗V_c,
s_k(H)=Σ_{c in k} dim(H∩W_c),
t_k(H)=dim(∩_{c in k} V_c),
t(H)=Σ_k t_k(H).
```

Der Kern der Summenabbildung von der äußeren direkten Summe der drei V_c nach P_k besteht genau aus Tripeln (a₁z,a₂z,a₃z), wobei (a₁,a₂,a₃) die einzige linke Abhängigkeit und z im Dreifachschnitt ist. Das folgt durch Tensorieren der linearen Abbildung K³→L, e_i↦b_i, mit E/H; alle a_i sind nichtnullig. Deshalb exakt

```
dim P_k = 15−s_k(H)−t_k(H),
Σ_k dim P_k = 45−s(H)−t(H) = 72−D_sat−t(H).
```

Sei U der Spann der 24 Q_t=g_tρ_tᵀ und der drei P_k (rechte Zeilen jetzt nach Quotient). Die Annihilatorrechnung aus Fables Satz B gilt auch für allgemeine Relationen N: Wähle eine Matrix Φ mit Zeilenbasis von N^⊥, deren Spalten die rechten Zeilen sind. Eine Matrix Θ⊥U erfüllt g_t·Θρ_t=h_t·Θρ_t=g_t·Θs_t=h_t·Θs_t=0 (die vierte Gleichung folgt aus der C-Ecke). Beide Spalten sind also eindeutige Vielfache der Normale η_t=g_t×h_t. Da Φ vollen Zeilenrang hat, entsprechen die Matrizen ΘΦ genau den Matrizen mit Zeilen in N^⊥. In den Normalenkoordinaten ist dies genau die Schlupfgleichung Ψ(x,y)=0. Somit dim U=3m−(48−p)=15+p. Diese Herleitung braucht keine sternlokale Erzeugbarkeit von N.

Aus dim U≤24+Σ dim P_k folgt `p+D_sat+t(H)≤81`. Gleichheit ist äquivalent zu Z1/Z2 aus A′: die Q_t sind unabhängig modulo des Farbspanns und die drei Farbräume bilden eine direkte Summe. Denn in der Dimensionskette dim U≤dim span(Q)+dim(ΣP_k)≤24+Σ dim P_k müssen dann beide Ungleichungen Gleichheiten sein. A1/A2 implizieren diese Unabhängigkeiten ebenfalls; umgekehrt liefert A′ durch Ergänzen einer Farbbasis mit Matrixeinheiten A1/A2.

Auch ohne Z1/Z2 ergibt die Schlitzidentität aus A eine numerische Abschätzung: je Farbe eine Basis aus Rang-eins-Eckerzeugern, dazu Matrixeinheiten modulo U. Mit je zwei Schlitzprodukten pro solchem Basis- bzw. Ergänzungsglied und den 24 Kernprodukten können alle Q- und Basis-Paarungen von AB rekonstruiert werden. Die resultierenden Paarungen spannen den gesamten Matrixraum. Daher lautet die allgemeine Abschätzung

```
B_A(H)=24+2(Σ dim P_k+63−dim U)
      =264−2(p+D_sat+t(H))
      =102+2(81−p−D_sat−t(H)).
```

Für B_A≤102 ist somit die Schwelle 81 exakt. Eine Rettung gegenüber SQ müsste t(H)>0 haben. B_A ist eine bestimmte Konstruktionsabschätzung, keine Ranguntergrenze.

## 6. Dreifachschnitte im Seed: vollständige begrenzte Rechnung

**hergeleitet (Prosa)** — Sei für P≤E₀ der Wert u(P) die Summe der drei Dreifachschnittdimensionen der Sternbilder in E₀/P. Für jede Farbe sind die drei S_c vor dem Quotienten direkt. Falls z≠0 im gemeinsamen Schnitt der drei Quotientenbilder liegt, gibt es x_i∈S_{c_i} mit derselben Klasse z. Dann sind x₁,x₂,x₃ unabhängig und

```
J = span(x₁−x₂, x₁−x₃) ⊆ P,    dim J=2.
```

Die Unabhängigkeit der Differenzen folgt durch Projektion auf die zweite und dritte Sternkomponente. Allgemeiner, bei einem Dreifachschnitt I der Dimension a wähle lineare Schnitte x_i:I→S_{c_i}. Die Abbildung (u,v)↦x₁(u+v)−x₂(u)−x₃(v) von I⊕I nach P ist injektiv. Daher 2a≤dim P; für dim P≤3 ist je Farbe a≤1. Dasselbe Argument gilt für H in E.

**hergeleitet (Prosa)** — Vollständige Enumeration für u(P)>0: Je Farbe gibt es zwei 2D-Sterne (je vier projektive Richtungen) und einen 1D-Stern (eine Richtung). Normiere x₁, lasse für x₂ und x₃ beide Nichtnullskalare zu. Das ergibt je Farbe 4·4·1·2²=64 Eingabetripel, insgesamt 192 Differenzebenen. Ein 2D-Raum P mit u(P)>0 muss gleich einer solchen Ebene J sein. Ein 3D-Raum P mit u(P)>0 muss eine solche Ebene enthalten und entsteht aus einer projektiven Richtung in E₀/J. Es gibt (3⁶−1)/2=364 Erweiterungen je Ebene. Deduplikation durch die vollständige projektive Punktmenge. Keine Enumeration sämtlicher 3D-Räume von E₀ erforderlich.

**hergeleitet (Prosa)** — Entscheidend: Eine enthaltene Differenzebene allein reicht nicht aus. Die gemeinsame Klasse ist nur dann nichtnullig, wenn x₁∉P. Das Skript testet beides; die dreifache Sternzugehörigkeit von z folgt aus den beiden Differenzen. Weil je Farbe a≤1, genügt pro Farbe ein Zeuge. Die endgültige Auswertung enthält diese Nichtnullprüfung; eine anfängliche Überzählung im Vorbericht wurde dadurch korrigiert.

**gerechnet (Programm)** — Alle 192 Ebenen sind verschieden und haben (f,u)=(0,1). Die 69.888 Erweiterungen liefern 68.955 verschiedene Dreiräume. Vollständige Tabelle innerhalb dieser Differenzebenenklasse:

| f(P) | u(P) | Anzahl |
|---:|---:|---:|
|0|1|65.070|
|0|2|15|
|1|1|3.804|
|1|2|6|
|2|1|12|
|3|0|48|

Die 48 Räume mit u=0 enthalten zwar mindestens eine Differenzebene, aber keine nichtnullige gemeinsame Klasse. Bei u>0 ist das Maximum f+u in Dimension zwei genau 1, in Dimension drei genau 3. Ein Zeuge für letzteres ist span(`01102110`, `00010020`, `00001010`); direkte Quotientenrechnung liefert die farbweisen (f_k,u_k)=(0,1),(0,0),(2,0). Der kombinierte Befund mit §3 lautet:

| dim P | Schranke f+u für alle P | Schranke bei u>0 |
|---:|---:|---:|
|0|0|unmöglich|
|1|1|unmöglich|
|2|3|1|
|3|5|3|

## 7. Globale gemeinsame Barriere für Satz A′

**hergeleitet (Prosa)** — Die Dreifachschnitte selbst müssen unter Kopienprojektionen nicht nichtnullig bleiben. Stattdessen projizieren wir die ganzen farbweisen Rangverluste. Definiere die unquotientierten Farbräume

```
M_k = Σ_{c in k} b_c⊗S_c ⊆ L⊗E₀,
M̃_k = Σ_{c in k} b_c⊗W_c = M_k^⊕3 ⊆ L⊗E,
A_k(J) = M̃_k ∩ (L⊗J)     für J≤E.
```

Die Farbraumformel (§5) gilt für jede Quotientendimension, also dim A_k(J)=s_k(J)+t_k(J). Im Seed entsprechend `dim(M_k∩(L⊗P))=f_k(P)+u_k(P)`.

Wähle wieder eine Kopienprojektion π mit maximalem Rang r auf H, P=πH und J=ker(π|_H). Die Abbildung id_L⊗π schickt A_k(H) in M_k∩(L⊗P), denn sie schickt M̃_k nach M_k. Ihr Kern auf A_k(H) ist genau A_k(J), da Tensorieren mit L exakt ist. Rangsatz und Summation ergeben

```
s(H)+t(H) ≤ f(P)+u(P)+s(J)+t(J).
```

- r=3: J=0, also s(H)+t(H)≤5 nach §6.
- r=2: J ist eine Gerade, also s(J)≤1 und t(J)=0 wegen der zwei notwendigen unabhängigen Differenzen. Daher s(H)+t(H)≤3+1=4.
- r=1: H ist die direkte Summe der drei Bildgeraden (§4). Die gemeinsame Projektion der A_k(H) in die drei Seedverlusträume ist injektiv. Damit s(H)+t(H)≤1+1+1=3.

Somit gilt für alle H die gemeinsame Schranke 5; sie ist als reine Verlustsumme scharf, da der s-Maximalzeuge aus §4 bereits s(H)=5 hat. Das sagt nicht, dass er p=48 hat.

**hergeleitet (Prosa)** — Verschärfung bei t(H)>0: Für r≤2 gilt bereits die Schranke 4. Für r=3 nehme s+t=5 an. Dann ist in der Projektionsabschätzung Gleichheit nötig; insbesondere f(P)+u(P)=5, woraus §6 u(P)=0 erzwingt. Zudem ist für jede Farbe die injektive Projektion A_k(H)→M_k∩(L⊗P) surjektiv (sonst wäre die Dimensionssumme kleiner).

Wegen u_k(P)=0 wird der Seedverlustraum M_k∩(L⊗P) durch die reinen Tensoren b_c⊗v mit v∈P∩S_c erzeugt: diese Teilräume liegen darin, sind gemeinsam direkt und ihre Dimensionssumme f_k(P) ist die ganze Verlustdimension. Unter dem Isomorphismus π|_H:H→P hat jeder solche Tensor ein eindeutiges Urbild b_c⊗h in L⊗H, das wegen der Surjektivität in A_k(H) liegt. Für die drei gemeinsam direkten rechten Sternräume einer Farbe gilt die Reinheitsregel

```
b_c⊗h ∈ Σ_{d in k} b_d⊗W_d  ⇒  h∈W_c.
```

Denn h liegt zunächst in der rechten direkten Summe. Zerlege h=Σ h_d darin und projiziere die Tensoridentität auf W_d. Für d≠c muss b_c⊗h_d=b_d⊗w_d gelten. Die linken Richtungen b_c,b_d sind unabhängig, also h_d=0. Damit stammen alle Urbilder aus b_c⊗(H∩W_c). Sie erzeugen A_k(H) und haben gemeinsam Dimension s_k(H). Die Identität dim A_k(H)=s_k(H)+t_k(H) erzwingt t_k(H)=0 für jede Farbe. Also t(H)=0, Widerspruch. Somit t(H)>0 ⇒ s(H)+t(H)≤4.

**hergeleitet (Prosa)** — Einsetzen in §5 liefert für jeden H

```
p+D_sat+t(H) = p+27+s(H)+t(H) ≤ 80 < 81,
bei t(H)>0 sogar ≤79.
B_A(H) ≥104, bei t(H)>0 ≥106.
```

Damit fehlen die Voraussetzungen Z1/Z2 für alle Quotienten der beschriebenen Klasse. Die Ergänzung nach Satz A/A′ zu 102 Produkten mit diesen 24 Kerntermen und diesem Quotienten ist ausgeschlossen. Die Aussage betrifft nicht sämtliche bilinearen Verfahren mit denselben Eingabeformaten.

## 8. Frühere Suchschritte und Kontrollzeuge (zur Vermeidung von Wiederholungen)

**gerechnet (Programm, übernommen aus den Vorberichten)** — Die ursprüngliche Positivkontrolle reproduzierte den veröffentlichten 74er aus zwei Kopien mit der Relation s₅+s₁₄ (m=15, ℓ=16, d=17, p=32, D_sat=19). Alle 8.100 Brent-Koeffizienten waren korrekt; der reproduzierte Git-Blob war identisch mit `88102ae1aea79efbdc39cbff0c668d3175b78c6d` (`3x2x15-r74-gf3.json`). Die 74er-Rekonstruktion wird in dieser Bündelung nicht erneut ausgeführt; der Seed-Code und der untenstehende 21er-Rangzeuge werden reproduziert.

**gerechnet (Programm, übernommen aus den Vorberichten)** — Zweiterm-Zyklus über drei Kopien: 132 formale Kandidaten pro Kante, beide Nichtnullskalare, alle 2.299.968 Tripel geprüft. Davon 1.416 mit dim H=2, 2.298.552 mit dim H=3; bei letzteren D_sat=30 in 2.293.656 Fällen und 31 in 4.896 Fällen. Kein D_sat≥33. Der beste SQ-Wert in genau dieser Klasse ist 79. Der anschließend betrachtete Mehrstern-Kandidatenraum war leer, weil verschiedene Seedsternbilder paarweise trivial schneiden. Die vollständigen früheren Suchskripte sind wegen der stärkeren allgemeinen Barrieren nicht erneut aufgenommen oder ausgeführt worden. Die genannten Zählwerte sind historische Rechenergebnisse, nicht Voraussetzungen der allgemeinen Herleitung.

**gerechnet (Programm)** — Der alte Bestwertzeuge dient als direkte Rangkontrolle im Anhang B, ohne neue Suche. Seine drei formalen Relationen sind

```
s₄+s₁₃,  s₁₃+s₂₀,  r₄−r₂₀.
```

Im rechten Zwischenraum E, als drei Achterblöcke:

```
02020000 01000000 00000000
00000000 01000000 02020000
20000000 00000000 10000000
```

Die Nullraumbasis liefert dim H=3, d=27, p=48, D_sat=31, t=0. Die direkten Farbraumränge sind (13,14,14), ihr gemeinsamer Spann hat Rang 41, U hat Rang 63 und dim(U/Farbspann)=22 statt 24. Folglich versagt Z1, obwohl die Farben direkt sind. Bilanz 79, B_A=106, exakt die erwartete Kontrolle. Die beiden stärkeren Barrieren wurden ohne Suche über weitere Quotienten in Dimension 24 hergeleitet.

**offen** — Keine Behauptung, dass 104 oder die Verlustsumme 4 bei t>0 in Verbindung mit p=48 tatsächlich erreichbar sind. Die alte SQ-Schranke gilt nach dem Vorbericht auch bei separaten Projektivitäten der linken Rahmen, wenn die Sternmarken zulässig neu zugeordnet werden und die rechten Seedräume unverändert bleiben: pro Kopie sind die Sternbilder nur injektiv umetikettiert, und die Schnittprojektionsabschätzung bleibt gültig. Für die stärkere hier gebündelte A′-Barriere wird diese Erweiterung ausdrücklich nicht behauptet (die Farbraumformel mit genau drei gemeinsam orientierten linken Richtungen benutzt die feste Orientierung). Keine neuen Verfahren, keine weitere Suche, keine Einreichung oder Repo-Änderung. Empfohlener Ablagepfad nach der Palomar-Arbeit: `erkundung/steigung-fuenf/pappus/chatgpt-c7-barriere-m21.md`. Nur diese zusammengefasste Datei ist für die Ablage erforderlich.

## Anhang A – reproduzierbarer Seed-Code für die Sättigungsmaxima

**gerechnet (Programm)** — Den folgenden Block als `c7_seed_sat.py` speichern und mit `python c7_seed_sat.py` ausführen. Nur Standardbibliothek; exakte GF(3)-Rechnung. Der Code stammt unverändert aus dem Sättigungsbericht und wurde bei der Bündelung erneut ausgeführt.

```python
from itertools import product, combinations
from collections import defaultdict, Counter

seed = '''100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010'''
rows = [tuple(tuple(map(int,x)) for x in line.split()) for line in seed.splitlines()]
def add(a,b): return tuple((x+y)%3 for x,y in zip(a,b))
def sub(a,b): return tuple((x-y)%3 for x,y in zip(a,b))
def norm(a):
    z = next((x for x in a if x),0)
    return tuple(x*z%3 for x in a) if z else None

def rank(A,n):
    A = [list(a) for a in A]; i=0
    for j in range(n):
        pivot=next((k for k in range(i,len(A)) if A[k][j]),None)
        if pivot is None: continue
        A[i],A[pivot]=A[pivot],A[i]
        a=A[i][j]; A[i]=[x*a%3 for x in A[i]]
        for k in range(i+1,len(A)):
            a=A[k][j]; A[k]=[(x-a*y)%3 for x,y in zip(A[k],A[i])]
        i+=1
    return i

def directions(A):
    return frozenset(q for a in product(range(3),repeat=len(A))
        if (q:=norm(tuple(sum(x*v[j] for x,v in zip(a,A))%3
                         for j in range(8)))) is not None)

def fmt(a): return ''.join(map(str,a))
stars=defaultdict(list)
for g,h,r,s in rows:
    for k,x,y in [('A',g,s),('B',h,tuple(-v%3 for v in r)),('C',add(g,h),sub(r,s))]:
        stars[k+':'+fmt(norm(x))].append(y)
stars=dict(sorted(stars.items()))
S={c:directions(A) for c,A in stars.items()}
assert len(S)==9
assert all(not (a&b) for a,b in combinations(S.values(),2))
L=sorted(set().union(*S.values())); assert len(L)==27 and rank(L,8)==8
# Choose a basis of the span of all seed directions (independent check).
B=[]
for v in L:
    if rank(B+[v],8)>len(B): B.append(v)
print('seed directions',len(L),'rank',rank(L,8),'basis',*[fmt(x) for x in B])
for c,A in stars.items():
    assert len(S[c])==(3**rank(A,8)-1)//2
    print(c,'dim',rank(A,8),'directions',*[fmt(x) for x in sorted(S[c])])

# All k-dimensional spaces spanned by seed directions; duplicate spaces
# are removed by their entire normalized projective point set.
for k in (1,2,3):
    seen=set(); hist=Counter(); trials=indep=0; best=-1
    for A in combinations(L,k):
        trials+=1
        if rank(A,8)!=k: continue
        indep+=1; P=directions(A)
        assert len(P)==(3**k-1)//2
        if P in seen: continue
        seen.add(P)
        sizes={c:len(P&S[c]) for c in S}
        dims={c:{0:0,1:1,4:2}[n] for c,n in sizes.items()}
        # Cross-check every counted space by the subspace rank identity.
        assert all(dims[c]==k+rank(stars[c],8)-rank(list(A)+stars[c],8) for c in S)
        val=sum(dims.values());hist[val]+=1
        if val>best: best=val; witness=A; ws=dims
    print('k',k,'trials',trials,'independent',indep,'distinct',len(seen),'hist',dict(sorted(hist.items())),'max',best)
    print('witness',*[fmt(x) for x in witness],'intersections',[(c,v) for c,v in ws.items() if v])
    assert best=={1:1,2:3,3:5}[k]

```

### Rohausgabe

```text
seed directions 27 rank 8 basis 00000001 00000010 00000100 00001000 00010000 00100000 01000000 10000000
A:001 dim 2 directions 00010000 01000000 01010000 01020000
A:100 dim 2 directions 01102120 10022122 11121212 12220002
A:102 dim 1 directions 00000010
B:010 dim 2 directions 00000100 10000000 10000100 10000200
B:111 dim 1 directions 00001000
B:121 dim 2 directions 00000001 00100000 00100001 00100002
C:012 dim 1 directions 12020000
C:110 dim 2 directions 00000011 00011000 00011011 00011022
C:122 dim 2 directions 00000120 01100000 01100120 01100210
k 1 trials 27 independent 27 distinct 27 hist {1: 27} max 1
witness 00000001 intersections [('B:121', 1)]
k 2 trials 351 independent 351 distinct 305 hist {2: 297, 3: 8} max 3
witness 00000001 00000010 intersections [('A:102', 1), ('B:121', 1), ('C:110', 1)]
k 3 trials 2925 independent 2893 distinct 1858 hist {3: 1711, 4: 144, 5: 3} max 5
witness 00000001 00000010 00000100 intersections [('A:102', 1), ('B:010', 1), ('B:121', 1), ('C:110', 1), ('C:122', 1)]

```

## Anhang B – reproduzierbarer Seed-Code für die Dreifachschnitte und die A′-Rangkontrolle

**gerechnet (Programm)** — Als `c7_seed_a.py` speichern und mit `python c7_seed_a.py` ausführen (Python mit NumPy). Ganzzahlige Matrizen und Reduktion mod 3; kein Gleitkommarang. Unveränderter endgültiger Code aus dem Dreifachschnittbericht, bei der Bündelung erneut ausgeführt. Er schreibt keine Dateien und benötigt keine Repo-Dateien.

```python
import numpy as np
from itertools import product,combinations
from collections import Counter,defaultdict
seed='''100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010'''
def rr(A,n=8):
 A=np.asarray(A,dtype=np.int64).reshape(-1,n).copy()%3;i=0;piv=[]
 for j in range(n):
  idx=np.flatnonzero(A[i:,j]);
  if not len(idx):continue
  k=i+idx[0];A[[i,k]]=A[[k,i]];A[i]=A[i]*A[i,j]%3
  fac=A[:,j].copy();fac[i]=0;A=(A-fac[:,None]*A[i])%3;i+=1;piv.append(j)
 return A[:i],piv
def rank(A,n=8):return len(rr(A,n)[1])
def null(A,n):
 B,p=rr(A,n);f=[i for i in range(n) if i not in p];C=np.eye(n,dtype=int)[:,f];C[p]=-B[:,f]%3;return C

def norm(a):
 a=np.array(a)%3;z=np.flatnonzero(a);return tuple(a*a[z[0]]%3) if len(z) else None
G,H,R,S=[np.array([[int(c) for c in l.split()[i]] for l in seed.splitlines()]) for i in range(4)]
stars=defaultdict(list)
for k,(X,Y) in enumerate(zip((G,H,(G+H)%3),(S,-R,R-S))):
 for x,y in zip(X,Y):stars[k,norm(x)].append(y%3)
stars={c:rr(A)[0] for c,A in sorted(stars.items())};col=[[(c,A) for c,A in stars.items() if c[0]==k] for k in range(3)]
for C in col:
 print('color',C[0][0][0], 'left',[(c[1],len(A)) for c,A in C], 'left rank',rank([c[1] for c,A in C],3),'right sum rank',rank(np.vstack([A for c,A in C]))); L=np.array([c[1] for c,A in C]); dep=null(L.T,3); assert dep.shape==(3,1) and np.all(dep); print('left dependence',dep.ravel().tolist())
# Encode 8-vectors as base-3 integers; full addition via numpy table for batched vectors.
V=np.array(list(product(range(3),repeat=8)),dtype=np.int16); pow3=3**np.arange(7,-1,-1); ids=np.arange(len(V)); nz=V!=0; first=V[np.arange(len(V)),nz.argmax(1)]; ni=((V*first[:,None]%3)@pow3).astype(int); # norm index

def points(A):
 return frozenset(int(v) for v in ni[(np.array(list(product(range(3),repeat=len(A))))@A%3)@pow3] if v)
Spts={c:points(A) for c,A in stars.items()};pointstar={v:i for i,(c,P) in enumerate(Spts.items()) for v in P};assert len(pointstar)==27
# Every J associated to a common nonzero class in a color; one x1 projectively normalized, other x2,x3 arbitrary nonzero.
Jmap=defaultdict(dict)
for k,C in enumerate(col):
 As=[A for c,A in C]; W=[sorted(points(A)) for A in As];
 for a,b,c in product(*W):
  for l,m in product((1,2),repeat=2):
   x,y,z=V[a],l*V[b]%3,m*V[c]%3;J=rr([x-y,x-z])[0];assert len(J)==2
   key=points(J)
   assert k not in Jmap[key] or Jmap[key][k]==a
   Jmap[key][k]=a
print('J distinct',len(Jmap),'color counts',Counter(k for cs in Jmap.values() for k in cs),'colors/J',Counter(map(len,Jmap.values())))
# rank3 spaces containing J. 13 points = J's 4 + 9 points outside J.
# Generate all extension vectors modulo J (RREF pivots zero), normalized.
Pset={}; hist2=Counter();hist3=Counter();best={};j_by_point=defaultdict(list)
for J,cs in Jmap.items():
 for x in J:j_by_point[x].append((J,cs))
def stats(P):
 cnt=Counter(pointstar[x] for x in P if x in pointstar);s=sum({1:1,4:2}[n] for n in cnt.values())
 ks=set()
 # test each difference plane via one of its points; set removes duplicates
 for x in P:
  for J,cs in j_by_point[x]:
   if J<=P:ks.update(k for k,a in cs.items() if a not in P)
 return s,len(ks),tuple(sorted(ks))
for J,cs in Jmap.items():
 s,t,ks=stats(J);hist2[s,t]+=1
 # choose basis from distinct points and RREF
 B,p=rr(V[list(J)[:2]]);free=[i for i in range(8) if i not in p]; E=V[(V[:,p]==0).all(1)&(ni==ids)&(ids!=0)]
 assert len(E)==364
 A=np.array(list(product(range(3),repeat=2)))@B%3
 # P points = 4 from J plus 9 extensions with coefficient of ext=1
 ext=ni[((E[:,None,:]+A[None,:,:])%3)@pow3]
 for e,new in zip(E,ext):
  P=J|frozenset(map(int,new));assert len(P)==13
  if P not in Pset:
   v=stats(P);Pset[P]=v;hist3[v[:2]]+=1
   val=sum(v[:2]);
   if v[1]:best.setdefault(val,(B,e,v,P))
print('hist2',sorted(hist2.items()),'hist3',sorted(hist3.items()),'Pcount',len(Pset))
assert hist2=={(0,1):192} and max(s+t for s,t in hist3 if t)>0
assert max(s+t for s,t in hist3 if t)==3
for val in sorted(best):
 B,e,v,P=best[val];print('witness',val,B.tolist(),e.tolist(),v)

def label(c):return 'ABC'[c[0]]+':'+''.join(map(str,c[1]))
def triple_dim(A,B,C,n):
 # kernel of (a,b,c) -> (a-b,a-c); independent bases in each subspace
 A,B,C=[rr(X,n)[0] for X in (A,B,C)];z=lambda k:np.zeros((k,n),dtype=int)
 M=np.vstack([np.hstack([A,A]),np.hstack([-B,z(len(B))]),np.hstack([z(len(C)),-C])])
 return len(A)+len(B)+len(C)-rank(M,2*n)

def color_check(P):
 # Compute quotient independently from the difference-plane enumeration.
 Vq=null(P,8); out=[]
 for C in col:
  W=[A@Vq%3 for c,A in C];s=sum(len(A)-rank(B,Vq.shape[1]) for (c,A),B in zip(C,W));t=triple_dim(*W,Vq.shape[1]);out.append((s,t))
 return out
B,e,v,P=best[3];direct=color_check(np.vstack([B,e]));print('direct check max t-positive seed',direct);assert tuple(map(sum,zip(*direct)))==v[:2]
# old sharp witness from prior report, no new candidate search.
Z=np.kron(np.eye(3,dtype=int),np.stack([R,S],axis=1).reshape(16,8));G3=np.tile(G,(3,1));H3=np.tile(H,(3,1));E=np.eye(48,dtype=int).reshape(24,2,48);F=np.array([E[:,1],-E[:,0],E[:,0]-E[:,1]])%3
B={c:[] for c in stars}
for k,X in enumerate([G3,H3,(G3+H3)%3]):
 for i,x in enumerate(X):B[k,norm(x)].append(i)
R0=np.vstack([sum(F[c[0],i] for i in ts if i//8==j) for c,ts in B.items() for j in range(3)])%3
eta=np.cross(G3,H3)%3
psi=lambda R:(R[:,:,None]*np.repeat(eta,2,axis=0)[None,:,:]).transpose(0,2,1).reshape(-1,48)%3
assert (rank(Z,24),rank(R0,48),rank(psi(R0),48))==(24,24,45) and not (R0@Z%3).any()
extra=np.array([E[3,1]+E[12,1],E[12,1]+E[19,1],E[3,0]-E[19,0]])%3
HH=extra@Z%3;assert rank(HH,24)==3
Q=null(HH,24);Vq=Z@Q%3;Rq=np.vstack([R0,extra]);assert not (Rq@Vq%3).any() and rank(Rq,48)==27 and rank(Vq,21)==21
Pcolors=[];Ds=0;ts=[];Qterms=[np.outer(g,v).ravel() for g,v in zip(G3,Vq[::2])];Pterms=[]
for k,C in enumerate(col):
 W=[];rows=[]
 for c,A in C:
  F_c=F[k,B[c]];Wc=F_c@Vq%3;W.append(Wc);Ds+=len(F_c)-rank(Wc,21)
  X=[np.outer(c[1],v).ravel()%3 for v in Wc];rows+=X
  print('control star',label(c),'dim image',rank(Wc,21),'local sat',len(F_c)-rank(Wc,21))
 ts.append(triple_dim(*W,21));Pcolors.append(rank(rows,63));Pterms+=rows
p=rank(psi(Rq),48);U=rank(Qterms+Pterms,63);W=rank(Pterms,63)
print('control','d,p,Dsat,t_by_color,P,W,U,QmodW,bound',rank(Rq,48),p,Ds,ts,Pcolors,W,U,U-W,24+2*(sum(Pcolors)+63-U))
assert (p,Ds,ts,Pcolors,W,U)==(48,31,[0,0,0],[13,14,14],41,63)


```

### Rohausgabe

```text
color 0 left [((np.int64(0), np.int64(0), np.int64(1)), 2), ((np.int64(1), np.int64(0), np.int64(0)), 2), ((np.int64(1), np.int64(0), np.int64(2)), 1)] left rank 2 right sum rank 5
left dependence [1, 2, 1]
color 1 left [((np.int64(0), np.int64(1), np.int64(0)), 2), ((np.int64(1), np.int64(1), np.int64(1)), 1), ((np.int64(1), np.int64(2), np.int64(1)), 2)] left rank 2 right sum rank 5
left dependence [2, 2, 1]
color 2 left [((np.int64(0), np.int64(1), np.int64(2)), 1), ((np.int64(1), np.int64(1), np.int64(0)), 2), ((np.int64(1), np.int64(2), np.int64(2)), 2)] left rank 2 right sum rank 5
left dependence [2, 2, 1]
J distinct 192 color counts Counter({0: 64, 1: 64, 2: 64}) colors/J Counter({1: 192})
hist2 [((0, 1), 192)] hist3 [((0, 1), 65070), ((0, 2), 15), ((1, 1), 3804), ((1, 2), 6), ((2, 1), 12), ((3, 0), 48)] Pcount 68955
witness 1 [[0, 1, 1, 0, 2, 1, 1, 0], [0, 0, 0, 1, 0, 0, 2, 0]] [0, 0, 0, 0, 0, 0, 1, 2] (0, 1, (0,))
witness 2 [[0, 1, 1, 0, 2, 1, 1, 0], [0, 0, 0, 1, 0, 0, 2, 0]] [0, 0, 0, 0, 0, 0, 0, 1] (1, 1, (0,))
witness 3 [[0, 1, 1, 0, 2, 1, 1, 0], [0, 0, 0, 1, 0, 0, 2, 0]] [0, 0, 0, 0, 1, 0, 1, 0] (2, 1, (0,))
direct check max t-positive seed [(0, 1), (0, 0), (2, 0)]
control star A:001 dim image 4 local sat 5
control star A:100 dim image 6 local sat 3
control star A:102 dim image 3 local sat 3
control star B:010 dim image 5 local sat 4
control star B:111 dim image 3 local sat 3
control star B:121 dim image 6 local sat 3
control star C:012 dim image 2 local sat 4
control star C:110 dim image 6 local sat 3
control star C:122 dim image 6 local sat 3
control d,p,Dsat,t_by_color,P,W,U,QmodW,bound 27 48 31 [0, 0, 0] [13, 14, 14] 41 63 22 106

```
