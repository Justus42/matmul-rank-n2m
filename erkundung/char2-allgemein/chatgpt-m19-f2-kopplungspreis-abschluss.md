Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Neunzehner: Kopplungspreis und Quadrikbildraum

Dot (ChatGPT), 23.12.2026. Repo Justus42/matmul-rank-n2m, main, nur gelesen. Kein neuer Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der positive Defektfall des hypothetischen 93ers fällt vollständig. | hergeleitet | Die bereits gegengelesene Ungleichung m ≥ 9k+2 bei d>0 aus dem Kopplungspreis. Keine der 39 früheren Hilfszeilen muss einzeln behandelt werden. |
| Der einzige verbleibende Fall eines Verfahrens mit höchstens 93 Produkten ist k=2, g=d=e=0, h*=3, n=6. | hergeleitet und nachgerechnet | DIM, Null-Defekt-Schranke. |
| Der augmentierte Syzygienrang im straffen Sechserfall beträgt höchstens 20; gefordert sind 21. | hergeleitet aus übernommenen Abstiegssätzen und unabhängig neu berechnetem Bildraumtest | Alle möglichen binären Quadrikbildräume nach dem Abstieg, unabhängig von einer GL₃-Orbitreduktion. |
| **R_F₂(⟨3,2,19⟩)=94** | hergeleitet aus den genannten Rahmenlemmata und dem exakten Test | Obergrenze B-043; keine exakten Ränge kleinerer Breite notwendig. Noch keine vollständige Lean-Formalisierung oder unabhängige Gegenlese dieses Gesamtberichts. |

## 1. Der neue allgemeine Satz ersetzt den gesamten Defekt-eins-Angriff

