Außerhalb der Stufen, ungeprüft, kein Status.

# Was trägt die F₂-Maschine über anderen Körpern? Farben sind Wurzeln, der Dreiwurzelsatz und das binäre α-Gerüst über jedem Körper der Charakteristik 2

Autor: Claude Code, Sitzung zum Auftrag `fable-farben-jenseits-f2`. Datum: 20.12.2026. Auftrag: `erkundung/a10-a12/auftrag-fable-farben-jenseits-f2.md`. Lesestand: `main` bei `77304460cd5e7ab302c4842d84cf5ebde309e68f` (Merge von Pull Request 1694). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Datei selbst entstand in `9608a3e340276f4d3ef9374fadc1158e56f2af89`. Keine Subagenten, keine Fremdmodell-Anfrage. Eingeblendet waren nur `CLAUDE.md` und die Auftragsnachricht.

**Belegarten.** *hergeleitet* (eigener Beweis in diesem Text), *nachgerechnet* (eigenes Programm, Anhang A), *übernommen* (mit Quelle, nicht neu geprüft).

## 0. Ergebnis zuerst

**Einen Ausschluss von A₁₀ über einem ganzen weiteren Körper habe ich nicht.** Über F₃, über F₄ und über allen Körpern bleibt A₁₀ offen. Was vorliegt:

1. **Farben sind Wurzeln (hergeleitet, §2).** Astras drei Farben sind die Wurzelklassen des Büschels x² − xT + N auf 𝒱, also die Klassen [v_t] ∈ ℙ¹ der Rang-eins-Faktoren α_t = P_t v_tᵀ. Die Farbzerlegung ist die Zerlegung in gemeinsame Eigenräume von T und N. Ein binäres α lässt nur drei Wurzeln zu, ein α über F_q höchstens q + 1.
2. **F₂ ist die Ecke des bekannten Spektralbudgets (hergeleitet, §3).** Für jede Wurzel gilt m_β ≤ 13. Das steht schon in `chatgpt-a10-ungerade.md` (17); ich gebe einen zweiten, kurzen Beweis über die Quotientenbasis. Bei 38 Y-Stellen sind drei Wurzeln das Minimum, und drei Wurzeln erzwingen die Vielfachheiten (13, 13, 12). Von 2733 Zahlenprofilen im Haushalt u_Ω = 9 und 341 im Haushalt u_Ω = 8 ist das je eines.
3. **Dreiwurzelsatz (hergeleitet, §4).** Hat ein A₁₀ mit L = 18 über irgendeinem Körper genau drei Wurzeln, so gilt Astras §3 fast wörtlich:
   - T und N vertauschen, 𝒱 = V₁ ⊕ V₂ ⊕ V₃ mit den Dimensionen 6, 6, 7;
   - dim D ≤ 1 folgt ohne weiteren Eingang, und D liegt in der Siebenerfarbe;
   - in den beiden Sechserfarben liegt jeder Pfadwert im Block eines Y-Punktes. Dieser Schritt braucht keine endliche Punktmenge;
   - in der Siebenerfarbe gilt dasselbe, wenn D = 0 ist. Sonst bleibt genau der Fall „Defektträger kollinear, Endpunkt auf der Defektgeraden“ aus `fable-a10-nichtinzidenz.md`;
   - an jedem Knoten (Punkt, Farbe) gilt t ≤ 2d, und die Summe der Fehlbeträge 2d − t ist je Farbe 1, 1, 3.
4. **Alle bekannten Verfahren sind Dreiwurzelverfahren (nachgerechnet, §5).** Die 55 auswertbaren Dateien für ⟨3,2,m⟩ im Repo (m = 5 bis 99, Längen 5m bis 5m − 9, über Z, Q und elf endlichen Körpern) haben jeweils genau drei Wurzelklassen. An zwölf davon (m = 13 bis 18) habe ich die Aussagen aus Nr. 3 einzeln nachgerechnet: Alle treffen zu.
5. **Neuer bedingter Ausschluss (hergeleitet und nachgerechnet, §6).** Über **jedem** Körper K der Charakteristik 2 gibt es kein A₁₀, dessen linke Faktoren α_t binär sind. β_t und γ_t dürfen beliebig in K liegen. Die Bedingung an α lässt sich auch so sagen: drei Wurzeln, und alle Y-Punkte liegen in einer Fano-Unterebene. Der Schluss steht unter denselben Eingängen wie Astras Kette. Astras Aufzählung reicht dafür nicht, weil der Relationsraum nicht mehr über F₂ definiert ist. Die neue Aufzählung rechnet mit beliebig vielen Relationsklassen und lässt keine Belegung übrig. Weil Lemma F nur binäre α braucht, gilt für diese Klasse auch die Reduktion: keine Zerlegung der Länge 49 von ⟨3,2,10⟩ über K mit binärem α-Gerüst.
6. **Wo die Maschine wesentlich an F₂ hängt (hergeleitet und nachgerechnet, §7).** An vier Stellen, die voneinander unabhängig sind:
   - *drei Wurzeln* (über F₃ sind es bis zu vier; dann gibt es Blöcke ohne gemeinsame Eigenvektoren und Träger mit vier Punkten);
   - *einheitliche Punktvertreter*, weil F₂* = {1} ist (über Q haben die verketteten Pfade der Pappus-Verfahren keine einzige Relation, über F₂ zwei);
   - *die Zählung 14 = 2 · 7* (sieben Punkte, lokale Kerne genau zweidimensional);
   - *Lemma F und der Ausschluss von L = 17*, die beide die Fano-Lage der Y-Punkte brauchen.

**Was das leistet.** Die Frage „über welchem Körper?“ ist für die Maschine die falsche Achse. Tragend ist das α-Gerüst: die Zahl der Wurzeln und die Lage der Y-Punkte. Der Körper der β und γ spielt keine Rolle (Nr. 5). Der natürliche nächste Fall ist deshalb nicht F₃ oder F₄, sondern der **Dreiwurzelfall über beliebigem Körper**. Dort liegen alle bekannten Verfahren, dort gilt Astras §3 schon, und es fehlt ein Ersatz für die zwei Fano-Schritte aus §4 (§8).

**Was fehlt.** Ein Ausschluss des Dreiwurzelfalls außerhalb der Fano-Ebene. Jede Aussage zu vier oder mehr Wurzeln, die über die bekannte Landkarte hinausgeht. Jede Aussage zu L = 17 und zu B₁₀ außerhalb des binären α-Gerüsts.

## 1. Rahmen und Bezeichnungen

**übernommen (AF = `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`; U = `chatgpt-a10-ungerade.md`; Astra = `codex-astra-a10-f2-aufzaehlung.md`).** A₁₀ im bewegten SC/FE-Rahmen über einem Körper F, L = 18.

- A = F³, W = F¹⁰ = (A ⊗ H_c) ⊕ F mit H_c = F³, E = A ⊗ W. 𝒱 ⊂ E hat Dimension 19 (AF §3.1).
- 11 Ω-Stellen (α = (a b) vom Rang zwei), 38 Y-Stellen (α = (a, b₀a)). Für jede Stelle: z = a⊗q, l = b⊗q − a⊗p, n = −b⊗p in 𝒱, und (sa+tb)⊗(sq−tp) = s²z + st·l + t²n (AF (18), (19)). T, N ∈ End(𝒱) mit Tz = l, Nz = n (AF (20)).
- 𝒱 = ⊕_P X_P über die Y-Punkte, X_P ⊂ 𝒱_P = {P⊗(P⊗h, x) : F_i(P)·h = ℓ_i(P)x}, d_P = dim X_P. T und N erhalten jeden Block. Für t ∈ Y_P ist (z_t, β_t z_t) eine Basis von X_P², und (β_t² − β_tT + N)z_t = 0 (AF (21)–(23)). dim 𝒱_P ≤ 2, 3 oder 4 je nach Lage von P (AF (29)).
- Auf Ω: q = (a⊗h_ω, x), p = (−b⊗h_ω, y), h_ω ≠ 0 (AF (10), (12)). Ich schreibe Λ_ω = span(a_ω, b_ω) und η_ω : Λ_ω → W für die lineare Abbildung mit η_ω(a) = q, η_ω(b) = −p, also η_ω(u) = (u⊗h_ω, G_ω(u)). Der Pfad ist λ⊗η_ω(λ) mit λ = sa + tb.
- Die Klassen ξ_ω = [b_ω⊗q_ω] bilden eine Basis von E/𝒱, dim E/𝒱 = 11 (AF §3.1).
- Die Projektionen der Ω-Zeilen spannen jeden Block: span{pr_P z_ω} = X_P (AF (26)).
- π₀ ist die Kontraktion des ersten Faktors mit der Normierungsform, D = ker(π₀, π₀T, π₀N) (U (5)).

