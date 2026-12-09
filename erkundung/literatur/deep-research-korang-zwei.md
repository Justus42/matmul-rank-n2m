# Literaturbericht: Spektrale Klassen, Kronecker–Weierstraß-Rang und gesättigte Klassen bei \(\langle 3,2,m\rangle\)

## Ergebnis in Kürze

Die Literatur enthält ein **sehr nahes Modell für „Kosten einer Eigenwertklasse“ bei Zwei-Scheiben-Tensoren**, aber nicht in der Form, die für die geschilderte Größe
\[
\delta_\beta
=9-\dim \pi(M(\beta)V)
\]
unmittelbar benötigt würde. Bei Grigoriev sowie Sumi–Miyazaki–Sakata wird der Rang eines Matrixpencils über seine Kronecker–Weierstraß-Daten kontrolliert. Für einen festen Eigenwert \(\beta\) entsteht ein zusätzlicher Rangbeitrag, wenn dort **mehrere nichttriviale Jordan-Ketten** auftreten. Entscheidend ist dabei die Zahl der Jordanblöcke von Größe mindestens \(2\), nicht die geometrische Vielfachheit \(\dim\ker M(\beta)\) an sich. Noch wichtiger: In der globalen Rangformel ist der spektrale Zusatzterm im regulären quadratischen Fall typischerweise ein **Maximum über die Eigenwerte**, nicht die Summe der Beiträge aller Eigenwerte. Damit erhält man aus dieser Theorie nicht automatisch eine additive Abschätzung \(\sum_\beta c\,\delta_\beta\). citeturn568448search3turn818165view0

Für die spezielle „gesättigte“ Identität
\[
u\otimes\chi
 =\sum_s P_s(u)\ell_s(\chi)\Gamma_s,
\qquad
\{P_s\otimes\ell_s\}_{s=1}^{3\delta}
\text{ Basis von }(\mathbb F^3)^*\otimes H_\beta^*,
\]
gibt es zudem eine elementare Obstruktion gegen den erhofften Schluss: **Diese Bedingungen allein schließen \(\delta\ge2\) überhaupt nicht aus.** Für jedes \(\delta\) und über jedem Körper, also auch über \(\mathbb F_2\), liefert eine gewöhnliche Produktbasis von \((\mathbb F^3)^*\otimes H^*\) genau eine solche Identität. Der Ausschluss von \(\delta\ge2\) muss daher zusätzliche Information aus dem zugrunde liegenden Matrixmultiplikationsalgorithmus benutzen — etwa weitere Rang-eins-Bedingungen an den \(\Gamma_s\), Beziehungen zwischen verschiedenen Klassen, oder eine Verbindung zwischen \(\delta_\beta\) und der Länge von Jordan-Ketten. Das ist eine eigene Beobachtung, keine Aussage aus der zitierten Literatur.

Die 2026 genannten Arbeiten existieren tatsächlich. Yang, arXiv:2609.14393, und Tsyganov–Parkina–Samsonov–Rakhuba, arXiv:2609.22054, beweisen neue untere Schranken für \(\langle 3,2,m\rangle\) über **beliebigen Körpern**; Shitov gibt 2026 einen Preprint zur exakten Rangformel für \(\langle2,2,m\rangle\). Keiner dieser drei Beweise gruppiert jedoch die Summanden in Eigenwertklassen eines Pencils und „berechnet“ pro Klasse einen projizierten Korang. Bei Tsyganov et al. tritt ein gemeinsamer Eigenvektor zweier kommutierender Operatoren im Gleichheitsfall auf; das ist der nächstliegende spektrale Mechanismus, aber strukturell deutlich anders. citeturn818165view3turn818165view4turn818165view5

## Kronecker–Weierstraß-Theorie und Rang von Paaren bilinearer Formen

Der klassische Ausgangspunkt ist Joseph JáJá, **“Optimal Evaluation of Pairs of Bilinear Forms”**, *SIAM Journal on Computing* **8**(3) (1979), 443–462, DOI 10.1137/0208037. JáJá behandelt \(p\times q\times2\)-Tensoren mittels Kroneckers Theorie der Matrixpencils und bestimmt die bilineare Komplexität vollständig, wenn der Grundkörper die Nullstellen des zugehörigen Polynoms enthält. Die Arbeit betont ausdrücklich die Abhängigkeit vom Körper: ein bestimmtes Paar \(3\times3\)-Formen hat Rang \(3\) über \(\mathbb Z_7\), aber Rang \(4\) über \(\mathbb Z_5\) und \(\mathbb Z_{11}\). Damit ist gerade für Charakteristik \(2\) Vorsicht geboten. citeturn568448search0

Die exakten Satznummern in JáJás Originalartikel konnte ich aus einer frei zugänglichen Originalfassung **nicht direkt verifizieren**. Die spätere Arbeit von Sumi–Miyazaki–Sakata verweist auf JáJá u.a. als “[6, Theorem 2.1]”, “[6, Theorem 3.3]” und “[6, Theorem 3.6]”; ohne Sicht auf das Original sollte man diese Nummern aber nicht als eigenständig überprüft zitieren. Die bibliographischen Daten des SIAM-Artikels selbst sind verifiziert. citeturn568448search0turn568448search2

