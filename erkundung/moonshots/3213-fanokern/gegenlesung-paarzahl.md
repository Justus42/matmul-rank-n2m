Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: die Paarzahl β ≥ 22 + u + d_Ω − 2q_Ω im Profil 13.3

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-paarzahl.md` (Auftragsnummer `gegenlesung-paarzahl`).

**Lesestand:** Der Auftrag kam mit `562173e` in den Zweig. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `52645b14195ef609ae210b76f6fd9143b91ee357` (Merge von Pull Request #1895). An diesem Stand habe ich gearbeitet.

**Kürzel.** SK = `chatgpt-straffe-kette-13-3.md` (Gegenstand: §2.1), AH = `chatgpt-3213-ausnahmegerade-hankel.md`, OP = `opus-gegenlesung-produktspann.md`, RP = `../../char2-allgemein/chatgpt-restprofile-9-11.md`, G2 = meine `gegenlesung-13-3-pi-zwei.md`. Meine Programme liegen unter `gegenlesung-paarzahl/`.

**Belegarten.** *Hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet. *Nachgerechnet:* mit eigenem Programm belegt. *Übernommen:* Eingang, den der Auftrag ausnimmt; ich beurteile nur den Anschluss.

## Kurzantwort

1. **Gesamturteil:** Die Ungleichung β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 trägt unter den übernommenen Eingängen. Ich habe keinen falschen Schritt und keine Lücke gefunden, die sie ändert.
2. **Schritte 1 bis 3 (dim W = dim M):** Schritt 1 trägt, Schritt 2 trägt, Schritt 3 trägt mit Präzisierung (Zeilen sind GP ⊗ z(t), nicht P ⊗ z(t); Rohkoordinaten im binären Rahmen). Unabhängig davon habe ich eine zweite, rahmenfreie Herleitung gefunden: **dim W − dim M = dim Δ und dim M − dim U ≥ 3 dim Δ**, mit Δ = ⋂_P Z̃_P (§3.4). Daraus folgt dim W = dim M schon bei dim M − dim U ≤ 2. Invarianz, Eigenblöcke und der generische Rahmen werden dafür nicht gebraucht.
3. **Blockzählung:** trägt mit Präzisierung. Die Zerlegung in Einzel-, Paar- und Dreierblöcke ist die Klassifikation der Darstellungen des Köchers D₄. Der Satz „Indem man … ergänzt“ ist nur skizziert; ich gebe in §4 zwei vollständige Wege an. Genauer als der Kasten gilt die Gleichung **p = 24 − q_Ω − c** (c = Zahl der Dreierblöcke), also π′ ≤ 1 + q_Ω + c. Der Kasten ist der schlechteste Fall c = ε.
4. **Stichproben:** 400 künstliche Y-Systeme, erschöpfende kleine Modelle für die Schritte 1 und 2, und 88 binäre Zerlegungen (Hopcroft–Kerr m = 5 bis 8, der 65er, der 69er, der 79er und zufällige Rang-eins-Umbasierungen). Kein Widerspruch. Einen 64er gibt es nicht; die Läufe prüfen die Bausteine, nicht die Zahlen von 13.3.
5. **Folgerungen für π′ ≥ 3:** Teil 2 Punkt 1 von G2 (u ≤ 1 bei π′ = 3; q_Ω = 1, u + d_Ω ≤ 1 bei π′ = 4; q_Ω = 1, u = d_Ω = 0 bei π′ = 5; π′ ≥ 6 unmöglich) folgt jetzt aus einer gegengelesenen Ungleichung. Mit Punkt 3 erzwingt π′ ≥ 3 außerdem Dreierblöcke (§5).

## Teil 1: Urteile

### 1. Bezeichnungen im binären Rahmen

Ich rechne im binären Rahmen ohne Normierungsskalierung. Für einen Term t mit linker Rang-eins-Matrix A_t = P κ^T (Y-Stelle am Außenpunkt P, innere Richtung κ) ist der Pfad z(t) = ι_P(x(t)) mit ι_P(x) = (P ⊗ x_c)_c und x(t) ∈ X³, X = F₂^13. Der Kanal der Nullfarbe von κ ist null.
- Y_P sind die Y-Stellen am Punkt P und E_{P,κ} ⊂ Y_P die Stellen mit Linksmatrix P κ^T.
- Z_P = ⟨z(t) : t ∈ Y_P⟩ und Z̃_P = ι_P⁻¹(Z_P) ⊆ X³.
- K′ = {(ψ(z(t)))_t : ψ ∈ V*}, der Ausgabekern (OP Teil 1 §1, Teil d; nachgerechnet in allen 88 Zerlegungen).
- U_bin = K′_Y, W = ⊕_P pr_P(U_bin) mit dim W = Σ_P dim Z_P, und M_bin = U_bin + D₁U_bin + D₂U_bin.

**Anschluss an SK.** SK setzt U = S_Y. Bei g = 0 ist S = ΛK′ mit Λ = diag(1/ℓ_{v,0}(t)) (OP Teil g: die Einträge von S sind Funktionale von z(t) bis auf diesen Faktor; dim S = dim K′ = 25). Also ist U = ΛU_bin und M = ΛM_bin. Λ ist diagonal und vertauscht mit D₁, D₂ und b₀. Alle Dimensionen, Durchschnitte mit F^Ω und Blockzerlegungen bleiben gleich. Das ist SKs Satz „Alle Dimensionen ändern sich unter Rücknahme der Rahmenskalierung nicht“, hier ausgeschrieben.

### 2. Übernommene Eingänge und Zählgrößen

| Ort | Urteil | Begründung |
|---|---|---|
| π′ = 25 − β, d = 1, Profil (12, 9, 40) | trägt (Anschluss) | So in OP Teil 1 (K8), §4. **Hergeleitet, Ergänzung:** Nach OP (H5)/(K8) hat ein Spann der Klasse I₂ mit θ ≥ 1 in *jeder* Basis d = 1. Die Ungleichung gilt daher in jeder Rang-eins-Basis des 64ers, jeweils mit deren u, d_Ω, q_Ω und y. Diese Größen hängen von der Basis ab, β und π′ nicht. |
| Z ⊂ C ∩ F^Ω, S ∩ Z = 0, dim S = 25, dim Z = 14, dim C = 40 | trägt (Anschluss) | RP §0 (1) mit r = 64, m = 13, g = 0, d = 1: ρ_J = 39 − 25 = 14, dim C = 3m + g + d = 40. |
| \|Ω\| = 14 + u + d_Ω + q_Ω, 0 ≤ d_Ω ≤ 1 | trägt (Anschluss) | RP (14) mit ρ_J = 14. SKs u = dim(S ∩ F^Ω) ist RPs u = dim(K′ ∩ F^Ω), weil S = ΛK′. |
| q_Ω ≤ 1 | trägt (Anschluss) | RP (3): p ≤ q ≤ g + d = 1. SK nennt die Quelle nicht ausdrücklich. |
| dim C_Y = 26 − u − d_Ω | trägt | **Hergeleitet:** Nach Definition von d_Ω ist dim(C ∩ F^Ω) = 14 + u + d_Ω, also dim C_Y = 40 − 14 − u − d_Ω. |
| F^Y = S_Y + b₀S_Y | trägt | **Hergeleitet:** F^64 = S ⊕ Θ(J³) (übernommen). Auf Y gilt Θ(j) = Σ b_i j_i = b₀(j₀ + a₁j₁ + a₂j₂) ∈ b₀ · JP₁ = b₀S. Ohne Modulannahme. **Nachgerechnet:** U_bin + b₀U_bin = F^Y in allen 88 Zerlegungen, b₀ = (GA_t w)₀/(GA_t v)₀ mit zufälligen v, w, G über GF(2¹⁶). b₀ ist auf jedem E_{P,κ} konstant, nicht null und für die drei κ eines Punkts verschieden (auch nachgerechnet). |
| y = 50 − u − d_Ω − q_Ω, u ≤ d_Ω + q_Ω | trägt | **Hergeleitet:** y = 64 − \|Ω\|. Außerdem y ≤ 2 dim U = 50 − 2u. |

### 3. Die Schritte 1 bis 3: dim W = dim M

Mit dim U = 25 − u und dim M = 26 − u − d_Ω ist dim M/U = 1 − d_Ω ≤ 1. Ich setze 𝒜 für die von D₁ und D₂ erzeugte Algebra. Die Werte a(P) = GP/(GP)₀ sind sieben verschiedene Punkte, daher enthält 𝒜 alle Punktprojektionen e_P. Damit ist W = 𝒜U ⊇ M ⊇ U. Die Behauptung lautet also: M ist 𝒜-invariant.

#### 3.1 Schritt 1

**Urteil: trägt (hergeleitet, nachgerechnet).**
- *Fall U = M.* U ist invariant und zerfällt nach den e_P, also ist M = W.
- *Fall dim M/U = 1 mit unabhängigen Übergängen λ₁, λ₂.* Setze μ_i : M/U → F^Y/M. Wegen D_iU ⊆ M ist μ_i wohldefiniert. Aus D_jD_iu = D_iD_ju folgt λ_i(u)μ_j = λ_j(u)μ_i für alle u. Bei unabhängigen λ gibt das μ₁ = μ₂ = 0, also ist M invariant.
- *Fall λ₁ = λ₂ = 0.* Dann ist M = U, also fällt dieser Fall unter den ersten.

Präzisierung: „die gemeinsamen Eigenwerte trennen die Punkte“ braucht (GP)₀ ≠ 0 für alle sieben P, also die Generizität von G (vgl. OPs Präzisierung zu Teil n). Die Verschiedenheit der a(P) folgt dann von selbst.

**Nachgerechnet** (`p2_schritte.py`, erschöpfend): über GF(3) mit n = 4 und n = 5 und über GF(5) mit n = 4, jeweils mit zufälligen Diagonalen D₁, D₂ und allen Unterräumen U. In allen 2756 Fällen mit dim M = dim U + 1 gilt die Aussage, bei 792 davon mit unabhängigen Übergängen.

#### 3.2 Schritt 2

**Urteil: trägt (hergeleitet, nachgerechnet).** Sind die Übergänge proportional und nicht beide null, gibt es eine Kombination D = sD₁ + tD₂ ≠ 0 mit Übergang null, also DU ⊆ U. Ein D′ mit Übergang ≠ 0 gibt M = U + D′U, und dann ist DM = DU + D′DU ⊆ M. D ist nicht skalar, weil 1, a₁, a₂ als Funktionen auf den sieben Punkten unabhängig sind (GP spannt F³). Ein Eigenwertblock von D enthält die binären P mit (−c, s, t) · GP = 0. Das ist der Kern einer F-Linearform auf F₂³, also ein F₂-Unterraum der Dimension ≤ 2: höchstens drei Punkte, und bei drei Punkten eine binäre Gerade. **Nachgerechnet:** in denselben 1964 proportionalen Fällen gibt es stets ein solches D mit DM ⊆ M.

Präzisierung: Schritt 3 braucht nicht, dass die Blockpunkte kollinear sind. Er gilt für je höchstens drei verschiedene Punkte.

#### 3.3 Schritt 3

**Urteil: trägt mit Präzisierung (hergeleitet, nachgerechnet).**
- M_bin ist der Spaltenraum der Matrix mit den Zeilen a(t) ⊗ z(t) = ℓ_v(t) ⊗ z(t)/ℓ_{v,0}(t). Auf Y ist ℓ_v(t) = κ(v) · GP. Die Zeilen sind also bis auf Nichtnullfaktoren **GP ⊗ z(t) = GP ⊗ ι_P(x(t))**. SK schreibt P ⊗ z(t) und „P ⊗ P“. Gemeint ist (G ⊗ 1)(P ⊗ P), und die Unabhängigkeit überträgt sich durch G⁻¹ ⊗ 1.
- Je höchstens drei verschiedene Punkte haben unabhängige P ⊗ P, kollinear oder nicht.
- Ist M D-invariant, so ist M = ⊕_β e_βM. Die Dimension von e_βM ist der Zeilenrang der Blockzeilen, also Σ_{P∈β} dim Z_P. Damit gilt die Gleichheit.

„Rohkoordinaten“ und der Zeilenraum der z(t) sind im binären Rahmen zu lesen (§1).

#### 3.4 Zweite Herleitung ohne Rahmen

**Hergeleitet, neu.** Für jedes System von Y-Stellen gilt

  dim W − dim M = dim Δ,  dim M − dim U = dim Rel − dim Δ ≥ 3 · dim Δ,

mit Δ = ⋂_P Z̃_P (über alle sieben Punkte; Z̃_P = 0, falls Y_P leer ist) und Rel = {(x_P) ∈ ⊕_P Z̃_P : Σ_P P ⊗ x_P = 0}.

*Herleitung.*
1. dim M = dim Σ_P (GP ⊗ Z_P) = dim Σ_P (P ⊗ P ⊗ Z̃_P), nach §3.3.
2. Die sieben P ⊗ P spannen Sym²(F₂³) (Dimension 6). Ihre einzige Relation ist die Summe aller sieben (nachgerechnet). Der Kern von ⊕Z̃_P → F₂³ ⊗ F₂³ ⊗ X³ ist daher {(x, …, x) : x ∈ Δ}. Das gibt dim M = dim W − dim Δ.
3. dim U = dim Σ_P Z_P = dim W − dim Rel, denn Σ_P ι_P(x_P) = 0 genau dann, wenn Σ_P P ⊗ x_P = 0.
4. Die Relationen der sieben Fano-Punkte bilden den Hamming-Code H₇ der Dimension 4. Für x ∈ Δ und h ∈ H₇ liegt (h_P x)_P in Rel. Also ist Rel ⊇ H₇ ⊗ Δ, mit Dimension 4 dim Δ.

**Folgerung.** Bei dim M − dim U ≤ 2 ist Δ = 0, also dim W = dim M. In 13.3 ist dim M − dim U = 1 − d_Ω. Das bestätigt die Schritte 1 bis 3 auf einem zweiten Weg und zeigt, was sie inhaltlich sagen: **Es gibt kein x ≠ 0 mit ι_P(x) ∈ Z_P an allen sieben Punkten.** Diese Fassung braucht weder Invarianz noch Eigenblöcke noch einen generischen Rahmen.

**Nachgerechnet.**
- `p1_modell.py`: Fano-Fakten (Rang 6, einzige Relation 1111111, dim H₇ = 4, die sieben Geraden liegen in H₇). 400 künstliche Y-Systeme, die Hälfte mit eingepflanztem gemeinsamem x. Der Rahmenrang über GF(2¹⁶) ist stets gleich dem binären Rang von {P ⊗ z(t)}. Beide Formeln gelten in allen 400. Bei dim Δ = 1 ist der kleinste beobachtete Abstand dim M − dim U genau 3. Die Schranke ist also scharf.
- `p3_verfahren.py`: In allen 88 Zerlegungen ist Δ = 0. In den 67 mit dim M − dim U ≤ 1 ist dim W = dim M. Die übrigen haben Abstand 2 bis 6 und ebenfalls Δ = 0.

### 4. Blockzerlegung und Zählung

| Ort | Urteil | Begründung |
|---|---|---|
| F^{Y_P} = W_P + b₀W_P, ε_P = dim(W_P ∩ b₀W_P) = 2 dim W_P − y_P ≥ 0 | trägt | **Hergeleitet:** b₀ ist diagonal und vertauscht mit pr_P. |
| Entfernen der Einzelfasern, Paarsumme dim W′ + ε′ | trägt | **Hergeleitet:** Die Projektionen auf die drei Innenblöcke sind surjektiv (aus W + b₀W = E), also gilt dim W′_{ij} = dim W′ − e′_k. |
| Injektion der Dreifachrelationen in W′ ∩ b₀W′ | trägt | **Hergeleitet:** Ohne Einzelfasern hat eine Relation (e₁, e₂, e₃) ≠ 0 alle e_i ≠ 0. Die Gewichte μ ∝ (1/β₂ + 1/β₃, 1/β₁ + 1/β₃, 1/β₁ + 1/β₂) lösen Σμ_i = Σμ_i/β_i = 0 und sind alle ≠ 0. |
| „Indem man … ergänzt, erhält man die Graphpaare und Dreierblöcke“ | trägt mit Präzisierung | Nur skizziert. **Hergeleitet, zwei vollständige Wege:** (a) Mit A_{ij} = pr_i(W′_{ij}) und T_i = Bild der Relationen gilt A_{ij} ∩ A_{ik} = T_i und A_{ij} + A_{ik} = E′_i. Komplemente von T_i in A_{ij} werden durch den Graphen von W′_{ij} auf Komplemente von T_j in A_{ji} abgebildet, und die Zerlegung schließt. (b) (W; E₁, E₂, E₃) ist eine Darstellung des Köchers D₄, der endlichen Typ hat. Ihre Unzerlegbaren sind die zwölf positiven Wurzeln, über jedem Körper. Wegen W ↪ ⊕E_i und W + b₀W = E (blockweise) bleiben nur (1;1) einzeln, (1;1,1) Graphpaar und (2;1,1,1) gerader Dreier. Ausgeschlossen sind (0;1) und der Diagonaldreier (1;1,1,1), denn dort ist W + b₀W zu klein. Die Basiswechsel sind blockdiagonal und binär innerhalb der E_{P,κ}, also innerhalb gleicher Linksmatrix P κ^T, wie SK sagt. |
| Graphpaar ⇒ gleiche Pfade ⇒ reiner Pfad | trägt mit Präzisierung | **Hergeleitet.** Im binären Rahmen sind die zwei Koordinaten gleich, in S_Y proportional (Faktor aus Λ). Basisfrei gilt: Die Zahl der Graphpaare zwischen κ_i und κ_j am Punkt P ist dim(Z_{P,i} ∩ Z_{P,j}) mit Z_{P,i} = ⟨z(t) : t ∈ E_{P,κ_i}⟩. Dieser Durchschnitt ist in zwei Kanälen null, also rein. |
| β ≥ Zahl der Graphpaare (OPs Abgleich) | trägt (Anschluss) | OP Teil 1 §4 braucht, dass die Produkte unabhängig sind. Das gilt, weil jeder 64er minimal ist (R ≥ 64 über jedem Körper, laut README-Tabelle im Hauptbaum). |
| ε = 2 dim W − y = 2 − u − d_Ω + q_Ω und der Kasten | trägt | **Hergeleitet:** Arithmetik nachgerechnet: (y − 3ε)/2 = (44 + 2u + 2d_Ω − 4q_Ω)/2. π′ ≤ 3 bei q_Ω = 0, sonst π′ ≤ 5. |

**Nachgerechnet** (`p3_verfahren.py`):
- Pro Punkt bestimmt das Programm s_i, p_{ij} und c aus den Durchschnittsdimensionen dim(W_P ∩ F^S). Das überbestimmte System (e_i, dim W_P, ε_P) ist in allen 88 Zerlegungen widerspruchsfrei.
- Es gilt stets dim(Z_{P,i} ∩ Z_{P,j}) = p_{ij}, und die Summe aller dieser reinen Räume hat genau die Dimension p.
- β ≥ p ≥ (y − 3ε)/2 gilt überall.
- Dreierblöcke kommen tatsächlich vor (17 Zerlegungen aus Umbasierungen des 65ers und des 69ers). Ein Beispiel ist der 65er (Umbasierung 10) mit dim M − dim U = 1, y = 52, ε = 2, s = 1, c = 1, p = 24 = (y − 3ε)/2 + s.

**Hergeleitet (Präzisierung der Zählung).** Mit y = 2p + s + 3c und ε = s + c ist p = (y − ε − 2c)/2. Einsetzen gibt

  **p = 24 − q_Ω − c**, also β ≥ 24 − q_Ω − c und π′ ≤ 1 + q_Ω + c,  0 ≤ c ≤ ε = 2 − u − d_Ω + q_Ω.

Der Kasten ist der Fall c = ε. Die Lücke zwischen p und dem Kasten ist genau die Zahl der Einzelblöcke. Das ist in allen 88 Läufen so (s. `stichproben.txt`).

### 5. Gesamturteil und Folgerungen für π′ ≥ 3

**β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 trägt** unter den übernommenen Eingängen: Rahmenidentitäten (RP), Brent-Zerlegung F⁶⁴ = S ⊕ Θ(J³), OPs Abgleich, Satz I und (H5) sowie die Profilzuordnung. Die Schritte 1 bis 3 tragen, und §3.4 bestätigt sie unabhängig. Die Blockzählung trägt mit der Präzisierung aus §4. Ich habe keine Lücke gefunden.

**Folgerungen aus G2 Teil 2 Punkt 1.** Die Folgerungen sind jetzt hergeleitet, unter den Eingängen:
- π′ = 3: u ≤ 1.
- π′ = 4: q_Ω = 1 und u + d_Ω ≤ 1.
- π′ = 5: q_Ω = 1 und u = d_Ω = 0.
- π′ ≥ 6 ist ausgeschlossen.

Mit Fables Lemma D (übernommen) ist damit k_H ≥ 12 − u ≥ 11 für alle π′ ≥ 3. Vermutet bleiben zwei Punkte, die hier nicht Gegenstand sind: die Übertragung des Auswertungsfilters vom Typ π′ = 1 und die Formel u = π′ − dim D_Y (G2 Teil 2 Punkt 2).

**Hergeleitet, mit p = 24 − q_Ω − c:**
- π′ = 3, q_Ω = 0: u = d_Ω = 0, ε = c = 2, s = 0.
- π′ = 3, q_Ω = 1: c ≥ 1.
- π′ = 4: q_Ω = 1, c ≥ 2.
- π′ = 5: q_Ω = 1, u = d_Ω = 0, c = ε = 3, s = 0, y = 49 und p = β = 20. Die neun Y außerhalb der Paare bilden genau drei Dreierblöcke.

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet: Dreierblöcke sind der Hebel für π′ ≥ 3.** In jeder Rang-eins-Basis eines 64ers mit π′ ≥ 3 gibt es mindestens 2 − q_Ω ≥ 1 Dreierblöcke. Ein Dreierblock sind drei Y-Produkte am selben Punkt P mit allen drei inneren Richtungen. Ihre Pfade summieren sich zu null, und ihre Summe ist ein τ_{P⊗y} (AH §1, innere Matrix I₂ · (h + f + g)). Ich erwarte, dass π′ = 5 (drei starre Dreier, s = 0, u = d_Ω = 0) und π′ = 4 sich mit dieser Starrheit und den Kollisionsregeln für gleiche rechte Faktoren schnell erledigen lassen. Die Kapazitätsprogramme sollten c ≥ 2 − q_Ω und y = 2p + s + 3c als harte Nebenbedingungen erhalten.
2. **Vermutet: Der Fall π′ = 3, q_Ω = 0 ist der billigste Einstieg.** Dort sind u = d_Ω = 0, s = 0 und c = 2 festgelegt. Mit u = 0 ist k_H ≥ 12, und der Kern der Auswertung ist höchstens eins. Das ist dieselbe Lage wie im Kern von π′ = 1, nur mit zwei Dreierblöcken mehr. Erst danach würde ich q_Ω = 1 angehen, wo u ≤ 1 und c ≥ 1 offen bleiben.
3. **Vermutet: Die rahmenfreie Fassung aus §3.4 trägt weiter.** Die Aussage „dim W − dim M = dim Δ, Abstand ≥ 3 dim Δ“ braucht nur die Fano-Kombinatorik über F₂: H₇ und die einzige Relation der P ⊗ P. Sie erlaubt Abstand zwei statt eins. Sie könnte deshalb auch Paarzahlen in anderen Nichtmodulprofilen liefern, etwa bei (11, 8, 41), sofern dort dim C_Y − dim K′_Y ≤ 2 gilt. Außerdem wäre sie ein kleiner, gut formalisierbarer Lean-Baustein. Nicht ausgeführt.

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Rechenblöcke.** Drei von höchstens sechs, jeder unter 30 Minuten (2026-12-21, UTC):
- Block 1 (21:32:40): Probelauf `p3_verfahren.py` mit einer Umbasierung je Verfahren. Er zeigte β < p. Ursache war ein Fehler in meinem Programm: Die Reinheitsprüfung benutzte eine nicht kanonische Reduktion modulo V. Ich habe ihn durch eine volle Reduktion behoben.
- Block 2 (21:32:53): derselbe Lauf mit zwei Umbasierungen, ohne Widerspruch.
- Block 3 (21:34:02): `run.sh` vollständig (2,3 s), Ausgabe in `gegenlesung-paarzahl/stichproben.txt`.

**Eigene Dateien.** `gegenlesung-paarzahl/`: `gemein.py` (GF(2), GF(2¹⁶), Laden mit Brent-Kontrolle, Pfade, Rang-eins-Umbasierung), `p1_modell.py`, `p2_schritte.py`, `p3_verfahren.py`, `run.sh`, `stichproben.txt`. Python 3, nur Standardbibliothek. Kein Code aus anderen Ordnern übernommen; die Lese- und Pfadkonventionen sind dieselben wie in OPs `eigen.py` und werden beim Laden mit allen Brent-Gleichungen kontrolliert.

**Gelesen.**
- Regeln und Auftrag: `CLAUDE.md`, der Auftrag, `PROTOKOLL.md` §§5 und 11.1 und die Gliederung.
- Gegenstand: SK §§1.1 (Kopf), 2.1 ganz, 2.2 und 2.5.
- Eingänge: AH ganz; OP ganz; RP §0 und §3; meine G2 ganz.
- Fremde Programme: OPs `eigen.py` (Anfang) und `paare.py` (Anfang), nur um Dateiformate und Konventionen abzugleichen.

`STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. `versuche/` habe ich nur nach Dateinamen durchsucht (`V-A13-b1-rahmentest.md`, `V-M13-beweisarchitektur.md`, nicht geöffnet), weil ich keinen eigenen Beweisansatz begonnen habe.

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. G2 ist meine eigene frühere Gegenlesung. Ihr Teil 2 hat diese Gegenlesung angeregt, und ich habe ihn als Eingang gelesen. Fremde Urteile zu SK §2.1 kenne ich nur aus G2 („nur gelesen“) und aus der π′ = 1-Gegenlesung, die G2 zitiert.

**Verbrauch.** Ein Agent (ich), keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.
