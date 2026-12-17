Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Stapleton + 2, Dualrangabfall und Kette“

Leser: Claude Code (Opus), 17.12.2026. Auftrag: `erkundung/format-npm/auftrag-opus-gegenlesung-stapleton-dualrueckkehr.md`.

**Lesestand.** Die Auftragsdatei kommt mit Commit `78fc84b71575040741279c8bda0403f84fcbd283` hinzu. Auf `main` liegt sie zuerst im Merge-Commit `114d647` (Pull Request 1456). Zwischen beiden Commits gibt es keinen Unterschied. Gelesen habe ich am Stand `114d647`.

**Gelesene Dateien.**
- vollständig: `erkundung/format-npm/chatgpt-stapleton-plus-zwei-dualrueckkehr.md` (im Folgenden DR) und `erkundung/format-npm/chatgpt-stapleton-plus-zwei-kette.md` (im Folgenden KE);
- die Eingänge: `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` (im Folgenden S2), §§1–3, §2.2 (Lemma DG) und §5.1;
- für den Wortlaut der Eingänge: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (im Folgenden S1), §3 (SN, Normalform), §4.3 (Inklusion (5), Definition von B_*), §5 Kopf und §5.1 (gewichtete Quadrikeninjektivität).

Die Eingänge selbst habe ich nicht geprüft. Ich habe nur geprüft, ob sie so benutzt werden, wie sie dort stehen.

## 0. Urteil

| Punkt | Urteil |
|---|---|
| 1. Dualrangprofil (DR §2) | **trägt** |
| 2. Kanalidentität, Kopplung (K), Schranken t+1 ≤ e ≤ 2t−1, Fasern (DR §3) | **trägt** |
| 3. Extremfall, Wahl von (x,y), Kette, Zahl der Quotienten (DR §3, KE) | **trägt mit Lücke**: Es sind Darstellungslücken, keine Fehler. (a) KE sagt nicht, warum g, zg, …, z^(s−1)g linear unabhängig sind. (b) KE definiert „erreichte Koordinaten“ nicht. (c) Die „Normalform“, die einen Eigenvektor ausschließt, ist SN selbst. KE nennt das nicht. (d) KE sagt nicht, auf welcher Koordinatenmenge die Quotienten gezählt werden. Alle vier Lücken schließen sich mit den Mitteln des Textes, siehe §3.3 bis §3.5 unten. Keine Lücke verändert eine Aussage. |

Die Abbruchregel greift nicht. Ich habe keinen Fehler gefunden, der einen der Punkte 1 bis 3 kippt.

**hergeleitet.** Die Urteile gelten innerhalb des Rahmens d = 2t ≥ 6, n = 2t+1, p = t+2, a = t+1, m ≥ n, und relativ zu den Eingängen SN, (5), B_*, Q-out-Gleichheit und Quadrikeninjektivität. Daraus folgt kein Ausschluss des Profils. DR und KE behaupten auch keinen.

## 1. Eingänge und ihre Benutzung

**übernommen (S1 §3).** SN lautet: Für x ≠ 0 und η ≠ 0 gilt A_x B_η ≠ 0, auch nach jeder Körpererweiterung von F. Wegen q_x = A_x/u mit koordinatenweise nichtnullem u ist das gleichwertig mit q_x B(η) ≠ 0. Die Abbildung x ↦ q_x ist linear. Also ist (x,η) ↦ M(x⊗η) = q_x B(η) bilinear.

**übernommen (S1 §4.3, (5)).** R^{⊕a} ⊂ row M ⊂ (X⊗Y)^{*⊕a}. Die Form r ∈ R „im i-ten Kanal“ ist x⊗η ↦ r(x, π_i η). Es gilt B_* = b + l − a j. Weil dim row M = rk M = dim P = b + l ist, ist B_* genau die Zahl der Formen, die eine Basis von R^{⊕a} zu einer Basis von row M ergänzen.