**Eigene Schreibweisen.**
- Π_x = x²·id − xT + N für x ∈ F. Für eine Y-Stelle ist Π_{β_t}z_t = 0. Für eine Ω-Stelle ist Π_x z_ω = P_x(ω)⊗η_ω(P_x(ω)) mit P_x(ω) = b_ω − x·a_ω. Das ist der Pfadwert am Punkt mit dem Parameter x auf der Rohgeraden.
- Eine **Wurzel** ist ein Wert β, der als β_t einer Y-Stelle vorkommt. m_β ist die Zahl dieser Stellen, ρ die Zahl der Wurzeln.
- V^x = Π_x𝒱. Weil Π_x die Blöcke erhält, ist V^x = ⊕_P Π_xX_P = ⊕_P P⊗D^x_P mit Räumen D^x_P ⊂ W. D^x = Σ_P D^x_P, d^x = dim V^x, w^x = dim D^x.
- Ein **Knoten** ist ein Paar ν = (P, c) aus Y-Punkt und Farbe mit X_{P,c} ≠ 0. t_ν ist die Zahl der Ω-Stellen, deren Endpunkt der Farbe c am Punkt P liegt, d_ν = dim X_{P,c}.

## 2. Wörterbuch: Farben sind Wurzeln

**hergeleitet.** Eine Y-Stelle hat α_t = P_t v_tᵀ mit P_t ∈ A und v_t ∈ F². Der linke Pfadwert bei einem Argument k ∈ F² ist α_t k = (v_t·k)P_t. Er verschwindet genau für k ⊥ v_t. Im bewegten Rahmen ist das der Parameter β_t. Zwei Y-Stellen haben also genau dann dieselbe Wurzel, wenn ihre v_t proportional sind. Die Wurzelklassen sind die Punkte [v_t] ∈ ℙ¹, und sie hängen nicht vom Rahmen ab.

Bei Astra (§3) ist die Farbe c eines der drei binären Argumente, und U_c ist der Spann der z_t, deren linke Spalte bei c verschwindet. Das ist U_c = ker Π_{β_c} für die drei Wurzeln β_c. Sein Schnitt X_{P,c} = U_{c′} ∩ U_{c″} ist der gemeinsame Eigenraum von T und N zum Wurzelpaar {β_{c′}, β_{c″}}: Aus Π_{β′}v = Π_{β″}v = 0 folgt Tv = (β′+β″)v und Nv = β′β″v.

| Bei Astra (über F₂) | Körperfrei | Über F_q |
|---|---|---|
| drei Farben = die drei Punkte von ℙ¹(F₂) | Wurzelklassen [v_t] ∈ ℙ¹(F) | höchstens q + 1 Klassen |
| Y-Punkte auf den sieben Fano-Punkten | beliebige Punkte von ℙ²(F) | höchstens q² + q + 1 Punkte |
| U_c | ker Π_β, Dimension m_β | ebenso |
| X_{P,c} | gemeinsamer Eigenraum von T, N im Block X_P | ebenso; spannt den Block nicht mehr auf, sobald ρ ≥ 4 |
| Pfadwert bei Farbe c | Π_β z_ω, reiner Tensor am Punkt b_ω − βa_ω | ebenso |
| binärer Vertreter eines Punktes | kein ausgezeichneter Vertreter | Vertreter bis auf F_q* |

## 3. Spektralfassung über beliebigem Körper

**hergeleitet (Satz 1).** Für jedes x ∈ F, Wurzel oder nicht, gilt 𝒱 + A⊗D^x = E. Daraus folgt

 3w^x − 11 = dim(𝒱 ∩ A⊗D^x) ≥ d^x, w^x ≤ d^x, d^x = 19 − m_x.

*Beweis.* Der Kern von Π_x auf X_P ist der Spann der z_t mit t ∈ Y_P und β_t = x: Ein Vektor v im Kern gibt den Eigenvektor (v, xv) der Begleitmatrix zum Eigenwert x, und deren Eigenraum wird von den (z_t, xz_t) aufgespannt. Diese z_t sind unabhängig. Also ist d^x = 19 − m_x.
Für eine Ω-Stelle liegt P_x(ω)⊗η_ω(P_x(ω)) in V^x ⊂ A⊗D^x. Ein Funktional f mit f(P_x(ω)) = 1 gibt η_ω(P_x(ω)) ∈ D^x. Weil λ⊗η_ω(λ) ∈ 𝒱 für alle λ ∈ Λ_ω gilt, ist (v, w) ↦ [w⊗η_ω(v)] ∈ E/𝒱 alternierend auf Λ_ω. Für jedes w ∈ Λ_ω außerhalb von F·P_x(ω) ist also [w⊗η_ω(P_x(ω))] ein Vielfaches ≠ 0 von ξ_ω. Der Vertreter liegt in A⊗D^x. Das Bild von A⊗D^x in E/𝒱 enthält damit alle elf Basisklassen. Also 𝒱 + A⊗D^x = E und dim(𝒱 ∩ A⊗D^x) = 3w^x + 19 − 30. Der Schnitt enthält V^x, und w^x ≤ Σ_P dim D^x_P = d^x. □

**Abgleich (übernommen: U (12), (14), (17)).** U setzt δ_β = 10 − rk π₀Π_β. Mit Y-Punkten in der Normierung P₀ = 1 ist π₀(P⊗u) = u, also rk π₀Π_β = w^β und δ_β = 10 − w^β. Dann ist 3w − 11 ≥ d dasselbe wie m_β ≥ 3δ_β (U (14)), und w ≤ d dasselbe wie 2δ_β + ε_β ≤ 9 mit ε_β = m_β − 3δ_β (U (17)). U leitet (14) aus der Brent-Identität mit einer speziellen rechten Eingabe her. Der Beweis oben braucht nur die Blockzerlegung und die Quotientenbasis und teilt nirgends durch zwei. Neu ist am Satz also nur der Weg und die Lesart als Transversalität.

**hergeleitet (Folgerungen).**
- (1a) m_β ≤ 13 für jede Wurzel, und δ_β ≤ 4. Denn 3w − 11 ≥ d und w ≤ d geben 2d ≥ 11, also d ≥ 6, und 3w ≥ 17 gibt w ≥ 6.
- (1b) Der Kern der Summenabbildung ⊕_P D^x_P → D^x hat die Dimension d^x − w^x ≤ (2d^x − 11)/3. Bei m_x = 13 ist er null, bei m_x = 12 oder 11 höchstens eindimensional.
- (1c) **Inzidenz am Parameter x.** Ist dieser Kern null, so liegt jeder reine Tensor P⊗u ∈ V^x in einem einzigen Block: Für f mit f(P) = 0 ist Σ_Q f(Q)u_Q = 0, und die Summe ist direkt, also u_Q = 0 für Q ≠ P. Für eine Wurzel mit m_β = 13 geht deshalb jede Rohgerade am Parameter β durch einen Y-Punkt, und Π_βz_ω liegt in dessen Block. Das gilt für jede Wurzelzahl und in beiden Defekthaushalten.
- (1d) **Wurzelzahl.** Wegen Σm_β = 38 ist ρ ≥ 3, und ρ = 3 erzwingt (13, 13, 12).
- (1e) Ist D = Fk ≠ 0, so liegt k in ker Π_β für jede Wurzel mit m_β = 13. Denn π₀Π_βk = 0, und π₀ ist auf V^β injektiv.

