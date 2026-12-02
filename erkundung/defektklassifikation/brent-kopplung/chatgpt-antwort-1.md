6m 12s nachgedacht

Geminis Audit ist ein deutlicher Fortschritt. Besonders erfreulich ist, dass es nicht nur E2 unabhängig nachgerechnet hat, sondern die Methode auf positive Defekte erweitert und eine neue, charakteristikfreie Dimensionsschranke gefunden hat.

Ich würde allerdings drei Dinge voneinander trennen:

* Die Bestätigung von E2 und die Reduktion seiner Voraussetzungen.

* Die neuen Ausschlusssätze für .

* Den weiterhin offenen Angriff auf Charakteristik 2.

Der dritte Punkt enthält interessante Ideen, aber auch Stellen, deren Begründung im Dokument noch nicht vollständig ausgeführt ist.

### 1\. Die numerische Bilanz stimmt

Ich habe die vorhandene Python-Enumeration erneut ausgeführt und Geminis neue Filter auf beide Formate angewandt.

Für Charakteristik ungleich 2 ergibt sich tatsächlich:

| Filterstufe, jeweils         | m=12, r=59 | m=13, r=64 |
| ---------------------------- | ---------- | ---------- |
| Ursprüngliche Klassifikation | 22         | 32         |
| Nach Büschel-Hilfssatz       | 18         | 27         |
| Nach E2                      | 17         | 27         |
| Nach Geminis Defekt-E2       | 16         | 27         |

Für werden damit zusätzlich die beiden Kerntupel

(0,0,1,1,4,0)

und

(1,0,1,0,4,1)

ausgeschlossen, jeweils in der Reihenfolge .

Bei bleibt die Anzahl unverändert. Die Rechnung bestätigt also Geminis Bilanz; sie ist noch keine unabhängige Verifikation sämtlicher neuer mathematischer Filter.

### 2\. Geminis offener Lean-Signaturen-Check ist erledigt

Ich habe die vier betreffenden Sätze direkt im Repository überprüft.

| Lean-Satz | Tatsächliche Voraussetzungen |
| --------- | ---------------------------- |
| Fam3.k1   | SC                           |
| Fam3.k2   | SC, FE, Modulstruktur        |
| R328.d1   | SC                           |
| R328.d2   | SC                           |

Keiner dieser Sätze verlangt SN2 oder FB.

Geminis Analyse der Minimalvoraussetzungen ist somit auch hinsichtlich der tatsächlichen Lean-Signaturen korrekt.

Insbesondere würde ich E2 in seiner allgemeineren Form festhalten:

\\boxed{
\\begin{gathered}
(\\mathrm{SC}),\\quad d=0,\\quad D=0,\\\\
\\operatorname{char}K\\neq2
\\\\\[2pt\]
\\Longrightarrow
6\\dim D_N\\leq\\dim(JP_1).
\\end{gathered}}

Die rechte Seite ist exakt

\\dim(JP_1)=r-3m-g.

Diese Version ist allgemeiner und präziser als meine ursprüngliche Formulierung.

### 3\. Geminis Defekt-E2 halte ich für tragfähig

Insbesondere habe ich das entscheidende symmetrische Zeilenlemma aus Abschnitt 4.3 nachgerechnet.

Sei

R=\\ker(\\mu_1|_{H_0^{\\mathrm{err}}}),
\\qquad \\dim R\\leq1.

Angenommen, eine nichtverschwindende symmetrische Koeffizientenmatrix besitzt sämtliche Zeilen in .

Dann existiert im eindimensionalen Fall ein Erzeuger

(v_0,v_1,v_2)\\in R

und Skalare mit

h_{ij}=\\lambda_i v_j.

Wegen der Symmetrie gilt

\\lambda_i v_j=\\lambda_j v_i.

Wählt man einen Index mit , folgt daraus, dass sämtliche skalare Vielfache eines einzigen Nichtnullvektors sind.

Die Syzygienbedingung ergibt dann

(\\lambda_0+\\lambda_1a_1+\\lambda_2a_2)v=0.

Das widerspricht T15.