Besonders präzise ist D. Yu. Grigoriev, **“Some new bounds on tensor rank”**, LOMI Preprint E-2-78 (1978), 12 Seiten. Grigorievs Publikationsverzeichnis bestätigt Titel, Preprintnummer und Jahr. In **Theorem I** betrachtet er über einem **algebraisch abgeschlossenen Körper** ein Paar \((A,B)\) in Kronecker–Weierstraß-Normalform. Sind die singulären \(L\)-Blöcke von Größen \(\alpha_i\times(\alpha_i+1)\), die transponierten Blöcke von Größen \((b_j+1)\times b_j\), ist der reguläre quadratische Teil insgesamt von Größe \(p\), und bezeichnet \(d_\lambda\) für jeden Eigenwert \(\lambda\), einschließlich \(\infty\), die Zahl der regulären Jordanblöcke zu \(\lambda\) mit Größe mindestens \(2\), so ist mit
\[
d=\max_\lambda d_\lambda
\]
der Tensorrang
\[
R(A,B)=
\sum_i(\alpha_i+1)
+\sum_j(b_j+1)
+p+d.
\]
Das ist konzeptionell sehr nah an einer „Kostenrechnung nach Eigenwerten“, aber der Zusatz ist \(\max_\lambda d_\lambda\), nicht \(\sum_\lambda d_\lambda\). citeturn568448search3

Für Ihre Anwendung ist die Unterscheidung der Vielfachheiten zentral. Ist \(L(x)\) ein regulärer Pencil bzw. eine starke Linearisierung eines regulären Matrixpolynoms, dann ist die **geometrische Vielfachheit** eines Eigenwerts die Zahl aller Jordanblöcke zu diesem Eigenwert; die **algebraische Vielfachheit** ist die Summe ihrer Größen. Grigorievs \(d_\lambda\) zählt dagegen nur diejenigen Blöcke, deren Größe mindestens \(2\) ist. Ein Eigenwert kann daher große geometrische Vielfachheit besitzen, aber bei vollständiger Semisimplizität \(d_\lambda=0\) haben. Umgekehrt erzeugen viele nichttriviale Jordan-Ketten bei demselben Eigenwert einen Rangaufschlag. Dieser Aufschlag misst also eher **Nicht-Semisimplizität bzw. Anzahl verlängerbarer Ketten** als geometrische Vielfachheit. citeturn568448search3turn818165view0

Die modernste direkte Ausarbeitung ist Toshio Sumi, Mitsuhiro Miyazaki und Toshio Sakata, **“Rank of 3-tensors with 2 slices and Kronecker canonical forms”**, *Linear Algebra and its Applications* **431** (2009), 1858–1868, DOI 10.1016/j.laa.2009.06.023; arXiv:0808.1167. Die Autoren formulieren die vollständige Behandlung im Hauptteil für \(\mathbb R\) und \(\mathbb C\), leiten aber einzelne Unter- und Oberschranken für allgemeinere Körper \(K\) her. citeturn592938search17turn818165view0

Für einen quadratischen regulären Pencil \((E_n;A)\) ist **Theorem 3.5** besonders nützlich. Sind \(p_i(A)\) die Invariantenteiler und ist \(k\) die Zahl derjenigen \(p_i(A)\), die sich über \(K\) **nicht als Produkt verschiedener linearer Faktoren** zerlegen, so beweisen Sumi–Miyazaki–Sakata die untere Schranke
\[
R_K(E_n;A)\ge n+k.
\]
Für diese untere Schranke ist keine Kardinalitätsannahme an \(K\) nötig. Die passende obere Schranke in **Theorem 3.3** benötigt dagegen \(|K|\ge\deg p_1(A)\). Gerade diese Asymmetrie ist für kleine Körper relevant. citeturn818165view0

**Proposition 3.4** zeigt ausdrücklich, dass die Körpergrößenbedingung nicht kosmetisch ist: über \(GF(2)\) wird ein \(3\times3\)-Beispiel angegeben, bei dem \(R_{GF(2)}(E_3;A)\ge5\), während die groß-körperige Diagonalisierungsargumentation einen kleineren Wert erwarten ließe. Damit ist es nicht zulässig, die eleganten \(\mathbb C/\mathbb R\)-Formeln einfach auf Charakteristik \(2\), insbesondere auf \(\mathbb F_2\), zu übertragen. citeturn568448search2turn818165view0

Über \(\mathbb R\) bzw. \(\mathbb C\) gibt **Theorem 3.6** eine besonders transparente Formel. Bezeichnet \(\alpha_F(A,x)\) die Zahl der Jordanblöcke zu \(x\) von Größe mindestens \(2\) — im reellen Fall mit entsprechender Behandlung komplex konjugierter Blöcke —, dann
\[
R_F(E_n;A)=n+\max_x\alpha_F(A,x).
\]
Zugleich genügen genau so viele Rang-eins-Korrekturen, um den Pencil zu diagonalisieren. Das bestätigt präzise: Die „teure“ Eigenwertklasse ist diejenige mit den meisten nichttrivialen Jordan-Ketten; verschiedene Eigenwerte werden in dieser Formel gerade **nicht additiv belastet**. citeturn818165view0

