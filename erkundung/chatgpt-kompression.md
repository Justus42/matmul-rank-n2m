Außerhalb der Stufen, ungeprüft, kein Status.

# Kompression von exakten Verfahren für ⟨3,2,m⟩

**übernommen (Quelle)** — Auftrag `erkundung/auftrag-chatgpt-kompression.md`, Repository `Justus42/matmul-rank-n2m`, Zweig `main`, gelesener Commit [`a8e6915d824b8dbec2e10c23127b3c6df87a7dd1`](https://github.com/Justus42/matmul-rank-n2m/tree/a8e6915d824b8dbec2e10c23127b3c6df87a7dd1), 07.12.2026. Nur lesender Zugriff; kein Lean-Lauf, kein neuer LP-Lauf, keine Änderung des Repositorys.

**hergeleitet (Prosa)** — **Urteil (c)**: Der allgemeine Kompressionssatz bleibt offen. Der fehlende Schritt lässt sich jedoch exakt als gepaarte Trägerraum-Ungleichung formulieren. Es gibt eine notwendige und hinreichende, körperunabhängige Bedingung für die gleichzeitige Eliminierbarkeit beliebiger vorgegebener Summanden in den beiden Spaltenslots. Diese ist ein konkretes Werkzeug, nicht bloß eine Umbenennung der Rangfrage: Sie beseitigt die Quantifizierung über sämtliche Basiswechsel, liefert eine endliche vollständige Gegenprobe für jedes konkrete Verfahren und zeigt, welche Information aus den vorhandenen Defektbudgets noch fehlt. Als bedingter Spezialfall ergibt sich Rate 5 bei trennbaren Blöcken eines minimalen Gegenverfahrens. Die Gegenprobe an den vier HK-Dateien zeigt, dass selbst bei optimaler Länge eine verlustfreie Kompression nicht selbstverständlich ist.

## 1. Analogie ⟨2,2,m⟩: Was tatsächlich die Rate 7/2 trägt

**übernommen (Quelle)** — Yaroslav Shitov, *Determining the tensor rank of (2,2,m) matrix multiplication with GPT-5.6 Sol*, August 2026, [Volltext auf ResearchGate](https://www.researchgate.net/publication/413758894_Determining_the_tensor_rank_of_2_2_m_matrix_multiplication_with_GPT-56_Sol), DOI [10.13140/RG.2.2.29432.61441](https://doi.org/10.13140/RG.2.2.29432.61441), Theorem 2 und §§3–4. Die Aussage ist über jedem Körper: R_K(⟨2,2,m⟩)=⌈7m/2⌉. Der obere Teil entsteht aus Strassens 7 Produkten für zwei Spalten und gegebenenfalls vier Produkten für die Restspalte. Die Literaturzuordnung im Auftrag ist insofern zu präzisieren: Hopcroft–Kerr 1971 ist nicht ohne weiteres eine Quelle für die universelle untere Schranke; der klassische exakte Wert über F₂ ist von dem allgemeinen Körperfall zu unterscheiden. Alekseyev, *On the complexity of multiplication of matrices of small size*, J. Algorithms 6 (1985), 71–85, betrifft insbesondere den kleinen Fall m=3; Alekseev–Smirnov, Proc. Steklov Inst. Math. 282 (2013), 123–139, den Fall m=4. Diese älteren Arbeiten wurden nicht im Original vollständig gelesen. Der Shitov-Text ist ein Preprint, keine unabhängige Bestätigung seines Begutachtungsstatus.

**hergeleitet (Prosa)** — Der folgende Kern rekonstruiert Shitovs Argument in einer einheitlichen Notation. Sei B die lineare Abbildung der Eingabematrix Z in K^r, W die lineare Ausgabematrix, D(A) die Diagonalmatrix der α_t(A). Exaktheit bedeutet

$$W D(A) B(Z)=AZ.$$

Nullsummanden können entfernt werden. Über einer unendlichen Erweiterung kann durch Wahl eines invertierbaren A und Skalierung D(I)=I erreicht werden; zusätzlich lässt sich im Rang-eins-Orbit E₁₁ die Wahl so treffen, dass D(E₁₁) invertierbar ist (die endlich vielen nichttrivialen Linearformen verschwinden nicht identisch auf Rang-eins-Matrizen). Genauer kann man nach der Wahl von I eine Zerlegung I=P+(I−P) in zwei Rang-eins-Projektoren wählen, wobei alle α_t(P)≠0; die Menge der Rang-eins-Projektoren spannt den Matrixraum, auch in Charakteristik 2. Zum Nachweis: E₁₁, E₂₂ sowie E₁₁+E₁₂, E₁₁+E₂₁ sind solche Projektoren. Alle liegen im Konjugationsorbit von E₁₁; dieser ist über dem algebraischen Abschluss irreduzibel. Damit sind die endlich vielen offenen Bedingungen gemeinsam erfüllbar. Eine Untergrenze nach Körpererweiterung gilt auch vor der Erweiterung.

**hergeleitet (Prosa)** — Schreibe U₂ für den m-dimensionalen Eingaberaum mit nur zweiter Zeile. J=D(E₁₁)B(U₂) liegt in ker W und hat Dimension m. Die Ausgabeflattening ist surjektiv, also dim ker W=r−2m und dim Q=r−3m für Q=(ker W)/J. Für v∈U₂ definiere

$$k_1(v)=D(E_{12})B(v)-D(E_{11})B(E_{12}v),\qquad k_2(v)=D(E_{21})B(v).$$

Beide liegen in ker W. Die Abbildung v↦([k₁(v)],[k₂(v)])∈Q² ist injektiv: Sei k₁(v)=D(E₁₁)B(v′), k₂(v)=D(E₁₁)B(v″), mit v′,v″∈U₂. Dann gilt nach Kommutation der Diagonaloperatoren und Kürzen von D(E₁₁)

$$D(E_{21})[B(E_{12}v)+B(v')]=D(E_{12})B(v'').$$

Anwendung von W ergibt E₂₁E₁₂v=E₁₂v″, denn E₂₁v′=0. Die linke Seite hat nur zweite Zeile und ist dort v, die rechte nur erste. Also v=0. Daraus m≤2(r−3m), folglich r≥⌈7m/2⌉.

**hergeleitet (Prosa)** — Das ist keine Spalteninduktion. Der Preis des Quotienten Q wird durch zwei kommutierende Operatoren gleichzeitig gezählt. Entscheidend ist, dass zwei komplementäre Ausgabezeilen die Gleichung nach Anwendung von W trennen. Es werden keine 7 Produkte in zwei konkreten Spalten identifiziert. Der Analogieschluss „Strassen-Bausteine sind aus jedem kurzen Verfahren herauslösbar“ ist nicht Teil dieses Arguments.

**hergeleitet (Prosa)** — Für ⟨3,2,m⟩ kann man die zweizeilige Rechnung mit zwei gewählten Ausgabezeilen wiederholen. Die Ausgabe hat nun Dimension 3m, und nach Quotientieren des m-dimensionalen J bleibt dim Q=r−4m. Dieselbe Injektion liefert nur m≤2(r−4m), also r≥4,5m. Um die dritte Ausgabezeile zu verwerten, müssen die beiden Paare von Quotientenabbildungen gekoppelt werden (Yang, siehe §2); sie sind nicht zwei unabhängige Kopien desselben Budgets. Insbesondere wäre es unzulässig, m zweimal zu zählen, ohne die gemeinsame Schnittmenge der Bilder zu kontrollieren.

**hergeleitet (Prosa)** — Weitere unendliche exakt bekannte triviale Formate sind ⟨a,1,m⟩ mit Rang am (äquivalent ⟨a,m,1⟩ nach zyklischer Permutation): das Ausgabeflattening hat Rang am, und die Schulbuchzerlegung hat genau am Summanden. Hier ist keine Kompression für die untere Schranke nötig. Aus den kleinen exakten Werten der nichttrivialen Formate ⟨n,2,m⟩ mit n≥3 folgt dagegen keine solche allgemeine Rate. Ich habe keinen zweiten nichttrivialen allfeldigen Satz mit zwei festen Dimensionen aus den gelesenen Quellen identifiziert; das ist keine Vollständigkeitsbehauptung über die Literatur.

## 2. Yangs Rate und korrekte Induktionsarithmetik

**übernommen (Quelle)** — J. Yang, *New lower bounds on tensor rank of (2,n,m) matrix multiplication with GPT-6*, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393), v1-Volltext auch [ResearchGate](https://www.researchgate.net/publication/414316486_New_lower_bounds_on_tensor_rank_of_2nm_matrix_multiplication_with_GPT-6), §3, Lemma 9 und Beweis des Hauptsatzes. In der Projektnotation ist die v3-Schranke für m≥3 `⌈(24m+2)/5⌉`; entnommen aus den zugelassenen Ergebnisdateien und der Wegekarte. Die v3-Vollfassung konnte extern nicht vollständig abgerufen werden; die nachfolgende Ratenrechnung betrifft den linearen Kern der v1-Argumentation, nicht die Herkunft des additiven +2 in v3.

**hergeleitet (Prosa)** — In der rechteckigen Normalform (eine invertierbare D(E₀₀), kein D(I) nötig) sei J der von D(E₀₀)B(U₂) gebildete Raum, Q=(ker W)/J, q=r−4m. Im Quotienten seien F₁,F₂:U₂→Q die Bilder von D(E₁₀)B und D(E₂₀)B. Definiere L(u,v)=F₁u+F₂v, H(u)=(F₁u,F₂u), l=rk L, h=rk H. Mit den Korrekturabbildungen G_i(v)=[D(E_{i1})B(v)−D(E_{i0})B(E₀₁v)] (Zeilenindex i=1,2) verwendet Yang eine Injektion auf U₂² und einem Komplement von ker H, mit Ziel im L ⊕ Q²; ihre Komponenten sind in dieser Notation L(u,v), −G₁u+F₂z, −G₂v−F₁z. Der Kern des Abschätzens lautet

$$2m+h\le l+2q,\qquad l\le 2h,\qquad l\le q.$$

Die erste Ungleichung ist Yangs Injektionsschritt (Quelle oben), die beiden letzten folgen durch Dimension des Summenbildes und des Zielraums. Somit 2m≤(5/2)q und r≥24m/5.

**hergeleitet (Prosa)** — Eine exakte Slack-Identität macht den Verlust sichtbar. Setze s₀=l+2q−2m−h, s₁=q−l, s₂=2h−l. Alle sind nichtnegativ. Dann

$$\boxed{5r-24m=2s_0+s_1+s_2.}$$

Für r≥5m müsste diese Summe mindestens m betragen; für r≥(24/5+ε)m müsste sie mindestens 5εm betragen. In der scharfen Relaxation können alle drei Slacks verschwinden. Der zusätzliche Preis müsste also linear in m erzwungen werden. Keine der drei Dimensionen zählt von sich aus eliminierte Summanden. Yang liefert eine Rate für die Ranguntergrenze, nicht einen nachgewiesenen Kompressionsschritt mit derselben Rate.

**hergeleitet (Prosa)** — Schreibe R(m)=R_K(⟨3,2,m⟩) für einen festen Körper. Für eine exakte Restriktion, die k Spalten und d verschiedene Produkte entfernt, gilt immer

$$r\ge d+R(m-k).\tag{2.1}$$

Falls für jede minimale Zerlegung ab einer festen Schwelle m₀ ein 1≤k≤m−3 mit d≥ck existiert, ergibt Iteration bzw. starke Induktion

$$R(m)\ge cm-C_K,\qquad C_K=\max_{3\le j<m_0}(cj-R(j),0).$$

Ein minimaler Restalgorithmus darf jeweils neu gewählt werden; dieselben Produkte dürfen nicht mehrfach als wegfallend gezählt werden. Die resultierende Summe der Breitenabnahmen ist m−j. Ein uniformes c>1647/340≈4,844118 würde den im Auftrag genannten in Arbeit befindlichen Wert übertreffen; c=39/8 oder 49/10 sind konkrete Ziele oberhalb auch beider dort genannten LP-Decken.

**hergeleitet (Prosa)** — Die Formulierung `d≥ck−o(m)` allein reicht NICHT: Bei k=1 und Fehler c ist sie bereits durch d≥0 erfüllt. Bei wiederholten Schritten mit Breiten m_i und k_i muss die Summe der Fehler o(m_start) sein, nicht jeder Fehler bloß o(m_i). Zwei ausreichende Varianten sind:

- k_i≥η m_i für eine feste η>0 und ein uniformer Fehler e(m_i)=o(m_i). Für große m_i ist e(m_i)≤ε m_i≤(ε/η)k_i; die kleinen Restbreiten kosten insgesamt O_ε(1).
- d≥(c−ε)k für jedes ε>0 ab einer von ε abhängigen festen Schwelle, unabhängig von der Wahl des k. Dann liefert die Induktion liminf R(m)/m≥c−ε und ε→0.

**hergeleitet (Prosa)** — Noch direkter: Für jedes feste K ist R subadditiv (Spaltenblöcke werden unabhängig behandelt, die erste Matrix bleibt gemeinsam). Daher existiert die asymptotische Steigung ρ_K und ist das Infimum der Quotienten R(j)/j. Ein Gegenverfahren bei einer festen Breite j≥3 mit Defizit δ=5j−r>0 liefert durch Wiederholen die Steigung höchstens 5−δ/j. Eine Steigung 5, auch nur über eine unbeschränkte Teilfolge mit sublinearem Gesamtverlust, impliziert folglich die Hopcroft–Kerr-Aussage für jedes m≥3. Für einen kleinsten Gegenfall genügt ein einziger verlustfreier Schritt d≥5k mit m−k≥3. Ein Satz, der nur für kleinste Gegenfälle eine suboptimale Rate c<5 liefert, hingegen ergibt nicht automatisch eine allgemeine asymptotische Untergrenze c; dafür braucht man die entsprechende Quantifizierung über minimale Algorithmen oder eine eigene Minimalgegenbeispiel-Formulierung für R(m)<cm−C.

## 3. Exakter Kompressionsmechanismus: zwei gekoppelte Trägerraummatroiden

### 3.1 Kriterium für die Existenz eines gemeinsamen Basiswechsels

**hergeleitet (Prosa)** — Sei E=K^m der gemeinsame Spaltenraum (Zeilen der Eingabe werden als Vektoren in E aufgefasst). Aus dem t-ten Produkt bilden wir

$$V_t=\operatorname{rowspan}(v_t)\subseteq E^*,\qquad W_t=\operatorname{rowspan}(w_t)\subseteq E.$$

Hier ist w die im Repo gespeicherte 3×m-Ausgabematrix, keine transponierte Matrix. Wähle eine direkte Zerlegung E=S⊕D mit dim D=k. Eingabe: alle Zeilen in S. Ausgabe: Projektion auf S entlang D. Da A nur die Zeilen mischt, entsteht exakt ⟨3,2,m−k⟩, nicht ein beliebiger Resttensor. Ein Summand verschwindet genau dann, wenn V_t⊆S^⊥ oder W_t⊆D (Nullformen ausgenommen; diese wären bereits entfernt). Beide Möglichkeiten zählen zusammen nur einmal.

**hergeleitet (Prosa)** — **Lemma (gepaarte Trägerkosten).** Für zwei beliebige, nicht notwendig disjunkte Indexmengen I,J setze V=∑_{t∈I}V_t, W=∑_{t∈J}W_t, a=dim V, b=dim W und p=rk(V×W→K), den Rang der natürlichen Auswertungspaarung. Es existiert eine Zerlegung E=S⊕D, dim D=k, mit V⊆S^⊥ und W⊆D genau dann, wenn

$$\boxed{\kappa(I,J):=a+b-p\le k\le m.}\tag{C}$$

Notwendigkeit: W⊆D, und die Restriktion V→D* ist injektiv, weil V auf S verschwindet. Die Paarung mit W liefert Rang p; die k−b weiteren Dimensionen können den Rang um höchstens k−b erhöhen. Also a≤p+k−b.

Hinreichend: E→V* durch Auswertung ist surjektiv. Ergänze eine Basis von W durch a−p Vektoren, deren Bilder die Auswertung von W zu V* ergänzen. Die Vektoren sind modulo W unabhängig; der erzeugte Raum D₀ hat Dimension b+a−p und die Restriktion V→D₀* ist injektiv. Erweitere D₀ zu D der Dimension k. Dann hat D∩V^⊥ Dimension k−a. Wähle S als Komplement davon in V^⊥, welches Dimension m−a hat. So dim S=m−k und S∩D=0. Alle Schritte sind gewöhnliche lineare Algebra über K, auch in Charakteristik 2 und über endlichen Körpern.

**hergeleitet (Prosa)** — Der Begriff „Kosten“ ist wörtlich: κ ist die kleinste Anzahl entfernter Spalten, die gleichzeitig alle beabsichtigten Eliminierungen erlaubt. Die Summe a+b wäre zu teuer, die Zahl max(a,b) im Allgemeinen zu optimistisch. Beispielsweise kosten zwei eindimensionale Träger mit verschwindender Paarung zwei Spalten, mit nichtverschwindender Paarung nur eine. Die gemeinsame Basisänderung ist unverzichtbar. Unabhängige Tests der beiden Slots ohne p können einen falschen Eliminationsnachweis produzieren.

### 3.2 Endliche vollständige Charakterisierung des Maximums

**hergeleitet (Prosa)** — Definiere für einen Raum V⊆E* die Menge A(V)={t:V_t⊆V}, analog B(W)={t:W_t⊆W}. Dann ist das gesuchte Maximum

$$M_k=\max_{\dim V+\dim W-\operatorname{rk}\langle V,W\rangle\le k}|A(V)\cup B(W)|.\tag{3.1}$$

Es genügt, V und W jeweils über den Summen der ursprünglichen Trägerräume laufen zu lassen. Denn aus jeder tatsächlich realisierten Restriktion erhält man diese kleineren Räume, indem man nur die Träger der dabei getöteten Terme spannt. Umgekehrt realisiert (C) für jedes zulässige Paar eine Restriktion, die wenigstens die Vereinigung tötet. Dies gilt auch über unendlichen Körpern: Es ist eine endliche Aufzählung von Teilmengensummen, keine Stichprobe auf der Grassmannschen Varietät. Für k=1 werden lediglich die tatsächlich auftretenden Geraden (und Nullraum) benötigt. Für die vier HK-Verfahren wird diese vollständige Aufzählung unten ausgeführt.

**hergeleitet (Prosa)** — Als algorithmische Form kann man zu jedem Paar die zugehörigen Mengen A(V), B(W) mittels Bitmengen speichern. Überlappungen werden genau einmal gezählt. Der Rang p ist die gewöhnliche Matrix mit Einträgen v_i(w_j), für Basen der beiden Räume. Eine Restriktion mit Rate c ohne Verlust existiert genau dann, wenn ein Paar mit |A(V)∪B(W)|≥ck und κ≤k≤m−3 existiert. Für ein nichtleeres Paar kann man normalerweise k=κ wählen. Ein zusätzlicher Input-/Output-Pivot ist nicht frei: Er muss entweder in dieses Paar eingerechnet oder als nachweislich exakte Umformung des Resttensors gesondert behandelt werden.

### 3.3 Doppelzählung der Randterme: ein erster struktureller Spezialfall

**hergeleitet (Prosa)** — Für eine feste Zerlegung E=S⊕D seien L_S und L_D die Mengen der Terme, die bei Restriktion auf S bzw. D nicht verschwinden. Schreibe b_* = |L_S∩L_D| (beidseitig aktive Terme) und z_* = r−|L_S∪L_D| (beidseitig verschwindende Terme). Es gilt exakt

$$r=|L_S|+|L_D|-b_*+z_*,$$

$$d_S=r-|L_S|=|L_D|-b_*+z_*\ge R(k)-b_*+z_* .\tag{3.2}$$

Ein beidseitig aktiver Term hat in beiden Slots nichttriviale Projektionen auf beide Blöcke. Ist mindestens ein Slot jedes Terms vollständig in jeweils einem der beiden Blöcke lokalisiert (Dualblöcke im Eingabeslot), dann b_*=0. Für ein hypothetisches kleinstes Gegenverfahren mit 3≤k≤m−3 gilt nach Minimalität R(k)=5k. In diesem klar umrissenen Spezialfall liefert (3.2) d_S≥5k, also einen Widerspruch. Das ist kein allgemeiner Satz über alle Verfahren, wohl aber eine genaue trennbare Klasse. Sind die beiden Blöcke ≥3 und ist das Gegenverfahren um δ=5m−r zu kurz, folgt allgemeiner

$$\boxed{\delta\le b_*-z_* .}\tag{3.3}$$

**hergeleitet (Prosa)** — Diese Identität ist eine echte zweifache Restriktionszählung mit korrektem Überlappungsterm. In einer Klasse, in der für jedes Verfahren eine makroskopische Zerlegung mit b_*=o(m) und bereits optimalen kleineren Rängen existiert, wird aus (3.2) Rate 5−o(1). Achtung: Ohne die unabhängige untere Schranke R(k)≈5k ist dies zirkulär; bei bloßem Yang-Basissatz liefert (3.2) nur 24/5 abzüglich Randkosten. Ein sinnvoller asymptotischer Weg wäre daher, eine vollständige Blockzerlegung in feste exakt bekannte Breiten ≥3 zu konstruieren, mit einer Summe aller Überlappungskosten o(m). Die heute vorliegende Defektbuchhaltung zeigt diese Blockzerlegung nicht.

## 4. Anschluss an die vorhandenen Projektmechanismen

### 4.1 Paarraum- und Defektbuchhaltung

**übernommen (Quelle)** — Wegekarte §4.3: Im dortigen SC/FE-Rahmen ist D_def=n−g−d−e=3(5m−r)=3(ℓ−m−Δ_A). Das ist eine Identität der globalen Defizitbuchhaltung. B-036/B-037 (`ergebnisse/schranke-familie.md`, `ergebnisse/schranke-familie-3.md`) geben in m=5k+2 bzw. 5k+3 die Schranken 24k+11 bzw. 24k+16 (die zweite für k≥2); die Gewinne gegenüber der linearen Yang-Rate sind konstant. S7-09 §§1–3 beschreibt den Ersatz der einzelnen Geraden durch V₀ und die Dimensionsschranke dim K″+3m≤3dim K′+dim f₀(N). S10 beschreibt die Biorthogonalitäts-/Kernrechnung für e=0 sowie, dass die übertragene Zählung für n=4 kein neues Restprofil ausschließt. Es ist nicht legitim, den kleinen Familiengewinn pro entferntem Block einfach wiederholt zu addieren, solange der Block selbst nicht exakt extrahiert wurde.

**hergeleitet (Prosa)** — Die neue Trägerformulierung zeigt die fehlende Abbildung: Aus einer Defektdimension (z.B. dim K″−3m, einer Schnittdimension oder einem Raum V₀⊆K^r) muss eine Menge von ursprünglichen Summanden mit kleinen gemeinsamen V-/W-Trägern gewonnen werden. Ein Raum in K^r der Dimension h braucht keineswegs h Einheitsvektoren zu enthalten; er kann sogar jeden Koordinatenvektor vermeiden. Eine Dimensionszahl in K^r lässt sich daher nicht als Zahl entfernter Produkte abrechnen. Ebenso ist die Größe p in (C) eine *Paarung derselben gewählten Indexgruppen*, keine Summe unabhängig optimierter Rangdefekte. Die Identität für D_def gibt eine Zielgröße, aber noch keinen Trägerraumkompressionssatz.

**übernommen (Quelle)** — `versuche/V-R9-relativer-rangverlust.md`: Eine abstrakte Symmetrie T₁C₂=T₂C₁ kann mit T₁=id und T₂=Σ bei vollem Rang bestehen; der relative Rangverlust folgt nicht aus dieser Symmetrie allein. `versuche/V-K1-koszul-kette-untere-schranke.md`: Die vorhandenen Kettenungleichungen liefern nur obere Schranken für den Kettenverlust, und auf den relevanten LP-Profilen kann v=0 sein; weitere Turmterme bringen neue Fehler, in Charakteristik 2 fehlen gewöhnliche Quadratableitungen. Diese Hindernisse werden durch (C) nicht beseitigt. Ein erneuter Ketten-/LP-Lauf ohne neue Aussage über wirkliche Indexträger ist daher nicht mein Vorschlag.

### 4.2 Y-Biorthogonalität und Defektgeraden

**übernommen (Quelle)** — `erkundung/radar/methodentransfer-antigravity.md`, §§1.1, 3: Bei Split-Flattening-Sättigung Δ_A=∑rk α_t−6m=0 erhält man für die Summandenmatrizen M_t und die invertierbare Gesamtmatrix P paarweise orthogonale Idempotenten M_tP⁻¹. In der dortigen Faktornotation (γ_t∈K^{m×3}, also Transposition von w_t) gilt α_t β_s γ_t α_s=δ_ts α_t. Der Bericht weist auch auf ein HK-Verfahren mit Δ_A=Δ_B=0 hin, so dass die Orthogonalitätsidentitäten allein nicht das kurze Gegenprofil ausschließen. Für Δ_A>0 gibt es eine Gram-Korrektur vom Rang Δ_A; sie ist noch keine Kostenschranke für gemeinsame Trägerräume.

**hergeleitet (Prosa)** — Der exakte Sättigungsschritt ist leicht zu erklären: P=∑ M_t ist invertierbar und ∑rk M_t=dim P. Damit ist die Summe der Bilder im Ziel direkt und vollständig. M_tP⁻¹ wirken als die zugehörigen Projektionen. Für Y-Terme, α_t=a_t b_t^T vom Rang 1, liefert das Kreuzprodukt nach Kürzung der nichtnullen Außenfaktoren

$$b_t^T\beta_s\gamma_t a_s=\delta_{ts}\quad(t,s\in Y).\tag{4.1}$$

Die Diagonalgleichung nutzt die Normierung α_t=a_t b_t^T; die Offdiagonalgleichung ist Null. Die Orthogonalität ist nicht automatisch eine gewöhnliche Biorthogonalität fester Vektoren in E: Der Eingabefaktor b_t^Tβ_s hängt von t und s ab, der Ausgabefaktor γ_t a_s ebenfalls. Auch bei einer Faser mit gemeinsamen b und a können die ausgewählten kontrahierten Vektoren dual sein, während die übrigen Zeilen der β_t,γ_t außerhalb ihres Spanns liegen. Genau diese übrigen Zeilen erhöhen a oder b in (C).

**offen** — Erster überprüfbarer Teilauftrag an der A-Familie und, wichtiger, an einer uniformen Klasse mit Δ_A=0: Finde aus den Kreuzidentitäten und dem tatsächlichen Defektgeradensystem eine Familie von Indexgruppen I,J, deren volle Träger (nicht nur α-kontrahierte Vektoren) a,b,p erfüllen. Prüfe getrennt (i) die paarweise Kostenungleichung a+b−p, (ii) die Zahl der verschiedenen Indizes und (iii) das Ausmaß, in dem nicht erfasste Terme die Gruppen koppeln. Eine lokale Faserklassifikation ist erst ein Schritt zur Rate, wenn die Gruppen über beliebiges m summierbar werden. Positiver Überschuss Δ_A soll dabei als globaler Preis für zusätzliche Dimensionen erscheinen, nicht als kostenlos mehrfach verwendbarer Defekt. Eine quantitative Kopplung dieser Art habe ich nicht hergeleitet.

### 4.3 Wu–Peng: Substitution außerhalb aktiver Träger

**übernommen (Quelle)** — `erkundung/radar/methodentransfer-antigravity.md` §1.2 referiert Wu–Peng (hexagon:2612.00461v1, Lemma 3.1, §6): Bei Auswahl einer Menge S mit s Indizes und einer zu eliminierenden Linie u kann die Dimension der außerhalb S auf u aktiven B-Faktoren als b−p erfasst werden; dann ap≤s. Daraus resultiert eine Pivotzählung der Form r′≤r−s−b+p unter den dortigen Voraussetzungen. Hinzu kommt die Doppelzählung aktiver Träger mit Sylvester-Rangungleichungen. Die eigentliche binäre Doppelzählung benutzt die endliche Zahl von Linien in F₂-Räumen. Die externe Arbeit wurde hier nicht im Original durchgerechnet; dies ist eine Übernahme aus dem Radartransfer, keine Bestätigung der behaupteten Reichweite.

**hergeleitet (Prosa)** — Eine Pivotelimination ist stärker als das bloße Nullsetzen bereits vorhandener Summanden, weil sie eine Änderung der restlichen Koeffizienten erlaubt. Sie darf nur dann in (2.1) eingesetzt werden, wenn der erhaltene Tensor nachweislich gerade das vollständige kleinere Matrixmultiplikationsformat ist; ein Rest mit zusätzlichen gemischten Blöcken genügt nicht. Für die direkte Restriktion ist (C) exakt. Für eine Wu–Peng-artige Doppelzählung bietet (3.2) einen sauberen Ausgangspunkt: Die Kostensumme der beiden Substitutionen ist um b_*−z_* zu korrigieren. Ohne Kontrolle dieser Größe gibt es kein additives 5k-Konto. Die binäre Anzahl von Linien ist zudem nicht auf eine unendliche Erweiterung übertragbar; der körperunabhängige Pivotkern und die Spezialzählung über F₂ sind getrennt zu behandeln.

### 4.4 Mehrere Spalten und exakte statt grenzrangfeste Geometrie

**hergeleitet (Prosa)** — Unterraumkompression ist nicht die Summe von k optimalen Einspaltenkompressionen. Die zugehörigen Räume können erst im Paket günstig werden. So können bei k=3 alle 15 Terme eines echten 3-Spalten-Blocks gemeinsam verschwinden, auch wenn keine Linie fünf Terme tötet. Umgekehrt garantieren viele kleine günstige Paare keinen günstigen gemeinsamen Basiswechsel: Bei Vereinigung können neue Kreuzpaarungen entstehen oder verschwinden. Man muss κ für das ganze Paket rechnen oder die Restriktionen wirklich nacheinander durchführen und jeweils die verbleibenden Summanden verwenden.

**übernommen (Quelle)** — Wegekarte §3, PDF `gemini-deep-research-barrieren.pdf`, insbesondere S. 1–2 und 17–20: Über ℂ liegt der Grenzrang unter 14m/3+O(1). Die methodischen Vorschläge über Matrixbüschel, Minimalindizes und geteilte Potenzen sind nur dann relevant, wenn sie die Exaktheit der Zerlegungsfaktoren festhalten. In (C) wird ein tatsächliches D und ein tatsächliches S konstruiert; es wird keine degenerierende Basis und keine nur generisch gültige Eliminierung benutzt. Der PDF-Bericht belegt nicht den benötigten relativen Rangverlust im Projekt; insbesondere darf eine Kontrolle relativ zu d_Y nicht als Kontrolle relativ zu d_Ω ausgegeben werden (vgl. Wegekarte §3.5).

## 5. Vollständige Gegenprobe an den vier HK-Verfahren

**übernommen (Quelle)** — `verfahren/README.md` und die vier Dateien `verfahren/3x2x5-r25-hk71.json`, `3x2x6-r30-hk71.json`, `3x2x7-r35-hk71.json`, `3x2x8-r40-hk71.json`. Alle vier verwenden ganze Koeffizienten (ring Z). Die Dateien sind Rekonstruktionen bzw. Konstruktionen nach HK71; die nachfolgenden Befunde beziehen sich auf die gespeicherten konkreten Zerlegungen, nicht auf sämtliche Hopcroft–Kerr-Varianten.

**hergeleitet (Prosa)** — Rechnung über ℚ, ohne Rundung: Jede Brent-Koeffizientengleichung wird mit BigInt überprüft. Für jedes k=1,…,m−3 werden sämtliche durch V_t bzw. W_t erzeugten Räume der Dimension ≤k aufgeführt. Die maximalen Vereinigungskardinalitäten werden mittels (C) ermittelt. Es gibt keine Annahme, dass eine optimale Basis die Standardbasis sein muss. Der Beleg für die Vollständigkeit steht in §3.2. Resultat:

| m | r | M₁ | M₂ | M₃ | M₄ | M₅ | kleinstes k mit M_k≥5k |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 25 | 4 | 9 | — | — | — | keines |
| 6 | 30 | 4 | 9 | 15 | — | — | 3 |
| 7 | 35 | 4 | 9 | 14 | 19 | — | keines |
| 8 | 40 | 4 | 9 | 14 | 19 | 24 | keines |

**hergeleitet (Prosa)** — Für jede Zeile und jedes k hat das Maximum einen Zeugen mit D=span(e₁,…,e_k), S=span(e_{k+1},…,e_m); die Indizes der getöteten Summanden stehen in der Rohausgabe. Insbesondere werden im 30-Produkte-Verfahren beim Entfernen der ersten drei Spalten die Produkte 1 bis 15 eliminiert. Es bleiben 15, genau die HK-Zahl für m−k=3. Das entspricht der direkten 3+3-Blockstruktur dieses konkreten Verfahrens. Dagegen kostet bei m=7 und m=8 selbst der größte zulässige optimale Block einen Summanden gegenüber 5k. Die maximale beobachtete Rate ist bei m=5 gleich 9/2, bei m=6 gleich 5, bei m=7 gleich 19/4 und bei m=8 gleich 24/5.

**hergeleitet (Prosa)** — Diese Maxima gelten in jedem Körper der Charakteristik null, nicht nur für rationale Basiswechsel: Jede im Optimalitätskriterium auftretende Summe von Trägern wird aus den ursprünglichen ganzzahligen Zeilen erzeugt. Alle einschlägigen Ränge und Paarungsränge sind unter Körpererweiterung invariant. Umgekehrt können die rationalen Zeugen nach jeder Körpererweiterung verwendet werden. Die Rechnung ist keine Positivcharakteristik-Aussage: Modulo Primzahlen können Ränge und Paarungen springen. Die expliziten Koordinatenzeugen bleiben mindestens so gut, weil Nullkoeffizienten Null bleiben; die Optimalitätsobergrenzen sind ohne neue Rechnung dort nicht abgesichert.

**hergeleitet (Prosa)** — Dies widerlegt die Aussage „jedes optimale Verfahren dieser vier Breiten erlaubt einen verlustfreien zulässigen Abbau“. Es widerlegt NICHT die Aussage des Auftrags für hypothetische minimale Gegenverfahren oder nur hinreichend große Breiten. Insbesondere ist der Verlust eines einzelnen Terms bei m=7,8 keine asymptotische Barriere gegen 5−o(1). Die Gegenprobe ist aber eine strikte Warnung gegen jede automatische Einspaltenelimination oder die Gleichsetzung von Δ_A=0 mit trennbaren Spaltenblöcken.

## 6. Präziser nächster Satz und Abbruchkriterium

**offen** — **Zielsatz P(c)** für c=39/8 (oder 49/10): Für jedes minimale Verfahren über K der Breite m≥m₀, das r<cm−C hat (alternativ alle minimalen Verfahren im entsprechenden kurzen Bereich), existieren disjunkte Indexgruppen I,J mit

$$1\le\kappa(I,J)\le m-3,\qquad |I|+|J|\ge c\,\kappa(I,J).\tag{P(c)}$$

Ein positives Resultat dieser Form für alle Breiten und Körper, mit einer festen Anfangsschwelle, gäbe die Steigung c durch §2. Die Restriktion selbst ist bereits durch (C) hergestellt. Für das Fernziel 5 genügt dieselbe Aussage mit c=5 ausschließlich für kleinste Gegenverfahren. In der asymptotischen Version ist eine Fehlerklausel nur mit kontrolliertem Gesamtverlust zulässig. Disjunktheit kostet nichts: Man kann doppelt gezählte Indizes aus einer Gruppe entfernen, wodurch κ nicht steigt, da die Bedingung schwächer wird.

**offen** — **Erster struktureller Teilauftrag**, nicht ein weiterer Kleinfall: Untersuche das exakte Δ_A=0-System mit beliebigem m, unter der Gegenhypothese `kein Paar erfüllt P(c)`. Für jede Paarung (I,J) mit κ≤m−3 gilt dann |I∪J|<cκ. Diese Ungleichungen sind überprüfbare, direkt auf den originalen Faktoren formulierte notwendige Bedingungen für einen nichtkomprimierbaren kurzen Kandidaten. Der erste mathematische Schritt ist eine strukturelle Folgerung daraus zusammen mit (4.1), z.B. eine Trägerdimensionenabschätzung, die entweder eine günstige Vereinigung von Fasern liefert oder bereits eine lineare untere Schranke für r erzwingt. Besonders aussichtsreich sind die **vollen** V-/W-Räume von Y-Fasern und der Preis der übrigen Zeilen relativ zu ihren kontrahierten dualen Bildern. Separat zu testen ist, ob der positive Gram-Überschuss genau einen summierbaren Preis für diese Zusatzrichtungen liefert. Dies sind konkrete offene Behauptungen, keine angenommenen Sätze.

**hergeleitet (Prosa)** — Als erste Testinvariante kann ein Autor zu einer vorgeschlagenen Faserfamilie die Tabelle `(Anzahl Indizes, a, b, p, κ, |I∪J|−cκ)` erstellen. Übersteigt der letzte Wert null, liefert (C) die tatsächliche Basis. Werden nur kontrahierte Ränge angegeben, ist das Glied nicht vollständig. Liefert eine Fasergruppe nicht genügend Gewinn, kann ihre Vereinigung mit anderen Gruppen geprüft werden, ohne jedes Mal ein neues LP aufzubauen. Die vier HK-Gegenproben sind dabei negative Kontrollen; ein Lemma, das auf deren Voraussetzungen anwendbar wäre und trotzdem M₁≥5 behauptet, ist falsch.

**offen** — Abbruch: Wenn der Ansatz lediglich die bekannte abstrakte Quotientendimension, dieselben kleinen Restfälle, oder eine LP-Zeile ohne Verbindung zu V_t und W_t reproduziert, ist kein Kompressionsfortschritt erreicht. Ein globaler Hindernissatz für alle exakten Eliminationsmethoden oberhalb 24/5 wurde hier nicht gefunden. Das Resultat ist (c), nicht (a) im universellen Sinn und nicht (b) als allgemeine Barriere. Die neue bedingte Trennbarkeitsaussage §3.3 ist eine Spezialklasse, deren Auftreten im hypothetischen Gegenprofil noch zu erzwingen wäre.

## 7. Quellen- und Leseprotokoll

**übernommen (Quelle)** — Interne Fundstellen, sämtlich vom genannten Commit; die jeweils verwiesenen weiteren internen Dateien wurden nicht geöffnet:

- Auftragsdatei; `CLAUDE.md`; `versuche/README.md`; `versuche/V-R9-relativer-rangverlust.md`; `versuche/V-K1-koszul-kette-untere-schranke.md`.
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md`, §§1.6, 3, 4, 6.4, 6.6, 7: exakte Rangfamilie, Grenzrangbarriere, Defizitidentität, Kompressionsauftrag und Grenzen. §§4.2–4.3 und 7 gesondert abgerufen.
- `erkundung/s7-einschaetzung.md`, insbesondere §§1–3; `erkundung/s10-einschaetzung.md`, insbesondere Familienargument, Ψ-Biorthogonalität, Grenzen der n=4-Übertragung.
- `erkundung/radar/radar-2026-12-06.md`; `erkundung/radar/methodentransfer-antigravity.md`, §§1.1–1.2, 3: Split-Flattening, Gram-Korrektur und Pivottechnik. Angaben zu fremden aktuellen Arbeiten sind Sekundärangaben, soweit nicht ausdrücklich unten als extern gelesen genannt.
- `erkundung/literatur/gemini-deep-research-barrieren.pdf`, Blob `db3ff02c612558c9f68f95fc1320b6a08d6caa5e`: Textströme aller 26 Seiten aus dem PDF extrahiert, besonders S. 1–2, 17–20 ausgewertet. Webzugriff auf das PDF und eine Seitenbildkontrolle waren nicht erfolgreich; keine vollständige visuelle Lesung und keine unabhängige Überprüfung aller dort zitierten Arbeiten. Die numerische Lage aus dem Auftrag hat Vorrang vor älteren Schrankenangaben des Berichts.
- `ergebnisse/schranke-familie.md`; `ergebnisse/schranke-familie-3.md`, Aussagen und Argumentationskerne; kein eigener Check der dort verlinkten Lean-Dateien.
- `verfahren/README.md` und die vier HK-JSON-Dateien; alle vier vollständig als strukturierte Daten gerechnet.

**übernommen (Quelle)** — Extern gelesen: Shitov (2026), Theorem 2, §§3–4, und Yang (2026), v1, §3/Lemma 9 (Links in §§1–2). Yang v3: bibliographische Angabe und Schrankenformel über Projektquellen, kein vollständiger externer Zugriff. Klassische Vergleichsquellen: J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, SIAM J. Appl. Math. 20 (1971), 30–36; ältere Alekseyev-/Alekseev–Smirnov-Arbeiten siehe §1. Diese wurden bibliographisch eingeordnet, nicht vollständig gelesen. Für Wu–Peng und die neueren Methodenberichte kein eigenständiger Primärquellenbeleg in dieser Arbeit. Keine universelle Neuheitsbehauptung für das elementare Trägerkriterium (C); die eigene Herleitung ist unabhängig von seiner möglichen Bekanntheit.

**offen** — Lesegrenzen: Mehrere lange Markdown-Dateien wurden vollständig vom Connector abgerufen, aber die Werkzeugausgabe war teilweise gekürzt; nicht jeder Absatz dieser Dateien ist unabhängig im Modellkontext nachgelesen. Die oben genannten tragenden Passagen wurden ausgewertet bzw. gesondert abgerufen. Die verbotenen Pfade wurden nicht gezielt geöffnet; Zitate und Verweise darauf innerhalb erlaubter Dateien wurden nicht weiterverfolgt. Die Modellkontexte früherer Projektarbeiten wurden nicht als Beleg verwendet. Keine Lean-Formalisation, kein externer Begutachtungsnachweis, keine neue allgemeine Untergrenze. Die endlichen Rechnungen sind exakt, ihre Reichweite ist in §5 angegeben.

## Anhang A. Rechenprogramm

**hergeleitet (Prosa)** — Der folgende JavaScript-Code entspricht dem tatsächlich auf den per Connector abgerufenen vier JSON-Objekten ausgeführten BigInt-Kern. Zur lokalen Reproduktion wird lediglich die Eingabe durch `readFileSync` und die Ausgabe durch `console.log` ersetzt. Als `.mjs` im Wurzelverzeichnis eines Checkouts des oben genannten Commits ausführen: `node kompression.mjs`. Keine weiteren Dateien werden gelesen. `rr` liefert kanonische primitive ganzzahlige Zeilen einer rationalen reduzierten Zeilenbasis (Pivot darf von 1 verschieden sein); jede Elimination ist kreuzmultipliziert. Der Suchraum wird nach strikt wachsender Dimension aufgebaut. Die sortierte obere Schranke x.n+y.n ermöglicht das Überspringen von Paaren, die den aktuellen Rekord nicht übertreffen können. Keine heuristische Kürzung.

```javascript
import { readFileSync } from 'node:fs';
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function norm(a){
  let g=a.reduce(gcd,0n);
  if(!g)return a;
  if(a.find(x=>x!==0n)<0n)g=-g;
  return a.map(x=>x/g);
}
function rr(M){
  let B=[];
  for(let a of M){
    a=norm(a);
    for(let b of B){
      let j=b.findIndex(x=>x!==0n);
      if(a[j])a=norm(a.map((x,i)=>x*b[j]-a[j]*b[i]));
    }
    let j=a.findIndex(x=>x!==0n);
    if(j<0)continue;
    B=B.map(b=>b[j]?norm(b.map((x,i)=>x*a[j]-b[j]*a[i])):b);
    B.push(a);
    B.sort((a,b)=>a.findIndex(x=>x!==0n)-b.findIndex(x=>x!==0n));
  }
  return B;
}
const key=B=>B.map(a=>a.join(',')).join(';');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
function flats(A,K){
  let buckets=Array.from({length:K+1},()=>new Map());
  buckets[0].set('',[]);
  let G=[...new Map(A.map(B=>[key(B),B])).values()];
  for(let j=0;j<K;j++)for(let B of buckets[j].values())for(let C of G){
    let D=rr([...B,...C]);
    if(D.length>j&&D.length<=K)buckets[D.length].set(key(D),D);
  }
  return buckets.map(bucket=>[...bucket.values()].map(B=>{
    let mask=0n,n=0;
    A.forEach((C,i)=>{
      if(C.length<=B.length&&rr([...B,...C]).length===B.length){
        mask|=1n<<BigInt(i);n++;
      }
    });
    return {B,mask,n};
  }));
}
function pop(x){let n=0;while(x){x&=x-1n;n++;}return n;}
for(let m of [5,6,7,8]){
  let path=`verfahren/3x2x${m}-r${5*m}-hk71.json`;
  let d=JSON.parse(readFileSync(path,'utf8')),P=d.products;
  let exact=true;
  for(let a=0;a<3;a++)for(let b=0;b<2;b++)
  for(let c=0;c<2;c++)for(let e=0;e<m;e++)
  for(let f=0;f<3;f++)for(let g=0;g<m;g++){
    let s=P.reduce((s,p)=>s+BigInt(p.u[a][b])*BigInt(p.v[c][e])
                          *BigInt(p.w[f][g]),0n);
    if(s!==BigInt(+(a===f&&b===c&&e===g)))exact=false;
  }
  let V=P.map(p=>rr(p.v.map(a=>a.map(BigInt))));
  let W=P.map(p=>rr(p.w.map(a=>a.map(BigInt))));
  let K=m-3,F=flats(V,K),G=flats(W,K),results=[];
  for(let k=1;k<=K;k++){
    let A=F.slice(0,k+1).flat().sort((x,y)=>y.n-x.n);
    let B=G.slice(0,k+1).flat().sort((x,y)=>y.n-x.n);
    let best=-1,win=null;
    for(let x of A){
      if(x.n+B[0].n<=best)break;
      for(let y of B){
        if(x.n+y.n<=best)break;
        let n=pop(x.mask|y.mask);
        if(n<=best)continue;
        let a=x.B.length,b=y.B.length;
        if(a+b>k&&rr(x.B.map(v=>y.B.map(w=>dot(v,w)))).length<a+b-k)
          continue;
        best=n;
        win={V:key(x.B),W:key(y.B),
             kill:P.map((_,i)=>((x.mask|y.mask)>>BigInt(i))&1n?i+1:0)
                   .filter(Boolean)};
      }
    }
    results.push({k,best,...win});
  }
  console.log(JSON.stringify({m,exact,flatV:F.map(a=>a.length),
                              flatW:G.map(a=>a.length),results}));
}
```

## Anhang B. Rohausgabe

**hergeleitet (Prosa)** — Ungekürzte vier JSON-Ergebnisobjekte aus dem BigInt-Lauf. `flatV`/`flatW` zählen die verschiedenen erzeugbaren Unterräume nach Dimension einschließlich Nullraum. `V`, `W` sind die kanonischen Zeilenbasen des ersten maximierenden Paars, `kill` die 1-basierten Produktindizes; die Paarungsränge werden für jedes relevante Paar exakt berechnet. `exact:true` bedeutet alle Brent-Koeffizientenidentitäten über ℤ erfolgreich.

```jsonl
{"m":5,"exact":true,"flatV":[1,10,35],"flatW":[1,5,11],"results":[{"k":1,"best":4,"V":"1,0,0,0,0","W":"1,0,0,0,0","kill":[1,2,12,23]},{"k":2,"best":9,"V":"1,0,0,0,0;0,1,0,0,0","W":"1,0,0,0,0;0,1,0,0,0","kill":[1,2,3,4,11,12,13,15,23]}]}
{"m":6,"exact":true,"flatV":[1,12,54,110],"flatW":[1,6,15,20],"results":[{"k":1,"best":4,"V":"1,0,0,0,0,0","W":"1,0,0,0,0,0","kill":[1,2,8,13]},{"k":2,"best":9,"V":"1,0,0,0,0,0;0,1,0,0,0,0","W":"1,0,0,0,0,0;0,1,0,0,0,0","kill":[1,2,3,4,7,8,9,11,13]},{"k":3,"best":15,"V":"1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0","W":"1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0","kill":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]}]}
{"m":7,"exact":true,"flatV":[1,14,77,210,294],"flatW":[1,9,37,86,111],"results":[{"k":1,"best":4,"V":"1,0,0,0,0,0,0","W":"1,0,0,0,0,0,0","kill":[1,2,17,35]},{"k":2,"best":9,"V":"1,0,0,0,0,0,0;0,1,0,0,0,0,0","W":"1,0,0,0,0,0,0;0,1,0,0,0,0,0","kill":[1,2,3,4,15,16,17,18,35]},{"k":3,"best":14,"V":"1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0","W":"1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0","kill":[1,2,3,4,5,6,15,16,17,18,19,20,23,35]},{"k":4,"best":19,"V":"1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0;0,0,0,1,0,0,0","W":"1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0;0,0,0,1,0,0,0","kill":[1,2,3,4,5,6,7,8,15,16,17,18,19,20,21,22,23,24,35]}]}
{"m":8,"exact":true,"flatV":[1,16,104,352,660,672],"flatW":[1,11,59,182,344,382],"results":[{"k":1,"best":4,"V":"1,0,0,0,0,0,0,0","W":"1,0,0,0,0,0,0,0","kill":[1,2,18,38]},{"k":2,"best":9,"V":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0","W":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0","kill":[1,2,3,4,17,18,19,21,38]},{"k":3,"best":14,"V":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0","W":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0","kill":[1,2,3,4,5,6,17,18,19,20,21,22,24,38]},{"k":4,"best":19,"V":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0","W":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0","kill":[1,2,3,4,5,6,7,8,17,18,19,20,21,22,23,24,25,27,38]},{"k":5,"best":24,"V":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0","W":"1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0","kill":[1,2,3,4,5,6,7,8,9,10,17,18,19,20,21,22,23,24,25,26,27,28,30,38]}]}
```

**übernommen (Quelle)** — Blob-Identifikatoren der Datengrundlage: m=5 `ce279ec5f7d6a416dce1a4ae31590fe417413bb6`; m=6 `5c1812ee0dd5fab5e629fefda18b524f8214e6b6`; m=7 `423629ae7bbf73be4df77cc85177c7b788134a2c`; m=8 `0ab8a159eaec8c5584ee87e6b5e8ebac2c931931`.