**übernommen (S1 §5, §5.1; S2 §3.1).** Für η ∈ D_R ist E_η x = E_x η durch B(E_x η) = q_x B(η) eindeutig bestimmt. Für jedes η ≠ 0 in D_R ist die Auswertung Q ↦ μ_η Q(A) auf quadratischen Polynomen injektiv. Wegen q_{x'} q_{x''} B(η) = μ_η A_{x'} A_{x''} / u heißt das: Ist x'·x'' ≠ 0 in Sym²X, dann ist q_{x'} q_{x''} B(η) ≠ 0.

**übernommen (S2 §5.1, (Rand)).** Im Profil gilt l = 2t, j = m − t, k = t(2t+1), s = am − k und B_* = 2t + a t = t(t+3).

**hergeleitet.** DR §1 gibt diese Eingänge sinngemäß richtig wieder. Die Kontrollrechnung B_* = l − a(j−m) = 2t + (t+1)t = t(t+3) stimmt. Für ⟨7,5,m⟩ (t = 3, a = 4) ergibt sich k = 21, s = 4m − 21 ≥ 7, B_* = 18 und j = m − 3.

## 2. Punkt 1: Dualrangprofil — trägt

### 2.1 rk T(x) ∈ {j−1, j}

**hergeleitet.** Sei x ≠ 0 und η = (y_1, …, y_a) mit allen y_i ∈ ker T(x), η ≠ 0. Dann verschwindet jede Kanalform aus R^{⊕a} auf x⊗η. Verschwänden auch die B_* Ergänzungsformen, verschwände ganz row M auf x⊗η. Das hieße M(x⊗η) = 0, im Widerspruch zu SN. Die B_* Formen sind für festes x linear in η. Auf dem projektiven Raum P((ker T(x))^a) der Dimension a·dim ker T(x) − 1 haben sie also keine gemeinsame Nullstelle. Daraus folgt a·dim ker T(x) ≤ B_*, also

  dim ker T(x) ≤ t(t+3)/(t+1) = t + 2 − 2/(t+1) < t + 2.

Somit dim ker T(x) ≤ t + 1 und rk T(x) ≥ m − t − 1 = j − 1. Wegen j < m gilt auch rk T(x) ≤ j. Das stimmt mit DR §2 überein. Der Schritt läuft über dem algebraischen Abschluss. Das ist zulässig, weil SN nach Skalarerweiterung gilt.

### 2.2 dim Z ≥ t − 1

**hergeleitet.** Wegen 2.1 ist Z = {[x] : rk T(x) ≤ j − 1} abgeschlossen, und auf Z ist der Rang konstant j − 1. Die Varietät der j×m-Matrizen vom Rang ≤ j−1 ist irreduzibel und hat Kodimension (j−(j−1))(m−(j−1)) = t + 1. Nach dem affinen Dimensionssatz, angewandt auf den Schnitt des Graphen von x ↦ T(x) mit X × {rk ≤ j−1}, hat jede Komponente des Urbildkegels Dimension ≥ (2t+1) − (t+1) = t ≥ 3. Der Kegel ist also nicht nur der Ursprung. Damit ist Z nichtleer, und jede Komponente von Z hat Dimension ≥ t − 1. Das ist genau S2-Lemma DG mit v = t + 1. Dort ist c = v(w+v) = (t+1)·1 = t + 1 ≤ d zulässig, wie S2 §5.1 bemerkt. Die Benutzung stimmt also mit S2 überein.

### 2.3 dim Z ≤ t − 1: Inzidenz, Segre-Einbettung, Komponenten

**hergeleitet.** Sei Z' eine irreduzible Komponente von Z. Auf Z' ist rk T(x) = j − 1 konstant. Der Kern ist also ein Vektorbündel vom Rang m − j + 1 = t + 1 auf Z' mit reduzierter Struktur, und (ker)^a ist eines vom Rang a(t+1). Die Inzidenz

  I' = {([x],[η]) : [x] ∈ Z', η ∈ (ker T(x))^a} ⊂ P(X) × P(U)