Noch näher an einer lokalen Klassenabschätzung ist **Theorem 2.14** derselben Arbeit: Sind am selben Eigenwert \(x\) insgesamt \(\ell\) reguläre Jordanblöcke
\[
(E_{n_j};\,xE_{n_j}+J_{n_j})
\]
vorhanden, mit \(n_j\ge2\), und kommt daneben ein weiterer beliebiger Teil der Dimension \(n'\) hinzu, so ergibt sich eine untere Schranke vom Typ
\[
R\ge\sum_j n_j+n'+\ell.
\]
Die \(\ell\) nichttrivialen Ketten am festen Eigenwert kosten also tatsächlich mindestens \(\ell\) zusätzliche Rang-eins-Terme. **Theorem 3.8** setzt dies zur vollständigen Kronecker-Formel über \(\mathbb R,\mathbb C\) zusammen. citeturn818165view0

Das ist vermutlich das stärkste Literaturmodell für Ihre Situation. Um daraus aber etwa „eine gesättigte Klasse mit \(\delta_\beta\ge2\) kostet mindestens \(3\delta_\beta+c\)“ zu gewinnen, müsste man zunächst aus Ihren algorithmischen Gleichungen zeigen, dass \(\delta_\beta\) mindestens so viele **nichttriviale Jordan-Ketten** des companion pencils erzwingt. Genau diese Brücke ist in der gefundenen Literatur nicht vorhanden. Ihr
\[
\delta_\beta=9-\dim\pi(M(\beta)V)
\]
ist ein **projizierter Bildkorang**. Er ist weder der gewöhnliche Korang von \(M(\beta)\) noch automatisch \(\dim\ker M(\beta)\), und schon gar nicht automatisch die Zahl von Jordanblöcken der Länge mindestens \(2\). Die Kronecker–Weierstraß-Sätze können erst nach einem zusätzlichen Lemma dieser Art greifen.

Eine zweite Warnung ist die fehlende Additivität. Sumi–Miyazaki–Sakata weisen ausdrücklich darauf hin, dass der Rang einer Kronecker-Normalform im Allgemeinen **nicht die Summe der Ränge ihrer direkten Summanden** ist; die Invariantenteiler koppeln die Blöcke. Deshalb ist selbst eine lokale Abschätzung pro \(\beta\) nicht ohne Weiteres summierbar. citeturn818165view0

## Quadratische Matrixpolynome und companion linearizations

Für das Polynom
\[
M(x)=x^2I+xT+N
\]
ist die Standardliteratur zu Matrixpolynomen spektral sehr gut entwickelt, liefert aber nahezu keine bilinearen Ranguntergrenzen. Die zentrale Referenz ist D. Steven Mackey, Niloufer Mackey, Christian Mehl und Volker Mehrmann, **“Vector Spaces of Linearizations for Matrix Polynomials”**, *SIAM Journal on Matrix Analysis and Applications* **28** (2006), 971–1004, DOI 10.1137/050628350. citeturn266807search18turn266807search12

In **Theorem 4.3** (“Strong Linearization Theorem”) zeigen Mackey et al. für ein reguläres Matrixpolynom \(P\) und einen Pencil aus ihrem Raum \(\mathbb L_1(P)\), dass die relevanten Regularitäts- und Linearisierungseigenschaften äquivalent sind; die resultierende Linearisierung ist stark und erhält damit auch die Eigenstruktur bei \(0\) und \(\infty\) in der dafür vorgesehenen Weise. **Theorem 4.7** zeigt, dass für reguläres \(P\) fast jeder Pencil in \(\mathbb L_1(P)\) eine Linearisierung ist. citeturn266807search5turn818165view2

Besonders bekannt ist **Theorem 6.7**, das “Eigenvalue Exclusion Theorem”. Für einen Pencil im Doppel-Ansatzraum \(\mathbb{DL}(P)\), dessen Ansatzvektor \(v\) ein skalares \(v\)-Polynom bestimmt, ist der Pencil genau dann eine Linearisierung, wenn keine Nullstelle dieses skalaren Polynoms ein Eigenwert von \(P\) ist, mit der entsprechenden Behandlung von \(\infty\). Das ist ein präziser Mechanismus, der Eigenwertklassen des Matrixpolynoms an Eigenschaften einer Linearisierung bindet. Er enthält jedoch **keine Aussage über Tensor- oder bilinearen Rang**. citeturn266807search5turn266807search47

Für Ihre Begriffe ist außerdem wichtig: Bei einem regulären quadratischen Matrixpolynom ist
\[
m_\beta=\dim\ker M(\beta)
\]
die **geometrische Vielfachheit** von \(\beta\), sofern \(\beta\) im betrachteten Körper liegt. Die algebraische Vielfachheit ist die Nullstellenordnung von \(\det M(x)\), äquivalent zur Summe der Längen der zugehörigen Jordan-Ketten einer starken Linearisierung. Eine companion linearization erlaubt daher, Ihre \(m_\beta\) in die übliche Pencil-Sprache zu übersetzen; sie übersetzt jedoch den projizierten Korang \(\delta_\beta\) nicht in einen Standard-Kronecker-Invarianten. Die Literatur über linearisierte quadratische Eigenwertprobleme behandelt gewöhnliche Eigenstruktur, elementare Divisoren und Minimalindizes, nicht Größen der Form \(\operatorname{codim}\pi(M(\beta)V)\). citeturn266807search12turn266807search21

Yuji Nakatsukasa, Vanni Noferini und Alex Townsend, **“Vector spaces of linearizations for matrix polynomials: a bivariate polynomial approach”**, arXiv:1610.01859, entwickeln diese Theorie über eine bivariate/Bezoutsche Sicht weiter und geben insbesondere neue Beweise des Eigenvalue-Exclusion-Prinzips. Auch diese Richtung ist vor allem eine Theorie der spektralen Äquivalenz und nicht der bilinearen Komplexität. citeturn266807academia52

Meine Suche hat **keine veröffentlichte Aussage gefunden**, die für einen quadratischen Matrixpencil jedem Eigenwert \(\beta\) einen Tensor-Rangpreis proportional zu einem *projizierten* Korang
\[
\operatorname{codim}\pi(M(\beta)V)
\]
zuweist. Ebenso habe ich keine Standardaussage gefunden, die aus einer Gleichheit
\[
m_\beta=3\delta_\beta
\]
eine spezielle Jordanstruktur oder einen Widerspruch für \(\delta_\beta\ge2\) folgert. Hier scheint Ihre Struktur tatsächlich spezieller zu sein als die übliche QEP-/Linearization-Theorie.

Ein möglicher Weg, diese Literatur dennoch produktiv zu nutzen, wäre folgender. Man müsste aus den algorithmischen Identitäten zunächst beweisen, dass ein \(\delta_\beta\)-dimensionaler Verlust nach \(\pi\) entweder mindestens \(\delta_\beta\) voneinander unabhängige Jordan-Ketten der Länge \(\ge2\) im \(\beta\)-Primärteil erzwingt oder einen entsprechend großen nichtquadratfreien Invariantenteiler. Dann könnten Sumi–Miyazaki–Sakata, Theorem 2.14 bzw. 3.5, eine zusätzliche Rangkostenabschätzung liefern. Ohne ein solches Bindeglied bleibt die companion linearization nur eine Übersetzung des Problems, nicht dessen Lösung.

## Optimale kleine Zerlegungen, Isotropie und die gesättigte Basis

Für die Klassifikation optimaler bilinearer Algorithmen ist Hans F. de Groote grundlegend. Teil I ist **Hans F. de Groote, “On varieties of optimal algorithms for the computation of bilinear mappings. I. The isotropy group of a bilinear mapping”**, *Theoretical Computer Science* **7** (1978), 1–24, DOI 10.1016/0304-3975(78)90038-5. De Groote entwickelt dort die Isotropiegruppe einer bilinearen Abbildung und ihre Wirkung auf die Varietät optimaler Algorithmen. citeturn568448search7turn818165view1

**Theorem 2.7** ist für Ihre Rank-one-Geometrie potentiell relevant: Eine treue lineare Abbildung zwischen Tensorprodukten, die die Segre-Mannigfaltigkeit in die Segre-Mannigfaltigkeit schickt, ist — bis auf eine Permutation kompatibler Faktoren — ein Tensorprodukt linearer Monomorphismen. Informell: Ein linearer Operator, der *alle* zerlegbaren Tensoren strukturerhaltend abbildet, ist äußerst rigide. Das ist viel stärker als die Annahme, dass nur endlich viele \(3\delta\) Basisvektoren \(P_s\otimes\ell_s\) zerlegbar sind. citeturn818165view1

In **Theorem 3.1** beschreibt de Groote die Isotropiegruppe der Multiplikation einer endlichdimensionalen Algebra in Termen von Einheiten und Automorphismen; **Theorem 3.3** spezialisiert dies auf endlichdimensionale zentrale einfache Algebren und führt zu den bekannten „sandwiching“-Transformationen. Diese Resultate erklären die starke Starrheit von Matrixmultiplikationstensoren unter Rank-one-erhaltenden Symmetrien. citeturn818165view1

Teil II ist **Hans F. de Groote, “On varieties of optimal algorithms for the computation of bilinear mappings. II. Optimal algorithms for \(2\times2\)-matrix multiplication”**, *Theoretical Computer Science* **7** (1978), 127–148, DOI 10.1016/0304-3975(78)90045-2. Dort wird Strassens \(2\times2\)-Algorithmus in dem präzisen Sinn „wesentlich eindeutig“, dass optimale Algorithmen durch die natürlichen Transformationen der Isotropiegruppe miteinander verbunden sind. Den **genauen Satzindex dieses Eindeutigkeitssatzes konnte ich in einer Originalfassung nicht zuverlässig verifizieren**; ich gebe deshalb bewusst keine Satznummer an. Die Aussage selbst und die bibliographischen Daten sind gut belegt. citeturn568448search7

Für rechteckige Matrixmultiplikation ist ferner V. P. Burichenkos Arbeit **“The isotropy group of the matrix multiplication tensor”**, *Proceedings of the Institute of Mathematics of the National Academy of Sciences of Belarus* **24**(2) (2016), 106–118, einschlägig. Sie beschreibt die natürlichen Automorphismen rechteckiger Matrixmultiplikationstensoren. Das hilft bei der Frage, wann zwei optimale Algorithmen nur durch Basiswechsel, Faktorpermutationen und Sandwich-Operationen verschieden sind; es liefert aber keine Klassifikation aller optimalen Zerlegungen von \(F^3\otimes F^2\) der von Ihnen beschriebenen Art. Die Arbeit wird auch in Burichenkos späteren Matrixmultiplikationsarbeiten als Isotropiereferenz verwendet. citeturn266807search37

Ich habe **keinen verifizierten Satz** von de Groote oder Burichenko gefunden, der besagt, dass eine minimale \(3\delta\)-Term-Zerlegung der Identität auf \(F^3\otimes H\) für \(\delta\ge2\) aus Punkten einer festen Kurve stammen muss, oder dass in Charakteristik \(2\) zwangsläufig Frobenius-Bedingungen auftreten. Für \(\delta=1\) kann die projektive Geometrie dreier linear unabhängiger Punkte tatsächlich rigide aussehen; bei \(\delta\ge2\) ist die bloße Produktbasisbedingung wesentlich weniger rigide.

Hier liegt ein wichtiger, **eigenständig überprüfbarer Punkt**. Schreibe invariant \(A=F^3\) und sei \(\dim H=\delta\). Wähle Basen
\[
a_1^*,a_2^*,a_3^*\quad\text{von }A^*,
\qquad
h_1^*,\ldots,h_\delta^*\quad\text{von }H^*.
\]
Dann sind
\[
q_{ij}=a_i^*\otimes h_j^*
\qquad
(1\le i\le3,\;1\le j\le\delta)
\]
genau \(3\delta\) zerlegbare Funktionale und bilden eine Basis von
\[
(A\otimes H)^*\cong A^*\otimes H^*.
\]
Sei \(\Gamma_{ij}=a_i\otimes h_j\) die duale Basis. Dann gilt für jedes \(u\in A\) und \(\chi\in H\)
\[
u\otimes\chi
=
\sum_{i,j}
a_i^*(u)\,h_j^*(\chi)\,\Gamma_{ij}.
\]
Dies ist exakt die von Ihnen angegebene Gestalt. Es funktioniert für **jedes \(\delta\ge1\) und jeden Körper**, insbesondere in Charakteristik \(2\). Deshalb kann die Annahme „\(3\delta\) Produktformen bilden eine Basis und liefern die Rekonstruktionsidentität“ allein \(\delta\ge2\) nicht ausschließen.

Sogar bei \(\delta=2\) gibt es schon viele nichttriviale Familien von Produktbasen. Man kann etwa zu \(h_1^*\) eine Basis \(a_1^*,a_2^*,a_3^*\) von \(A^*\) und zu \(h_2^*\) eine *andere* Basis \(b_1^*,b_2^*,b_3^*\) verwenden:
\[
a_i^*\otimes h_1^*,\qquad b_i^*\otimes h_2^*.
\]
Auch diese sechs Vektoren bilden eine Produktbasis. Sie müssen nicht aus einem einzigen „\(3\times2\)-Gitter“ nach einem gemeinsamen Basiswechsel in \(A\) stammen. Somit hat der \(\delta=1\)-Fall mit seinen drei projektiven Punkten keine unmittelbare Eindeutigkeitsfortsetzung auf \(\delta=2\).

Der entscheidende Zusatz könnte stattdessen in den \(\Gamma_s\) liegen. Die duale Basis zu einer beliebigen Produktbasis besteht im Allgemeinen **nicht** wieder aus zerlegbaren Tensoren. Falls Ihre ursprüngliche bilineare Algorithmusstruktur erzwingt, dass auch \(\Gamma_s\) in einer bestimmten Segre-Varietät liegen, oder dass ihre Bilder in zusätzlichen Faktoren Rang eins haben, wird das Problem wesentlich rigider. Dann könnten Segre-erhaltende Ergebnisse vom Typ de Groote, Theorem 2.7, relevant werden. Das wäre aber eine zusätzliche Hypothese gegenüber der von Ihnen im Prompt isolierten gesättigten Klassenstruktur. citeturn818165view1

## Untere Schranken für dünne Matrixmultiplikation

John E. Hopcroft und Leslie R. Kerr, **“On Minimizing the Number of Multiplications Necessary for Matrix Multiplication”**, *SIAM Journal on Applied Mathematics* **20**(1) (1971), 30–36, DOI 10.1137/0120004, geben den klassischen dünnen Matrixmultiplikationsalgorithmus. Für \(p\times2\) mal \(2\times n\) benötigt ihre Konstruktion
\[
\left\lceil\frac{3pn+\max\{p,n\}}2\right\rceil
\]
Multiplikationen; im nichtkommutativen Modell ist sie für \(p=1,2\) und beliebiges \(n\) sowie für \(p=n=3\) optimal. Einen eigenwertklassenweisen Beweismechanismus konnte ich dort nicht verifizieren. citeturn266807search0turn266807search13

Joseph F. JáJá und Jean Takche, **“Improved Lower Bounds for Some Matrix Multiplication Problems”**, *Information Processing Letters* **21**(3) (1985), 123–127, sind für Charakteristik \(2\) unmittelbar relevant. Die bibliographischen Angaben sind verifiziert. Die 2026er Arbeit von Tsyganov et al. schreibt ihnen die Schranke
\[
R_{\mathbb F_2}(\langle3,2,m\rangle)
\ge
\left\lceil\frac{105m}{23}\right\rceil
\]
zu. Ich konnte den Originalartikel selbst nicht in einer Form einsehen, die den exakten Satztext und seine Satznummer zuverlässig überprüfen ließe; daher ist diese Formel hier **sekundär über Tsyganov et al. verifiziert**, nicht aus dem 1985er Original. citeturn266807search4turn818165view4

Markus Bläser, **“Lower bounds for the multiplicative complexity of matrix multiplication”**, *Computational Complexity* **8**(3) (1999), 203–226, DOI 10.1007/S000370050028, beweist mit der Substitutionsmethode eine allgemeine untere Schranke
\[
km+mn+k-m+n-3
\]
für die Multiplikation von \(k\times m\)- mit \(m\times n\)-Matrizen unter den dortigen Voraussetzungen. Der Beweis ist eine Substitutions-/Dimensionsargumentation, nicht eine Kronecker-Eigenwertklassifikation. citeturn568448search4turn568448search8

Sehr relevant für kleine Formate ist V. P. Burichenko, **“On bilinear complexity of multiplication of a \(3\times2\) matrix by a \(2\times3\) matrix”**, *Diskretnaya Matematika* **36**(1) (2024), 15–45, DOI 10.4213/dm1804. **Theorem 1** besagt, dass die bilineare Komplexität dieser Multiplikation über **jedem kommutativen Ring** gleich \(15\) ist. Das ist stärker als ein Körperresultat. Burichenkos Beweis arbeitet mit speziellen Matrixunterräumen und „truncated matrices“, nicht mit einer Zerlegung nach Eigenwertklassen. **Proposition 1** identifiziert die bilineare Komplexität mit einem entsprechenden Rangproblem für einen Matrixunterraum, was methodisch näher an klassischer bilinearer Komplexität als an der QEP-Theorie liegt. citeturn266807search3

Die drei vom Benutzer ausdrücklich genannten 2026er Referenzen lassen sich verifizieren. Yaroslav Shitov, **“Determining the tensor rank of \((2,2,m)\) matrix multiplication with GPT-5.6 Sol”**, August 2026, DOI 10.13140/RG.2.2.29432.61441, ist derzeit als Preprint auf ResearchGate auffindbar; die Quelle selbst weist darauf hin, dass Preprints dort nicht notwendigerweise begutachtet sind. Die Hauptaussage lautet
\[
R_F(\langle2,2,m\rangle)=
\left\lceil\frac{7m}{2}\right\rceil
\]
über einem **beliebigen Körper** \(F\). Eine arXiv-Nummer habe ich für diese Fassung nicht gefunden. citeturn818165view5

Jason Yang, **“New lower bounds on tensor rank of \((2,n,m)\) matrix multiplication with GPT-6”**, arXiv:2609.14393, 13. September 2026, beweist in **Theorem 1** für die entsprechende Permutation der Parameter eine Schranke der Größenordnung \((n+2)m\) für \(n\ge4\) und in **Theorem 2**
\[
R_F(\langle3,2,m\rangle)\ge
\left\lceil\frac{24m}{5}\right\rceil
\]
über **beliebigen Körpern**. Seine Argumentation benutzt Unterräume, Quotienten und injektive lineare Abbildungen; die entscheidenden technischen Schritte stehen u.a. in Lemma 6, Lemma 7 und Lemma 9. Ich habe im Text keinen Mechanismus gefunden, der Algorithmussummanden nach Eigenwerten eines Matrixpencils gruppiert oder einen Korang pro Klasse berechnet. citeturn818165view3

Askar Tsyganov, Uliana Parkina, Sergey Samsonov und Maxim Rakhuba, **“A lower bound for \(\langle3,2,m\rangle\) matrix multiplication”**, arXiv:2609.22054, 18. September 2026, beweisen in ihrem Hauptsatz über jedem Körper
\[
R_F(\langle3,2,m\rangle)>\frac{24m}{5}.
\]
Insbesondere folgt
\[
R_F(\langle3,2,5\rangle)=25
\]
zusammen mit der Hopcroft–Kerr-Obergrenze. Die Autoren geben außerdem an, den Beweis in Lean 4 formal verifiziert zu haben. citeturn818165view4

Hier findet sich die interessanteste Parallele zu Ihrem Eigenwertansatz. Nach einer Normalisierung, **Lemma 1**, konstruieren Tsyganov et al. kommutierende lineare Operatoren \(S,T\) und relevante Unterräume. **Lemma 2**, “Dimension inequality and equality case”, liefert die maßgebliche Dimensionsungleichung und sagt im Gleichheitsfall die Existenz eines nichttrivialen gemeinsamen invarianten Unterraums \(F\) voraus. **Lemma 3**, “Common eigenvector”, liefert darin einen gemeinsamen Eigenvektor von \(S\) und \(T\). Im Hauptbeweis führt dieser gemeinsame Eigenvektor dazu, dass die rechte Seite des bilinearen Algorithmus als Abbildung höchstens Rang \(2\) haben kann, während die tatsächliche Matrixmultiplikationsabbildung Rang \(3\) besitzt — ein Widerspruch. citeturn818165view4

Das ist aber **keine Klassenzerlegung nach Eigenwerten**. Der Eigenvektor wird einmal im extremalen Gleichheitsfall benutzt. Es gibt keine Größen \(\delta_\beta\), keine Summation über \(\beta\) und keine lokale Regel „Klasse \(\beta\) kostet mindestens \(3\delta_\beta+c_\beta\)“. Insofern ist die 2026er Arbeit eher ein Modell dafür, wie man **Gleichheit in einer globalen Dimensionsschranke durch Spektralstruktur ausschließt**, als ein Modell für eine additive Eigenwertkostenrechnung. citeturn818165view4

## Konsequenzen für die gesättigten Klassen

Die Literatur legt zunächst nahe, drei verschiedene Größen strikt getrennt zu halten:

\[
\begin{aligned}
m_\beta&=\dim\ker M(\beta)
&&\text{geometrische Vielfachheit},\\
a_\beta&=\operatorname{ord}_\beta \det M(x)
&&\text{algebraische Vielfachheit},\\
\delta_\beta&=
9-\dim \pi(M(\beta)V)
&&\text{projizierter Bildkorang}.
\end{aligned}
\]

Nach companion linearization ist \(m_\beta\) die Zahl der Jordan-Ketten zu \(\beta\), während \(a_\beta\) die Summe ihrer Längen ist. Die Grigoriev-/Sumi-Rangkosten hängen dagegen von der Zahl
\[
j_\beta^{\ge2}
=\#\{\text{Jordan-Ketten zu }\beta
\text{ mit Länge }\ge2\}
\]
ab. Aus \(m_\beta=3\delta_\beta\) folgt ohne weitere Information weder eine Untergrenze für \(j_\beta^{\ge2}\) noch für \(a_\beta-m_\beta\). Daher kann die bekannte Pencil-Rangtheorie die gesättigte Gleichung allein nicht brechen. citeturn568448search3turn818165view0

