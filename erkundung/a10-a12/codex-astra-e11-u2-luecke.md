Außerhalb der Stufen, ungeprüft, kein Status.

# E₁₁ bei u = 2 über F₂ – Parallelität am generischen Argument

**Nachgerechnet (Lesestand).** [ef1e96c56ab270ffe28372a1d1a01c4d66e6adb5](https://github.com/Justus42/matmul-rank-n2m/commit/ef1e96c56ab270ffe28372a1d1a01c4d66e6adb5) ist der erste Commit auf der ersten Elternlinie von main mit [dem Auftrag](auftrag-codex-astra-e11-u2-luecke.md).

**Hergeleitet und nachgerechnet, bedingt auf die Eingänge unten.** Für E.6 wähle ich M von Anfang an binär. Dann liegen die beiden gesuchten h im gemeinsamen Kern von u und w. E.7 braucht keine solche Parallelität. In §5 gilt die Parallelität zunächst nur am generischen Argument, was für einen direkten Produktraumtest genügt. Die folgenden Abschnitte ergänzen [Astra-E §§4–5](codex-astra-e11-c12-f2.md) zu [Opus E.6–E.8](opus-gegenlesung-m11.md). Die übrige Rangreduktion ist nicht Gegenstand dieses Nachtrags.

## 1. Koordinaten und Eingänge

**Übernommen aus Astra-E §§1–4 bis einschließlich der Rangfälle eins und zwei, mit Opus E.0–E.5.** Im Zweig k = 11, u = 2 arbeiten wir über dem bewegten Körper F der Charakteristik zwei. Es gelten Brent, K35a, die Injektivität von Θ auf dem Kern der Summation mit a, J = HP₁, dim H = 4 und die Eindeutigkeit der linearen H-Relation R bis auf Skalar. Ihr Rang ist mindestens zwei. Es gilt S = HP₂, C = HP₃ und S_Y = C_Y von Dimension 19. J schränkt sich injektiv auf Y ein.

**Übernommen.** In ursprünglichen Außen- und rechten Koordinaten sind die rechten Räume W_P der Y-Punkte binär definiert. Sie enthalten beide rechten Zeilen jeder zugehörigen Stelle und spannen zusammen den rechten Raum W. Der Raum D der Abbildungen W → F³ mit W_P → FP hat Dimension fünf. Er enthält die vierdimensionale Kopie von H aus den T_h mit T_h(q) = a h stellenweise in bewegten Koordinaten. Wir identifizieren H mit diesem Unterraum. Für eine H-Basis heißen die Spanne ihrer Auswertungszeilen bei P wie in Astra-E §3 D_P ⊆ F⁴. Sie annihilieren R(P). Es gibt eine nichtverschwindende symmetrische Matrix M von Linearformen auf W mit Spalten in D. Der Rang von x ↦ Mx ist nicht zwei. Rang eins liefert eine nichtverschwindende Form j auf W mit Y-Träger nur an einem Punkt.

**Hergeleitet (Rückzug).** Schreibe an einer Stelle in den ursprünglichen binären Basen
\[
 A(s,t)=\alpha(s,t)^T,\qquad Q(s,t)=(s,t)J_2\beta,
 \qquad J_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Hier ist α die linke 3×2-Matrix und β die rechte 2×11-Matrix. Für den inneren Basiswechsel B gilt B J₂ Bᵀ = det(B) J₂. Daher werden linker und rechter Pfad beim Rückzug am selben Argument ausgewertet, bis auf Nichtnullfaktoren. Äußere und rechte Basiswechsel ziehen wir auch bei T_h zurück. Insbesondere entspricht die erste bewegte Richtung projektiv (1,ζ) mit ζ transzendent über F₂. Die Gleichung T_h(q) = a h gibt an jeder Stelle
\[
 A(1,ζ)\times T_h(Q(1,ζ))=0. \tag{1}
\]
Hier und unten bezeichnet T_h in einer Formel mit A,Q die zurückgezogene Abbildung. Alle stellenspezifischen Normierungsfaktoren kürzen sich in der Parallelitätsbedingung. Für ein beliebiges T_h mit Koeffizienten aus F folgt aus (1) keine Identität in freien Variablen.

## 2. E.6 – die Wahl von M vor der Fallunterscheidung

**Hergeleitet.** Symmetrie und die Bedingungen an die Spalten von M sind ein homogenes lineares System über F₂, denn für W_P kann man binäre Erzeuger verwenden. Sein Kern über F ist die Skalarerweiterung des binären Kerns. Wähle **vor** der Rangunterscheidung eine nichtverschwindende binäre Lösung. Ist ihr Rang eins, greift §4 unten. Wir dürfen daher für E.6 und E.7 mit einer festen binären Lösung vom Rang drei arbeiten. Es wird keine Erhaltung des Rangs bei Spezialisierung vorausgesetzt.

**Hergeleitet.** Sogar wenn man mit einer gegebenen Lösung vom Rang drei startet, existiert eine binäre Lösung vom Rang drei. Sonst hätten alle nichtverschwindenden binären Lösungen Rang eins. Zwei solche Abbildungen mit verschiedenen Bildgeraden und verschiedenen Kernhyperebenen hätten Summe vom Rang zwei. Daher haben je zwei dieselbe Bildgerade oder denselben Kern. Gibt es zwei mit verschiedenen Bildern, haben sie denselben Kern, den jede weitere Lösung mit mindestens einer von beiden teilen muss. Andernfalls sind alle Bilder gleich. In beiden Fällen hätte auch der F-Spann nur Ränge ≤ 1.

**Hergeleitet.** Das Urbild von H unter x ↦ Mx hat Dimension mindestens zwei. Für unabhängige x,y darin schreibe Mx = T_{h_x}, My = T_{h_y}. Durch Symmetrie an q gilt
\[
 (x^T a) h_y + (y^T a) h_x = 0
\]
mit den entsprechend transformierten äußeren Kovektoren. Die beiden h sind unabhängig. Das ist also bis auf Skalar R, vom Rang zwei mit Nullpunkt d = ker x ∩ ker y. Eine dritte unabhängige Urbildrichtung gäbe eine zweite Relation. Das Urbild ist folglich genau d^⊥. Bei binärem d wählen wir darin eine binäre Basis x,y in ursprünglichen Koordinaten. Damit sind **beide Abbildungen** Mx und My binär, auch wenn die zugehörigen Elemente von H in bewegten Koordinaten vom Parameter abhängen.

**Hergeleitet (fehlender Schritt).** Für T = Mx oder My ist A(s,t) × T(Q(s,t)) eine homogene quadratische Spalte über F₂. Nach (1) verschwindet sie bei (1,ζ). Die Unabhängigkeit von 1,ζ,ζ² über F₂ macht sie zur Nullspalte als Polynom, an jeder Stelle einzeln. Nach Rückkehr zu bewegten Argumenten gilt daher für h = h_x,h_y
\[
 0=(sa+tb)\times(s a h+t p(h))
   =st\,u(h)+t^2 w(h),
 \qquad p(h)_i=\pi(a_i h).
\]
Koeffizientenvergleich und Linearität geben die verlangte Inklusion ⟨h_x,h_y⟩ ⊆ ker u ∩ ker w. Der Zweiraum ist intrinsisch der Spann der drei H-Koeffizienten von R, weil x und y unabhängig sind. Damit gilt die Inklusion auch für den Zweiraum einer ursprünglich anders gewählten Rang-drei-Lösung. Die Konstanz von D allein würde dafür nicht reichen.

**Hergeleitet (direkter Abschluss).** Auf Ω ist p(h)−b h parallel zu a und zu b, also null. Schreibe R als a·r = 0 mit 0 ≠ r ∈ H³. Alle r_i liegen im eben gefundenen Zweiraum. Auf Ω gilt daher
\[
 b\cdot r=\sum_i p(r_i)_i=\pi\left(\sum_i a_i r_i\right)=0.
\]
Auf Y gilt b·r = 0 wegen b = b₀a. Das widerspricht der Injektivität von Θ auf dem Relationskern in J³. Das Argument mit dem rationalen Faktor c aus dem früheren Absatz entfällt.

## 3. E.7 – nichtbinärer Nullpunkt

**Hergeleitet.** Die Kubiken auf den sieben binären Punkten haben Rang sieben (alle nichtleeren quadratfreien Monome), die Quadriken Rang sechs mit einziger Zeilenrelation der Summe über alle Punkte. Die Auswertungsräume von HP₃ und HP₂ auf Y haben daher Dimension Σ dim D_P bzw. Σ dim D_P − dim ∩ D_P. Tatsächlich ist der Kern der Summation der lokalen quadratischen Auswertungszeilen genau die Wahl desselben Vektors in allen sieben D_P, nach Rücknahme der Punktnormierung. Somit Σ dim D_P = 19 und ∩ D_P = 0.

**Hergeleitet.** Schreibe R = (X,Y,0,0) in einer H-Basis, X und Y hier unabhängige Linearformen. Für nichtbinäres d haben alle sieben Annullatoren R(P)^⊥ Dimension drei. Die freie Ebene E der letzten zwei Koordinaten bildet sich injektiv und damit bijektiv auf ⊕ R(P)^⊥/D_P ab (Dimension 21−19). Die Urbilder einer an die Summanden angepassten Basis liegen jeweils an mindestens sechs Punkten in D_P. Auch projiziert D_P auf die volle Gerade ⟨(Y(P),X(P))⟩ in den ersten beiden Koordinaten, da E den lokalen Quotienten ausfüllt.

**Hergeleitet und nachgerechnet.** Jedes Element von D ist wegen J = HP₁ durch eine 3×4-Matrix linearer Formen darstellbar. Auf jedem der zwei genannten Basisvektoren von E erhält man eine lineare Abbildung mit mindestens sechs festen projektiven Richtungen (Nullwerte erlaubt). Das Bedingungssystem hat für jede Auslassung Rang acht, also bleiben nur Skalare. Nach Abzug von H bleiben die ersten zwei Spalten L. Für binäre Außenkoordinaten v verschwindet daher die Kubik
\[
 v\times L(v)(Y(v),X(v))^T=B(v\times v^{[2]})
\]
an allen sieben Punkten. Die Darstellung rechts gilt formal, weil die drei unabhängigen Fano-Kubiken den dreidimensionalen Auswertungskern bilden. Aus dem Skalarprodukt mit v folgt B skalar, denn die Koeffizientenbedingungen an die neun Einträge von B haben Rang acht und die Identität liegt im Kern. Beide Rangtests in [check.py](codex-astra-e11-u2-luecke/check.py) sind binär und gelten durch Skalarerweiterung.

**Hergeleitet.** Einsetzen von d gibt B = 0, da d × d^[2] ≠ 0 (sonst wären alle Koordinatenverhältnisse binär). Wegen der teilerfremden Variablen ist L(v)(Y(v),X(v))ᵀ somit v mal einer Linearform. Diese verschwindet bei d, liegt also in ⟨X,Y⟩. Nach Abzug der zugehörigen H-Abbildung annihiliert jede Zeile das Paar (Y,X) formal und ist daher ein konstantes Vielfaches von (X,Y). Diese Zeilen stellen die Nullform in J dar. Damit wäre D = H. Dieser Widerspruch benutzt keine Parallelität an Ω.

## 4. E.8 – Sonderfall aus Astra-E §5

**Hergeleitet (lokale Zählung).** Sei j ≠ 0 auf Y nur bei P getragen, dargestellt wegen J = HP₁ durch eine lineare Spalte A₀ auf den vier H-Koordinaten. Sei b die Dimension des gemeinsamen Bildspanns von R und A₀, l die Summe der lokalen Ränge von R(Q), A₀(Q), wobei bei P nur R zählt. Die lokalen Annullatoren enthalten einen gemeinsamen Raum der Dimension 4−b. Dieser injiziert wegen ∩ D_Q = 0 in die Summe ihrer Quotienten nach D_Q. Also 4−b ≤ 28−l−19, mithin l ≤ 5+b.

**Hergeleitet.** Bei Rang drei von R kostet eine nichtverschwindende Projektion von A₀ modulo Bild R mindestens drei zusätzliche Ränge neben sieben (eine Linearform trifft mindestens vier Punkte, P ausgenommen bleiben mindestens drei). Sonst gilt b = 3 und der induzierte Endomorphismus ist nicht skalar, weil j ≠ 0. Unter den sieben Punkten hat er höchstens vier Eigenrichtungen, da seine Eigenräume direkt stehen und eine Ebene höchstens drei binäre Richtungen enthält. Also l ≥ 7+2 > 8. Bei Rang zwei von R kostet Projektionsrang eins oder zwei mindestens drei bzw. fünf zusätzlich zu mindestens sechs, jeweils mehr als erlaubt. Es bleibt b = 2, l ≤ 7.

**Hergeleitet.** Die Determinante von R,A₀ in dieser Bildebene ist keine formale Nullquadrik, sonst wäre A₀ wegen der beiden teilerfremden Einträge von R ein skalares Vielfaches. Sie kann daher nicht an sechs binären Punkten verschwinden. Ohne binären Nullpunkt von R gäbe es aber sechs Nullwerte außerhalb P. Bei binärem Nullpunkt C und A₀(C) ≠ 0 gäbe es für C ≠ P fünf Nullwerte außerhalb C,P und zusätzlich C. Für C = P wären mindestens fünf der übrigen sechs Werte null, ebenfalls zusätzlich C. Also A₀(C) = 0. Auf dem Quotienten nach C gibt es drei binäre Richtungen mit je zwei Urbildern. Mindestens eine ist keine Eigenrichtung des durch R identifizierten Endomorphismus A₀. Wegen l ≤ 7 kann es nur eine sein und P muss darüber liegen.

**Hergeleitet.** Nimm die beiden Eigenrichtungen als Achsen, ziehe einen Eigenwert mal R ab und skaliere. In binären Außenkoordinaten C = (0,0,1), P = (1,1,0) erhält man
\[
 R=(X,Y,0,0),\qquad j=Xh_1=Yh_2.
\]
Hier bedeuten X,Y die ersten beiden Koordinaten von a. Die beiden Eigenwerte sind verschieden, da sonst alle Richtungen Eigenrichtungen wären. Die Form j kann binär gewählt werden. Tatsächlich injiziert der Raum der nur bei P getragenen Formen j' via Pj' in D/H. Eine H-Abbildung mit Y-Träger auf einer Geraden ist null, da das Produkt des zugehörigen h mit der Geradengleichung in J auf Y verschwindet, also in J null ist, entgegen K35a für h ≠ 0. Damit hat der binär definierte Raum der j' Dimension eins. Die Umnormierung von j skaliert beide h gemeinsam.

**Hergeleitet.** Schreibe T_i = T_{h_i}. Dann hat T₁+Pj auf Y Träger in X = 0, denn bei X ≠ 0 bestimmt j den Wert von h₁ und ist nur bei P ungleich null. Entsprechend gilt dies für T₂+Pj bei Y = 0. Beide Abbildungen sind nicht null, da Pj nicht in H liegt. Die entsprechenden Teilräume von D sind binär definiert und injizieren wie eben in D/H. Also
\[
 T_1=Pj+f B_1,\qquad T_2=Pj+g B_2
\]
für feste binäre B₁,B₂ und f,g ∈ F ∖ {0}. Die erste Komponente von B₁ und die zweite von B₂ sind null, weil die W_Q zusammen W spannen. Die fünf Formen j, B₁₂, B₁₃, B₂₁, B₂₃ sind unabhängig (Indizes ab eins). Denn l = 7 und die beiden fehlenden Dimensionen der lokalen Annullatoren werden bereits durch die freie Ebene wie in §3 ausgefüllt. Somit sind die Projektionen auf die ersten beiden H-Koordinaten jeweils voll im erlaubten Raum. An den beiden Punkten von X = 0 außerhalb C ist jeweils ein Wert mit h₁ ≠ 0 verfügbar, B₁ trifft dort beide entsprechenden Richtungen, j und B₂ verschwinden. Analog für Y = 0. Bei P bleibt j.

### 4.1 Generischer Test ohne freie Parallelitätsannahme

**Hergeleitet.** Schreibe an Ω den binären linken Pfad bei (1,ζ) als V = (x,y,z) und die fünf rechten Koordinaten von Q(1,ζ) als (J',r,s,t,u). Jede Koordinate liegt in {0,1,ζ,1+ζ}. Nach (1) gelten genau die hier benötigten notwendigen Bedingungen
\[
 f\,[V\times(0,r,s)]=V\times(J',J',0)
   =g\,[V\times(t,0,u)]. \tag{2}
\]
Die Skalare f,g sind für alle Stellen dieselben und dürfen von ζ abhängen. Es wird kein Koeffizientenvergleich mit festgehaltenen f,g vorgenommen. Bei J' = 0 müssen beide linken Kreuzprodukte ohne Skalar verschwinden. Bei J' ≠ 0 ist die Mitte ungleich null, weil V bei transzendentem ζ nicht parallel zum festen P sein kann (Rang zwei von α). Somit bestimmt eine solche Stelle f und g eindeutig als Quotienten von Polynomen vom Grad höchstens zwei. Dies gilt auch bei größerem bewegtem Grundkörper.

**Hergeleitet.** Für jedes Paar lassen wir gleichzeitig alle passenden Ω-Produkte zu, einschließlich aller mit J' = 0. Gibt es nur solche, genügt deren eigener Test. Auf Y liegen die fünf rechten Koordinaten an P auf der ersten Achse, an (0,Y,Z) im Anteil von B₁ auf (Y,Z), an (X,0,Z) im Anteil von B₂ auf (X,Z). Bei C stehen beide Anteile zur Verfügung. Dies folgt für beide rechten Zeilen aus den W_Q. Für jede dieser sieben Kombinationen von Punkt und rechter Richtung nehmen wir alle vier Produkte innerer Basisvektoren in den Spann. Das enthält auch alle Linearkombinationen am Schnitt C.

**Hergeleitet.** Nach Projektion der rechten Zeilen auf die fünf unabhängigen Formen müssen die 15 Ausgabescheiben im Produktraum enthalten sein. Denn die Projektion des rechten Raums ist surjektiv und die ursprünglichen Ausgaben liefern durch Linearkombination jede der fünf rechten Richtungen je Außenkoordinate. In der Reihenfolge von Q mit vertauschten inneren Zeilen sind die Zielblöcke antidiagonal. Alle Produkte und Ziele sind binär. Für den Produktraum U' und den Zielraum Z' genügt daher der binäre Test dim(U'+Z')−dim U'. Ein positiver Wert schließt auch jede Teilmenge dieser Produkte aus.

**Nachgerechnet.** [run.sh](codex-astra-e11-u2-luecke/run.sh) startet Python 3 mit Standardbibliothek und Zeitgrenze 1700 Sekunden. [Protokoll](codex-astra-e11-u2-luecke/run.log). Das Programm durchläuft 42 linke Rahmen und jeweils 4⁵ rechte Möglichkeiten, insgesamt 43 008 Tupel. Polynome sind Bitmasken ihrer Koeffizienten. Kreuzmultiplikation testet die Brüche exakt, eine gemeinsame Reihenfolge aller Zähler-Nenner-Paare liefert eindeutige Vertreter. Zu den 28 Y-Produkten kommen zwölf gemeinsame nichttriviale Ω-Produkte mit J' = 0. Allein damit fehlen sechs Zieldimensionen. Für die 139 Paare aus Stellen mit J' ≠ 0 ergibt sich

| fehlende Zieldimensionen | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Paare | 12 | 21 | 18 | 28 | 60 |

**Hergeleitet.** Damit entfällt der Sonderfall schon mit dieser größeren Produktmenge. Anders als bei den 117 Paaren in Astra-E §5 ist hier auch ein Paar zugelassen, das nur durch Stellen mit x = y und J' ≠ 0 bestimmt wird. Die Normalen- und Pfadebenentests sowie eine endliche Spezialisierung von ζ sind entbehrlich. Der Schluss für E.6–E.8 bleibt an die in §1 übernommenen Eingänge gebunden.