**nachgerechnet (`wurzelprofile.py`; Eingänge U (13), (14), (17) übernommen).** Die Zahlenprofile (δ_β, ε_β) mit Σδ_β = 20 − u_Ω, Σm_β = 38, 2δ + ε ≤ 9, nach Zahl der Klassen:

| Klassen höchstens | 3 (F₂) | 4 (F₃) | 5 (F₄) | 6 (F₅) | 8 (F₇) | alle |
|---|---:|---:|---:|---:|---:|---:|
| u_Ω = 9 | 1 | 75 | 385 | 920 | 1974 | 2733 |
| u_Ω = 8 | 1 | 21 | 74 | 145 | 260 | 341 |

Die Gesamtzahlen 2733 und 341 stimmen mit U §2.5 und dessen Anhang überein; dort steht auch schon, dass mindestens drei Klassen nötig sind. Neu ist hier nur die Aufteilung nach der Klassenzahl. Das sind Zahlenprofile, keine Verfahren. Das eine Profil mit drei Klassen ist (13, 13, 12) mit δ = (4, 4, 3) bei u_Ω = 9 und δ = (4, 4, 4) bei u_Ω = 8.

**Lesart.** Ein binäres α erzwingt ρ ≤ 3 und damit die äußerste Ecke des Budgets: alle δ_β maximal. Schon ein viertes Element in ℙ¹ (F₃) gibt 75 bzw. 21 Profile frei. Das ist der erste Grund, warum F₂ besonders ist.

## 4. Der Dreiwurzelsatz

**hergeleitet (Satz 2).** Sei ρ = 3 mit Wurzeln β₁, β₂, β₃ über einem beliebigen Körper. Die Farbe c steht für die Wurzel β_c, und c′, c″ sind die beiden anderen.

- **(a) Zerlegung.** X_{P,c} = ker Π_{β_{c′}} ∩ ker Π_{β_{c″}} ∩ X_P. Es gilt X_P = ⊕_c X_{P,c}. T und N sind auf V_c = ⊕_P X_{P,c} die Skalare β_{c′}+β_{c″} und β_{c′}β_{c″}, vertauschen also. Π_{β_c} ist auf V_c der Skalar (β_c−β_{c′})(β_c−β_{c″}) ≠ 0 und auf den beiden anderen Summanden null. Damit V_c = V^{β_c}. Die Dimensionen d_c sind bis auf die Reihenfolge 6, 6, 7.
- **(b) Defekt.** D = ⊕_c (D ∩ V_c), und D ∩ V_c ist der Kern der Summenabbildung ⊕_P D_{P,c} → D_c (mit P₀ = 1). Also dim D = Σ(d_c − w_c) ≤ 1, und ein Defekt liegt in der Farbe mit d_c = 7. Der Raum der Relationen Σ_ω λ_ω(q_ω, p_ω) = 0 hat Dimension mindestens 2 + dim D.
- **(c) Geradenlage.** In einer Farbe mit w_c = d_c liegt jeder reine Tensor P⊗u ∈ V_c in einem einzigen Knotenraum X_{P,c}. Das trifft die beiden Farben mit d_c = 6 immer und die dritte bei D = 0. Ist D = Fk ≠ 0, so liegt P⊗u ∈ V_c nur dann nicht in einem Knotenraum, wenn der Träger K von k kollinear ist und P auf seiner Geraden L_D außerhalb von K liegt.
- **(d) Endpunkte.** Der Anteil von z_ω in V_c ist ein Vielfaches ≠ 0 des reinen Tensors P_c(ω)⊗η_ω(P_c(ω)) mit P_c(ω) = b_ω − β_ca_ω. Bei Geradenlage ist P_c(ω) ein Y-Punkt, und die Endpunkte der Farbe c am Punkt P spannen X_{P,c}.
- **(e) Knotenzählung.** Bei Geradenlage in der Farbe c sind die elf Elemente [Q_ω]⊗η_ω(P_c(ω)) in ⊕_ν (A/P_ν)⊗D_ν linear unabhängig. Dabei ist Q_ω ein zweiter Punkt der Rohgeraden und ν der Knoten des Endpunkts. Also t_ν ≤ 2d_ν an jedem Knoten, und Σ_ν (2d_ν − t_ν) = 2d_c − 11. Das ist 1 in den Sechserfarben und 3 in der Siebenerfarbe.
- **(f) Relationen an Knoten.** Sei Λ der Raum der Relationen der rechten Zeilen, in irgendeiner Skalierung der Ω-Stellen. Mit Vertretern k_c ∈ F² der drei Wurzelargumente, k₁ + k₂ + k₃ = 0, und den rechten Endpunkten e_{ω,c} = η_ω(α_ωk_c) gilt in jeder Farbe mit w_c = d_c und an jedem Knoten ν: Σ_{ω∈ν} λ_ω e_{ω,c} = 0. Die lokalen Kerne K_ν der rechten Endpunkte haben zusammen die Dimension Σ(t_ν − d_ν) = 33 − 19 = 14.

*Beweis.* (a) Die Paarbasis gibt Σ_c dim(ker Π_{β_c} ∩ X_P) = 2d_P. Ein Vektor im Kern dreier verschiedener Π_β ist null (Vandermonde in v, Tv, Nv). Die drei paarweisen Schnitte sind deshalb direkt in Summe: Zwei von ihnen liegen in einem gemeinsamen ker Π_β, der dritte schneidet diesen Kern nur in null. Ihre Dimensionen summieren sich auf mindestens 2·2d_P − 3d_P = d_P. Die Eigenwerte stehen in §2. Die Dimensionen folgen aus (1d): d_c = 19 − m_c.
(b) Die Koeffizientenvektoren (1, β_{c′}+β_{c″}, β_{c′}β_{c″}) der drei Quadriken (x−β_{c′})(x−β_{c″}) sind unabhängig. Für v = Σv_c ist also (π₀v, π₀Tv, π₀Nv) = 0 gleichwertig zu π₀v_c = 0 für alle c. Der Rest ist (1b). Zur letzten Aussage: Die Tripel (e_{ω,c})_c liegen im Kern von D₁ ⊕ D₂ ⊕ D₃ → W, weil Σ_c e_{ω,c} = η_ω(α_ω(k₁+k₂+k₃)) = 0 ist. ΣD_c = W gilt, weil sonst 𝒱 und alle elf Vertreter der Quotientenbasis in A⊗ΣD_c lägen. Der Kern hat also Dimension Σw_c − 10 = 9 − dim D, und elf Vektoren darin haben mindestens 2 + dim D Relationen. Eine Relation der Tripel ist eine Relation der Paare (q_ω, p_ω).
(c) Die erste Aussage ist (1c). Zur zweiten: Der Kern der Summenabbildung wird von κ = (κ_Q) aufgespannt, K = {Q : κ_Q ≠ 0}. Für P⊗u = Σ_Q Q⊗u_Q und f mit f(P) = 0 ist (f(Q)u_Q)_Q = γ(f)κ mit einer Linearform γ auf P^⊥. Ist γ = 0, so liegt P⊗u im Knotenraum. Sonst gibt es f₀ ≠ 0 mit γ(f₀) = 0 und f₁ mit γ(f₁) = 1. Aus f₀(Q)u_Q = 0 folgt, dass alle beteiligten Q ≠ P auf der Geraden f₀ = 0 durch P liegen. Aus f₁(Q)u_Q = κ_Q folgt K ⊂ {f₀ = 0} und P ∉ K.
(d) Π_{β_c}z_ω = P_c(ω)⊗η_ω(P_c(ω)) nach §1, und Π_{β_c} ist die Projektion auf V_c bis auf den Skalar aus (a). η_ω(P_c(ω)) ≠ 0, weil p_ω und q_ω unabhängig sind. Das Aufspannen folgt aus AF (26) und X_P = ⊕_c X_{P,c}.
(e) Die Abbildung ⊕_ν (A/P_ν)⊗D_ν → E/𝒱, (x mod P_ν)⊗u ↦ [x⊗u], ist wohldefiniert, weil P_ν⊗D_ν in 𝒱 liegt. Sie bildet das Element der Stelle ω auf ein Vielfaches ≠ 0 von ξ_ω ab (Beweis von Satz 1). Die ξ_ω sind unabhängig, also auch die Urbilder. Die Summe ist Σ2d_ν − Σt_ν = 2d_c − 11.
(f) Σ_ω λ_ω e_{ω,c} = 0 gilt in W, weil e_{ω,c} linear von (q_ω, p_ω) abhängt. In D_c = ⊕_ν D_ν zerfällt die Gleichung nach Knoten. Die Dimension ist Σt_ν − Σd_ν. □