Ein einfaches Gegenmodell zeigt die Lücke besonders deutlich. Für jedes \(\delta\ge2\) kann man \(M(\beta)\) semisimpel mit einer \(3\delta\)-dimensionalen Nullstelle wählen, sodass \(m_\beta=3\delta\), aber sämtliche \(\beta\)-Jordanblöcke Größe \(1\) haben. Dann ist der Grigoriev/Sumi-Zuschlag an diesem Eigenwert null, obwohl \(m_\beta\) groß ist. Natürlich muss ein solches abstraktes Beispiel nicht mit den übrigen Bedingungen Ihres Matrixmultiplikationsalgorithmus kompatibel sein; es zeigt nur, dass **geometrische Vielfachheit allein** nicht die gesuchte Zusatzkostenrechnung liefert.

Auch die projektive Abbildung \(\pi\) kann dieses Problem nicht ohne weitere Bedingungen lösen. Für einen linearen Operator \(A\colon V\to V\) und eine Surjektion \(\pi\colon V\to W\) ist
\[
\operatorname{codim}_W\pi(AV)
\]
nicht durch \(\dim\ker A\) bestimmt: Sie hängt davon ab, wie \(\operatorname{im}A\) zur Faser \(\ker\pi\) liegt. Explizit gilt
\[
\dim\pi(AV)
=
\dim AV-\dim(AV\cap\ker\pi),
\]
also
\[
\delta
=
\dim W-\operatorname{rank}A+
\dim(\operatorname{im}A\cap\ker\pi).
\]
Damit enthält \(\delta_\beta\) wesentlich **relative Lageinformation**, die in der gewöhnlichen Weierstraß-Normalform von \(M(x)\) nicht vorkommt. Dies erklärt strukturell, warum die recherchierte Pencil-Literatur den von Ihnen benötigten Satz nicht direkt enthält.