ist das zugehörige Projektivbündel. Sie ist abgeschlossen und irreduzibel und hat die Dimension dim Z' + a(t+1) − 1. Die Segre-Einbettung P(X) × P(U) → P(X⊗U) ist eine abgeschlossene Einbettung und erhält die Dimension. Auf dem Bild verschwindet R^{⊕a}. Hätten die B_* Ergänzungsformen dort eine gemeinsame Nullstelle, wäre das ein nichtnuller zerlegbarer Tensor x⊗η im Kern von M, im Widerspruch zu SN. Nach dem projektiven Dimensionssatz schneiden B_* Hyperebenen eine projektive Varietät der Dimension D nicht leer, falls B_* ≤ D. Also gilt B_* ≥ dim Z' + a(t+1), und daraus

  dim Z' ≤ t(t+3) − (t+1)² = t − 1.

Das Argument läuft pro Komponente. DR §2 sagt „über einer Komponente von Z“, also genau so. Zusammen mit 2.2 ist Z rein (t−1)-dimensional. Das ist mehr, als DR braucht.

**hergeleitet.** Für die Abschätzung genügt auch die schwächere Aussage ohne Bündel: Alle Fasern von I' → Z' sind projektive Räume der Dimension a(t+1) − 1. Über einem allgemeinen Punkt von Z' liefert das eine Komponente von I' mit dim ≥ dim Z' + a(t+1) − 1. Die Bündelstruktur ist also nicht tragend.

### 2.4 Eindeutige linke Nullrichtung

**hergeleitet.** Für [x] ∈ Z hat die j×m-Matrix T(x) den Rang j − 1. Ihr linker Kern in F^j ist daher eindimensional. Ein linker Nullvektor c entspricht r = Σ c_ν r_ν ∈ R mit r(x,·) = 0, und r ≠ 0, weil die r_ν eine Basis bilden. Also ist [r] ∈ P(R) eindeutig. Das stimmt mit DR §2 überein.

## 3. Punkt 2: Kanalidentität und Kopplung (K) — trägt

### 3.1 Kanalidentität

**hergeleitet.** Für η ∈ D_R und x, y ∈ X gilt M(y⊗E_xη) = q_y B(E_xη) = q_y q_x B(η). Das Hadamard-Produkt ist kommutativ, also gilt dieselbe Gleichung mit x und y vertauscht. Jede Form φ ∈ row M hat die Gestalt λ∘M. Daher gilt φ(y⊗E_xη) = φ(x⊗E_yη). Nach (5) ist die Kanalform x⊗η ↦ r(x, π_i η) für r ∈ R ein solches φ. Es folgt

  r(y, (E_xη)_i) = r(x, (E_yη)_i)   für alle i, x, y und alle η ∈ D_R.

Die Identität benutzt (5) genau in der Form, in der S1 §4.3 sie beweist: R annulliert jede i-te Projektion von ker M. Das ist gleichwertig mit der Aussage, dass die Kanalformen in row M liegen.

### 3.2 Inklusion (K)

**hergeleitet.** Sei x ∈ L_r, also r(x,·) = 0. Dann verschwindet die rechte Seite für jedes y, also r(y, (E_xη)_i) = 0 für alle y ∈ X. Damit liegt (E_xη)_i im rechten Kern V_r, und E_xη ∈ (V_r)^a. Weil E_xη linear in x und in η ist, folgt (K): span{E_xη : x ∈ L_r, η ∈ D_R} ⊂ (V_r)^a. Die Dimensionen dim L_r = 2t+1−e und dim V_r = m−e gehören zum Rang e von r als Abbildung X → Y*. Das stimmt.

### 3.3 Bilddimension und e ≤ 2t − 1

**hergeleitet.** Sei Φ: L_r ⊗ D_R → U, x⊗η ↦ E_xη. Aus E_xη = 0 folgt q_x B(η) = B(E_xη) = 0. Nach SN ist dann x = 0 oder η = 0, auch nach Skalarerweiterung. Also trifft P(ker Φ) die Segre-Varietät P(L_r) × P(D_R) nicht. Nach dem projektiven Dimensionssatz gilt dann

  dim ker Φ ≤ dim L_r · s − dim L_r − s + 1,