**Was Satz 2 gegenüber Astra §3 ändert.**
- Die Zerlegung (a), die Zahlen (6, 6, 7) und der Kern ≤ 1 sind Astras Schritte, hier nur ohne binäre Werte.
- Astras „entscheidender Schritt“ benutzt, dass auf einer Fano-Geraden nur zwei weitere Punkte liegen. Nach (c) braucht man das in zwei der drei Farben gar nicht. In der dritten Farbe braucht man es nur, wenn D ≠ 0 ist. Heliums Gegenbeispiel über F₄ (`antigravity-gegenlesung-farben.md`, Zeile zur Geradenlage) ist genau der verbleibende Fall: drei kollineare Punkte von K und ein vierter Punkt der Geraden.
- (b) gibt dim D ≤ 1 im Dreiwurzelfall, ohne U (5), (9).
- (e) ist schärfer als Astras Punktbudget t_P ≤ 2d_P, weil es je Farbe gilt.
- (f) sagt: Die Relationen der rechten Endpunkte gibt es über jedem Körper, mit denselben Koeffizienten in allen drei Farben. Was über F₂ dazukommt, steht in §7.2.

**hergeleitet (Verbindung zur Nichtinzidenz).** Im Dreiwurzelfall schrumpft der Baum aus `fable-a10-nichtinzidenz.md` §8 auf einen Ast. Nach (b) ist k ein gemeinsamer Eigenvektor von T und N, und zwar zum Paar der beiden Wurzeln mit m_β = 13. Nach (c) kann eine Stelle nur in der Siebenerfarbe aus den Blöcken herausfallen, und nur wenn K kollinear ist. Die Äste „K nicht kollinear“ und „k kein gemeinsamer Eigenvektor“ sind leer. Es bleibt „K kollinear, Eigenlinie, Endpunkt der Siebenerfarbe ein virtueller Punkt auf L_D“. Über F₂ ist auch der leer, weil L_D nur drei Punkte hat (Astra §3, Dots Kartenbericht).

Für ρ ≥ 4 trifft die Spektralfassung die Nichtinzidenz nur über (1c) und (1e): Eine Wurzel mit m_β = 13 erzwingt Inzidenz an ihrem Parameter, und der Defektvektor liegt in ihrem Kern. Mehr habe ich nicht.

## 5. Positivkontrolle: Die bekannten Verfahren sind Dreiwurzelverfahren

**nachgerechnet (`wurzelscan.py`, Ausgabe `wurzelscan-ausgabe.txt`).** Für jede Datei unter `erkundung/steigung-fuenf/pappus/` und `verfahren/` mit dem Format ⟨3,2,m⟩ habe ich die Rang-eins-Faktoren α_t = P_t v_tᵀ nach [v_t] sortiert.

| Länge | Dateien | Körper | Wurzelklassen |
|---|---:|---|---|
| 5m (Hopcroft–Kerr, m = 5 bis 8) | 4 | Z | 3 in jeder Datei |
| 5m − 1 (m = 13 bis 18) | 29 | Q, F₂, F₃, F₄, F₅, F₇, F₈, F₉, F₁₁, F₁₃, F₃₂ | 3 in jeder Datei |
| 5m − 2 (m = 25, 27) | 15 | Q, F₃, F₄, F₇, F₈, F₉, F₁₁, F₁₃, F₁₇ | 3 in jeder Datei |
| 5m − 3 (m = 37) | 2 | F₃, F₁₁ | 3 |
| 5m − 9 (m = 99) | 5 | Q, F₃, F₄, F₉, F₁₁ | 3 |

Neun Dateien über rationalen Funktionenkörpern habe ich nicht ausgewertet. Die Klassengrößen stehen in der Ausgabe, zum Beispiel (17, 17, 16) bei m = 13 und (21, 21, 20) oder (22, 20, 20) bei m = 16.

**nachgerechnet (`farbkontrolle.py`, Ausgabe `farbkontrolle-ausgabe.txt`).** An zwölf Verfahren der Länge 5m − 1 (m = 13 bis 18; vier über F₂, zwei über F₃, eines über F₅, fünf über Q modulo 1000003) habe ich die Aussagen von Satz 2 für das jeweilige m nachgerechnet. Die Rechnung ist rahmenfrei: Sie benutzt nur die drei Wurzelargumente k_c und die Pfadwerte (α_tk_c)⊗(k_cᵀJβ_t).

| Aussage | Ergebnis in allen zwölf Dateien |
|---|---|
| dim 𝒱 = r − 3m, d_c = dim 𝒱 − m_c, 𝒱 = V₁ ⊕ V₂ ⊕ V₃ | trifft zu |
| V_c ist direkte Summe der Knotenräume | trifft zu |
| w_c = d_c, und 3w_c − dim(𝒱 ∩ A⊗D_c) = \|Ω\| | trifft zu |
| jeder Ω-Endpunkt liegt im Knotenraum seines Punktes; die Endpunkte spannen jeden Knotenraum | trifft zu |
| Knotentensoren unabhängig; Σ(2d_ν − t_ν) = 2d_c − \|Ω\| je Farbe | trifft zu |
| Relationsraum der rechten Zeilen | Dimension 2 = \|Ω\| − u_Ω |

Für m = 13 ist zum Beispiel d = (8, 8, 9) und Σ(2d_ν − t_ν) = (2, 2, 4). Für m = 10 wären es (6, 6, 7) und (1, 1, 3). Die Familie hat also in jeder Farbe mehr Luft als ein A₁₀ hätte.

**Lesart (hergeleitet).** Satz 2 ist an echten Verfahren bestätigt, auch über Körpern mit vielen verfügbaren Wurzeln. Dass alle bekannten Verfahren drei Wurzeln haben, ist ein Befund über den Bestand, kein Satz. Er sagt aber, wo ein 49er am ehesten zu suchen oder auszuschließen wäre.

## 6. Binäres α-Gerüst über jedem Körper der Charakteristik 2

### 6.1 Aussage

**hergeleitet und nachgerechnet, bedingt auf die Eingänge in §10 (Satz 3).** Sei K ein Körper der Charakteristik 2. Es gibt kein A₁₀ mit L = 18 über K, dessen linke Faktoren α_t nach einem gemeinsamen Basiswechsel aus GL₃(K) × GL₂(K) und Skalierung der einzelnen Terme Einträge in F₂ haben. Die Faktoren β_t und γ_t sind beliebig.

**hergeleitet (Folgerung 3a, bedingt).** Über K gibt es dann auch keine Zerlegung der Länge 49 von ⟨3,2,10⟩ mit solchen α_t. Denn Lemma F braucht nur binäre α_t (übernommen: `opus-binaerer-schritt-m10-12.md` §1.1, letzter Absatz). Es gibt s = 0 und D_H = 0, also fallen B₁₀ und der Zweig L = 17, und C₁₀ fällt in jeder Charakteristik (übernommen: `opus-gegenlesung-f2-kette.md`, Teil 1a).