Damit funktioniert genau der von Gemini vorgeschlagene Übergang:

\\dim\\ker\\mu_2\\leq1

und folglich bei

6\\dim H_0^{\\mathrm{err}}
\\leq\\dim(JP_1)+1
=r-3m.

Auch die anschließende Fallunterscheidung beziehungsweise erscheint mir mathematisch tragfähig.

Status: unabhängig in Prosa nachgerechnet, noch nicht Lean-formalisiert.

### 4\. Die Δ-Schranke ist für mich das wertvollste neue Ergebnis

Gemini zeigt:

\\boxed{
\\dim\\bigl(J|_\\Omega+\\pi(J)|_\\Omega\\bigr)
\\leq r-4m.
}

Anders als E2 gilt diese Schranke auch in Charakteristik 2. Sie setzt nicht bei der quadratischen Relation an, sondern kontrolliert die gesamte Einschränkung der zweiten Eingabefaktoren auf die Rang-zwei-Stellen.

Die konkrete Rechnung lautet:

| Größe bei                     | m=12 | m=13 |
| ----------------------------- | ---- | ---- |
|                               | 23   | 25   |
|                               | 12   | 13   |
|                               | 11   | 12   |
|                               | 13   | 14   |
| Maximaler Rang von            | 11   | 12   |
| Erzwungene Mindestkodimension | 2    | 2    |

Ich sehe hier sogar eine weitere Vereinfachung der Voraussetzungen: Sobald und direkt vorausgesetzt werden, benötigt die Δ-Herleitung meines Erachtens auch FE nicht mehr.

Denn die Modulstruktur von , die Trägerinklusion von und

K''=K'\\oplus Z

liefern bereits die benötigte Modulstruktur von . Aus folgt unmittelbar die Injektivität der Einschränkung von auf .

FE wird benötigt, um unter anderen Voraussetzungen herzuleiten, aber nicht unbedingt für das anschließende Δ-Argument.

### 5\. Ein Präzisierungsbedarf in Geminis Charakteristik-2-Beweis

In Abschnitt 3.2, Punkt 3, steht die behauptete Injektivität von

v(j)=\\pi(j)-b_0j

auf , wobei .

Hier würde ich genauer unterscheiden.

In Charakteristik 2 gilt für :

v(h)|_\\Omega=0,
\\qquad
v(h)|_Y=\\beta(h|_Y).

Für

j=h_0+a_1h_1+a_2h_2

folgt aus Geminis Formeln:

v(j)|_\\Omega=c_1h_1+c_2h_2.

Wegen der Injektivität von auf dem Koszul-Unterraum erzwingt zunächst

h_1=h_2=0.

Es bleibt aber die Bedingung

\\beta(h_0|_Y)=0.

Damit erhält man exakt

\\boxed{
\\ker(v|_{HP_1})
=
\\{h\\in H:\\beta(h|_Y)=0\\}.
}

Die Injektivität von folgt also insbesondere bei injektivem . Ohne diese Voraussetzung müsste sie zusätzlich begründet werden.

Das beschädigt allerdings nicht die wichtige Dimensionsschranke