also dim im Φ ≥ s + dim L_r − 1. Das setzt dim L_r ≥ 1 voraus. Das ist erfüllt, denn r ist die Nullrichtung eines x ∈ Z, also x ∈ L_r. Ebenso ist s ≥ 1, denn s ≥ d + 1 nach S2 §5.1. Zusammen mit (K) ergibt sich

  s + 2t − e ≤ a(m − e) ⇔ (a−1)e + 2t ≤ k ⇔ t e + 2t ≤ t(2t+1) ⇔ e ≤ 2t − 1.

Die Rechnung in DR §3 stimmt.

### 3.4 P(L_r) ⊂ Z, e ≥ t + 1, disjunkte Fasern

**hergeleitet.** Für jedes x ≠ 0 in L_r gilt r(x,·) = 0. Dann hat T(x) einen nichtnullen linken Nullvektor, also rk T(x) ≤ j − 1, also [x] ∈ Z. Damit liegt ganz P(L_r) in Z, und es gilt 2t − e = dim P(L_r) ≤ dim Z = t − 1, also e ≥ t + 1. Läge [x] in P(L_r) ∩ P(L_{r'}) mit [r] ≠ [r'], hätte T(x) zwei unabhängige linke Nullvektoren und damit Rang ≤ j − 2. Das widerspricht 2.1. Die Faser der Abbildung Z → P(R), [x] ↦ [r], über [r] ist {[x] : r(x,·) = 0} = P(L_r). Sie hat die Dimension 2t − e ≥ 1. Alle Aussagen in DR §3 zu diesem Punkt stimmen.

**hergeleitet (Anmerkung).** Z und damit r und L_r leben über dem algebraischen Abschluss. Alle Schlüsse in 3.1 bis 3.4 sind lineare Algebra oder benutzen SN nach Skalarerweiterung. Ob L_r über F definiert ist, spielt also keine Rolle.

## 4. Punkt 3: Extremfall und Kette — trägt mit Lücke

### 4.1 Gleichheit im Extremfall e = 2t − 1

**hergeleitet.** Bei e = 2t − 1 ist dim L_r = 2. Die untere Schranke aus 3.3 ist s + 1. Die obere ist

  a(m − e) = (t+1)m − (t+1)(2t−1) = (t+1)m − 2t² − t + 1 = s + 1,

wegen s = (t+1)m − 2t² − t. Also gilt span E_{L_r}(D_R) = (V_r)^a mit Dimension s + 1. Die allgemeine Lücke ist a(m−e) − (s + 2t − e) = t(2t − 1 − e), wie in DR angegeben. Ist x, y eine Basis von L_r, gilt span E_{L_r}(D_R) = E_x D_R + E_y D_R, weil E linear in x ist. E_x und E_y sind nach SN injektiv. Damit ist dim(E_x D_R ∩ E_y D_R) = s − 1, und nach Anwendung des injektiven B gilt dim(q_x B(D_R) + q_y B(D_R)) = s + 1. Die Aussage trägt und braucht keine Generizitätsannahme.

**hergeleitet.** Für ⟨7,5,m⟩ gilt dim Z = 2 und e ∈ {4, 5}. Bei e = 4 ist P(L_r) eine Ebene in der zweidimensionalen Menge Z, also eine Komponente von Z. Bei e = 5 ist P(L_r) eine Gerade. Das stimmt mit DR überein.

### 4.2 Wahl von (x, y)

**hergeleitet (Lücke (b), geschlossen).** KE definiert „von der Geraden erreichte Produktkoordinate“ nicht. Eine passende Definition: Sei x_0, y_0 eine Basis von L_r und C = {c : (q_{x_0})_c ≠ 0 oder (q_{y_0})_c ≠ 0}. Für jedes c ∈ C ist (α, β) ↦ α(q_{x_0})_c + β(q_{y_0})_c eine nichtnulle Linearform. Ein x = αx_0 + βy_0 außerhalb der endlich vielen Kerngeraden hat also q_x ≠ 0 auf ganz C. Ein solches x gibt es, weil der Körper unendlich ist: F = K(z_1, …, z_a) oder dessen Abschluss. Wähle dann y so, dass x, y eine Basis von L_r ist. Außerhalb von C verschwinden q_x und q_y. Ebenso geht es mit der kleineren Menge C' = Träger von q_x B(D_R) + q_y B(D_R) ⊂ C. Die Schlüsse unten gelten für beide Lesarten.

**hergeleitet.** Sei D = {B(η)|_C : η ∈ D_R}. Die Einschränkung B(D_R) → D ist injektiv: Aus B(η)|_C = 0 folgt q_x B(η) = 0, denn q_x verschwindet außerhalb von C. Nach SN ist dann η = 0. Also dim D = s. Setze z = q_y/q_x koordinatenweise auf C. Das ist eine Diagonalabbildung, nicht unbedingt invertierbar, weil q_y Nullen haben darf. Nach Division durch q_x und Einschränkung auf C, wobei nichts verloren geht, wird 4.1 zu dim(D + zD) = s + 1. Das stimmt mit KE überein.

### 4.3 Kettenbeweis

**hergeleitet.** Sei D_i = {v ∈ D : z v, …, z^i v ∈ D}. Dann gilt D_{i+1} = D_i ∩ z^{-1}(D_i) als Urbild. Für v ∈ D_i ist z^i v ∈ D, also z^{i+1} v ∈ zD ⊂ D + zD. Die Abbildung D_i → (D + zD)/D, v ↦ z^{i+1} v mod D, hat den Kern D_{i+1} und ein Bild der Dimension ≤ 1. Pro Schritt geht also höchstens eine Dimension verloren, wie KE sagt.

**hergeleitet (Lücke (c), geschlossen).** Angenommen, es gibt einen Stillstand D_{i+1} = D_i ≠ 0. Dann ist zD_i ⊂ D_i. Über dem algebraischen Abschluss hat z|_{D_i} einen Eigenvektor v = B(η)|_C mit η ≠ 0 und zv = λv. Auf C heißt das q_y B(η) = λ q_x B(η). Außerhalb von C sind beide Seiten null. Also gilt M((y − λx)⊗η) = q_{y−λx} B(η) = 0 mit y − λx ≠ 0. Das widerspricht SN nach Skalarerweiterung. Die „Normalform“ in KE ist hier also genau SN, und SN wird dabei richtig benutzt. Damit gilt dim D_i = s − i für 0 ≤ i ≤ s. Insbesondere ist D_{s−1} eine Gerade F g.

**hergeleitet (Lücke (a), geschlossen).** KE begründet nicht, dass g, zg, …, z^{s−1}g linear unabhängig sind. Das folgt mit demselben Mittel. Andernfalls gibt es ein kleinstes k ≤ s − 1 mit z^k g ∈ span(g, …, z^{k−1} g). Dann ist W = span(g, …, z^{k−1} g) ein nichtnuller z-invarianter Unterraum von D, denn z^i g ∈ D für i ≤ s − 1. Wie oben enthält W einen Eigenvektor, im Widerspruch zu SN. Also ist g, …, z^{s−1}g eine Basis von D, und D = {p(z)g : deg p ≤ s−1}. Ebenso gilt z^s g ∉ D, sonst wäre D selbst z-invariant. Daraus folgt D + zD = span(g, …, z^s g). Nach Multiplikation mit q_x ist das das B-Bild von (V_r)^a auf C. Das ist der Satz „dieselben Auswertungen bis Grad s“ in KE. Er trägt.

### 4.4 Mindestens s + 2 verschiedene Quotienten

**hergeleitet (Lücke (d), geschlossen).** KE sagt nicht, auf welcher Koordinatenmenge gezählt wird. Das Argument trägt für die Werte von z auf supp g. Wegen D = {p(z)g} ist das zugleich der Träger von D. Die Menge ist kleiner als C, die Aussage also mindestens so stark. Beweis: Angenommen, z nimmt auf supp g höchstens s + 1 verschiedene Werte an. Wähle ein nichtnulles Polynom p vom Grad ≤ s − 1, das bis auf höchstens zwei Werte λ_1, λ_2 alle diese Werte als Nullstellen hat. Bei nur einem Rest sei λ_2 = λ_1. Dann ist v = p(z)g ≠ 0 wegen der Unabhängigkeit aus 4.3, und v = B(η)|_C mit η ∈ D_R, η ≠ 0. An jeder Koordinate von supp v ist z ∈ {λ_1, λ_2}. Also verschwindet q_{y−λ_1x} q_{y−λ_2x} B(η) = q_x² (z − λ_1)(z − λ_2) B(η) auf C. Außerhalb von C verschwindet es ohnehin. Das Element (y − λ_1x)(y − λ_2x) ist in Sym²X nicht null, denn es ist ein Produkt zweier nichtnuller Linearformen in einem Polynomring, auch in Charakteristik 2. Das widerspricht der gewichteten Quadrikeninjektivität aus S1 §5.1 für η. Also gibt es mindestens s + 2 Werte. Der Eingang wird dabei genau in der übernommenen Form benutzt. Das Ergebnis hängt nicht von der Basiswahl auf L_r ab, denn ein Basiswechsel wirkt auf die Quotienten als Möbiustransformation und ist auf den erreichten Koordinaten injektiv.

**hergeleitet.** Für ⟨7,5,m⟩ gilt s = 4m − 21 und damit s + 2 = 4m − 19, wie KE angibt. Zum Vergleich: Schon die Unabhängigkeit aus 4.3 allein erzwingt mindestens s Werte. Die Quadrik liefert zwei mehr.

### 4.5 Kontrollrechnung

**hergeleitet (ein Rechenblock, zwei Aufrufe, zusammen unter 5 Minuten; Skript nur im Scratchpad, nicht im Repo).** Ich habe das lineare Kernlemma von 4.3 erschöpfend über GF(q) geprüft. Gegeben ist eine Diagonalabbildung z auf GF(q)^N und ein Unterraum D der Dimension s mit dim(D + zD) = s + 1. D enthalte keinen Eigenvektor, also keinen nichtnullen Vektor, der auf einer einzigen Niveaumenge von z getragen ist. Behauptung: Dann ist D = span(g, …, z^{s−1}g) für ein g. Über GF(q) liegen alle Eigenwerte der Diagonalabbildung schon im Körper. Das Modell ist für das Lemma also treu, nicht aber für SN oder die Brent-Struktur. Geprüft wurde jedes z bis auf Permutation und jeder Unterraum in reduzierter Stufenform. Es gab kein Gegenbeispiel:

| q | N | s | Paare (z, D) | Hypothese erfüllt | Gegenbeispiele |
|---|---|---|---|---|---|
| 3 | 4 | 2 | 1950 | 48 | 0 |
| 3 | 5 | 2 | 25410 | 348 | 0 |
| 5 | 4 | 2 | 56420 | 3520 | 0 |
| 5 | 5 | 3 | 2558556 | 8256 | 0 |
| 3 | 5 | 3 | 25410 | 0 | 0 |
| 3 | 6 | 3 | 948640 | 0 | 0 |
| 2 | 6 | 3 | 9765 | 0 | 0 |

In den letzten drei Zeilen kommt die Hypothese nie vor. Das passt zu 4.3: Eine Krylow-Kette der Länge s + 1 braucht mindestens s + 1 verschiedene Werte von z, und GF(2) und GF(3) haben für s = 3 zu wenige. Die Rechnung belegt nichts über den Brent-Fall. Sie kontrolliert nur das Lemma.

## 5. Was nicht geprüft und nicht behauptet ist

**offen.** Die Eingänge SN, (5), Q-out-Gleichheit, die Quadrikeninjektivität und das Profil (Rand) habe ich nicht gegengelesen. Das war nicht verlangt. Ein Ausschluss von e = 5 oder e = 4 bei ⟨7,5,m⟩ folgt aus DR und KE nicht und wird dort auch nicht behauptet. Ebenso offen ist, ob die Auswertungscode-Form D = {p(z)g} mit der vollen quadratischen Gleichheit A²B(D_R) = P und den übrigen Brent-Bedingungen verträglich ist. Für e = 4 (dim L_r = 3) gibt es keine Kettenaussage. Die Gleichheit aus 4.1 gilt dort nicht, die Lücke beträgt t(2t − 1 − e) = 3. Die Abschnitte DR §4 (frühere Filter) und DR §5 waren nicht Gegenstand dieser Gegenlesung.