Über dem algebraischen Abschluss ist eine weitere Vorsicht nötig. Für einen Tensor \(T\) über \(F\) gilt bei Körpererweiterung \(F\subseteq\overline F\)
\[
R_{\overline F}(T)\le R_F(T).
\]
Eine über \(\overline F\) bewiesene Ranguntergrenze ist daher auch eine Untergrenze über \(F\). Aber eine **Klassifikation von Eigenwertklassen** über \(\overline F\) muss nicht über \(F\) absteigen: irreduzible Faktoren können zerfallen, neue einzelne Eigenwerte erscheinen, und Summen über \(F\)-rationale \(\beta\) verändern sich. JáJás Körperabhängigkeitsbeispiel und Sumi–Miyazaki–Sakatas \(GF(2)\)-Gegenbeispiel zeigen, dass diese Unterscheidung für Zwei-Scheiben-Rang tatsächlich materiell ist. citeturn568448search0turn568448search2turn818165view5

Für Charakteristik \(2\) würde ich deshalb nicht versuchen, die vollständige \(\mathbb C/\mathbb R\)-Formel von Sumi–Miyazaki–Sakata zu importieren. Der robustere Ansatz ist, ihre **körperunabhängigen unteren Schranken**, insbesondere Theorem 3.5, zu verwenden und die nötigen nicht-quadratfreien Invariantenteiler oder Jordan-Ketten direkt aus Ihren Algorithmusgleichungen herzuleiten. Proposition 3.4 zeigt gerade, dass kleine Körper zusätzliche, nicht weniger, Rangkosten erzeugen können; das ist für eine untere Schranke günstig, aber für eine exakte Normalform gefährlich. citeturn818165view0