**hergeleitet (Folgerung 3b, andere Fassung der Voraussetzung).** Die Voraussetzung ist gleichwertig zu: Es gibt genau drei Wurzeln, und alle Y-Punkte liegen in einer Fano-Unterebene Π von ℙ²(K). Eine Richtung ist klar. Umgekehrt: Nach Basiswechsel sind die v_t in {e₁, e₂, e₁+e₂} und die P_t binär. Für eine Ω-Stelle sind die drei farbigen Punkte b, a und a + b. Zwei davon gehören zu Sechserfarben und sind nach Satz 2 (c) Y-Punkte, also a = x₁P̂₁ und b = x₂P̂₂ mit binären P̂_i (bei anderer Lage der Farben entsprechend). Der dritte ist x₁P̂₁ + x₂P̂₂. Ist er ein Y-Punkt, so ist er der dritte Fano-Punkt der Geraden, also x₁ = x₂, und α_ω ist bis auf einen Skalar binär. Ist er keiner, so ist nach Satz 2 (c) der Träger K kollinear auf einer Geraden durch ihn. K hat mindestens drei Punkte: Zwei Vektoren κ_Q = (Q⊗h_Q, x_Q) an verschiedenen Punkten können sich nicht aufheben, weil ihre H-Anteile in verschiedenen Räumen Q⊗H_c liegen und ein reiner Ergänzungsvektor nur an P_* möglich ist (Astra §2). K besteht also aus den drei Fano-Punkten einer Fano-Geraden, und die einzige Fano-Gerade durch einen Nicht-Fano-Punkt von L_ω ist L_ω selbst. Dann hätte z_ω genau drei Trägerpunkte, und sein Anteil an P̂₁ läge in zwei Farben. Das widerspricht dem Dreipunkt-Lemma (übernommen: `fable-a10-nichtinzidenz.md`, Satz 3), nach dem jeder Anteil ein gemeinsamer Eigenvektor ist.

### 6.2 Was sich gegenüber Astra ändert

**hergeleitet.** Ich bin Astras §§2–4 Schritt für Schritt mit binären α_t und beliebigen β_t über K durchgegangen. Die Pfadwerte Z_ω(c) = (α_ωc)⊗(cᵀJβ_ω) haben weiter binäre linke Faktoren, aber rechte Faktoren in K¹⁰.

| Schritt bei Astra | Mit β über K |
|---|---|
| §2: Farben markieren die drei Fano-Punkte der Geraden; Determinante eins; h auf einer Geraden unabhängig | unverändert |
| §2: L = 17 unmöglich (Rang auf Y höchstens 14) | unverändert, braucht nur binäre Y-Punkte |
| §3: Farbzerlegung, (6, 6, 7), Kern ≤ 1, Geradenlage an Fano-Punkten, Endpunkte spannen | unverändert (Satz 2; die Endpunkte sind Fano-Punkte, weil α binär ist) |
| §4: ΣD_c = W, Abbildung ⊕V_c → W mit binären Vertretern, Rang der verketteten Pfade ≤ 9 | unverändert. Der Relationsraum Λ ist aber ein K-Raum und nicht mehr über F₂ definiert |
| §4: Σ_{n∋P} R_n(P) = 0, h_n = Mn | unverändert über K (Rang der Inzidenzmatrix ist 4 in Charakteristik 2) |
| §4: Eine Relation ≠ 0 lässt höchstens eine Gerade aus | unverändert. Aus h_{n₁} = h_{n₂} = 0 folgt M = h₀aᵀ mit a ∝ n₁ × n₂, also wieder vier Geraden mit demselben h; das Verkleben und Σn = 0 gelten über K |
| §4: Rangvektoren, „drei Einsen und vier Zweien“ | **bricht.** Über F₂ gibt es nur drei Relationen ≠ 0. Über K hat Λ viele Richtungen. Es folgt nur noch (G) unten |
| §4: lokale Kerne genau zweidimensional und gleich Λ\|_P | unverändert (keine Relation lässt drei Geraden aus; 14 = 7 · 2). Dazu dim Λ = 2 genau |
| §4: lokaler Farbtest | gilt in der Form (L) unten. Astras Begründung „jede Stelle kommt in einer der beiden Relationen vor“ entfällt: Eine Stelle kann in allen Relationen den Koeffizienten null haben |
| §§5–6: Aufzählung über 35 Rangvektoren | reicht nicht mehr; ersetzt durch §6.3 |

### 6.3 Das endliche Problem

**hergeleitet.** Jede Ω-Stelle ω gibt ein Funktional f_ω auf Λ (ihr Koeffizient). Weil dim Λ = 2 ist, zählt nur: f_ω = 0, oder die **Klasse** von f_ω in ℙ¹(K). Eine Menge von Stellen hat Rang 0, 1 oder 2, je nachdem, wie viele verschiedene Klassen sie enthält. Über F₂ gibt es drei Klassen, über F₄ fünf, über einem unendlichen K beliebig viele; mehr als elf werden nie gebraucht. Notwendig sind:

- **(O)** Auf jeder Fano-Geraden liegen höchstens drei Stellen (die h sind unabhängig), zusammen elf.
- **(G)** Jede Gerade hat Rang ≥ 1, insbesondere ist jede Gerade belegt. Geraden vom Rang 1 haben paarweise verschiedene Klassen. *Begründung:* Eine Gerade vom Rang 0 wird von jeder Relation ausgelassen, eine vom Rang 1 von genau der Relation, die ihre Klasse tötet. Jede Relation ≠ 0 lässt höchstens eine Gerade aus. Gäbe es eine Gerade vom Rang 0, so hätten die anderen sechs Rang 2, also mindestens zwölf Stellen.
- **(T)** 4 ≤ t_P ≤ 6 an jedem Punkt. *Begründung:* d_P = t_P − 2 wegen des lokalen Kerns, d_P ≤ 4 nach AF (29), und t_P ≤ 2d_P nach Satz 2 (e).
- **(L)** An jedem Punkt haben die drei Farben die Ränge (2, 0, 0) oder (1, 1, 0), im zweiten Fall mit zwei verschiedenen Klassen. *Begründung:* Der lokale Kern ist Λ|_P und zerfällt nach Farben, weil die Endpunkte verschiedener Farben in verschiedenen X_{P,c} liegen. Der Anteil der Farbe c ist {(f_ω(λ))_ω : f_τ(λ) = 0 für alle τ anderer Farbe}, mit Dimension 2 − Rang(andere Farben). Die Summe dieser Dimensionen ist genau in den beiden genannten Fällen gleich 2.
- **(X)** An jedem Knoten sind die Tensoren [L_ω]⊗e_ω unabhängig (Satz 2 (e)). Für die drei Geraden L¹, L², L³ durch P ist [L³] = [L¹] + [L²] in A/P. Sei A_i ⊂ Λ der Annullator der Funktionale der Stellen des Knotens auf Lⁱ. Dann lautet die Bedingung dim A₁ + dim A₂ + dim A₃ − dim(A₁+A₂+A₃) = 2·dim(A₁∩A₂∩A₃). *Begründung:* Der Relationsraum der Endpunkte des Knotens ist das Bild von Λ. Eine Relation der Tensoren besteht aus λ ∈ A₂ und λ′ ∈ A₁ mit λ − λ′ ∈ A₃, und sie ist genau dann trivial, wenn beide in A₁∩A₂∩A₃ liegen.

(X) enthält, dass jeder Endpunkt ≠ 0 ist und dass die Endpunkte zweier Stellen derselben Geraden am selben Knoten unabhängig sind.

**nachgerechnet (`fano_k.py`).** Das Programm zählt in zwei Phasen. Phase 1 wählt Geradenweise die Belegung und die Klassen (bis auf Umbenennung der Klassen und Reihenfolge der Stellen einer Geraden) und prüft an jedem Punkt, dessen drei Geraden belegt sind, ob es überhaupt eine lokale Färbung mit (T), (L), (X) gibt. Phase 2 sucht die Farbbijektionen. Farben, Klassen und Stellen einer Geraden werden nicht weiter symmetriereduziert; es zählt nur, ob etwas übrig bleibt.

| Lauf | Klassen | Nullfunktional | Muster nach Phase 1 | mit Färbung | Zeit |
|---|---|---|---:|---:|---|
| F₂ (Astras Fall) | ≤ 3 | nein | 3 780 | **0** | 2 s |
| | ≤ 4 | nein | 79 082 | **0** | 10 s |
| | ≤ 4 | ja | 89 314 | **0** | 20 s |
| F₄ | ≤ 5 | ja | 410 059 | **0** | 46 s |
| **beliebiges K** | beliebig | ja | 1 156 496 | **0** | 1 min 54 s |
| Kontrolle ohne (X) | beliebig | ja | 2 341 150 | 0 | 3 min 20 s |
| Kontrolle ohne Klassenbedingung in (G) | ≤ 4 | ja | 89 314 | 0 | 21 s |
| Kontrolle mit abgeschwächtem (L) (Rangsumme ≤ 3) | ≤ 3 | nein | 3 780 | 140 | 2 s |

