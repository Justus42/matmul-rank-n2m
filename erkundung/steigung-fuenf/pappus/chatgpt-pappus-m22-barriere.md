Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus bei m=22 über GF(3): Barriere für die Ergänzung eines festen Kerns

## 1. Schlussaussage und Reichweite

**Exakt gerechnet.** Der reparierte 21-Term-Kern in Breite 22 hat drei direkte Farbräume der Dimensionen (13,14,14), also 41 Farbdimensionen, und 21 unabhängige Kernrichtungen daneben. Sein gemeinsamer Spann U hat Dimension 62 im 66-dimensionalen Matrixraum. Unter diesen festen Farben trägt keiner der 624 nichtentarteten linken Rahmen eine neue Richtung modulo U bei: Der erreichbare Rang im vierdimensionalen Quotienten ist **0, nicht 4**.

**Hergeleitet.** Damit ist jede Ergänzung dieses festen 21-Term-Kerns durch vier weitere Terme mit der betrachteten Satz-A-Methode zu 107 Produkten ausgeschlossen. Das Farbbudget ist ausgeschöpft, und die neuen Terme müssten die drei Farben unverändert lassen. Selbst beliebig viele zusätzliche Terme mit genau diesen Farbräumen können U nicht vergrößern. Dies ist **keine Tensorrang-Untergrenze**, kein allgemeiner Ausschluss eines 107er-Verfahrens und kein Ausschluss anderer Kerne oder Ergänzungsmethoden. Die Untergrenze 107 war Auftragsvorgabe und wurde hier nicht neu geprüft.

## 2. Lesestand, Notation und Zielbilanz