Die Zählung
\[
\sum_\beta\delta_\beta=11,\qquad
m_\beta\ge3\delta_\beta,\qquad
\sum_\beta(m_\beta-3\delta_\beta)=1
\]
sagt, dass global nur **eine Einheit Slack** gegenüber der elementaren Schranke \(m_\beta\ge3\delta_\beta\) vorhanden ist. Wenn man also ein zusätzliches, algorithmisch begründetes Lemma der Form
\[
\delta_\beta\ge2,\quad
m_\beta=3\delta_\beta
\quad\Longrightarrow\quad
\text{mindestens zwei zusätzliche unabhängige Bedingungen/Kosten}
\]
beweisen könnte, wäre der Widerspruch unmittelbar. Die bestehende Pencil-Literatur liefert ein sehr plausibles Muster für ein solches Lemma — zusätzliche Jordan-Ketten kosten Rang —, aber sie identifiziert Ihren projizierten Korang nicht mit der Zahl dieser Ketten.

Eine erfolgversprechendere lokale Frage ist daher nicht unmittelbar „Kann \(\delta_\beta\ge2\) sein?“, sondern:

\[
\boxed{\text{Was erzwingt Sättigung }m_\beta=3\delta_\beta
\text{ über die Lage von }\ker M(\beta),
\,\operatorname{im}M(\beta),
\,\ker\pi?}
\]