Die Ausgaben liegen in `lauf-*.txt`. Der F₂-Lauf gibt wie bei Astra und Opus null. Der abgeschwächte Lauf findet Belegungen, die Null kommt also nicht aus einem Suchfehler. Ohne (X) bleibt die Null. Ohne die Klassenbedingung in (G) ändert sich bei höchstens vier Klassen nicht einmal die Zahl der Muster nach Phase 1 (89 314 mit und ohne); neben (X) schneidet sie dort nichts mehr ab. Einen Lauf ohne beide Bedingungen zugleich habe ich nach zwölf Minuten abgebrochen; dazu gibt es keine Aussage. Tragend sind also (O), (T), der Farbtest (L) und eine der beiden Bedingungen (G), (X).

**nachgerechnet (Kontrollen der Codierung).**
- `selbsttest_x.py`: Für 16 863 zufällige Knoten über GF(1000003) stimmt die Formel (X) mit dem direkt berechneten Rang der Tensoren überein (7 061 unabhängig, 9 802 abhängig). Für 20 000 zufällige Punkte stimmt die Rangregel (L) mit der direkt berechneten Zerlegung des lokalen Kerns nach Farben überein (2 545 zerfallen, 17 455 nicht).
- Symmetriebrechung: `fano_k.py --raw-labels` zählt ohne Normalform der Klassen und ohne Sortierung der Stellen einer Geraden und bringt die Treffer nachträglich auf Normalform. Im abgeschwächten Lauf mit höchstens drei Klassen und Nullfunktional findet die rohe Zählung 8 064 Muster mit Färbung. Das sind 140 verschiedene Normalformen, so viele wie der Lauf mit Symmetriebrechung findet (`lauf-symmetrie-klassen3.txt`). Dieselbe Kontrolle mit vier Klassen lief in der rohen Zählung in die Zeitgrenze von 25 Minuten und ist nicht abgeschlossen; der Lauf mit Symmetriebrechung findet dort 684 Muster.
- `muster_binaer.py`: An den vier binären Verfahren mit m = 16, 17, 18 habe ich Geraden, Farbbijektionen und Klassen der Ω-Stellen ausgelesen. (X) gilt an jedem Knoten. (G) gilt in allen vier Dateien. (L) trifft an drei oder vier der sieben Punkte zu; an den übrigen ist die Rangsumme der Farben größer als 2. Das ist bei m ≥ 16 zulässig, weil dort die lokalen Kerne zusammen mehr als 14 Dimensionen haben, und bei m = 10 nicht. Das prüft die Codierung von (X) und (G) an echten Daten. Eine Positivkontrolle für das ganze System bei m = 10 gibt es nicht, weil kein A₁₀ bekannt ist.

### 6.4 Reichweite

- Satz 3 betrifft über F₄, F₈ und jedem anderen Körper der Charakteristik 2 nur die Zerlegungen mit binärem α. Eine Zerlegung über F₄ mit echten F₄-Einträgen in α kann bis zu fünf Wurzeln und 21 Y-Punkte haben und ist nicht erfasst.
- Die Klasse ist echt größer als „über F₂“: Bei festem binärem α sind die Bedingungen an β und γ nicht linear, eine Lösung über K muss nicht über F₂ existieren.
- Bedingt ist der Satz auf alles, worauf Astras Kette bedingt ist (§10). Neu geprüft habe ich davon nichts.
- Der Satz sagt, worauf es bei der Maschine ankommt: auf das α-Gerüst. Dass β und γ in F₂ liegen, wird nirgends gebraucht.

## 7. Wo die Maschine wesentlich an F₂ hängt

### 7.1 Drei Wurzeln

**hergeleitet.** Für ρ ≥ 4 spannen die gemeinsamen Eigenräume den Block nicht mehr auf. Beispiel: d_P = 2 mit vier Y-Stellen zu vier verschiedenen Wurzeln. Die vier Kerne ker Π_β sind vier verschiedene Geraden in X_P, je zwei schneiden sich in null, T_P und N_P vertauschen nicht. Ein solcher Block hat keinen gemeinsamen Eigenvektor. Eine Ω-Stelle mit drei Trägerpunkten hat nach dem Dreipunkt-Lemma nur gemeinsame Eigenvektoren als Anteile, kann also einen solchen Block nicht treffen. Er muss von Stellen mit mindestens vier Trägerpunkten aufgespannt werden. Das sind die offenen Blätter (a) und (h) der Landkarte. Über F₃ sind vier Wurzeln und vier Punkte je Gerade möglich, also schon beides.

Es bleibt Satz 1: Für jede einzelne Wurzel gelten die Transversalität und die Kernschranke (1b). Mit wachsender Wurzelzahl werden die d^β groß (im Mittel 19 − 38/ρ) und die Schranke wird schwach.

### 7.2 Einheitliche Punktvertreter

**hergeleitet.** Astras §4 summiert an einem Punkt P über die Farben und fasst die Stellen einer Geraden n zu einer linearen Abbildung R_n zusammen. Dazu muss der Endpunkt jeder Stelle an P derselbe Vektor sein. Allgemein ist α_ωk_c = γ_{ω,c}·P̂ mit Skalaren γ_{ω,c}, die von Stelle und Farbe abhängen. Die Knotenrelation aus Satz 2 (f) lautet dann Σ_ω λ_ωγ_{ω,c}η_ω(P̂) = 0, und die Summe über die Farben ist keine Aussage über R_n mehr. Über F₂ ist γ ≡ 1, weil F₂* = {1} ist. Über F₃ bleibt ein Vorzeichen je Stelle und Punkt, über einem großen Körper ein freier Skalar.

**nachgerechnet (`farbkontrolle.py`).** Der Relationsraum der *rechten Zeilen* hat in allen zwölf Dateien die Dimension 2. Der Relationsraum der *verketteten Pfade* (dieselben Koeffizienten für die Tensoren Z_ω(c) in allen drei Farben), mit dem Astra arbeitet, hat die Dimension

| Dateien | Dimension |
|---|---:|
| vier Verfahren über F₂ (m = 16, 17, 18) | 2 |
| m = 16 über F₃ | 2 |
| m = 13 über F₃ | 1 |
| m = 13 über F₅; m = 13 bis 16 über Q | 0 |

Astras Ausgangspunkt „elf verkettete Pfade vom Rang höchstens neun“ ist also keine Eigenschaft von A-Profilen, sondern eine der binären Vertreter. Über Q sind die verketteten Pfade der Pappus-Verfahren unabhängig.

Daran hängen zwei Schritte: die Inzidenzgleichung Σ_{n∋P} R_n(P) = 0 mit ihrem Kern {n ↦ Mn}, und damit „eine Relation lässt höchstens eine Gerade aus“. Dieser Schluss benutzt außerdem, dass der Kern der Fano-Inzidenzmatrix aus den linearen Funktionen besteht. Für eine andere Punkt-Geraden-Lage müsste man ihn neu führen.

### 7.3 Die Zählung 14 = 2 · 7

**hergeleitet.** Die lokalen Kerne haben zusammen die Dimension 14. Über F₂ gibt es sieben Punkte, und an jedem ist Λ|_P zweidimensional. Also ist jeder lokale Kern genau Λ|_P, und der Farbtest (L) folgt. In PG(2,q) mit q ≥ 3 gibt es mindestens 13 Punkte, und 14 < 2 · 13. Dann ist an den meisten Punkten nichts erzwungen. Auch im Dreiwurzelfall über einem großen Körper bleibt nur Rang(Λ|_ν) ≤ t_ν − d_ν an jedem Knoten.