Übernommener Repo-Commit: [`a092d9e427a43b5c85ba6e3aa77e67c60b4c67d1`](https://github.com/Justus42/matmul-rank-n2m/commit/a092d9e427a43b5c85ba6e3aa77e67c60b4c67d1), `Justus42/matmul-rank-n2m`, damaliges `main`. Kein erneuter Repo-Abruf. Bezugspunkte (relativ zu `erkundung/steigung-fuenf/pappus/`):

- `claude/fable-kernsatz.md`, §§2–3, 5 und 6 (Sätze A/A′, B, F);
- `chatgpt-kernsatz-sternquotient.md`, §2, besonders §2.3 (allgemeine Ergänzungsabschätzung);
- `chatgpt-c7-barriere-m21.md`, §§1, 5, 7 (andere, bereits ausgeschlossene C7-1-Klasse; nicht erneut untersucht).

Diese Bündelung ersetzt die folgenden vier Zwischenberichte und den Chat-Zwischenschritt mit s₃=0. Die lokalen Quelldateien wurden gelesen. SHA-256 zur Identifikation, nicht als Nachweis mathematischer Korrektheit:

- `chatgpt-pappus-m22-neue-kopplung.md`: `668c274a4b429b9007845fd7f0cab5d5244a1e8e0d3d9c39f0849ba87acf3c92`
- `chatgpt-pappus-m22-dreierumbau.md`: `2df10f4121e5da46798bad0f05827bf577c23ae3c74ef312108b2eba628739fa`
- `chatgpt-pappus-m22-relationswechsel.md`: `b8e3ba54710260194f7b46fc1e6efafed1d166e69201ac3e42699bb992947858`
- `chatgpt-pappus-m22-vier-richtungen.md`: `6714563ddf66396df54b102351a626650d7ca44cc0bd724f01c2f17963cb3dbc`

**Notation (durchgehend GF(3)).** Für jeden Term mit linken Rahmen g,h und rechten Vektoren ρ,s:

```
Q = g⊗ρ,  A = g⊗s,  B = h⊗ρ,  C = (g+h)⊗(ρ−s).
P_A = span(A_t), P_B = span(B_t), P_C = span(C_t).
W = P_A+P_B+P_C,  U = W+span(Q_t).
κ = ℓ + Σ dim P_k − dim U.
```

A,B,C bezeichnen im Folgenden Eckerzeuger, nicht die Eingabematrizen der Multiplikation. Indizes sind nullbasiert. Die allgemeine Ergänzungsabschätzung ist `6m−ℓ+2κ` (Sternquotient §2.3), hier `132−ℓ+2κ`. Für ℓ=25 braucht man κ=0, d.h. direkte Farben und unabhängige Q modulo W. Dann müssen `Σ dim P_k≤41` und `dim U=25+Σ dim P_k` gelten. Wenn die Farbrangsumme bereits 41 ist, muss U den gesamten Matrixraum ausschöpfen. Farbbasen bestehen aus nichtnulligen Rang-eins-Erzeugern; weitere Matrixeinheiten können bei Bedarf modulo U ergänzt werden. Der Ausdruck der Abschätzung ist keine untere Schranke für den Tensorrang.

## 3. Warum vier Dreiecke keine gültige F-Paarung bilden (hergeleitet)

Die Formel von Satz F für n_T=4, n_S=0 liefert zwar (m,r)=(22,108), gilt aber nur bei einer zulässigen Paarung.

Verwende die affine Realisierung mit Farben k=0,1,2 und Punkten P(k,v)=(1,k,v), v∈GF(3). Eine Netzgerade ist das Tripel L=(a,a+d,a+2d), also genau ein Tripel mit Summe 0. Die 18 Dreiecke sind die Tripel z=(z₀,z₁,z₂) mit S(z)=z₀+z₁+z₂≠0. Schreibe ε_k für den k-ten Koordinatenvektor im Tripelraum.

Die Umleitungsgerade L durch den Fehlpunkt z_k trifft keinen weiteren Fehlpunkt. In den beiden anderen Koordinaten sind die Differenzen z_i−L_i ungleich null und haben Summe S(z)≠0. Über GF(3) müssen sie gleich sein, nämlich −S(z).

Eine disjunkte Umleitungsgerade M ist parallel, also M=L+δ(1,1,1) mit δ≠0. Die Reinheit von z auf M erzwingt δ≠−S(z), folglich δ=S(z). Soll das Partnerdreieck w auf L rein sein und um M_k umgeleitet werden, müssen seine beiden anderen Differenzen w_i−M_i gleich δ sein (die jeweils andere Wahl ergäbe w_i=L_i). Somit w_i=z_i für i≠k und w_k=z_k+S(z). Der zulässige Partner ist eindeutig:

```
F_k(z) = z + S(z) ε_k.
```

Dabei wechselt die Summe ihr Vorzeichen. Zwei aufeinanderfolgende verschiedene Flips ergeben

```
F_j(F_i(z)) = z + S(z)(ε_i − ε_j).
```

Die Differenzvektoren spannen die zweidimensionale Ebene der Tripel mit Summe 0 auf. Damit erreicht man mit geradzahlig vielen Flips alle neun Dreiecke derselben Summe; ein weiterer Flip erreicht die andere Summenklasse. Der Flipgraph ist zusammenhängend. Für jede Farbe muss eine Paarung die Anzahl der Kopien von z mit der Anzahl der Kopien von F_k(z) ausgleichen. Also sind alle 18 Multiplizitäten gleich. Insbesondere gibt es keine Paarung von genau vier Dreiecken im Sinne von F §5.1.


Der Befund betrifft reine Dreieckssysteme nach den exakten F-Voraussetzungen auf diesem Netz, nicht jede denkbare Pappus-Bauweise.

## 4. Historischer erster Kopplungsversuch (gewähltes Motiv und Rechnung)

Anstelle eines nicht belegten Vier-Dreiecke-F-Systems wurde eine gelockerte Konstruktion gewählt. Die vier Fehltripel sind z₀=(0,0,1), z₁=(1,1,2), z₂=(0,0,2), z₃=(1,1,0); Paare (0,1) und (2,3). Drei reine Terme je Atom mit Gewicht e_i, anschließend je Paar und Farbe zwei Umleitungsterme mit Gewicht e_i+e_j. Die parallelen Umleitungsgeraden schneiden sich im Fernpunkt, der die Ecke der Umleitungsfarbe ersetzt. Paarsterne bleiben getrennt markiert; die Partner sind nicht überall rein. Darum wird Satz F nicht angewendet.

Formale rechte Einheitskoordinaten r_t,s_t stehen bei 2t,2t+1 in GF(3)^48. Die Sternrelationen sind Gewichtszeilen in den Formen s_t, −r_t, r_t−s_t. Zunächst ergibt die unrelaxierte Konstruktion D=36 und Relationsrang 32 (Breite 16). Lösche am Netzstern (k,v) die Gewichtsbedingungen i mit z_i[k]=v (im Code: setze die Zeile null, damit die Zeilennummern erhalten bleiben). Damit entsteht Rr mit D=30 und Rang 28, Breite 20. Paarsternrelationen bleiben erhalten.

Die nächsten beiden Zeilen werden freigegeben: b₂₅=s₃+s₄ und b₂₂=−r₆−r₈, wobei b_j=Rr[j]. `Rminus` entsteht durch Löschen der Originalzeilen 25 und 22. Für den 25. Term auf der Netzgeraden (0,1,2) mit g₂₄=(1,0,0), h₂₄=(1,1,1) werden genau diese Relationen ersetzt durch:

```
s3+s4+s24=0,
−r6−r8−r24=0.
```

So koppelt der neue Term zwei verschiedene Paarblöcke; eine zusätzliche C-Sternrelation wird nicht verlangt. Die zwei neuen formalen Koordinaten erhöhen den Relationsrang von 26 auf 28 und bewahren die Breite 22.

**Exakt gerechnet (historische Bilanz, letzte drei Zeilen im Anhang erneut geprüft):**

| Schritt | ℓ | rk R | m | Farbränge | dim W | dim U | dim U/W | κ | A-Abschätzung |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| Unrelaxiert | 24 | 32 | 16 | (12,12,12) | 36 | 48 | 12 | 12 | 96 |
| Fehlpunktrelaxation | 24 | 28 | 20 | (14,14,14) | 42 | 60 | 18 | 6 | 108 |
| Alte Terme, zwei Zeilen frei | 24 | 26 | 22 | (15,15,14) | 44 | 66 | 22 | 2 | 112 |
| Gekoppelter 25. Term | 25 | 28 | 22 | (15,15,15) | 45 | 66 | 21 | 4 | 115 |

Die ersten beiden Zeilen betreffen andere Formate. Im freigegebenen alten Quotienten ist U schon voll, aber die 24 Q haben zwei Abhängigkeiten modulo W. Der neue Term erhöht P_C um eine Dimension; alle Farben bleiben direkt. Die gesamte Ein-Term-Anhängeregel, die die 24 alten Terme und den freigegebenen Quotienten unverändert lässt, kann κ=0 nicht erreichen: `κ≥25+44−66=3`, also A-Abschätzung mindestens 113. Der konkrete Kandidat liefert 115. Es wurde kein entsprechendes Brent-Zertifikat ausgegeben.

## 5. Dreierumbau und erster Relationswechsel

**Exakt gerechnet.** Entfernt werden nur die drei reinen Terme 3,4,5 des Atoms 1. Der Quotient `Vold=null(Rminus,48)` bleibt unverändert. I={0,1,2,6,…,23} ist die aktive Indexmenge. Die Farben haben Ränge (13,14,13) und bilden eine direkte Summe der Dimension 40. Obwohl die 21 Q untereinander unabhängig sind, gilt dim U=60 und damit dim(U/W)=20. Die folgende Relation S hat nichtnulligen Q-Anteil:

Die ursprüngliche Relationsbasis (aufsteigende Auswahl unabhängiger Zeilen) ist

```
J = [0,2,4,5,6,7,8,9,10,12,13,14,15,16,19,20,27,29,31,33,34,35,36,40,50,54]
N_alt = span{b_j : j in J}, dim N_alt=26.
```

```
S = 2Q18 + Q19 + 2Q21 + Q22 + 2Q23
  + A8 + 2A9 + 2A18 + A20 + 2A21
  + B6 + B8 + 2B18 + B19 + 2B20
  + C18 + 2C19 + C22.
```

Hier stehen A_t,B_t,C_t für die drei W-Eckerzeuger und Q_t für die Kernmatrix. Für den Lift ersetzt man in jeder Matrix die quotientierten rechten Vektoren durch die formalen Einheitsvektoren r_t,s_t bzw. deren Differenz. Der resultierende Tensor L hat drei Zeilen L_0,L_1,L_2 in GF(3)^48:

```
L0 = r6+r8+s8+2s9+s18+2s19+s20+2r21+2s21+r22+2r23
L1 = r6+r8+s19+r20+2r22+s22
L2 = r6+r8+2s8+s19+r20+2s20+2r22
```

Ihre exakten Darstellungen als Relationen sind:

```
L0 = b2+b6+b7+b10+2b14+b15+b19+b31+b34+b35+2b54
L1 = b2+b6+b10+b14+b34+b50
L2 = b2+b6+b10+b34+b50.
```

Der Anhang verifiziert jede dieser Gleichungen als 48-Koordinaten-Identität und L V=0. Insbesondere kommt b34 mit Koeffizient 1 in **allen drei** linken Koordinaten vor.


Eine feste Q-Abhängigkeit bleibt bei jedem Anhängen weiterer Terme wahr, auch wenn W wächst. Daher κ≥1 bei jeder Vier-Term-Ergänzung dieses alten festen Kerns; die A-Abschätzung ist mindestens 109.

**Gezielter Wechsel (hergeleitet und gerechnet).** Da b₃₄ in allen drei Liftzeilen mit Koeffizient 1 vorkommt, wurde diese Relation der Farbe C (Netzstern ('n',2,1), Gewicht 2) freigegeben:

```
H = span{b_j : j in J, j != 34}, dim H=25.
b34 = (r6−s6)+(r18−s18)+(r20−s20).
b34' = b34+(r6−s6).
N_bad = H+span(b34').
```

Nicht bloß die Zeile 34 aus der redundanten Matrix löschen: H ist ausdrücklich die oben definierte 25-dimensionale Basis-Teilmenge. N_bad hat Rang 26 und schneidet N_alt genau in H. Der alte Zeuge S ist im neuen Quotienten nicht mehr null. Dennoch entsteht der neue Zeuge

```
S' = S + 2Q6 + A6 + C6 = 0.
```

Der Grund ist lokal und wiederverwendbar: In GF(3) gilt formal `2Q6+A6+C6 = h6⊗(r6−s6)`; allgemein steht −Q6 statt 2Q6. Da h₆=(1,1,1), addiert die Korrektur in jeder linken Zeile genau δ=r₆−s₆. In den drei formalen Liftzerlegungen wird b₃₄ durch b₃₄+δ=b₃₄' ersetzt, sämtliche übrigen Summanden liegen in H. Der Q-Anteil bleibt nichtnullig; der Defekt ist exakt 1. Der Koeffizientenwechsel verschiebt die Abhängigkeit lediglich. Das ist eine Erklärung für diesen Wechsel, keine allgemeine Barriere für Relationswechsel.

## 6. Erfolgreiche Reparatur durch s₃=0 (exakt gerechnet und hergeleitet)

Die entscheidende Trennung ist zwischen dem Freigeben der alten Relation und der Wiederherstellung der Breite. Zunächst wird **nur** durch H quotientiert. Die Breite ist dann 23, aber der aktive rechte Spann E_act der 42 rechten Vektoren der 21 festen Terme hat bereits Dimension 22. Die Farbrangsumme steigt auf 41, und der Q-Modulrang auf 21. Der Defekt ist verschwunden.

Setze nun nicht wieder eine aktive Relation, sondern die inaktive Relation s₃=0. Das lineare Funktional auf den 48 formalen Koordinaten

```
λ = 2 r3* + 2 s3* + s4* + r5*
```

annulliert H und sämtliche aktiven Einheitskoordinaten r_t,s_t für t∈I, erfüllt aber λ(s₃)=2. Deshalb liegt s₃ modulo H außerhalb von E_act. Der reparierte Quotient ist

```
N = H + span(s3),   V = null([basis(H); s3],48).
```

Die Einheitszeile s₃ ist F[7]. V ist die kanonische 48×22-Nullraumbasis in aufsteigender freier Spaltenordnung; die Quotientenabbildung auf Zeilen lautet v↦vV. Die 21 aktiven formalen Rahmen bleiben unverändert.

**Warum jede inaktive Ersatzrichtung beim selben H dieselbe Rangbilanz liefert (Prosa).** Im 23-dimensionalen Quotienten E/H ist E_act 22-dimensional. Für jede Ersatzrelation v mit [v] außerhalb von E_act ist die Gerade span([v]) komplementär zu E_act. Die weitere Quotientenabbildung auf (E/H)/span([v]) ist daher auf E_act ein Isomorphismus. Tensorieren mit GF(3)^3 liefert einen Isomorphismus auf dem gesamten von den aktiven Tensoren benutzten Raum. Alle Farbräume, ihre gemeinsamen Schnitte und der Q-Modulrang bleiben erhalten. Die Wahl s₃=0 ist somit ein besonders einfacher Zeuge, kein isolierter Glückstreffer. Unterschiedliche inaktive Ersatzrichtungen sind bei festem H hinsichtlich der aktiven Daten bis auf rechten Basiswechsel äquivalent. Der reparierte Kern schöpft jetzt den gesamten rechten Raum aus.

**Exakt gerechnet (kompakte Vergleichstabelle):**

| Größe | N_alt | N_bad | H allein | H+⟨s₃⟩ |
|---|---:|---:|---:|---:|
| Relationsrang | 26 | 26 | 25 | 26 |
| Breite | 22 | 22 | 23 | 22 |
| Feste Terme | 21 | 21 | 21 | 21 |
| Aktiver rechter Spann | 21 | 21 | 22 | 22 |
| Farbränge | (13,14,13) | (13,14,13) | (13,14,14) | (13,14,14) |
| Farbrangsumme = dim W | 40 | 40 | 41 | 41 |
| dim span(Q) | 21 | 21 | 21 | 21 |
| dim U | 60 | 60 | 62 | 62 |
| dim U/W | 20 | 20 | 21 | 21 |
| κ_fest | 1 | 1 | 0 | 0 |

Der reparierte Kern ist unabhängig modulo der direkten Farben. Das sagt noch nichts darüber, ob er ergänzbar ist.

## 7. Vollständiger Rahmen-Test bei festen Farben

**Herleitung der linearen Rechnung.**

Schreibe m=22, L=GF(3)^3 und identifiziere Mat(3,m) mit Zeilen der Länge 66 in zeilenweiser Reihenfolge. Die festen Erzeuger sind Q_t=g_t⊗ρ_t, A_t=g_t⊗s_t, B_t=h_t⊗ρ_t, C_t=(g_t+h_t)⊗(ρ_t−s_t). Die Zeilenmatrizen P_A,P_B,P_C enthalten jeweils alle 21 tatsächlichen Erzeuger, U enthält diese und die 21 Q. Die Farbränge werden direkt daraus bestimmt.

Für einen Zeilenspann S in GF(3)^66 sei N_S eine Matrix mit Spaltenbasis seines Annihilators (im Code `null(S,66)`). Eine Matrix X liegt genau dann in S, wenn vec(X) N_S=0. Für einen linken Vektor v definiere die 22×dim(S^⊥)-Matrix D_S(v) durch Kontraktion der linken Koordinate:

```
D_S(v)[j,b] = sum_i v[i] N_S[22*i+j,b].
```

Damit ist vec(v⊗w) N_S = w D_S(v), wenn w als Zeile geschrieben wird. Für jeden festen linken Rahmen (g,h) sind die zulässigen rechten Paare z=(ρ,s) (als 44×1-Spalte) genau der Kern folgender Matrix:

```
M(g,h) = [ 0              D_A(g)^T    ]
         [ D_B(h)^T       0           ]
         [ D_C(g+h)^T    -D_C(g+h)^T  ].
```

Eine Spaltenbasis K des Kerns liefert sämtliche rechten Lösungen; keine Enumeration rechter Vektoren nötig. Die Quotientenabbildung q_U:X↦vec(X)N_U hat Kern U und Ziel GF(3)^4. Daher sind die Zeilen von `K[:22].T @ D_U(g)` genau die Bilder einer Basis aller zulässigen rechten Paare. Sie erzeugen das gesamte Bild dieses Rahmens. Der Rang ihrer Vereinigung über alle Rahmen ist exakt der gesuchte Rang.

Vollständigkeit der Rahmenliste: g ist einer der 26 nichtnulligen Vektoren; für h werden die 3 Vektoren in span(g) ausgeschlossen, also bleiben 24. Insgesamt 26·24=624 geordnete Rahmen. Es wird nicht projektiv normiert: g,h und ihre relativen Skalierungen werden sämtlich einzeln erfasst. Auch rechte Lösungen mit Nullvektoren werden nicht weggeworfen. Damit ist die geprüfte Klasse mindestens so groß wie die der nichtentarteten Kernterme.

**Zusatz (hergeleitet):** Selbst linear abhängige linke Rahmen können keine neuen Bilder liefern. Ist g=0, dann Q=0. Ist h=cg mit c≠0, dann Q=c^(-1)B∈P_B. Ist h=0 und g≠0, dann Q=A+C∈P_A+P_C. Somit würde eine Zulassung entarteter Rahmen das Ergebnis nicht ändern.


**Exakt gerechnet:**

| dim ker M(g,h) | Bildrang | Anzahl Rahmen |
|---:|---:|---:|
| 0 | 0 | 590 |
| 1 | 0 | 26 |
| 2 | 0 | 8 |
| **Summe** | | **624** |

Nur 34 Rahmen haben überhaupt eine von null verschiedene rechte Lösung. Alle Bilder ihrer Lösungsbasen sind null. Es wird zusätzlich für jeden der 624 Rahmen per gestapelter Rangprüfung bestätigt, dass die vier Gleichungen für das Verschwinden des Q-Bildes bereits Zeilenkombinationen der drei Farbraum-Mitgliedschaftssysteme sind:

```
rank([M(g,h); D_U(g)^T | 0]) = rank(M(g,h)).
```

Das ist eine zweite rechnerische Prüfung derselben festen Rahmenmenge, keine zusätzliche Kandidatensuche. Die Mitgliedschaft aller ausgegebenen Lösungsbasisvektoren in den tatsächlichen Farbräumen wird auch direkt per äußeren Produkten geprüft.

**Konkrete Gleichungen:** In der kanonischen rechten Basis V aus §2, nullbasierte linke Zeilen i=0,1,2 und rechte Spalten j=0,…,21, ist für X=(x_ij) die Quotientenabbildung durch die folgenden vier Linearformen gegeben (mod 3):

```
y1 = 2*x[0,1] + x[2,1]
y2 = 2*x[0,5] + 2*x[1,5] + x[2,5]
y3 = sum_{i=0}^2 (2*x[i,0] + x[i,9])
y4 = x[0,11] + x[0,12] + x[2,11] + x[2,12]
```

Diese sind die vier Spalten von N_U, als Linearformen ausgeschrieben. Sie sind unabhängig und ihr gemeinsamer Kern ist U (dim 62). Die Rechnung beweist, dass **alle vier** Gleichungen y1=y2=y3=y4=0 für jedes zulässige Q=g⊗ρ gelten. Insbesondere wäre schon y1=0 eine verlangte nichttriviale lineare Barriere im Zielquotienten; tatsächlich verschwindet das ganze Bild.


## 8. Abschluss und offene Fragen

**Hergeleitet.** Jede Ergänzung um vier neue Terme mit κ=0 bei m=22 müsste bei Farbrangsumme mindestens 41 und dim U≤66 die alte Farbrangsumme genau 41 bewahren. Da die drei neuen Farbräume die alten jeweils enthalten, müssten sie alle unverändert bleiben. Die vollständige Rahmenprüfung zeigt aber, dass jedes zulässige Q bereits in U liegt. Also bleibt dim U=62, κ=25+41−62=4; der Ausdruck der allgemeinen A-Abschätzung wäre 115 statt 107. Das schließt jede solche Ergänzung des festen 21-Term-Kerns aus, nicht nur ein bestimmtes Vier-Term-Motiv. Es ist keine Aussage, dass 115 optimal oder dass 107 über eine andere Konstruktion unmöglich wäre.

**Offen.** Andere Kerne (insbesondere Änderungen an den alten Termen, die andere Farbräume schaffen), andere Teilräume H oder echte andere Kopplungs- und Ergänzungsmethoden bleiben ungetestet. Inaktive Ersatzrelationen bei demselben H allein helfen dagegen nicht, da sie die aktiven Daten nur isomorph umkoordinieren. Kein 107er-Kandidat, daher keine Brent-Prüfung. Keine neue Suche über Kerne, kein Lean, kein PR, kein Versand; A₉ und die Einreichung bleiben unberührt. Die Bündelung ist noch nicht unabhängig gegengelesen.

## Anhang – eigenständiger Prüfcode und Rohausgabe

Python 3 mit NumPy; keine Repo-Dateien erforderlich, keine Gleitkommaränge. Der Code rekonstruiert deterministisch den alten Termbestand, die freigegebenen Relationen, den gescheiterten Koeffizientenwechsel und die Reparatur. Die bereits festgelegten historischen Rangzeugen und der vollständige Rahmen-Test werden erneut geprüft. Es werden keine alternativen Kandidaten, Dreiergruppen oder Quotienten gesucht. Die Ausgabe unten stammt aus dem erneuten Lauf bei dieser Bündelung.

```python
import numpy as np
from itertools import product
from collections import defaultdict
lines=[tuple((a+d*k)%3 for k in range(3)) for a,d in product(range(3),repeat=2)]
def pure(z,L):return all(x!=y for x,y in zip(z,L))
def bypass(z,k):return next(L for L in lines if L[k]==z[k] and sum(x==y for x,y in zip(z,L))==1)
def point(k,v):return np.array([1,k,v])
def norm(L):return np.cross(point(0,L[0]),point(1,L[1]))%3
def frame(P):
 return next((a*P[0]%3,b*P[1]%3) for a,b,c in product([1,2],repeat=3) if np.all((a*P[0]+b*P[1]-c*P[2])%3==0))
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
Z=[(0,0,1),(1,1,2),(0,0,2),(1,1,0)]
T=[]
E=np.eye(4,dtype=int)
for i,z in enumerate(Z):
 for L in lines:
  if pure(z,L):T.append((frame([point(k,v) for k,v in enumerate(L)]),E[i],tuple(('n',k,v) for k,v in enumerate(L)),(i,L,'pure')))
for i,j in [(0,1),(2,3)]:
 for k in range(3):
  L,M=bypass(Z[i],k),bypass(Z[j],k);assert all(x!=y for x,y in zip(L,M))
  H=np.cross(norm(L),norm(M))%3
  for v,N in [(i,L),(j,M)]:
   P=[point(c,x) for c,x in enumerate(N)];P[k]=H
   marks=[('n',c,x) for c,x in enumerate(N)];marks[k]=('p',i,j,k)
   T.append((frame(P),E[i]+E[j],tuple(marks),(v,N,'bypass'+str(k))))
def relaxed(T):
 n=len(T);F=np.eye(2*n,dtype=int).reshape(n,2,2*n);F=[F[:,1],-F[:,0],F[:,0]-F[:,1]];stars=defaultdict(list)
 for i,(_,a,marks,_) in enumerate(T):
  for k,c in enumerate(marks):stars[c].append((a,F[k][i]))
 rows=[]; D=0
 for c,ts in stars.items():
  A=np.asarray([a for a,f in ts]).T@np.asarray([f for a,f in ts])%3
  if c[0]=='n':
   _,k,v=c
   for j,z in enumerate(Z):
    if z[k]==v:A[j]=0
  rows.extend(A);D+=rank(A,2*n)
 return np.array(rows)
Rr=relaxed(T)

stars={}
for _,_,marks,_ in T:
 for c in marks:stars.setdefault(c,None)
labels=[(c,j) for c in stars for j in range(4)]
# one chosen coupling: A0, atom 1 and B1, atom 2; 0-based terms
assert labels[25]==(('n',0,0),1) and labels[22]==(('n',1,1),2)
assert [(i,int(x)) for i,x in enumerate(Rr[25]) if x]==[(7,1),(9,1)]
assert [(i,int(x)) for i,x in enumerate(Rr[22]) if x]==[(12,2),(16,2)]
Rminus=np.delete(Rr,[25,22],axis=0)

# Original 24-term released quotient and single coupled 25th term.
def all_data(TT,RR):
 vv=null(RR,2*len(TT)); m=vv.shape[1]; n=3*m
 gg,hh=np.array([t[0] for t in TT]).transpose(1,0,2)
 rr0,ss0=vv[::2],vv[1::2]
 qq=np.array([np.outer(x,y).ravel() for x,y in zip(gg,rr0)])%3
 pp=[np.array([np.outer(x,y).ravel() for x,y in zip(X,Y)])%3
     for X,Y in [(gg,ss0),(hh,rr0),(gg+hh,rr0-ss0)]]
 return (rank(RR,2*len(TT)),m,[rank(x,n) for x in pp],rank(np.vstack(pp),n),rank(np.vstack([qq,*pp]),n))
Rc=np.pad(Rr,((0,0),(0,2))); Rc[25,49]=1; Rc[22,48]=2
Tc=T+[(frame([point(0,0),point(1,1),point(2,2)]),np.zeros(4,dtype=int),(),('new',))]
assert all_data(T,Rr)==(28,20,[14,14,14],42,60)
assert all_data(T,Rminus)==(26,22,[15,15,14],44,66)
assert all_data(Tc,Rc)==(28,22,[15,15,15],45,66)
print('old released',all_data(T,Rminus),'coupled 25',all_data(Tc,Rc))

I=[i for i in range(24) if i not in (3,4,5)]
G,H=np.array([t[0] for t in T]).transpose(1,0,2)
inds=[0,2,4,5,6,7,8,9,10,12,13,14,15,16,19,20,27,29,31,33,34,35,36,40,50,54]
B=Rr[inds]%3
assert rank(B,48)==rank(np.vstack([B,Rminus]),48)==26
C=B[[i!=34 for i in inds]]
F=np.eye(48,dtype=int)
Rnew=np.vstack([C,F[7]])
V=null(Rnew,48)
assert rank(C,48)==25 and rank(Rnew,48)==26 and V.shape==(48,22) and not np.any(Rnew@V%3)
lam=2*F[6]+2*F[7]+F[9]+F[10]
assert not np.any(C@lam%3) and not np.any(F.reshape(24,2,48)[I].reshape(42,48)@lam%3) and lam[7]==2
# Historical fixed-kernel quotients: same data, no search.
def fixed_data(V):
 m=V.shape[1]; n=3*m; r,s=V[::2],V[1::2]
 Q=np.array([np.outer(x,y).ravel() for x,y in zip(G,r)])[I]%3
 P=[np.array([np.outer(x,y).ravel() for x,y in zip(X,Y)])[I]%3
    for X,Y in [(G,s),(H,r),(G+H,r-s)]]
 W=np.vstack(P); U=np.vstack([Q,W])
 return ([rank(X,n) for X in P],rank(W,n),rank(U,n),rank(Q,n),
         rank(V.reshape(24,2,m)[I].reshape(42,m),m))
Vold=null(Rminus,48); Vfree=null(C,48)
r0,s0=F[::2],F[1::2]
assert labels[34]==(('n',2,1),2)
assert np.array_equal(Rr[34]%3,(r0[6]-s0[6]+r0[18]-s0[18]+r0[20]-s0[20])%3)
Nbad=np.vstack([C,(Rr[34]+r0[6]-s0[6])%3]); Vbad=null(Nbad,48)
assert rank(Nbad,48)==26 and rank(np.vstack([B,Nbad]),48)==27
for label,Vi,expected in [
 ('old',Vold,([13,14,13],40,60,21,21)),
 ('coefficient change',Vbad,([13,14,13],40,60,21,21)),
 ('H alone',Vfree,([13,14,14],41,62,21,22)),
 ('s3=0',V,([13,14,14],41,62,21,22))]:
 assert fixed_data(Vi)==expected
 print(label,'m',Vi.shape[1],'P,W,U,Q,active',fixed_data(Vi))
coeffs=[('Q',18,2),('Q',19,1),('Q',21,2),('Q',22,1),('Q',23,2),
        ('A',8,1),('A',9,2),('A',18,2),('A',20,1),('A',21,2),
        ('B',6,1),('B',8,1),('B',18,2),('B',19,1),('B',20,2),
        ('C',18,1),('C',19,2),('C',22,1)]
formal={k:np.array([np.outer(x,y) for x,y in zip(X,Y)])%3
        for k,X,Y in [('Q',G,r0),('A',G,s0),('B',H,r0),('C',G+H,r0-s0)]}
L=sum(c*formal[k][t] for k,t,c in coeffs)%3
D=[[(2,1),(6,1),(7,1),(10,1),(14,2),(15,1),(19,1),(31,1),(34,1),(35,1),(54,2)],
   [(2,1),(6,1),(10,1),(14,1),(34,1),(50,1)],
   [(2,1),(6,1),(10,1),(34,1),(50,1)]]
for i,d in enumerate(D):
 assert np.array_equal(sum(c*Rr[j] for j,c in d)%3,L[i])
assert not np.any(L@Vold%3) and np.any(L@Vbad%3)
assert np.any(L@Vfree%3) and np.any(L@V%3)
assert np.any(sum(c*formal[k][t] for k,t,c in coeffs if k=='Q')@Vold%3)
Delta=(2*formal['Q'][6]+formal['A'][6]+formal['C'][6])%3
assert np.array_equal(Delta,np.tile((r0[6]-s0[6])%3,(3,1)))
assert not np.any((L+Delta)@Vbad%3)
print('formal lift and compensation verified')
r,s=V[::2],V[1::2]
Q=np.array([np.outer(x,y).ravel() for x,y in zip(G,r)])[I]%3
P=[np.array([np.outer(x,y).ravel() for x,y in zip(X,Y)])[I]%3 for X,Y in [(G,s),(H,r),(G+H,r-s)]]
W=np.vstack(P); U=np.vstack([Q,W]); m=22; n=66
pr=[rank(X,n) for X in P]; wr=rank(W,n); ur=rank(U,n)
assert (pr,wr,ur)==([13,14,14],41,62)
assert rank(V.reshape(24,2,22)[I].reshape(42,22),22)==22
print('fixed P,W,U,Qmod:',pr,wr,ur,ur-wr)
# right multiplication maps into annihilator coordinates
NA,NB,NC=[null(X,n).reshape(3,m,-1) for X in P]
NU=null(U,n); NU3=NU.reshape(3,m,-1)
Z0=lambda k:np.zeros((k,m),dtype=int)
def contract(v,N):return np.einsum('i,ijk->jk',v,N)%3
from collections import Counter
stats=Counter(); images=[]; terms=[]; witnesses=[]; count=0
vecs=[np.array(x) for x in product(range(3),repeat=3)]
for g in vecs:
 for h in vecs:
  if rank([g,h],3)!=2:continue
  count+=1
  a,b,c=contract(g,NA).T,contract(h,NB).T,contract(g+h,NC).T
  M=np.vstack([np.hstack([Z0(len(a)),a]),np.hstack([b,Z0(len(b))]),np.hstack([c,-c])])%3
  K=null(M,44)
  assert not np.any(M@K%3)
  Y=K[:m].T@contract(g,NU3)%3
  stats[(K.shape[1],rank(Y,4))]+=1
  for z,y in zip(K.T,Y):
   rho,sigma=z[:m],z[m:]
   assert not np.any(np.outer(g,sigma).ravel()@NA.reshape(n,-1)%3)
   assert not np.any(np.outer(h,rho).ravel()@NB.reshape(n,-1)%3)
   assert not np.any(np.outer(g+h,rho-sigma).ravel()@NC.reshape(n,-1)%3)
   if rank(images+[y],4)>len(images):
    images.append(y); terms.append((g.copy(),h.copy(),rho.copy(),sigma.copy())); witnesses.append((g.tolist(),h.tolist(),rho.tolist(),sigma.tolist(),y.tolist()))
assert count==624
print('frames',count,'hist',sorted(stats.items()))
print('reachable rank',rank(images,4),'basis',np.array(images).tolist(),'annihilator',null(images,4).tolist())
print('U annihilator basis (columns transposed):')
for row in NU.T:print(' / '.join(''.join(map(str,x)) for x in row.reshape(3,m)))
print('witnesses',witnesses)
print('annihilator sparse, zero-based (row,col,value):')
for col in NU.T:
 print([(i//m,i%m,int(x)) for i,x in enumerate(col) if x])
# Independent check of the kernel-image test as row-space inclusion.
# For all independent frames, the four equations for the Q-image must
# be consequences of the three color-membership systems.
checked=0
for g in vecs:
 for h in vecs:
  if rank([g,h],3)!=2:continue
  a,b,c=contract(g,NA).T,contract(h,NB).T,contract(g+h,NC).T
  M=np.vstack([np.hstack([Z0(len(a)),a]),np.hstack([b,Z0(len(b))]),np.hstack([c,-c])])%3
  D=np.hstack([contract(g,NU3).T,Z0(4)])%3
  assert rank(np.vstack([M,D]),44)==rank(M,44)
  checked+=1
assert checked==624
print('independent stacked-rank checks',checked)
```

### Rohausgabe

```text
old released (26, 22, [15, 15, 14], 44, 66) coupled 25 (28, 22, [15, 15, 15], 45, 66)
old m 22 P,W,U,Q,active ([13, 14, 13], 40, 60, 21, 21)
coefficient change m 22 P,W,U,Q,active ([13, 14, 13], 40, 60, 21, 21)
H alone m 23 P,W,U,Q,active ([13, 14, 14], 41, 62, 21, 22)
s3=0 m 22 P,W,U,Q,active ([13, 14, 14], 41, 62, 21, 22)
formal lift and compensation verified
fixed P,W,U,Qmod: [13, 14, 14] 41 62 21
frames 624 hist [((0, 0), 590), ((1, 0), 26), ((2, 0), 8)]
reachable rank 0 basis [] annihilator [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
U annihilator basis (columns transposed):
0200000000000000000000 / 0000000000000000000000 / 0100000000000000000000
0000020000000000000000 / 0000020000000000000000 / 0000010000000000000000
2000000001000000000000 / 2000000001000000000000 / 2000000001000000000000
0000000000011000000000 / 0000000000000000000000 / 0000000000011000000000
witnesses []
annihilator sparse, zero-based (row,col,value):
[(0, 1, 2), (2, 1, 1)]
[(0, 5, 2), (1, 5, 2), (2, 5, 1)]
[(0, 0, 2), (0, 9, 1), (1, 0, 2), (1, 9, 1), (2, 0, 2), (2, 9, 1)]
[(0, 11, 1), (0, 12, 1), (2, 11, 1), (2, 12, 1)]
independent stacked-rank checks 624
```