\\dim(K'|_\\Omega)\\geq3n.

Diese folgt unmittelbar aus den sechs -Familien und der Injektivität der Koszul-Abbildung.

Ich würde deshalb Geminis Fallunterscheidung etwas anders organisieren:

* Fall A: . Dann existiert das Funktional , und der 15-Funktionen-Ansatz steht zur Verfügung – auch wenn nicht injektiv sein sollte.

* Fall B: . Dann muss einen nichttrivialen Kern besitzen.

Das ist eine kleine, aber für die weitere Beweisführung nützliche Präzisierung. Einen Fehler im eigentlichen Satz E2 habe ich dabei nicht gefunden.

### 6\. Ein weiterer Ansatz über die ursprüngliche Tensorstruktur

Geminis Δ-Schranke hat noch eine interessante Konsequenz, wenn man sie nicht als Aussage über Koordinatenräume, sondern direkt über die Faktoren der Tensorzerlegung interpretiert.

Neue Herleitung: Bezeichne mit

B_\\Omega=\\operatorname{span}\\{\\beta_t:t\\in\\Omega\\}

den Raum der zweiten Eingabeformen, die zu Rang-zwei-Formen gehören.

Durch Transposition der Koeffizientenmatrix folgt

\\dim B_\\Omega
=
\\dim(J|_\\Omega+\\pi(J)|_\\Omega).

Damit lautet Geminis Ergebnis intrinsisch:

\\boxed{\\dim B_\\Omega\\leq m-1}

für und .

Zugleich gilt in diesem Regime

\\sum_{t=1}^r\\operatorname{rk}(\\alpha_t)
=|Y|+2|\\Omega|
=6m.

Hier wird eine natürliche Matrixabflachung des Matrixmultiplikationstensors exakt ausgeschöpft.

Die Abflachung besitzt Rang . Jeder Summand trägt höchstens den Rang seiner -Koeffizientenmatrix bei. Wegen der Gleichheit müssen die von den einzelnen Summanden beigetragenen Bildräume direkt summieren.

Für folgt daraus insbesondere, wenn die Koeffizientenmatrizen der drei Faktoren bezeichnen,

B_tC_t^{\\mathsf T}A_t=I_2.

Somit gilt zwingend:

\\operatorname{rk}(B_t)=2,
\\qquad
\\operatorname{rk}(C_t)\\geq2.

Darüber hinaus liegen sämtliche zweidimensionalen Bildräume der Rang-zwei-Summanden in

K^3\\otimes B_\\Omega.

Da sie direkt summieren, folgt

2|\\Omega|\\leq3\\dim B_\\Omega.

Zusammen mit der Δ-Schranke erhalten wir charakteristikfrei:

\\boxed{
\\left\\lceil\\frac{2(m+1)}3\\right\\rceil
\\leq\\dim B_\\Omega\\leq m-1.
}

| Format     | Untergrenze | Obergrenze |
| ---------- | ----------- | ---------- |
| m=12, r=59 | 9           | 11         |
| m=13, r=64 | 10          | 12         |

Das ist noch kein Widerspruch. Es eröffnet aber einen Zugang über die gemeinsame Struktur aller drei Tensorfaktoren, statt ausschließlich über die Polynomfiltrierung von .

Status: neue Prosaherleitung, noch nicht unabhängig geprüft. Insbesondere wäre zu untersuchen, ob die zusätzlichen Orthogonalitätsbedingungen zwischen den verschiedenen Summanden die Untergrenze weiter verschärfen.

### 7\. Meine Priorisierung nach Geminis Audit

| Forschungsstrang                             | Priorität                |
| -------------------------------------------- | ------------------------ |
| E2 und N1–N3 in Lean absichern               | Sehr hoch                |
| Defekt-E0 und Defekt-E2 für                  | Hoch                     |
| Charakteristikfreie Δ-Schranke               | Sehr hoch                |
| Charakteristik 2, minimale Testinstanz       | Interessant              |
| Weitere rein numerische Defektklassifikation | Gering                   |
| Höhergradige Fortsetzung von E2              | Derzeit geringe Aussicht |
| Gleichheitsfall der Tensorabflachung         | Neue Forschungsrichtung  |

Ich würde Claude inzwischen nicht mehr nur E2 zur Prüfung geben, sondern E2, Defekt-E2 und die Δ-Schranke als drei eigenständige strukturelle Ergebnisse.

Geminis Arbeit hat die ursprüngliche Untersuchung deutlich weitergebracht. Der größte Wert liegt mittlerweile weniger darin, dass bei zwei weitere Restfälle wegfallen, sondern darin, dass wir zunehmend allgemeine Werkzeuge erhalten, die auch bei anderen Formaten einsetzbar sind.

Prüfstatus: Die Repository-Signaturen wurden überprüft und die Enumeration wurde erneut ausgeführt. Meine mathematischen Ergänzungen sind Prosaherleitungen, keine neuen Lean-Beweise. Charakteristik 2 bleibt offen; ein vollständiger Rangschluss für 60 oder 65 ist weiterhin nicht erreicht.