**nachgerechnet (`farbkontrolle.py`).** In den Verfahren mit m = 13 (über Q, F₃, F₅), m = 14 (über Q) und m = 16 (über F₂) ist trotzdem an jedem Knoten der lokale Kern gleich der Einschränkung von Λ (zum Beispiel Summe 17 = 17 bei m = 13). Bei m = 15, 16 über Q, m = 16 über F₃ und m = 17, 18 über F₂ ist er an einzelnen Knoten größer. Ein allgemeines Gesetz ist das also nicht.

### 7.4 Lemma F und L = 17

**übernommen (`opus-binaerer-schritt-m10-12.md` §1, §4).** Lemma F braucht λ² = α(x^{[2]}(v^{[2]})ᵀ), also α-Koeffizienten in F₂. Über F_q gilt dieselbe Aussage mit der q-ten Potenz und trägt in den Restprofilen nichts.

**hergeleitet (geometrische Lesart).** Ist α über F_q rational, so sind die Y-Punkte P = Su mit u ∈ F_q³. Dann ist P^{[q]} = S^{[q]}u = MP mit M = S^{[q]}S⁻¹. Auf Y ist das eintragsweise Potenzieren mit q also eine Kollineation, und a_i^q = (Ma)_i/(Ma)_0. Auf Ω gilt das nicht, weil a_ω im bewegten Rahmen kein rationaler Punkt ist. Der Inhalt von Lemma F in der q-ten Potenz sitzt deshalb ganz auf Ω.

Für q = 2 gibt das einen zweiten Weg zu Astras Ausschluss von L = 17: Die reine Relation Σ a_i²h_i = 0 wird auf Y zur linearen Relation Σ_i (Ma)_ih_i = 0. Das ist ein Element von HP₁ = H ⊕ a₁H ⊕ a₂H, das auf ganz Y verschwindet. Weil S → F^Y injektiv ist (AF (2), U = 0), ist es null, und weil M invertierbar ist, sind alle h_i = 0. Über F₄ ist P^{[2]} = S^{[2]}ū mit dem konjugierten Punkt ū; das ist keine Kollineation, und der Schluss entfällt. Astras Zählung gibt dasselbe: 2 · 7 = 14 < 17, aber 2 · 21 ≥ 17.

**Folge.** Außerhalb des binären α-Gerüsts stehen in Charakteristik 2 weder s = 0 noch L = 18 zur Verfügung. Dort bleiben A₁₀ mit L = 17, A₁₀ mit L = 18 und B₁₀.

### 7.5 Was über F₃ und F₄ bliebe

**hergeleitet.** Über F₃ (2 ≠ 0, nur A₁₀ mit L = 18): höchstens vier Wurzeln, 13 mögliche Y-Punkte, 13 Geraden mit je vier Punkten, Vertreter bis aufs Vorzeichen. Es bleiben 75 + 21 Zahlenprofile statt 2733 + 341. Satz 2 gilt nur im Teilfall mit drei Wurzeln. Dort fehlen die Schritte aus §7.2 und §7.3. Im Teilfall mit vier Wurzeln fehlt schon die Zerlegung (§7.1). Über F₄ kommen L = 17 und B₁₀ dazu.

Ein endlicher Ausschluss über F₃ wäre deshalb kein Nachbau von Astras Aufzählung, sondern eine Aufzählung über der Landkarte mit den Zusatzangaben „Punkte in PG(2,3), höchstens vier Wurzeln“. Ich habe sie nicht begonnen.

## 8. Der Dreiwurzelfall über beliebigem Körper: was schon gilt und was fehlt

**hergeleitet.** Für ρ = 3 über beliebigem F gilt Satz 2. Zusätzlich:

- **Verkleben ohne Fano.** Sei h ∈ H_c ∖ 0. Dann haben höchstens drei Ω-Stellen ein h_ω ∝ h, und sie liegen auf verschiedenen Geraden. *Beweis.* Zwei Stellen derselben Geraden haben unabhängige h. Nach AF (28) verschwindet die skalare Kubik κ·h auf jeder Rohgeraden mit h_ω ∝ h. Bei vier Geraden wäre κ·h ≡ 0. Dann gibt es eine Linearform g mit F_i·h = ℓ_ig, und R(v) = (v⊗h, g(v)) erfüllt v⊗R(v) ∈ 𝒱 für alle v ∈ A. Also ist (v, w) ↦ [w⊗R(v)] alternierend auf A und faktorisiert über Λ²A. Für jede der vier Stellen ist η_ω ein Vielfaches von R|_{Λ_ω}, also ξ_ω ein Vielfaches des Bildes von a_ω ∧ b_ω. Vier Vektoren in Λ²A sind abhängig, die ξ_ω aber nicht. □ Im regulären Chart steht das schon in `chatgpt-a10-z7-kern.md` §4 (übernommen aus K §2.2). Astras Verklebeschritt ist der Sonderfall, in dem die Inzidenzgleichung vier Geraden mit demselben h liefert.
- **Nicht alle Knoten eindimensional.** Bei Geradenlage in allen drei Farben liegen mindestens vier der 19 Dimensionen in Knoten der Dimension ≥ 2. *Beweis.* Ein Knoten mit d = 1 hat t ≤ 2. Bei t = 2 sind die beiden Endpunkte proportional, also auch die h. Zwei Stellen mit proportionalem h liegen auf verschiedenen Geraden und teilen höchstens einen Knoten. Bei Klassen der Größe ≤ 3 gibt es höchstens 3 + 3 + 3 + 1 = 10 solche Knoten. Knoten mit t = 1 gibt es höchstens fünf (Summe der Fehlbeträge). Also höchstens 15 eindimensionale Knoten. □

**Was für einen Ausschluss fehlt.** Zwei Dinge, die über F₂ die Fano-Ebene liefert:
1. ein Ersatz für „eine Relation lässt höchstens eine Gerade aus“. Im Allgemeinen hat man nur die Knotenrelationen aus Satz 2 (f), und die koppeln die Farben nicht;
2. ein Ersatz für die Gleichheit „lokaler Kern = Λ|_ν“. Im Allgemeinen gilt nur Rang(Λ|_ν) ≤ t_ν − d_ν bei Σ(t_ν − d_ν) = 14.

Ohne beides ist das Problem keine endliche Aufzählung: Die Punkte sind frei, und die Bedingungen aus Satz 2 lassen sich nach meiner Einschätzung kombinatorisch erfüllen (nicht nachgerechnet). Mein Versuch, daraus einen Ausschluss zu machen, ist in `versuche/V-A10-FQ-farben-jenseits-f2.md` abgelegt.

**Empfehlung, kein Ergebnis.** Der Dreiwurzelfall ist die Stelle, an der sich ein weiterer Schritt am ehesten lohnt:
- Alle bekannten Verfahren liegen dort (§5). Ein Ausschluss des Dreiwurzelfalls für m = 10 würde jeden 49er vom Bau der bekannten Familie verbieten, über jedem Körper.
- Die Zählung ist bei m = 10 eng: Fehlbeträge (1, 1, 3) statt (2, 2, 4) bei m = 13.
- Ein enger Zwischenfall wäre: drei Wurzeln und höchstens sieben Y-Punkte in beliebiger Charakteristik. In Charakteristik ≠ 2 sind das sieben Punkte mit höchstens sechs Dreipunktgeraden (vollständiges Viereck mit Diagonalpunkten). Die Schritte aus §7.2 müsste man für diese Lage neu führen.

## 9. Antwort auf die Frage des Auftrags

| Teil der F₂-Maschine | Lässt sich heben? | Belegt in |
|---|---|---|
| Farbzerlegung (Astra §3, erster Absatz) | ja, über jedem Körper, genau wenn es drei Wurzeln gibt | Satz 2 (a) |
| Dimensionen (6, 6, 7), Kern ≤ 1 | ja, bei drei Wurzeln; für jede einzelne Wurzel in der Form von Satz 1 | Satz 1, Satz 2 |
| Geradenlage | in zwei Farben ja, ohne endliche Punktmenge; in der dritten nur bei D = 0 oder bei Fano-Punkten | Satz 2 (c) |
| zwei Relationen | als Relationen der rechten Zeilen über jedem Körper; als Relationen der verketteten Pfade nur mit einheitlichen Vertretern | Satz 2 (b), (f); §7.2 |
| „höchstens eine Gerade ausgelassen“, lokaler Kern = Λ\|_P, Farbtest | nur in der Fano-Ebene; dort aber mit β, γ über jedem K | §6, §7.2, §7.3 |
| Lemma F, L = 17 | nur mit binärem α | §7.4 |
| endliche Aufzählung | mit binärem α über jedem K der Charakteristik 2 | Satz 3 |

