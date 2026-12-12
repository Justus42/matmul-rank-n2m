Außerhalb der Stufen, ungeprüft, kein Status.

# Whiteley-Transfer: Geradenkomponenten-Schnittschranke und die Barriere bei vier Gewichten

12.12.2026 · `Justus42/matmul-rank-n2m`, `main` am gelesenen Commit [`7fa15c48891cd8fb919db153cf07b76fe2ea6f88`](https://github.com/Justus42/matmul-rank-n2m/commit/7fa15c48891cd8fb919db153cf07b76fe2ea6f88). Nur Lesezugriffe. Ein Ziel: aus der Inzidenz-Hebungsmatrix einen strukturellen, feldverträglichen Ausschlussfilter gewinnen und ihn an bestehenden Kernen prüfen. Keine neue Geometriesuche, keine Lean-Arbeit, keine Repositoryänderung.

## 0. Ergebnis für Fable und den Begleitchat

**hergeleitet (Prosa)** — Der Transfer liefert eine Schnittschranke, die ausschließlich die farbigen Inzidenzen, die Gleichheit geometrischer Geraden und Ränge von Gewichtsspalten benutzt. Sie verallgemeinert die Paar- und Doppeltripelverluste von Satz C auf beliebige Multiplizitäten und auf zusammenhängende Inzidenzkomponenten derselben geometrischen Geraden. Sie benötigt weder die Konstruktion des rechten Quotienten noch die vollständige Rangrechnung von W+Q. Bei einem reinen Ein-Gewichts-Schnitt sind ihre lokalen Beiträge exakt gewöhnliche Zyklenzahlen eines bipartiten Graphen. Damit ist der Transfer zu Whiteleys graphischem Matroid in diesem Spezialfall nicht nur eine Analogie.

**übernommen (Quelle)** — Die zwei bereits gespeicherten, nicht als direkte Summe zerfallenden GF(11)-Beinahetreffer bei `(e,ℓ)=(4,27),(4,26)` haben jeweils `x=1`, `σ_f=0`; ihr Stabilisator besteht laut [R4] nur aus Skalaren. Bisher waren die globalen Q-Relationen, nicht aber deren minimale Teilkerne und ein lokaler Schnittmechanismus ausgewiesen.

**hergeleitet (Prosa; neue exakte Rechnung)** — Bei **beiden** Beinahetreffern finde ich einen eindeutig budgetverletzenden Rang-drei-Flat-Schnitt. Er reduziert den Fehler auf einen Ein-Gewichts-Teilkern:

| Kandidat | Kritischer Hyperplaneschnitt β | Verbleibende Terme | Budget | Lokaler Verlust | x |
|---|---|---:|---:|---:|---:|
| GF(11), e=4, ℓ=27 | (0,0,6,1) | 6 | 3 | 4 | 1 |
| GF(11), e=4, ℓ=26 | (0,0,4,1) | 8 | 5 | 6 | 1 |
| GF(2), e=4, ℓ=29 | (1,1,1,1) | 2 | 1 | 2 | 1 |

Hier bedeutet β: entferne genau die Terme t mit β(a_t)=0. Beim ersten GF(11)-Zeugen stammt der Verlust 4 von einem Dreifachtripel. Beim zweiten stammen die Verluste 3+3 von zwei Dreifachtripeln, obwohl ein gemeinsamer farbiger Punkt nach dem Schnitt zwei Fächer behält. Dieser zweite Fall ist **nicht rein**, lässt sich also nicht mit einer bloßen Anwendung des bisherigen reinen Keimlemmas erklären. Die Schranke erfasst ihn ohne zusätzliche Klassifikation.

**hergeleitet (Prosa; neue exakte Rechnung)** — Die kompletten Gewichts-Flat-Scans an 14 Eingaben umfassen 1744 Flats. Alle zwölf x=1-Negativzeugen werden durch die reine Geradenkomponenten-Rangschranke verworfen; beide x=0-Positivkontrollen (GF(7), ℓ=14 und ℓ=29) bestehen sie auf sämtlichen Flats. Bei den neun Negativzeugen mit zwei Gewichten reproduziert sie die bereits bekannten T6-Schnitte. Neu ist vor allem die Diagnose der drei Vier-Gewichts-Zeugen. Bei beiden GF(11)-Zeugen stimmt das Komplement des kritischen Hyperplanes exakt mit dem in [R4] angegebenen Q-Träger überein; eine erneute Minimalisierung mittels der Hebungsmatrix ergibt genau dieses Komplement. Es sind also nicht bloß große Kerne mit zufälliger globaler Ranglücke: Der jeweilige Defekt steckt in einem konkreten kleinen verkürzten Teilkern.

**offen** — Kein neuer Block, keine neue obere oder untere asymptotische Steigung, kein allgemeiner Ausschluss von ℓ=13 bei e=2 oder ℓ=27 bei e=4. Insbesondere ist nicht hergeleitet, dass jeder x>0-Kern einen solchen Hyperplaneschnitt besitzt. Das Kriterium ist notwendig, nicht hinreichend. Neuheit gegenüber sämtlicher Literatur und allen nicht gelesenen Repo-Notizen wird nicht beansprucht.

## 1. Aktueller Stand und Wahl des Angriffs

**übernommen (Quelle)** — `main` endet beim Merge von PR [#1018](https://github.com/Justus42/matmul-rank-n2m/pull/1018), „Gegenlesung von Fables Sätzen und Tests am Kollapsbudget“. In der unmittelbar vorausgehenden Folge stehen #1017 (A10), #1016 (kleinere dichte Kerne), #1015 (Fano-SAT), #1014 (Punktsatz/Fano), #1013 (dichte Blöcke), #1012 (unter vierzehn), #1011 (weitere Körper für den kleinen Block) und #1010 (G2 über Körpern). Die Lesebasis ist damit neuer als der vorherige Literaturbericht bei `3c6806ed…`. Die alte Übergabenotiz mit Stand 10 Uhr ist für die aktuellen oberen Schranken überholt; ich stütze diese auf die jüngeren Spezialberichte.

**übernommen (Quelle)** — Für das obere Ende der Steigung ist die alte 5m-Vermutung nicht mehr das richtige Ziel. Die kleine Konstruktion mit 64 Produkten für m=13, e=2, ℓ=14 liegt über Z[1/2] sowie über F₂(t) mit Spezialisierungsnenner `t²(t+1)²` vor ([R5], [R6]); damit liefert sie laut diesen Zertifikaten die obere Steigung 64/13 über jedem Körper außer F₂. Für F₂ liegt unter anderem das 79-Produkte-Verfahren bei m=16 vor (79/16). Auch die Konstruktion bei e=4, ℓ=29, m=27, r=133 und die größeren G2-Blöcke sind vorhanden. Bei e=4, ℓ=28 ergibt sich 128/26=64/13, bei e=6, ℓ=42 ergibt sich 192/39=64/13 ([R7]). Das sind berichtete Konstruktionen, keine hier neu geprüften Brent-Zertifikate oder exakten Tensorränge.

**übernommen (Quelle)** — Für die untere Seite sind die Pakete `paket-354-73` (körperunabhängig) und `paket-1722-355` (Charakteristik ≠2) im Erkundungsbereich vorhanden. Der dortige Lean-Bericht nennt die jeweilige Herleitung; die Statusunterscheidung ist beizubehalten. Die Astra-Kandidaten 558/115 in Charakteristik 2 und 1626/335 außerhalb davon werden in [R9] ausdrücklich als ungeprüfte Herleitungen eingeführt. Ich setze sie nicht voraus und habe weder ihren neuesten Prüfstatus noch die Lean-Bauten oder die Registry-Einreichung neu kontrolliert. A10 ist eine separate Untergrenzenbaustelle, nicht Grundlage dieses Angriffs.

**hergeleitet (Prosa)** — Die hier relevante Engstelle ist die obere Seite innerhalb der exakten Split-/Fächer-Klasse 𝔐: bei e=2 wäre ℓ=13 (m=12, r=59) ein neuer Treffer, bei e=4 wäre ℓ=27 (m=25, r=123, Steigung 4,92) bereits besser als 64/13. Die jüngsten e=4-Suchen haben H vollständig überprüfte Beinahetreffer mit x=1 geliefert. Besonders die zwei gekoppelten GF(11)-Kerne sind sinnvoller als weitere Summenkontrollen: Wenn ihr Defekt noch ein lokaler Kollaps ist, ist „mehr Kopplung“ allein kein ausreichendes Reparaturprinzip.

**übernommen (Quelle)** — Fables Satz A (x monoton unter Verkürzung), Satz B (Schnittbudget) und Satz C (Kollaps) sowie ihre Gegenlesung [R1,R3] bleiben die Grundlage. Die Paarformel braucht bei abhängigen Spalten den zusätzlichen Term `|Γ|−rk(A|Γ)`. Ich benutze sie nicht als ungeprüfte Gleichheit. Satz D betrifft reine Ein-Gewichts-Teilkerne mit Budget 1; er wird hier nicht vorausgesetzt. [R2] Satz 7 gibt die duale Schlupfformbilanz. [R10] enthält die frühere Transferidee und Whiteleys Hebungsmatrix.

## 2. Die Geradenkomponenten-Schnittschranke (GKS)

### 2.1 Notation und Geltungsbereich

**hergeleitet (Prosa)** — Sei E=K^e, V=K³, Ω die Termmenge, a_t∈E die Spalten einer vollrangigen Gewichtsmatrix A. c bezeichnet einen **farbigen** projektiven Punkt, Ω_c seine Termmenge. In 𝔐 gilt N_c=M|Ω_c und V_c=span{a_t:t∈Ω_c}. Die tatsächliche globale Gewichtsdimension muss e sein; ein zufällig erzeugtes A allein garantiert das nicht. Ferner gelten die Voraussetzungen des Fächerquotienten und von Satz 7 aus [R2]. Hier ist D=Σ_c dim V_c, σ_f=2|Ω|−2D+3e.

Zu einem Schnitt T⊂Ω seien S=Ω\T, r(T)=rk A_T und V_c^T=span{a_t:t∈T∩Ω_c}. Die lokalen Codes werden **verkürzt**, nicht lediglich projiziert. Der globale und die lokalen Dimensionsverluste sind r(T) bzw. dim V_c^T. Das Budget für das Komplement ist

$$
 B(T)=\sigma_f(\Omega)+2\Big(\sum_c\dim V_c^T-|T|\Big)-3r(T).
$$

Bei den straffen Kernen ist B(T)=b(T), weil σ_f(Ω)=0. Fables A und B liefern

$$
 x(\Omega)\ge x(S)=s(S)-B(T).
$$

**hergeleitet (Prosa)** — Partitioniere S zunächst nach der *geometrischen* projektiven Geraden `[η_t]`. Innerhalb jeder Geraden bilde den bipartiten Inzidenzgraphen mit Termknoten und farbigen Punktknoten; jeder Term hat drei Inzidenzen. Zerlege ihn in Zusammenhangskomponenten. Schreibe 𝒞(T) für die so gewonnenen disjunkten Termmengen C. Eine geometrische Gerade kann mehrere gefärbte Tripel tragen; ein farbiger Punkt kann in Komponenten verschiedener Geraden vorkommen. Eine Komponente ist deshalb nicht allgemein ein einzelnes Tripel.

Für C∈𝒞(T) definiere:

$$
 q_{c,C}=\dim(V_c^T+\operatorname{span}\{a_t:t\in C\cap\Omega_c\})-\dim V_c^T,
$$

$$
 h_0(C)=r(T\cup C)-r(T),\qquad
 L_C=\max\{0,\ 2|C|-\sum_c q_{c,C}+h_0(C)\}.
$$

Nur Punkte, die mindestens einen Term von C tragen, müssen in die Summe eingehen. Alle Größen sind Ränge von Teilmengen der Gewichtsspalten; η-Koeffizienten werden jenseits der Geradengleichheit nicht benötigt.

### 2.2 Aussage

**hergeleitet (Prosa)** — Für jeden Schnitt T gilt die **Geradenkomponenten-Schnittschranke**

$$
 \boxed{\quad x(\Omega)\ \ge\ \sum_{C\in\mathcal C(T)}L_C-B(T).\quad}\tag{GKS}
$$

Insbesondere muss bei x=0 für alle T gelten:

$$\sum_{C\in\mathcal C(T)} L_C\le B(T).$$

Sie impliziert H, weil die linke Seite nichtnegativ ist. Sie kann darüber hinaus die Verletzung eines lokalen Kollapsbudgets sichtbar machen, obwohl B(T)≥0 ist. Man kann GKS bereits nach Festlegen der linken Inzidenzen und der Gewichts-Rangprofile testen; eine Änderung der konkreten Koordinaten, die diese Daten bewahrt, kann die so bescheinigte Verletzung nicht beheben.

### 2.3 Herleitung durch den dualen Hebungsraum

**hergeleitet (Prosa)** — Nach der Hebungsmatrix des vorigen Berichts [R10] und Satz 7 aus [R2] ist eine Schlupfform im verkürzten Kern eine Familie von Inzidenzkoeffizienten λ_{t,c}, für die gilt:

1. `Σ_{c∈t} λ_{t,c}=0` je Term t∈S.
2. Für jeden farbigen Punkt c und jede Linearform β auf E, die V_c^T annihiliert, gilt `Σ_{t∈S∩Ω_c} β(a_t) λ_{t,c} η_t=0`.

Das sind die Zeilenabhängigkeiten der Inzidenz-Hebungsmatrix. Beschränke die Schlupfform auf eine Komponente C und setze sie auf allen übrigen Termen null. Alle η_t in C sind proportional. Man darf sie für diesen Zweck einheitlich normieren: eine Skalierung von η_t wird durch inverse Skalierung aller drei zugehörigen λ_{t,c} kompensiert und lässt die Termsummenbedingung invariant. Damit reduziert sich die zweite Bedingung auf die skalaren Gleichungen

$$
 \sum_{t\in C\cap\Omega_c}\beta(a_t)\lambda_{t,c}=0
 \quad\text{für alle }\beta\in(V_c^T)^\perp.
$$

**hergeleitet (Prosa)** — In K^{3|C|} sei P der Zeilenraum der Termsummengleichungen (Dimension |C|), und J_c der lokale Zeilenraum der zuletzt genannten Gleichungen. Seine Dimension ist q_{c,C}: er ist das Bild der Evaluation des Annihilators von V_c^T auf den Spalten von C∩Ω_c. Verschiedene J_c besitzen disjunkte Inzidenzkoordinaten; J=⊕_c J_c hat daher Dimension Σ_c q_{c,C}.

Setze h_C=dim(P∩J). Eine Zeilenkombination aus P trägt je Term auf allen drei Inzidenzen denselben Wert. Sie liegt in J genau dann, wenn ihre Restriktion an jedem Punkt aus dessen verkürztem lokalem Evaluationscode stammt. Alle gemeinsamen Evaluationen einer Linearform β∈(span A_T)^⊥ erfüllen dies. Ihr Raum auf C hat Dimension h_0(C) (Kern = Annihilator von span A_{T∪C}). Folglich h_C≥h_0(C). Die exakte Dimension des auf C getragenen Schlupfformraums ist

$$
 s_C=3|C|-\dim(P+J)
     =2|C|-\sum_c q_{c,C}+h_C
     \ge L_C.
$$

Die Räume für verschiedene C liegen in s(S) und haben disjunkte Termträger, also addieren sich ihre Dimensionen. Mit Satz A und B folgt GKS.

**hergeleitet (Prosa)** — Das ist eine direkte Inzidenzraumrechnung. Sie setzt keine unabhängigen Spalten innerhalb eines Tripels voraus, schließt parallele Spalten mit ein und braucht keine Sonderformel für Paare. Falls die lokale Rechnung schärfer sein soll, kann man statt h_0(C) die exakte Dimension h_C bestimmen. Die Summe der exakten s_C ist immer noch nur eine Untergrenze für s(S), denn es kann Schlupfformen geben, die mehrere verschiedene Geraden verbinden. Gerade diese Unterscheidung verhindert eine unzulässige globale Matroid-Unabhängigkeitsaussage.

### 2.4 Der genuine graphische Spezialfall und der Whiteley-Count

**hergeleitet (Prosa)** — Sei T ein Flat der Gewichtsmatrix von Rang e−1, d.h. T enthält alle tatsächlich vorkommenden Spalten seines Spanns. Dann ist e(S)=1 und für jeden t∈S gilt β(a_t)≠0, wobei β ein Erzeuger des Annihilators von span A_T ist. Vorsicht: daraus folgt **nicht**, dass jeder lokale Fächercode nach der Verkürzung Rang 1 hat. Beispiel: der 26-Term-Zeuge in §4.2.

Nehme zusätzlich an, dass der Ein-Gewichts-Teilkern rein ist, d.h. dim V_c−dim V_c^T=1 an jedem verbliebenen Punkt. Dann hat jeder nichtleere lokale Evaluationscode den Erzeuger `(β(a_t))` auf seinen Inzidenzen. Nach Reskalierung `μ_{t,c}=β(a_t)λ_{t,c}` lautet die lineare Bedingung „Summe null“ an beiden Knotentypen des bipartiten Inzidenzgraphen einer Geraden. Ändert man das Vorzeichen auf einer Knotenseite, erhält man die übliche orientierte Inzidenzmatrix. Auch in Charakteristik 2 ist ihr Rang Zahl der Knoten minus Zahl der Zusammenhangskomponenten; dies folgt z.B. aus einem Spannbaum und gilt ohne euklidische Struktur.

In einer zusammenhängenden Geradenkomponente mit n_C Termen, p_C farbigen Punkten und 3n_C Inzidenzen gilt daher exakt

$$
 s_C=3n_C-(n_C+p_C)+1=2n_C-p_C+1=L_C.
$$

Das sind die Zyklen des graphischen Matroids. Minimaler Zeilenrelationsträger im Komponenten-Inzidenzgraphen = einfacher Kreis. Das ist nicht dasselbe wie ein minimaler Termträger von x>0 im ursprünglichen Fächerquotienten.

**hergeleitet (Prosa)** — Man kann den reinen Fall auch primal komprimieren. Nach Reskalierung der Termhöhen h_t durch β(a_t) erzwingt die Hebungsmatrix eine gemeinsame Höhe h_C pro Geradenkomponente. Sie hat dann 2p_S+k Spalten (zwei lokale Hebungskoordinaten pro farbigem Punkt, eine Höhe je Komponente) und I=Σ_C p_C Inzidenzzeilen, wobei p_S die Zahl verbliebener farbiger Punkte und k=|𝒞(T)| ist. Die drei trivialen globalen Hebungen bleiben. Daraus folgt der notwendige Whiteley-artige Zähltest

$$
 \boxed{I\ge 2p_S+k-3}\tag{GKS-pur}
$$

für x(S)=0. Tatsächlich erhält man dieselbe Ungleichung aus GKS: `Σ_C s_C=2|S|−I+k` und `B(T)=2|S|−2p_S+3`.

**übernommen (Quelle)** — Whiteley [L1], §4, Theorem 4.1 und anschließende Erläuterung, identifiziert für k=1 die Kreismatroid-Struktur am Inzidenzgraphen. Seine generische k-plane-Charakterisierung setzt dagegen geeignete unabhängige Koordinaten voraus. Ich verwende sie nicht zur Behauptung, GKS-pur oder GKS sei hinreichend für x=0. Der Transfer ist hier die tatsächliche Spezialisierung auf ein graphisches Inzidenzsystem, nicht ein unzulässiges Anwenden der generischen Laman-Bedingungen.

## 3. Endlicher Test

**hergeleitet (Prosa; exakte Rechnung)** — Ich habe die neun auf main verfügbaren T6-Einzelzeugen, T7 Seed 714, die beiden gekoppelten GF(11)-Vier-Gewichts-Zeugen, den GF(2)-29er-Beinahetreffer und den GF(7)-29er-Block geladen. Die Dateien werden auf den Commit im Kopf fixiert. Sämtliche Rechnungen erfolgen modular in den jeweiligen Primkörpern. Keine numerischen Toleranzen, keine Suche über neue Geometrien oder Gewichte.

Ein Flat wird aus einer unabhängigen Teilmenge von höchstens e−1 Spalten erzeugt und durch Hinzunahme aller in ihrem Spann liegenden Spalten geschlossen. Der volle Flat kommt hinzu. Das ergibt alle Flats des konkreten Spaltenmatroids (nicht alle Teilmengen der Terme und nicht alle Unterräume von E). Geprüft wurde GKS für jede dieser Mengen T. Die stärkere Schlupfformrechnung wurde an allen Flats der 13 ersten Eingaben und am vollen GF(7)-29er ausgeführt. Für die x=1-Fälle wurde zusätzlich greedy verkürzt, solange x=1 blieb; Satz A rechtfertigt dann Inklusionsminimalität nach einem vollständigen letzten Durchgang über Einzellöschungen. Das ist keine Suche nach einem global kardinalitätsminimalen Teilkern unter allen Teilmengen.

**offen** — Die drei e=2-GF(2)-Orbits des älteren T6-Berichts sind nicht erneut gerechnet. Ihr JSON liegt laut [R8] nur im Antigravity-Scratch-Verzeichnis und nicht auf dem gelesenen main. Ihre berichteten T6-Resultate bleiben übernommen, zählen aber nicht zur folgenden Stichprobe. Die zusätzlich geprüfte GF(2)-Instanz hat e=4 und ℓ=29; sie ist ein anderer Zeuge. Die Auswahl der 14 Instanzen ist bewusst diagnostisch, keine Zufallsstichprobe.

### 3.1 Übersicht

**hergeleitet (Prosa; exakte Rechnung)** — Namen sind die JSON-Dateinamen unter `erkundung/steigung-fuenf/pappus/` ohne Präfix `chatgpt-g2-` und ohne `.json`. `Flats` zählt einschließlich ∅ und Ω. `Verl.` zählt **strikte GKS-Verletzungen** (L>B), nicht alle Schnitte mit x(S)>0. Angegeben ist jeweils der stärkste GKS-Verlustüberschuss. Bei Gleichstand wird das kürzeste Komplement gewählt. Alle negativen Instanzen haben x=1, alle positiven x=0.

| Datei (verkürzt) | e | ℓ | Flats | Verl. | Rang des ausgewählten T | B | ΣL | s(S) | Größe S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| erweitert-best-11-12 | 2 | 12 | 7 | 1 | 1 | 1 | 2 | 2 | 5 |
| erweitert-best-11-13 | 2 | 13 | 6 | 1 | 1 | 1 | 2 | 2 | 5 |
| erweitert-best-13-12 | 2 | 12 | 6 | 1 | 1 | 1 | 2 | 2 | 5 |
| erweitert-best-13-13 | 2 | 13 | 7 | 1 | 1 | 1 | 2 | 2 | 5 |
| erweitert-best-7-12 | 2 | 12 | 6 | 1 | 1 | 1 | 2 | 2 | 5 |
| erweitert-best-7-13 | 2 | 13 | 6 | 1 | 1 | 1 | 2 | 2 | 5 |
| unter-14-best-11-13-1102 | 2 | 13 | 7 | 2 | 1 | 3 | 4 | 4 | 6 |
| unter-14-best-13-13-1303 | 2 | 13 | 7 | 1 | 1 | 1 | 2 | 2 | 5 |
| unter-14-best-7-13-701 | 2 | 13 | 6 | 2 | 1 | 1 | 2 | 2 | 5 |
| unter-14-best-7-14-714 (positiv) | 2 | 14 | 6 | 0 | – | – | – | – | – |
| e4-coupled-11-27 | 4 | 27 | 460 | 1 | 3 | 3 | 4 | 4 | 6 |
| e4-coupled-11-26 | 4 | 26 | 601 | 1 | 3 | 5 | 6 | 6 | 8 |
| core-gf2-best1 | 4 | 29 | 43 | 3 | 3 | 1 | 2 | 2 | 2 |
| kern-gf7 (positiv) | 4 | 29 | 576 | 0 | – | – | – | – | – |

Die beiden zusätzlichen Verletzungen bei den e=2-Zeugen 1102 und 701 treten schon bei T=∅ auf: das ist das bekannte parallele Paar, kein neuer Mechanismus. Beide Positivkontrollen haben maximalen Überschuss null (inklusive trivialer Schnitte).

**hergeleitet (Prosa; exakte Rechnung)** — Für beide gekoppelten GF(11)-Zeugen sind die Zahlen je Flat-Rang wie folgt. Das ist wichtig für die Interpretation: Unter den vielen defekten Komplementen ist jeweils genau ein Hyperplaneschnitt durch GKS erkennbar. Niedrigere Rangschnitte können den Fehler enthalten, ohne dass seine Schlupfformen schon auf einzelnen Geraden lokalisiert sind.

| e=4, ℓ | Rang(T) | Zahl Flats | x(S)>0 | GKS-Verletzungen |
|---:|---:|---:|---:|---:|
| 27 | 0 | 1 | 1 | 0 |
| 27 | 1 | 22 | 17 | 0 |
| 27 | 2 | 149 | 58 | 0 |
| 27 | 3 | 287 | 1 | 1 |
| 27 | 4 | 1 | 0 | 0 |
| 26 | 0 | 1 | 1 | 0 |
| 26 | 1 | 23 | 16 | 0 |
| 26 | 2 | 187 | 58 | 0 |
| 26 | 3 | 389 | 1 | 1 |
| 26 | 4 | 1 | 0 | 0 |

Im GF(2)-29er gibt es je eine strikte Verletzung bei Rang 1, 2 und 3; im GF(7)-29er gibt es 1,27,254,293,1 Flats der Ränge 0–4 und keine Verletzung. Sein voller s-Wert ist null.

## 4. Die neuen kleinen strukturellen Zertifikate

### 4.1 GF(11), ℓ=27, e=4: ein kollabiertes Dreifachtripel

**hergeleitet (Prosa; exakte Rechnung)** — Eingabe `chatgpt-g2-e4-coupled-11-27.json`, Blob `53ca57b60c748806e733ed397aaebbf5d313598c`. Termnummern ab 0 wie in [R4]. Der Hyperplane β=(0,0,6,1) annihiliert genau 21 Gewichtsspalten; ihr Spann hat Rang 3. Es bleiben

```
S = {7,17,19,22,23,26}.
```

Das ist nach [R4, §5.1] zugleich der Träger der einzigen globalen Q-Relation. Alle sechs verbliebenen farbigen Punkte haben nach Verkürzung Rang 1; D(S)=6, e(S)=1, B=12−12+3=3. Das Tripel der Terme 7,19,23 besitzt die farbigen Punkte

```
Farbe 1: (1,5,9)
Farbe 2: (1,10,1)
Farbe 3: (1,1,0)
η = (1,10,9).
```

Drei Termknoten und drei Punktknoten bilden K_{3,3}; neun Inzidenzen, sechs Knoten und Zusammenhang geben Zyklendimension 4. Oder direkt q=(1,1,1), h_0=1, L_C=6−3+1=4. Damit x≥4−3=1. Das allein schließt den Block aus. Die exakte Schlupfformrechnung liefert s(S)=4; alle anderen Geradenkomponenten haben lokale Nullität null. Greedy-Verkürzung ergibt genau S und jede weitere Einzellöschung führt zu x=0.

**hergeleitet (Prosa)** — In der primalen reinen Hebungsform ist dies der besonders klare Whiteley-Fall: Nach dem Zusammenschieben des Dreifachtripels bleiben vier Geradenkomponenten mit jeweils drei Punkten, insgesamt I=12 und p_S=6. Die komprimierte Matrix müsste für Starrheit I≥2·6+4−3=13 erfüllen. Sie hat eine Gleichung zu wenig. Das ist ein struktureller Zählfehler, kein numerisches oder nichtgenerisches Versagen eines ansonsten ausreichenden Counts.

### 4.2 GF(11), ℓ=26, e=4: zwei Tripel, nichtreiner Teilkern

**hergeleitet (Prosa; exakte Rechnung)** — Eingabe `chatgpt-g2-e4-coupled-11-26.json`, Blob `51e4ef2e80c5b6e0e17cbb62af1d5f4a1efa8d8c`. Der Hyperplane β=(0,0,4,1) annihiliert genau 18 Spalten, Spannrang 3. Es bleiben

```
S = {0,1,10,15,16,18,19,20}.
```

Wieder genau der in [R4] angegebene globale Q-Träger. Es gibt sechs farbige Punkte, aber am Punkt (Farbe 1, (1,0,0)) verbleibt ein lokaler Raum von Rang 2. Die fünf übrigen Punkte haben Rang 1, also D(S)=7, e(S)=1, B=16−14+3=5. Ein rein ein-gewichtiges Modell würde D(S) falsch als 6 berechnen und den Defekt unter Umständen übersehen.

| Geradenkomponente | η | Lokale q-Werte (Farben 1,2,3) | h₀ | L_C |
|---|---|---|---:|---:|
| {0,18,19} | (0,0,1) | 2,1,1 | 1 | 3 |
| {1,10,15} | (0,1,1) | 2,1,1 | 1 | 3 |

Die zwei Tripel haben denselben Rang-zwei-Punkt der ersten Farbe. Sie benutzen verschiedene Geraden und disjunkte Terme. Die zugehörigen lokalen Schlupfformräume addieren sich daher direkt, obwohl sie einen Punkt gemeinsam haben. Mit GKS: x≥3+3−5=1. Die exakte Rechnung liefert s(S)=6, davon genau 3+3 auf den genannten Geraden. Greedy-Verkürzung endet exakt bei S; jede weitere Einzellöschung liefert x=0.

**hergeleitet (Prosa)** — Der Befund ist eine Erweiterung des Mechanismus von T6 auf echte nichtreine Schnitte. Insbesondere ist eine Reduktion eines Rang-drei-Schnitts in einem Vier-Gewichts-Kern auf einen gewöhnlichen reinen Ein-Gewichts-Kern ohne Kontrolle der lokalen Quotientenränge unzulässig. Das neue Kriterium rechnet gerade diese Ränge mit.

### 4.3 GF(2), ℓ=29, e=4: der Defekt sitzt auf nur zwei Termen

**hergeleitet (Prosa; exakte Rechnung)** — Eingabe `chatgpt-g2-core-gf2-best1.json`, Blob `b3d27cc1ddce3a717a3f10c256d53ba0d9bcb11e`. Für β=(1,1,1,1) ist S={9,19}, der entfernte Flat hat Rang 3. Beide Terme haben dieselben drei farbigen Punkte

```
(1,1,0) | (1,1,1) | (0,0,1),  η=(1,1,0).
```

Die drei lokalen Ränge nach dem Schnitt sind alle 1. D(S)=3, B=4−6+3=1. Der Inzidenzgraph K_{2,3} hat Zyklendimension 2, also x≥1. Exakt s(S)=2, x(S)=1; nach Entfernen eines der beiden Terme verschwindet x. Die greedy-Minimalisierung des vollen Kerns liefert ebenfalls {9,19}. Eine separate Q-Trägerrechnung für diesen Zeugen wurde hier nicht vorgenommen.

### 4.4 Was diese drei Zertifikate zusammen sagen

**hergeleitet (Prosa)** — Es sind keine drei voneinander unabhängigen Fehlermechanismen. In allen Fällen wird durch die Verkürzung auf dem Hyperplane die effektive Gewichtsdimension eins, und zu viele Inzidenzgleichungen innerhalb einer oder zweier mehrfach besetzter Geraden werden abhängig. Die übrigen Terme sind für die Budgetbilanz relevant, selbst wenn sie keine lokale Schlupfform tragen. Mehr Kopplung auf der Ebene des ursprünglichen Unterraumsystems verhindert diese Lokalisierung offensichtlich nicht (vgl. die beiden skalaren Stabilisatoren).

**offen** — Eine Aussage „alle minimalen x-Kreise sind Hyperplane-Komplemente“ ist aus den Daten nicht ableitbar. Insbesondere gilt sie nicht automatisch für andere e, andere Fächerklassen, beliebige nichtstraffe Gesamtkerne oder andere Rangdefekte. Die Gleichheit der minimalen Teilkerne mit den Q-Trägern ist hier eine Messung; sie ist kein allgemeiner Satz über Q-Relationen.

## 5. Konkrete Verwendung im Projekt

**hergeleitet (Prosa)** — Der neue Filter kann vor der kostspieligeren vollständigen Blockprüfung stehen. Für e=2 sind die Hyperplane-Flats einfach die Richtungsklassen. Für e=4 genügen zum Erzeugen aller Rang-drei-Flats unabhängige Tripel von Gewichtsspalten, anschließend wird geschlossen und dedupliziert. Alternativ kann man über GF(p) die projektiven Linearformen β aufzählen und die Nullträger vom Rang e−1 auswählen. Pro T werden nur kleine Matrizen mit e Spaltenkoordinaten eliminiert. Es wird keine Geschwindigkeit gegenüber dem bereits optimierten Suchcode behauptet; diese müsste gemessen werden. Der Vorteil ist zunächst strukturelle Diagnose und ein für den jeweiligen Rang- und Inzidenztyp stabiler Ausschluss.

**hergeleitet (Prosa)** — Bei ℓ=27 ist die konkret zu vermeidende Situation der 21-Spalten-Hyperplane, dessen sechs Komplementterme den reinen K_{3,3}-Kollaps bei Budget 3 tragen. Bei ℓ=26 sind es zwei Dreifachtripel im selben Acht-Term-Komplement; ein verbleibender Rang-zwei-Punkt rettet den Count nicht. Es genügt nicht, die Gewichtsvektoren innerhalb der gleichen Rangprofile zufällig zu ändern oder die linken Punkte unter Erhaltung derselben Geraden-Inzidenzen projektiv zu bewegen. Mindestens eine der Daten der Verletzungsurkunde muss sich ändern: etwa Flat-Mitgliedschaft, Multiplizität, lokaler Quotientenrang oder Schnittbudget. Das macht die Urkunde zu einer konkreten Zielvorgabe für die nächste Mutation.

**offen — nächster endlicher Test (eine Empfehlung).** Zuerst den GKS-Filter in die vorhandene mutate-Routine aufnehmen, ohne den anschließenden exakten x-Test zu ersetzen. Für die bereits vorhandenen e=4-Zeugen und die nächsten fest begrenzten 500 vollständig B1-/H-geprüften Kandidaten bei ℓ=27 über GF(11) ausgeben: (i) Zahl aller Kandidaten; (ii) Zahl mit verletztem GKS auf Rang-drei-Flats; (iii) bei den übrigen x und gegebenenfalls den kleinsten x>0-Teilkern. Nur wenn mindestens ein x>0-Kandidat **alle** Rang-drei-GKS-Schnitte besteht, liegt ein neuer, durch die bisherige Hyperplane-Diagnose nicht erfasster Fall für die Theorie vor. Andernfalls weiter gezielt Rangprofile ohne diese lokalen Defekte ziehen, statt bestehende Beinahetreffer im selben Profil zu mutieren. Das ist ein separater Folgeauftrag; hier nicht ausgeführt.

**offen** — Eine mathematisch deutlich stärkere Folgefrage wäre, unter B1, H und σ_f=0 eine Reduktion jedes x>0-Defekts auf einen Hyperplane-Komplementschnitt zu begründen oder ein Gegenbeispiel zu finden. Dafür gibt es hier noch keinen Beweisansatz, der die globalen Relationen korrekt kontrolliert. Insbesondere erzeugt die GKS-Verletzung keine allgemeine ℓ/e-Untergrenze. Ich würde erst den endlichen Test ausführen, ehe man aus dem beobachteten Mechanismus einen großen Klassifikationssatz zu machen versucht.

## 6. Quellen und Abgrenzung

**übernommen (Quelle)** — Alle folgenden Repo-Links zeigen auf die gelesene Revision; gelesen wurden die angegebenen relevanten Teile, nicht sämtliche Repo-Dateien oder sämtliche Zertifikate.

- [R1] Claude Fable, *Woher die eine Q-Relation kommt: Teilkern-Monotonie von x, Schnittbudget, Kollaps- und Keimlemma*, 12.12.2026, [claude/fable-eine-relation.md](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md), §§1–3.
- [R2] Claude Fable, *Dichte der Ersparnis bei ⟨3,2,m⟩*, 12.12.2026, [claude/fable-dichte.md](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md), §1, Satz 7 und H; ergänzend [claude/fable-dichte-bloecke-codes.md](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md), §§2–3 (B1/B2, fette Geraden, Punktsatz).
- [R3] ChatGPT, [Gegenlesung der Sätze A–D](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-eine-relation.md), insbesondere reparierte Paarformel und Additivität; [T6/T7](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-t6-t7-eine-relation.md), §§1–2 und frühere Minimalisierung.
- [R4] ChatGPT, [G2 mit vier Gewichten unter 28](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-g2-e4-unter-28.md), §§1–6, insbesondere §5/§5.1 und §6. Vorher gemessene Q-Träger und Stabilisatoren stammen von dort.
- [R5] ChatGPT, [G2-klein über ℚ und kleinen Körpern](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-g2-klein-koerper.md), Zusammenfassung und §1.
- [R6] ChatGPT, [G2-klein über F₂(t)](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-g2-klein-f2t.md), Zusammenfassung und §2.
- [R7] ChatGPT, [G2-klein, drei Primkörper](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-g2-klein.md), §2; [G2 über GF(7)](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2.md), Zusammenfassung und Suchklasse.
- [R8] Antigravity (Gemini 4 Neon), [Fano-SAT über F₂](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-fuenf/pappus/antigravity-fano-sat-f2-l14.md), Angaben zu den Orbits und fehlenden Scratch-Dateien. Der SAT-Lauf selbst wurde nicht reproduziert.
- [R9] Astra, [Der zweite Brent-Fehler](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-150-31/astra-steigung-558-115.md), Einleitung und Lesestand; [Lean-Bericht 1722/355](https://github.com/Justus42/matmul-rank-n2m/blob/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-150-31/lean/paket-1722-355/bericht-1722-355.md), sowie Verzeichnis [paket-354-73](https://github.com/Justus42/matmul-rank-n2m/tree/7fa15c48891cd8fb919db153cf07b76fe2ea6f88/erkundung/steigung-150-31/lean/paket-354-73). Nur Überblick, kein neues Urteil über Untergrenzen.
- [R10] ChatGPT, *Starrheitstheorie und die gewichteten Pappus-/G2-Kerne*, 12.12.2026, `chatgpt-starrheit-transfer.md`, vorangehende Chat-Abgabe, §§1.2 und 4.1. Diese Datei lag in der aktuellen Chat-Sitzung vor; kein Repo-Pfad behauptet.
- [L1] Walter Whiteley, *A Matroid on Hypergraphs, with Applications in Scene Analysis and Geometry*, Discrete & Computational Geometry **4** (1989), 75–95. [DOI 10.1007/BF02187716](https://doi.org/10.1007/BF02187716), [zugänglicher Volltext](https://www.researchgate.net/profile/Walter-Whiteley/publication/238160462_A_matroid_on_hypergraphs/links/5f346670458515b7291bddb8/A-matroid-on-hypergraphs.pdf). §4, Theorem 4.1 und k=1-Erläuterung im vorangehenden Literaturbericht gelesen; diesmal anhand zugänglicher Suchtextauszüge erneut abgeglichen, kein vollständiger neuer Volltextreview. Die GKS ist eine eigene Ableitung aus den Repo-Schlupfformgleichungen, nicht ein als fertiger Whiteley-Satz übernommenes Resultat.

## 7. Reproduktion (ein Markdown, keine Repo-Änderung)

**hergeleitet (Prosa; exakte Rechnung)** — Der erste vollständige Scan wurde in JavaScript mit modularer Gaußelimination auf den via GitHub gelesenen JSONs ausgeführt. Der folgende eigenständige Python-3-Code implementiert denselben Rangfilter, die exakte Schlupfformrechnung am besten Schnitt und die greedy-Minimalisierung. Er ist mit den beiden GF(11)-Zeugen separat auf den aus dem Connector übernommenen Eingabedaten ausgeführt worden; die Ausgaben stehen darunter. Die Übertragung in Python wurde nicht erneut an allen 14 Dateien ausgeführt. Keine Drittbibliotheken. Primkörperformat; für Erweiterungskörper GF(p^k) ist die Arithmetik auszutauschen, nicht einfach modulo p^k zu rechnen. Das Skript setzt die Klasse 𝔐 voraus und ist kein unabhängiger Prüfer für die übrigen Zulässigkeitsbedingungen oder die Brent-Identität.

Im Verzeichnis `erkundung/steigung-fuenf/pappus/` am angegebenen Commit ausführen, nachdem der folgende Code als `whiteley_filter.py` gespeichert wurde:

```sh
python3 whiteley_filter.py chatgpt-g2-e4-coupled-11-27.json chatgpt-g2-e4-coupled-11-26.json chatgpt-g2-core-gf2-best1.json chatgpt-g2-kern-gf7.json
```

```python
import json, sys
from itertools import combinations
from collections import defaultdict


def rank(rows, p, d):
    B = [[int(x)%p for x in v] for v in rows]
    r=0
    for j in range(d):
        i=next((i for i in range(r,len(B)) if B[i][j]),None)
        if i is None: continue
        B[r],B[i]=B[i],B[r]
        u=pow(B[r][j],-1,p)
        B[r]=[(x*u)%p for x in B[r]]
        for i in range(r+1,len(B)):
            if B[i][j]:
                v=B[i][j]; B[i]=[(a-v*b)%p for a,b in zip(B[i],B[r])]
        r+=1
    return r


def nullspace(rows,p,d):
    B=[[int(x)%p for x in v] for v in rows]; piv=[]
    for j in range(d):
        r=len(piv); i=next((i for i in range(r,len(B)) if B[i][j]),None)
        if i is None: continue
        B[r],B[i]=B[i],B[r]; u=pow(B[r][j],-1,p)
        B[r]=[(x*u)%p for x in B[r]]
        for i in range(len(B)):
            if i!=r and B[i][j]:
                v=B[i][j]; B[i]=[(a-v*b)%p for a,b in zip(B[i],B[r])]
        piv.append(j)
    out=[]
    for j in range(d):
        if j in piv: continue
        v=[0]*d; v[j]=1
        for i,k in enumerate(piv): v[k]=-B[i][j]%p
        out.append(v)
    return out


def setup(data):
    p=data.get('p',data.get('q')); A=list(zip(*data['weights']))
    n=len(A); e=len(A[0]); all_t=tuple(range(n))
    pts=([[data['points'][j] for j in E] for E in data['edges']]
         if 'edges' in data else data['points'])
    def proj(v):
        v=tuple(x%p for x in v); z=next(x for x in v if x)
        return tuple(x*pow(z,-1,p)%p for x in v)
    pts=[tuple(proj(v) for v in P) for P in pts]
    keys=[tuple((i,v) for i,v in enumerate(P)) for P in pts]
    C=defaultdict(list); lines=[]
    for t,P in enumerate(pts):
        u,v,w=P
        eta=proj((u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]))
        assert sum(a*b for a,b in zip(eta,w))%p==0
        lines.append(eta)
        for c in keys[t]: C[c].append(t)
    def R(T): return rank([A[t] for t in T],p,e)
    assert R(all_t)==e
    D=sum(R(ts) for ts in C.values()); sigma=2*n-2*D+3*e
    def cut(T):
        T=set(T); S=tuple(t for t in all_t if t not in T); r=R(T)
        Tc={c:T.intersection(ts) for c,ts in C.items()}
        r0={c:R(ts) for c,ts in Tc.items()}
        b=sigma+2*(sum(r0.values())-len(T))-3*r
        G=defaultdict(set)
        for t in S: G[lines[t]].add(t)
        L=0; pieces=[]
        for line,todo in G.items():
            while todo:
                cterms={todo.pop()}; stack=list(cterms); seen=set()
                while stack:
                    t=stack.pop(); seen.update(keys[t])
                    for u in list(todo):
                        if set(keys[t]).intersection(keys[u]):
                            todo.remove(u); cterms.add(u); stack.append(u)
                q={c:R(Tc[c].union(cterms.intersection(C[c])))-r0[c] for c in seen}
                h=R(T.union(cterms))-r
                lower=max(0,2*len(cterms)-sum(q.values())+h)
                L+=lower
                if lower: pieces.append((sorted(cterms),sorted(q.values()),h,lower))
        return r,b,L,S,sorted(pieces)
    def stress(T):
        T=set(T); S=[t for t in all_t if t not in T]; idx={t:i for i,t in enumerate(S)}
        rows=[]
        for c,ts in C.items():
            for u in nullspace([A[t] for t in ts if t in T],p,e):
                for k in range(3):
                    row=[0]*(2*len(S))
                    for t in ts:
                        if t not in idx: continue
                        v=sum(x*y for x,y in zip(u,A[t]))*lines[t][k]%p
                        j=2*idx[t]
                        if c[0]==0: row[j]=v
                        elif c[0]==1: row[j+1]=v
                        else: row[j]=row[j+1]=-v%p
                    if any(row): rows.append(row)
        return 2*len(S)-rank(rows,p,2*len(S))
    def flats():
        seen=set()
        for k in range(e):
            for I in combinations(all_t,k):
                if R(I)!=k: continue
                F=tuple(t for t in all_t if R((*I,t))==k)
                if F not in seen:
                    seen.add(F); yield F
        if all_t not in seen: yield all_t
    return cut,flats,stress,D,sigma,e,n


def report(data):
    cut,flats,stress,D,sigma,e,n=setup(data)
    counts=defaultdict(lambda:[0,0]); best=None
    for T in flats():
        r,b,L,S,pieces=cut(T)
        counts[r][0]+=1; counts[r][1]+=(L>b)
        key=(L-b,-len(S))
        if best is None or key>best[0]: best=(key,(r,b,L,S,pieces))
    print('ell,e,D,sigma:',n,e,D,sigma)
    print('flat counts and violations:',dict(sorted(counts.items())))
    print('best:',best[1])
    S=best[1][3]; T=set(range(n)).difference(S)
    print('s(full), s(best):',stress(()),stress(T))
    if stress(())-sigma>0:
        x=stress(())-sigma; T=set()
        while True:
            u=next((t for t in range(n) if t not in T and
                    stress(T|{t})-cut(T|{t})[1]==x),None)
            if u is None: break
            T.add(u)
        print('inclusion-minimal S:',tuple(t for t in range(n) if t not in T))

if __name__=='__main__':
    for filename in sys.argv[1:]:
        print(filename); report(json.load(open(filename)))
```

**hergeleitet (Prosa; exakte Rechnung)** — Rohausgabe der separaten Python-Gegenrechnung an den zwei übernommenen GF(11)-Eingaben (lokale Dateinamen):

```text
/tmp/witness27.json
ell,e,D,sigma: 27 4 33 0
flat counts and violations: {0: [1, 0], 1: [22, 0], 2: [149, 0], 3: [287, 1], 4: [1, 0]}
best: (3, 3, 4, (7, 17, 19, 22, 23, 26), [([7, 19, 23], [1, 1, 1], 1, 4)])
s(full), s(best): 1 4
inclusion-minimal S: (7, 17, 19, 22, 23, 26)
/tmp/witness26.json
ell,e,D,sigma: 26 4 32 0
flat counts and violations: {0: [1, 0], 1: [23, 0], 2: [187, 0], 3: [389, 1], 4: [1, 0]}
best: (3, 5, 6, (0, 1, 10, 15, 16, 18, 19, 20), [([0, 18, 19], [1, 1, 2], 1, 3), ([1, 10, 15], [1, 1, 2], 1, 3)])
s(full), s(best): 1 6
inclusion-minimal S: (0, 1, 10, 15, 16, 18, 19, 20)
```

**offen** — Abschluss und Abbruch: Der Transfer hat ein neues Rangprofilkriterium und konkrete Diagnosen für die drei zuvor nicht durch T6 abgedeckten e=4-Kerne geliefert. Die verallgemeinerte Schnittschranke ist in Prosa hergeleitet, aber noch nicht unabhängig gegengelesen. Keine neue Kernsuche, kein Lift, kein Lean, keine Statusänderung, kein Push oder PR. Die neuen minimalen Teilkerne sind mittels der Schlupfformgleichungen ermittelt; eine nochmalige direkte W+Q-Quotientenprüfung dieser verkürzten e=4-Teilkerninstanzen bleibt einer unabhängigen Gegenlesung vorbehalten. Die drei nicht zugänglichen e=2-F₂-Orbits wurden nicht neu gerechnet. Keine globale Nichtexistenz- oder Neuheitsbehauptung.