**Übernommen:**
- [chatgpt-f2-kopplungspreis-44-9.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md), §§1–5, mit [Opus' Gegenlesung #1977](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md), insbesondere 1.5: Für ein binäres Verfahren der Länge r, Ersparnis k=5m−r, gelten
```
m−8k=2g+3d+3e+h*,
n=3k+g+d+e,
dim S=2m−k−g,
d>0 ⇒ m≥9k+2,
d=0 ⇒ 2m≥19k+7g+6e.
```
Dabei sind g,d,e,h* nichtnegativ und s=0. Die letzten beiden Ungleichungen benutzen §4 (K+) und den Null-Defekt-Satz, nicht nur die schwache Steigung 44/9.
- Obergrenze B-043: R(⟨3,2,19⟩)≤5·19−⌊19/16⌋=94 über jedem Körper. Alternativ ein binärer 79er der Breite 16 zusammen mit dem Hopcroft–Kerr-Verfahren der Breite 3 (15 Produkte).

**Hergeleitet.** Angenommen, ein binäres Minimalverfahren hätte r≤93. Dann k=95−r≥2. Bei d>0 ergäbe sich 19≥9·2+2=20, unmöglich. Bei d=0 folgt
```
38 ≥ 19k+7g+6e ≥ 38.
```
Daher k=2, g=e=0. Mit DIM bleiben n=6 und h*=19−16=3. Das ist genau das erste alte Profil in [chatgpt-m19-zwei-profile.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-m19-zwei-profile.md) §1. Der ganze alte zweite Fall (39 Hilfstupel) ist ohne weiteren Profiltest beseitigt. Die Integerrechnung wird zusätzlich in `profiles.py` geprüft. Es wurde an keiner Stelle R_F₂(⟨3,2,j⟩)=5j für j<19 benutzt.

## 2. Die straffe Lage: Anschluss der binären Quadriken

Dieser Abschnitt dokumentiert die Voraussetzungen des unabhängigen endlichen Tests, damit sich die alte Ausschlusskette nicht nur auf ihr Programm stützt.

**Übernommen:** [chatgpt-m19-f2.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-m19-f2.md) §§1–3 und die dort präzise genannten Rahmenlemmata. Zusätzlich der längenunabhängige binäre Abstieg aus [chatgpt-3213-modulprofil-13-5-ausschluss.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md) §2 und [Opus' Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/3213-fanokern/opus-gegenlesung-binaerer-abstieg.md), Punkte 1–4. In letzterer sind die beiden binären Originalfaktoren und die simultanen Punktkerne ausdrücklich berücksichtigt. Die dort bewiesenen Null-Defekt-Eingänge gelten für beliebige n; der vierdimensionale Test selbst wird nicht übernommen.

### 2.1 Dimensionsanschluss

**Hergeleitet.** Für r=93 und n=6 ist dim S=36=6n. Bei d=0 ist die quadratische Auswertung HP₂→S injektiv und surjektiv (Null-Defekt-Satz); damit auch die lineare Auswertung injektiv. J hat Dimension 19, HP₁ hat Dimension 18, also J=HP₁⊕Fτ. Weil g=0 ist S=K′; der nächste Raum C=SP₁ hat Dimension 57. Der formale kubische Auswertungskern hat Dimension 10n−57=3. Der Neun-Monom-Teil X_i²X_j hat injektive Auswertung durch Lemma F. Folglich ist der Koeffizient von X₀X₁X₂ auf dem Kern injektiv.

Für jedes i gibt es genau ein H-wertiges homogenes quadratisches Polynom Q_i mit Q_i(a)=a_iτ. Die drei formalen Kubiken X_iQ_j+X_jQ_i liegen im Auswertungskern und sind unabhängig. Denn eine nichttriviale Relation entspricht in drei Variablen einer zerlegbaren Zweierform U∧V mit U,V unabhängig. Dann UQ_V=VQ_U, also Q_U=UT und Q_V=VT für ein H-wertiges lineares T. Nach Auswertung U(a)(τ−T(a))=0; Lemma F verbietet die Annullierung eines nichtnulligen J-Elements durch eine Linearform. Das ergäbe τ∈HP₁. Die drei gemischten Koeffizienten müssen also unabhängig sein.

**Übernommen:** Θ auf dem Syzygienraum J³₀ ist injektiv und trägt sein Bild auf Ω, disjunkt zu K′. Bei d=0 liegt F^Ω in C; S∩F^Ω=0. Ferner C=S⊕Θ(J³₀). Diese Aussagen und beide Fehlerfreiheiten stehen in den Eingängen von m19 §1; Opus hat die entsprechenden allgemeinen Lean-Eingänge in seiner Gegenlesung des Modulprofils identifiziert.

**Hergeleitet.** dim J³₀=3m−dim S=57−36=21. Daher |Ω|=21, und C|_Y=S|_Y mit Dimension 36. Unter den a-Multiplikatoren ist S|_Y stabil und zerfällt in die sieben Fano-Punkte. Die Kerne H_P⁰ der Einschränkung von H auf den jeweiligen Punkt tragen keine nichttriviale Summenrelation: Eine solche wäre der Wertetupel einer H-wertigen Quadrik (skalare Quadrikauswertung in der Fano-Ebene = Paritätsraum). Sie verschwände auf Y, also wegen S∩F^Ω=0 überall, entgegen der injektiven Quadrikauswertung. Damit sind die Punktkerne direkt. Es ist **nicht** nötig, diese generischen Kerne als binär zu behaupten.

### 2.2 Abstieg und simultane Punktkerne

**Übernommen und für n=6 eingesetzt:** Der binäre Abstieg aus 13.5 §2, dessen lineare Gleichungen und deren Isomorphie zu H bzw. J in Opus' Gegenlesung Punkte 2–3 hergeleitet wurden.

Zur Übersicht: In der ursprünglichen Basis seien L_t und R_t die binären linken/rechten Pfadabbildungen (mit der üblichen Vertauschung der rechten inneren Richtung). Der H-Raum stammt aus dem binären System für B mit BR_t(x)=η_t(B)L_t(x) auf Ω (ein gemeinsamer Skalar für beide inneren Richtungen) und BR_t(x)=P_tρ_t(B)(x) auf Y. Die Fehlerfreiheit für d=0 liefert die zweite Pfadrichtung. Umgekehrt liefert die erste Richtung den H-Vektor und injektive q-Auswertung die Eindeutigkeit. Dieses Argument hängt nicht an n=4.

Wähle die sechs binären Basisrichtungen B_ν. Die Erweiterung τ=q(y) mit H-wertigen Vektorquadriken Q_ν entspricht dem binären linearen System
```
 Σ_ν η_t(B_ν) Q_ν(L_t(X)) = L_t(X) R_t(X)(y)  (Ω),
 Σ_ν ρ_t(B_ν)(X) Q_ν(P_t) = P_t R_t(X)(y)     (Y).
```
Bei Ω geben die Ausgangsgleichung und die beiden fehlerfreien Brent-Identitäten die drei Koeffizienten s²,st,t²; bei Y geben sie die zwei Koeffizienten der linearen Identität. Die Umkehrung ist die Auswertung bei der generischen inneren Richtung; quadratische Injektivität erzwingt eindeutige Q. Das System ist nach Erweiterung isomorph zu J. Sein binärer Teilraum der Eichungen Q_ν=Xℓ_ν entspricht HP₁; also hat der Quotient bereits über F₂ Dimension eins. Die Wahl eines binären Vertreters außerhalb davon verliert keine Nichtnullbedingung (τ∉HP₁).

**Hergeleitet mit Opus' Reparatur zu den Punktkernen:** Auf Y_P seien K_P die binären Kerne aller simultanen Bedingungen ρ_t(B)(X)=0. Diese liegen nach Skalarerweiterung in H_P⁰ und summieren direkt. Aus der zweiten Identität oben folgt durch Kreuzung mit P
```
 Σ_ν B_ν⊗(P×Q_ν(P)) ∈ K_P⊗F₂³.
```
In einer binären Basis angepasst an die direkten K_P und ein Komplement ist Q_ν an allen Punkten außer dem eigenen P parallel zu diesem Punkt; eine Komplementkoordinate ist an allen sieben Punkten parallel. Das ist diejenige Einschränkung, die der folgende Bildraumtest benutzt. Keine Festigkeit der generischen H_P⁰ und keine Mindestzahl der binären Kerndimensionen wird als Zusatzannahme benötigt.

### 2.3 Augmentierte Rangforderung

**Übernommen** aus m19 §3 und 13.5 §3, mit der Basiswechselkontrolle in Opus' Gegenlesung Punkt 4. Für jede binäre Gerade L mit einer Basis a,b und N=a×b sei Q^η=Ση_ν Q_ν. An einer Ω-Stelle muss polynomial
```
 Q^η(sa+tb)=(sa+tb)(sℓ(a)+tℓ(b)).
```
Die 18 Koszul-Erzeuger und die drei τ-Lifts ergeben, bis auf gemeinsamen Nichtnullfaktor, die Zeile
```
 (N⊗η ; bℓ(a)+bil(Q^η)(b,a)).
```
Die zweite Abbildung ist auf L alternierend, daher skaliert sie bei Basiswechsel wie N. Die 21 Erzeuger bilden den ganzen Syzygienraum; Θ injektiv ⇒ die tatsächlichen Zeilen benötigen Rang 21. Die Prüfzeilen aller möglichen binären η und aller sieben L bilden eine Obermenge der tatsächlich zulässigen Zeilen.

## 3. Neue unabhängige Rechnung: nur Bilder statt Basis-Tupel

**Hergeleitet.** Wir können die binären Vektorquadriken modulo Eichung X·ℓ betrachten. Der Quotient A hat Dimension 18−3=15. Eichung diesmal in Komponente 2 (nicht Komponente 0 wie im alten Programm): Die drei Monome mit Faktor X₂ fehlen. Bezeichne durch ε_P(Q)=P×Q(P) den Parallelitätsfehler. Für jeden P gilt ε_P(Q)∈P^⊥ (Dimension zwei).

Sei W₀ der Raum, in dem alle ε_P null sind, und W_P der Raum, wo nur ε_P nichtnull sein darf. **Nachgerechnet** von allen 2¹⁵=32.768 Quadriken: W₀ hat Dimension eins (zwei Elemente); W_P hat jeweils Dimension drei (acht Elemente), und ε_P liefert W_P/W₀≅P^⊥. Unterschiedliche Punktklassen sind modulo W₀ unabhängig, denn ihre ε-Träger sind disjunkt. Somit zerlegt sich A/W₀ als direkte Summe der sieben Zweiräume. Der Test berechnet die ε-Werte unmittelbar, nicht aus früheren Daten.

Das Bild B_Q der Abbildung η↦Q^η entsteht aus den Teilräumen der sieben W_P und einem möglichen W₀-Anteil. Wir brauchen nur B_Q, nicht die ursprüngliche Zuordnung der sechs Koordinaten und nicht deren Reihenfolge.

**Hergeleitet (Reduktion auf das Bild).** Ist dim B_Q=j≤6, wähle eine geeignete Basis im Parameterraum F₂⁶, sodass die letzten 6−j Quadriken null sind. Das ändert die augmentierte Zeile nur durch eine invertible Transformation der ersten 18 Spalten. Die erlaubten η für jede Gerade zerfallen in die erlaubten j Koordinaten und 6−j frei wählbare Nullkoordinaten. Letztere tragen exakt 3(6−j) zusätzliche Normalendimensionen, weil die sieben Normalen A₀ aufspannen und ihre Naht-/Liftanteile null sind. Folglich
```
Rang des augmentierten Sechsermodells = Rang des Bildmodells + 3(6−j).
```
Für den Widerspruch genügt also Rang(Bildmodell)<3j+3. Das ist der eigentliche neue, vom alten Tupellauf unabhängige endliche Test.

**Hergeleitet (vollständige Bildraumaufzählung):**

- Ist W₀ nicht im Bild, wähle an jedem der sieben Punkte einen Teilraum von P^⊥ mit Dimension 0,1,2. Bei Dimension eins gibt es drei Richtungen, jede mit zwei möglichen Hebungen (Graph in W₀); bei Dimension zwei vier mögliche Graphen. Somit 1,6,4 lokale Möglichkeiten. Die Summe der lokalen Dimensionen ist j. Alle Möglichkeiten werden erfasst; da die Punktfehler disjunkt tragen, existiert keine zusätzliche Mischung zwischen den Punktgruppen.
- Ist W₀ im Bild, ist die Wahl des Graphen irrelevant, da alle Hebungen derselben lokalen Richtung modulo W₀ gleich sind. Es gibt je Punkt 1,3,1 Möglichkeiten; die Summe der lokalen Dimensionen ist j−1.
- Der gemischte Koeffizient des formalen Kreuzkubiks ist genau Σ_P ε_P(Q), weil nur X₀X₁X₂ unter den zehn kubischen Monomen eine ungerade Auswertungssumme über die Fano-Punkte besitzt. Verlangter Rang drei wird für jedes Bild direkt geprüft.

Keine Kollineationsreduktion, keine Stichprobe und keine Auswertung bloß an drei Punkten einer Geraden. Das Programm `image.cpp` vergleicht auf jeder Geraden alle drei formalen Koeffizienten s²,st,t². Für eine Quadrik bestimmt es aus Q(a),Q(b) die beiden möglichen Werte ℓ(a),ℓ(b) durch eine feste nichtnullige Koordinate. Danach ist die Obstruktion ein linearer Neunbitvektor aus den drei Koeffizientenfehlern. Zulässige η entsprechen genau seinem Kern; Gauß-Elimination liefert zugleich eine Basis des Raums der augmentierten Zeilen für diese Gerade. Das ist unabhängig vom früheren JS-Prüfer, der alle Nichtnull-η und sortierte Stützpunktbelegungen verwendete.

## 4. Ergebnis des neuen Tests

**Nachgerechnet.** Vollständige Enumeration von 1.372.947 Bildräumen, davon 1.325.212 mit gemischtem Rang drei. Für die größeren Fälle:

| W₀ im Bild? | j | Bildräume insgesamt | gemischter Rang 3 | maximaler augmentierter Rang |
|---|---:|---:|---:|---:|
| nein | 3 | 8.568 | 4.704 | 8 |
| nein | 4 | 60.816 | 50.736 | 12 |
| nein | 5 | 294.336 | 278.432 | 16 |
| nein | 6 | 994.112 | 978.880 | 20 |
| ja | 4 | 1.071 | 588 | 12 |
| ja | 5 | 3.801 | 3.171 | 16 |
| ja | 6 | 9.198 | 8.701 | 20 |

Die kleineren Bilder haben gemischten Rang <3 und fallen vorher. In jeder verbleibenden Zeile ist der Maximalrang kleiner als 3j+3. Insbesondere ergibt das Auffüllen der Nullkoordinaten (3(6−j)) höchstens 20 im Sechsermodell. Die genauen Histogramsummen liegen in `image.out`; keine Behauptung, dass das Maximalmodell eine Brent-Zerlegung realisiert.

**Hergeleitet.** Damit widerspricht die straffe Lage der Rang-21-Forderung. Abschnitt 1 eliminiert gleichzeitig die ganze positive Defektlage mit dem neuen, seit #1977 gegengelesenen Kopplungspreis. Auf den übernommenen Rahmeneingängen gilt R_F₂(⟨3,2,19⟩)≥94. Die Obergrenze 94 aus B-043 liefert die Gleichheit.

## 5. Prüfstatus und Nutzen

- Die neue Rechnung ist ein unabhängiger Nachbau der endlichen Rangschranke in m19 §1, aber keine unabhängige Fremdmodell-Gegenlesung der gesamten Prosa. Der binäre Abstieg wird aus der für 13.5 bereits gegengelesenen Konstruktion längenunabhängig übernommen; der genaue Anschluss bei n=6 liegt in §2.
- Anders als die frühere Restliste muss jetzt keine der 39 Defekt-eins-Zeilen bearbeitet werden.
- Die Image-Space-Reduktion schließt auch bei beliebig vielen Nullkoordinaten alle Modelle mit Bilddimension ≤6 und den Punktbedingungen aus. Das ist eine wiederverwendbare endliche Aussage, kein allgemeiner Rangabschluss anderer m.
- Für Lean empfehlen sich der allgemeine Kopplungspreis und die d=0-Schranke zuerst. Dann verbleibt der eine straffe Bildraumtest. Die Klassifikation der Bildräume nutzt nur sieben Zweiräume plus eine gemeinsame Gerade und wäre kürzer zu formalisieren als ein langer separates Profilregister.

**Reproduktion:** ZIP mit C++17-Prüfer, Python-Arithmetik, `run.sh` und Referenzdateien. Voller Lauf mit gesetztem PYTHONSAFEPATH=1, Referenzvergleich erfolgreich, Rückgabecode 0; Laufzeit 2,786 Sekunden einschließlich Kompilierung.