Bringt das A₁₀ über einem weiteren Körper voran? Über keinem Körper vollständig. Neu ausgeschlossen ist, bedingt, die Klasse „binäres α-Gerüst“ über allen Körpern der Charakteristik 2. Für 2 ≠ 0 ist nichts ausgeschlossen. Dort ordnet Satz 2 den Dreiwurzelfall und verkleinert meine Nichtinzidenz auf einen Ast.

## 10. Eingänge für die Gegenlesung

| Nr. | Eingang | Belegart | Quelle | Gebraucht in |
|---|---|---|---|---|
| E1 | 𝒱, z, l, n, T, N; Blockzerlegung, Paarbasis, (β² − βT + N)z = 0 | übernommen | AF (18)–(23) | überall |
| E2 | Ω-Normalform, h_ω ≠ 0, binäre Identität, κ\|_L·h_ω = 0 | übernommen | AF (10), (12), (13), (28) | Sätze 1–3, §8 |
| E3 | ξ_ω = [b_ω⊗q_ω] ist Basis von E/𝒱 | übernommen | AF §3.1 | Sätze 1–3, §8 |
| E4 | Ω-Projektionen spannen jeden Block | übernommen | AF (26), über (9) | Satz 2 (d), Satz 3 |
| E5 | dim 𝒱_P ≤ 2, 3, 4 | übernommen | AF (29) | (T) in §6.3 |
| E6 | δ_β, Σδ_β = 20 − u_Ω, m_β ≥ 3δ_β, 2δ_β + ε_β ≤ 9 | übernommen | U (12)–(14), (17) | nur Abgleich und Zahlenprofile in §3 |
| E7 | D = ker(π₀, π₀T, π₀N) | übernommen (Definition) | U (5) | Satz 2 (b), (c) |
| E8 | Astras §§2–4 in der Fassung für F₂ | übernommen, in §6.2 Schritt für Schritt über K neu hergeleitet | `codex-astra-a10-f2-aufzaehlung.md`; beide Gegenlesungen | Satz 3 |
| E9 | Lemma F mit binärem α und beliebigen β, γ; daraus s = 0, D_H = 0 | übernommen | `opus-binaerer-schritt-m10-12.md` §1 | Folgerung 3a |
| E10 | Reduktion eines 49ers auf A₁₀ mit L = 18 bei s = 0 (DIM1/DIM2, C₁₀, Diagonalreduktion, A-Rahmen) | übernommen | `opus-gegenlesung-f2-kette.md` Teil 1a | Folgerung 3a |
| E11 | Dreipunkt-Lemma für reine Pfade | übernommen (eigener früherer Bericht, nicht gegengelesen) | `fable-a10-nichtinzidenz.md` Satz 3 | Folgerung 3b, §7.1 |
| E12 | ein reiner Ergänzungsvektor P⊗(0, x) ∈ 𝒱 ist nur an P_* möglich | übernommen | Astra §2, vierter Punkt; `fable-a10-nichtinzidenz.md` H2 | Folgerung 3b |
| E13 | Dateien der Verfahren | übernommen als Daten | `erkundung/steigung-fuenf/pappus/`, `verfahren/` | §5, §6.3, §7 |
| S1–S3 | Sätze 1–3 mit Folgerungen | hergeleitet | §§3, 4, 6 | — |
| R1 | Aufzählung §6.3 | nachgerechnet | `fano_k.py`, `lauf-*.txt` | Satz 3 |
| R2 | Musterformen von (X) und (L) | nachgerechnet | `selbsttest_x.py` | §6.3 |
| R3 | Positivkontrollen | nachgerechnet | `farbkontrolle.py`, `muster_binaer.py`, `wurzelscan.py` | §5, §6.3, §7 |
| R4 | Zahlenprofile | nachgerechnet | `wurzelprofile.py` | §3 |

**Besonders nachzuprüfen.**
- Satz 1: Der Schluss „das Bild von A⊗D^x enthält alle elf Klassen“ und die Gleichsetzung δ_β = 10 − w^β.
- Satz 2 (c): die Behandlung der Siebenerfarbe bei D ≠ 0.
- §6.2: die Zeile „Eine Relation ≠ 0 lässt höchstens eine Gerade aus“ über K, und dim Λ = 2 genau.
- §6.3: die Herleitung von (L) mit Nullfunktionalen und die Vollständigkeit der Symmetriebrechung in `fano_k.py` (Klassen in der Reihenfolge des ersten Auftretens, Stellen einer Geraden nach Klasse sortiert).
- Folgerung 3b: der Fall, dass der Endpunkt der Siebenerfarbe kein Fano-Punkt ist.

## 11. Offenlegung

Gelesen: `CLAUDE.md`; `versuche/README.md` und die drei Einträge `versuche/V-A10-*.md` ganz, die übrigen Einträge `versuche/V-*.md` quer (Ziel und Grund des Scheiterns); der Auftrag; Astras Bericht; beide Gegenlesungen (Helium, Opus); `opus-binaerer-schritt-m10-12.md`; `begleitchat-lesenotiz.md`; mein früherer Bericht `fable-a10-nichtinzidenz.md` mit `labor.py`; AF ganz; die Landkarte ganz; aus U die Abschnitte zum Spektralbudget ((12)–(17)); aus dem Z7-Kern §4 nur die Stellen zu K₀ und den h-Klassen. Nicht gelesen: die Bestandsaufnahme (nur über die Lesenotiz), Dots Kartenbericht im Original, DT, Restprofile, die Lean-Dateien. Verweise darauf sind als übernommen gekennzeichnet.

Den Dreiwurzelfall außerhalb der Fano-Ebene habe ich nicht ausschließen können. Über F₃ und F₄ habe ich keine Aufzählung begonnen. Die Laufzeiten aller Programme zusammen liegen unter 15 Minuten, kein Block über 30 Minuten.

## Anhang A: Programme

Alle unter `erkundung/a10-a12/fable-farben-jenseits-f2/`, Python 3, nur Standardbibliothek, Aufruf mit `python3 -I`. `farbkontrolle.py`, `muster_binaer.py` und `selbsttest_x.py` benutzen `linalg.py` aus `../fable-a10-nichtinzidenz/`. `run.sh` wiederholt alle Läufe.

| Datei | Inhalt | Ausgabe |
|---|---|---|
| `fano_k.py` | Aufzählung zu Satz 3: Belegungen, Relationsklassen und Farbbijektionen auf der Fano-Ebene unter (O), (G), (T), (L), (X); Schalter für die Kontrollen | `lauf-allgemein.txt`, `lauf-f2-und-kontrolle.txt`, `lauf-klassen4.txt`, `lauf-klassen4-mit-null.txt`, `lauf-klassen5.txt`, `lauf-ohne-x.txt`, `lauf-ohne-g.txt`, `lauf-symmetrie-klassen3.txt` |
| `selbsttest_x.py` | Musterformen von (X) und (L) gegen direkte lineare Algebra | `selbsttest_x-ausgabe.txt` |
| `muster_binaer.py` | (G), (L), (X) an den binären Verfahren mit m = 16, 17, 18 | `muster_binaer-ausgabe.txt` |
| `farbkontrolle.py` | Satz 2 an zwölf bekannten Verfahren, rahmenfrei | `farbkontrolle-ausgabe.txt` |
| `wurzelscan.py` | Wurzelklassen aller Verfahrensdateien | `wurzelscan-ausgabe.txt` |
| `wurzelprofile.py` | Zahlenprofile nach Klassenzahl | `wurzelprofile-ausgabe.txt` |
