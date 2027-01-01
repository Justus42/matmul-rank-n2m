Außerhalb der Stufen, ungeprüft, kein Status.
(Hinweis des Begleitchats, 01.01.2027: Wörter wie „geprüft“ bezeichnen in diesem Bericht Rechen- oder Kernelprüfungen, keinen Status nach Abschnitt 5.)

# Methodenpilot: Projektive Hermite-Interpolation statt Erweiterungskörper im F₂-Büschel

OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert), 01.01.2027. Nur lesend, keine Repo-Änderung, kein Lean-Lauf. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| J: Rang eines linearen 3-Zeilen-Büschels exakt durch drei F₂-Punkte und höchstens einen ersten Jet | H | beliebige Breite, auch singuläre Büschel |
| J+: Rangtest an 2823 realen τ-Spaltenräumen = alter Test über GF(128); genau 189 normale Räume | N | 14.8, Normalformregister |
| H: polynomialer Mitgliedschaftsraum aus einer einzigen Pivotminor-Wahl und projektiven Hasse-Koeffizienten | H | beliebige Körper, beliebige Grade, unabhängig von Körpergröße |
| H+: alle 1890 realen φ-Räume mit K₀ und K₁, nicht bloß fünf Bahnen; identische Unterräume | N | 14.8, μ-Reparatur |
| Kein neuer Ausschluss oder Rangwert | H | Rechenweg ersetzt; Eingangsvollständigkeit separat |

**Ergebnis [H/N]:** Die Idee aus dem OpenAI-Update bringt einen konkreten, rein binären Ersatz für zwei generische Rang- bzw. Mitgliedschaftsrechnungen. Im ersten Test reichen höchstens drei kleine F₂-Ränge und ein Blockrang (6 Zeilen); im zweiten verschwinden die Auswertungen über GF(512), ohne Mutanten durchzulassen. Es ist eine Vereinfachung des mathematischen/Formalisierungswegs, nicht eine neue Untergrenze.

## 0. Quellen und Reichweite [Ü]

OpenAI/math [a2bbc6fd](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185), Update #12: [BinaryJet.Basic](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/LinearAlgebra/Langlands/BinaryJet/Basic.lean), insbesondere `sym`, `der`, `sym_mul`, `hermite`. Die vorliegende Herleitung benutzt das Prinzip des letzten Lemmas, nicht die archimedischen Abschnitte oder arithmetischen Anwendungen. Gelesen, nicht kompiliert.