Falls Sättigung etwa impliziert, dass \(\ker M(\beta)\) transversal zu einer bestimmten algorithmisch definierten Fahne liegt, könnte man die Gleichung \(M(x)=x^2I+xT+N\) differenzieren bzw. Jordan-Kettenbedingungen
\[
M(\beta)v_0=0,\qquad
M(\beta)v_1+M'(\beta)v_0=0
\]
untersuchen. In Charakteristik \(2\) ist
\[
M'(x)=T
\]
weil \(2xI=0\). Damit wird eine Jordan-Kette der Länge \(2\) an \(\beta\) durch
\[
M(\beta)v_1+Tv_0=0
\]
kontrolliert. Das ist ein auffällig einfacher char-\(2\)-Mechanismus. Wenn Ihre Sättigungsidentitäten erzwingen könnten, dass viele \(v_0\in\ker M(\beta)\) auch \(Tv_0\in\operatorname{im}M(\beta)\) erfüllen, würde dies tatsächlich viele nichttriviale Jordan-Ketten erzeugen und Sumi/Grigoriev direkt relevant machen. Dies ist eine **eigene Folgerungsrichtung**, nicht ein in den gefundenen Artikeln formulierter Satz.

Ein zweiter möglicher Hebel liegt in der Dualbasis \(\Gamma_s\). Die Produktbasis
\[
\{P_s\otimes\ell_s\}
\]
an sich ist zu flexibel. Erzwingt der Algorithmus aber zusätzlich, dass die dualen \(\Gamma_s\) eine zweite Rank-one-Bedingung erfüllen, dann befindet man sich nahe bei der Klassifikation linearer Abbildungen, die Segre-Geometrie respektieren. Genau dort bietet de Grootes Theorem 2.7 ein starkes Starrheitsprinzip. citeturn818165view1