N2M [3478d298](https://github.com/Justus42/matmul-rank-n2m/commit/3478d298585b53f9388b9715a6c1394cf87db686): `erkundung/char2-allgemein/chatgpt-f2-14-8-luecke.md`, §§2–3, `normalcheck.py`, `phi.py`, die 1890 φ-Räume aus der bei der Lieferung am 31.12. tatsächlich erzeugten Datei `phi-spaces.txt`. Das mitgelieferte Register ist die unveränderte lokale Ausgabe jener Rechnung (SHA256 b5c8e15b65f51c20ea2762c99ab03b1ab30eec77a696fa2806a1f0a292814e7e); hier nicht die Generierung aller 1890 Räume aus den vorigen Preisbedingungen erneut durchgeführt. `mu.py`, `field.py`, `phi.py`, `sat8.py` aus der eigenen 31.12.-Lieferung als Vergleichsprogramme. Befund unabhängig von einer Behauptung über R₂(14). Keine Übernahme eines beliebigen generischen Ranges aus numerischer Auswertung.

## 1. J – Drei Punkte plus Hasse-Jet [H]

Sei M(s,t)=sP+tQ eine 3×n-Matrix über F₂[s,t]. Gesucht ist der generische Zeilenrang drei. Für n<3 ist er ohnehin unmöglich. Jeder 3-Minor F ist homogen kubisch.

An einem projektiven Punkt v wähle eine lokale affine Koordinate u mit u=0 in v. Wenn die spezialisierte Matrix Rang a hat, bringt eine konstante invertierbare Zeilenoperation 3−a Zeilen zum Verschwinden bei u=0. Jeder 3-Minor der transformierten Matrix ist durch u^(3−a) teilbar, somit auch der ursprüngliche (die Operation multipliziert bei drei Zeilen jeden 3-Minor mit derselben invertierbaren Determinante). Folglich ist an v die Verschwindungsordnung jedes 3-Minors mindestens 3−a.

Setze a_v = Rang M(v), v∈{(1,0),(1,1),(0,1)}.

- Ist eines a_v=3, ist der generische Rang drei.
- Ist Σ(3−a_v)>3, dann hat jeder kubische Minor mehr Nullstellen mit Vielfachheiten als sein Grad und ist null.
- Andernfalls bleiben bei allen a_v≤2 zwingend genau (2,2,2). Jeder Minor ist dann ein Vielfaches von s t(s+t). Der gesamte Rang-drei-Test reduziert sich auf die ersten Hasse-Koeffizienten der Minoren bei genau einem Punkt, z. B. (1,0).

Die Minoren müssen nicht einzeln gebildet werden. Setze
```
T₂ = [ P  0 ]
     [ Q  P ].
```
Dies stellt die Multiplikation mit M(1,u)=P+uQ modulo u² dar. Über F₂[[u]] kann man wegen a₀=2 zwei Einheiten als Pivots abtrennen (Zeilen- und Spaltenoperationen über dem lokalen Ring). Der verbleibende Rest hat eine Zeile und ist durch u teilbar. Modulo u² liefern die beiden Einheitspivots Rang 4. Der Rest liefert Rang 1 genau dann, wenn wenigstens ein 3-Minor nicht durch u² teilbar ist. Also ist der generische Rang drei **genau dann, wenn Rang_F₂ T₂=5**. Dieser Schluss folgt auch direkt aus der Abbildung ker P → coker P, x↦Qx: sie muss nichtnullig sein. Er setzt keinen generischen Punkt über einem großen Körper voraus.

### 1.1 Anwendung [N]

Alle 2823 Unterräume M⊂F₂⁶ der Dimension 1–5 wurden unabhängig wie in der alten Normalcheck-Methode über RREF erzeugt. Die nachstehende Klassenzahl ist nicht die Zahl der fertigen 189 Formen.

| Entscheidung | Rang 3 | Rang <3 |
|---|---:|---:|
| Punktwert | 1787 | 0 |
| Vielfachheitssumme | 0 | 595 |
| erster Jet | 168 | 273 |

Jede Entscheidung mit ursprünglichem GF(128)-Rang abgeglichen. Der übliche Nullfarbenfilter und die reine Hülle führen genau zu den früheren 189 Räumen (Mengenvergleich, nicht bloß Zahl). Punktwerte allein hätten die 168 Jet-positiven Fälle nicht erkannt.

Gegenprobe: diag(s,t,s+t) hat überall nur Rang zwei an den drei F₂-Punkten, aber generischen Rang drei. Die Matrix mit erster Zeile (s,t,0,0), zweiter (0,0,s,t), dritter Null hat ebenfalls überall Rang zwei, generisch aber zwei. Der Jet trennt sie. Erfasst in Gegenprobe 1 und 2 im Prüfer.

## 2. H – Mitgliedschaft in einem beweglichen Polynomraum [H]

Sei K ein beliebiger Körper, P eine Matrix aus r rational unabhängig gewählten Zeilen homogener Formen vom Grad D. (Für die folgenden Identitäten reichen auch unterschiedliche Grade, mit angepasster Summe.) Wähle r Pivotspalten I mit nichtidentisch verschwindendem Minor Δ. Die Zeilen erzeugen über K(t) einen Raum. Gesucht sind die Polynomvektoren w homogen vom Grad d, deren affine Auswertung in diesem rationalen Raum liegt. Für jede Spalte j außerhalb I bilde den (r+1)-Minor F_j aus den r Zeilen von P, der Zusatzzeile w und den Spalten I∪{j}. Seine Koeffizienten hängen **linear** von denen von w ab. Er hat Grad rD+d.

Wegen Δ≠0 gilt w∈span(P) genau dann, wenn alle F_j identisch Null sind: im Bruchkörper entscheidet der Pivotblock die r Koeffizienten eindeutig; die F_j sind genau die durch Δ multiplizierten Restkoordinaten, bis auf Vorzeichen. In der Rückrichtung ist keine Division im ursprünglichen Körper nötig.

Wähle nun paarweise verschiedene projektive Punkte v_i mit lokalen invertierbaren Basen, und n_i≥0, Σ n_i>rD+d. Fordere je F_j die ersten n_i Hasse-Koeffizienten an v_i gleich null. Das ist äquivalent zu F_j≡0 (projektive Hermite-Interpolation; jede Nullstelle kostet ihren Linearfaktor mit Vielfachheit). Man erhält ein lineares System ausschließlich über K, auch wenn K klein ist. Keine gewöhnliche Differentiation mit Division durch Fakultäten. Bei F₂ genügen 0,1,∞ mit entsprechend vergrößerten Vielfachheiten. Bei ∞ sind die Koeffizienten des homogenen Polynoms in umgekehrter Reihenfolge zu lesen. Für Grad 7 nehmen wir (3,3,2), für Grad 6 (3,2,2). Summe jeweils Grad+1.

**Präzisierung:** Das ist kein bloßes Testen, ob w in den punktweisen Spannen P(v) liegt. Das wäre bei einem rangabfallenden P nicht notwendig. Man testet die Minoren (bzw. deren Hasse-Jets), nicht die unsaturierte Bildfaser.

### 2.1 Konkrete 14.8-Rechnung [N]

In der μ-Reparatur hat jeder φ-Schlüsselraum Dimension 4. Die drei Kreuzprodukt-Zeilen bilden P mit r=3, D=2, zwölf Spalten. Gesucht K₀ und K₁; also Grad der vierzeiligen Minoren höchstens 6 bzw. 7. Implementiert wurden die neun pivotgestützten Nebenminoren je Kandidatenraum als binäre lineare Abbildungen. Auswertung der Hasse-Koeffizienten ergibt deren Kern als binäre Basis. Unabhängig dazu die vollständigen Koeffizientensysteme und die ursprüngliche GF(512)-Methode aus `phi.py`: für alle 1890 Räume und beide Grade **exakt dieselben Unterräume** (beidseitige Rang-/Enthaltenseinsprüfung). Verteilung der alten Größen (dim K₀, dim K₁, erlaubte Rang-eins-Richtungen):
- (0,1,1): 1512;
- (0,2,2): 378.

Dritter Gegencheck: t² hat gewöhnliche Ableitung null in Charakteristik zwei, aber nicht verschwindenden Hasse-Koeffizienten; deshalb darf man die zweite Ordnung nicht mit gewöhnlichen Ableitungen modellieren. Zusätzlich vollständige Rangprüfung des Hermite-Koeffizientenoperators für alle Grade 0–12.

**Was der Pilot wirklich spart [H]:** Im τ-Test keine F128-Implementierung, kein Irreduzibilitätstest, keine Auswertungsinjektion längerer Polynomgrade, keine Matrixrechnung über einer Erweiterung. Im K₀/K₁-Test dasselbe für F512. Die Lean-Beweisgrenze ist jetzt ein projektives Lemma + eine elementare Minor-/Pivotidentität + binäre Rangzertifikate. Es wäre nicht seriös, die gesamte alte Beweisarchitektur als ersetzt zu melden. Die Python-Laufzeit kann bei einem naiven Jet-Algorithmus höher sein als bei einer optimierten Erweiterungskörperrechnung; die Einsparung ist formaler Infrastrukturaufwand, nicht ein nachgewiesener CPU-Faktor.

## 3. Was sich ergibt [V]

1. J mit zwei Hasse-Jets verallgemeinert auf höhere Rangziele: für k-Minoren eines Grad-D-Büschels ist der Gesamtgrad kD; lokale Smith-Exponenten geben die kleinste Minorenvielfachheit. Eine Horner-/Toeplitz-Formalisierung könnte viele Spezialfarbenprüfungen in der 14.7/14.8-Kette bündeln. Hier nur J vollständig ausgearbeitet.
2. H bietet sich auch für CA-Matrixfamilien und Tangenten-/Restfaktorpolynome in einer projektiven Linie an. Ein konkreter weiterer Profilgewinn muss separat gezeigt werden; für multivariate Familien genügt H nicht unmittelbar.
3. In Lean zunächst die vorhandene BinaryJet-Aussage mechanisch auf ein Polynomrepräsentationsmodell der 14.8-Kette anwenden. Die hier gelieferten F₂-Rangmatrizen sind klein und ohne Erweiterungskörper auswertbar. Kein Lean-Lauf, keine unabhängige Gegenlese dieser Lieferung. Keine neue Gesamtbehauptung für die 70.

## Prüfer [N]

ZIP enthält `check.py`, das 31.12.-Vergleichsmaterial und das tatsächliche Eingaberegister. `PYTHONSAFEPATH=1 sh run.sh` prüft SHA256SUMS, erzeugt die Ausgabe neu und vergleicht byteweise mit `check.ref`. Die beiden importierten älteren Skripte werden nur für ihre benannten Hilfsfunktionen benutzt. Die Rechnung ist lokal, ohne Repo-Zugriff.