Ein dritter Hebel wäre **klassenübergreifend**. Die Kronecker-Rangformel warnt davor, Rangkosten verschiedener Eigenwerte einfach zu summieren. Ihr Algorithmus besitzt jedoch zusätzliche gemeinsame Daten — dieselben \(T,N,\pi\), dieselben Bilinearformen und dieselbe Gesamtlängenbeschränkung. Es ist daher denkbar, dass die benötigte Additivität nicht aus allgemeiner Tensorrangtheorie, sondern aus dieser gemeinsamen Matrixmultiplikationsstruktur folgt. Die 2026er Arbeiten von Yang und Tsyganov et al. sind hierfür methodisch wahrscheinlich relevanter als die reine Pencil-Theorie: Sie gewinnen strenge Schranken gerade aus globalen Kompatibilitäten zwischen mehreren Unterräumen und Operatoren. citeturn818165view3turn818165view4

## Bibliographisches Fazit und Nähe zum gesuchten Satz

Die einschlägigen Resultate lassen sich damit nach Nähe zu Ihrem Problem ordnen. Am nächsten liegt **Sumi–Miyazaki–Sakata, Theorem 2.14/3.5/3.6/3.8**: Nichttriviale Jordan-Ketten zu einem Eigenwert erhöhen den Zwei-Scheiben-Rang, und kleine Körper — insbesondere \(GF(2)\) — können zusätzliche Rangkosten verursachen. Der Abstand zu Ihrer Situation besteht darin, dass \(\delta_\beta\) ein projizierter Korang ist und nicht die Zahl solcher Ketten. citeturn818165view0

**Grigoriev, Theorem I** liefert die sauberste kanonische Formel über algebraisch abgeschlossenen Körpern. Sie zeigt jedoch zugleich die Schwierigkeit einer additiven Klassenrechnung: Der reguläre Zusatzterm ist das Maximum der Zahlen nichttrivialer Jordanblöcke über alle Eigenwerte. citeturn568448search3

**Mackey–Mackey–Mehl–Mehrmann, Theoreme 4.3 und 6.7**, liefern den richtigen formalen Rahmen, um Ihr quadratisches \(M(x)\) als companion pencil zu behandeln und algebraische/geometrische Eigenstruktur korrekt zu transportieren. Sie enthalten aber keine Bilinear-Rangkosten. citeturn266807search12turn266807search5

**De Groote, Theorem 2.7**, wäre relevant, falls die gesättigte Klasse nicht nur eine endliche Produktbasis liefert, sondern einen linearen Operator, der eine ganze Segre-Varietät in eine Segre-Varietät abbildet, oder falls auch die \(\Gamma_s\) einer unabhängigen Rang-eins-Bedingung unterliegen. Für die isolierte Basisidentität ist das Resultat zu stark in seinen Voraussetzungen und daher nicht direkt anwendbar. citeturn818165view1

Bei den **dünnen Matrixmultiplikationsbeweisen** habe ich keinen verifizierten Vorläufer gefunden, der Summanden nach Eigenwerten eines Operatorpencils gruppiert und jeder Klasse proportional zu einem projizierten Korang Kosten zuweist. Hopcroft–Kerr, JáJá–Takche, Bläser und Burichenko verwenden andere kombinatorische, Substitutions- oder Matrixunterraumargumente. Yang 2026 arbeitet mit Quotienten und Injektivität; Tsyganov et al. 2026 benutzen im Gleichheitsfall einen gemeinsamen Eigenvektor kommutierender Operatoren, aber keine additive Eigenwertklassifikation. citeturn266807search0turn568448search4turn266807search3turn818165view3turn818165view4

Die konkrete 2026-Lage ist verifiziert: Yang ist arXiv:2609.14393; Tsyganov–Parkina–Samsonov–Rakhuba ist arXiv:2609.22054; Shitovs \((2,2,m)\)-Resultat ist als August-2026-Preprint mit DOI 10.13140/RG.2.2.29432.61441 auffindbar, aber in meiner Suche nicht als arXiv-Preprint. citeturn818165view3turn818165view4turn818165view5

Der derzeit klarste mathematische Schluss für Ihr konkretes Ziel ist daher negativ, aber nützlich: **Die ausdrücklich angegebenen Bedingungen einer gesättigten Klasse schließen \(\delta_\beta\ge2\) nicht aus.** Schon elementare Produktbasen liefern solche Klassen abstrakt. Ein Ausschluss muss mindestens eine weitere algorithmische Bedingung benutzen. Von den recherchierten Werkzeugen erscheinen zwei zusätzliche Aussagen besonders aussichtsreich: entweder ein Lemma, das \(\delta_\beta\ge2\) in mindestens zwei nichttriviale Jordan-Ketten des companion pencils übersetzt, oder ein Lemma, das neben \(P_s\otimes\ell_s\) auch die \(\Gamma_s\) in eine Rank-one-/Segre-Struktur zwingt. Für die erste Route sind Grigoriev und Sumi–Miyazaki–Sakata die unmittelbarsten Vorbilder; für die zweite de Groote. Einen bereits publizierten Satz, der genau Ihre gesättigte Klasse mit projiziertem Korang behandelt oder \(\delta_\beta\ge2\) unmittelbar verbietet, habe ich in der recherchierten Literatur **nicht gefunden**.