Außerhalb der Stufen, ungeprüft, kein Status.

# Begleitdatei: Konik-Rahmen und die Steigung 5 bei ⟨3,2,m⟩

Diese Datei ist in sich geschlossen. Sie ist für Modelle ohne Zugang zum Repo gedacht und fasst den Stand vom 09.12.2026, 09:00 Uhr, zusammen (§7 bis §9). Alle Aussagen sind ungeprüfte Prosa verschiedener Modelle; einige sind von einem zweiten Modell gegengelesen.

## 1. Problem

**übernommen (Quelle)** —
- Gegenstand ist der Rang R(⟨3,2,m⟩) des Tensors der Multiplikation einer 3×2- mit einer 2×m-Matrix über einem Körper K.
- Oben gilt R ≤ 5m (Hopcroft–Kerr). Die Rangfunktion ist subadditiv in m, deshalb ist „Steigung 5“, also R ≥ 5m − o(m), dasselbe wie R = 5m für alle m ≥ 3: ein seit 1971 offenes Problem.
- Bekannte untere Schranken im Projekt: Yang ⌈(24m+2)/5⌉, eine um eins bessere Schranke ab m = 12, und die Steigung 63/13 über jedem Körper (in Lean).
- Ziel ist ein Mechanismus, der mit m skaliert und über 63/13 hinausführt, im besten Fall bis 5.

## 2. Aufspaltung eines Verfahrens

**übernommen (Quelle)** —
- Ein Verfahren der Länge r ist eine Zerlegung des Tensors in r Terme α ⊗ β ⊗ γ mit α ∈ K^{3×2}, β ∈ K^{2×m}, γ ∈ K^{m×3}. Der α-Faktor hat Rang 1 oder 2. Konvention: y ist ein Zeilenvektor in K^{1×2}, Zeilen b von β werden als Spaltenvektoren in K^m gelesen, x bᵀ ∈ K^{3×m}.
- Ω ist die Menge der ℓ Terme mit Rang α = 2, geschrieben (A_t, B_t, C_t). Die übrigen r − ℓ Terme haben α_s = x_s y_s mit x_s ∈ K³ (Spalte), y_s ∈ K^{1×2} (Zeile) und die Faktoren B_s, C_s.
- Bilanz der Split-Abflachung: Die gesplittete Abflachung P ist eine invertierbare 6m×6m-Matrix und faktorisiert als P = LR über K^N mit N = r + ℓ (Rang-zwei-Terme zählen doppelt). Δ_A := N − 6m ≥ 0 ist der Rang von Π = I_N − R P⁻¹ L. Also r + ℓ = 6m + Δ_A. Bei Δ_A = 0 folgt die Blockorthogonalität unten.
- r ≥ 5m ⇔ ℓ ≤ m + Δ_A. Eine Kappe ℓ ≤ m + cΔ_A führt erst bei c < 7/6 über 63/13 hinaus.

## 3. Der Fall Δ_A = 0: exakter Kern plus Konik-Rahmen

**übernommen (Quelle)** —
- **Exakter Blockkern:** ℓ Tripel (A_t, B_t, C_t) mit B_u C_t A_u = δ_{tu} I₂ für alle t, u.
- Setze S = span{C_t} und X = S^⊥ = {N ∈ K^{3×m} : tr(C_t N) = 0 für alle t}. Dann ist dim X = 3m − ℓ.
- W₀ = Σ_u A_u sl₂ B_u liegt in X.
- **Konikschar:** Für y ∈ K^{1×2}, y ≠ 0, sei w_y ≠ 0 mit y w_y = 0. Alle Größen hängen nur vom projektiven Punkt [y] ∈ P¹(K) ab; Gruppierungen nach y und x laufen über projektive Punkte. Setze W_y = span{A_t w_y y B_t : t ∈ Ω} ⊂ W₀ ⊂ X. Der Erzeuger ist quadratisch in y.
- **Konik-Rahmen:** n = 2 dim X Daten (x_s, B_s; y_s, c̄_s) mit
  - (i) x_s b_{s,j}ᵀ ∈ X für beide Zeilen b_{s,j} von B_s,
  - (ii) c̄_s ∈ X^*, c̄_s ⊥ W_{y_s},
  - (iii) c̄_s(x_{s′} · y_s B_{s′}) = δ_{ss′}.
- **Äquivalenz (übernommen, hier nicht nachzuprüfen):** Ein Verfahren mit Δ_A = 0 und ℓ Rang-zwei-Termen ist dasselbe wie ein exakter Blockkern plus ein Konik-Rahmen. Seine Länge ist r = 6m − ℓ, und r < 5m ⇔ ℓ > m ⇔ dim X < 2m.
- **Kandidat K₀:** Trägt ein exakter Blockkern einen Konik-Rahmen, so gilt ℓ ≤ m. Allgemeiner Kandidat K: (r − ℓ) + Δ_A ≥ 4m.

## 4. Gleichwertige Formen

**übernommen (Quelle)** — Sei V = K² ⊗ X und κ_y : V → X die y-Kontraktion.
- **Reine Spalten:** P_x = {(x b₀ᵀ, x b₁ᵀ) : x bⱼᵀ ∈ X}.
- **Reine Zeilen:** R_y = Z_y^⊥ ⊂ V^* mit Z_y = κ_y⁻¹(W_y).
- **Basisform:** Ein Rahmen ist eine Basis (c_s) von V mit c_s ∈ P_{x_s}, deren duale Basis d_s ∈ R_{y_s} erfüllt.
- **(U):** V = ⊕_y U_y mit U_y = span{c_s : y_s = y}, jedes U_y von reinen Spalten aufgespannt, und Z_y ⊂ ⊕_{y′≠y} U_{y′}.
- **(KR):** Für jeden benutzten Punkt y gilt X = X_y ⊕ G_y mit G_y = κ_y(U_y), X_y = κ_y(⊕_{y′≠y} U_{y′}), W_y ⊂ X_y **und dim G_y = dim U_y** (κ_y ist auf U_y injektiv). Ohne die Dimensionsbedingung folgt (U) nicht; mit ihr ist (KR) für alle benutzten y zusammen mit V = ⊕ U_y gleichwertig zu (U). Diese Bedingung hängt von der Gruppierung nach y ab, nicht nur von Summenräumen.
- **Zerlegung der Eins:** Id_V = Σ_{x,y} M_{xy} mit M_{xy} ∈ P_x ⊗ R_y und Σ rank M_{xy} = n.
- **Erzwungene Teile (K endlich):** K_y := ∩ Z_{y′} über alle Punkte y′ ∈ P¹(K) ∖ {y}, benutzt oder nicht. Ist y benutzt, gilt K_y ⊂ U_y, also f_y := dim U_y ≥ dim K_y. Ist K_y ≠ 0, muss y benutzt werden.

## 5. Was gescheitert ist (bitte nicht wiederholen)

**übernommen (Quelle)** —
- **Lineare Tests sehen nur Summenräume.** Projektortest, Spanntests für Spalten und Zeilen und Ergänzungstests sind bei vollen Summenräumen leer. Jeder Beweis muss die Biorthogonalität (iii) beziehungsweise (KR) benutzen.
- **Blockgleichungen allein erzwingen keine Kappe.** Über F₂ gibt es einen exakten Sechserkern m = ℓ = 6 mit dim W₀ = 11. Vier gedrehte Kopien in getrennten Spaltengruppen plus ein angebautes Rang-zwei-Paar ergeben einen exakten Blockkern mit m = 24, ℓ = 25, über direkte Summen also ℓ = 25m/24.
- **Rechnung an diesem Kern:**
  - Über F₂ trägt er keinen Rahmen; das ist ein Kleinkörpereffekt, auch die Sechserkerne selbst scheitern über F₂.
  - Über F₄ ist es offen. Ein Rahmen müsste alle fünf Punkte von P¹(F₄) benutzen; Zeilen nur in F₂-rationalen Punkten sind ausgeschlossen.
  - Das Problem zerfällt bis auf einen Rest der Dimension 6 in vier lokale Stücke der Dimension 22.
  - Eine SAT-Suche ist ohne strukturelle Aussage aussichtslos; sie findet schon bekannte Rahmen kleiner Fälle mit allen fünf y-Punkten nicht.
- **Lokalisierung auf direkten Summen:**
  - Für zwei exakte Kerne in getrennten Spaltengruppen zerfallen X, W_y, P_x, Z_y und R_y direkt, also auch alle linearen Tests. Zwei lokale Rahmen ergeben einen globalen.
  - Die Umkehrung ist offen. Ein globaler Rahmen definiert komplementäre Projektoren Q₁, Q₂ in Rahmenkoordinaten; er ist genau dann lokal, wenn Q₁ diagonal ist.
  - Schon bei zwei Gruppen der Breite eins gibt es einen globalen Rahmen, der nach Projektion (KR) und (iii) verliert. Lokale Rahmen existieren dort aber trotzdem.
  - Fehlend ist das **Lemma (LR):** Aus Σ M_{xy} = Id mit Rangsumme n₁ + n₂ folgen lokale Zerlegungen Σ N_{i,xy} = Id_{V_i} mit Rangsumme höchstens n₁ + n₂, gegebenenfalls mit anderen Etiketten.
  - Warnung: Strassens Direktsummen-Vermutung ist allgemein falsch (Shitov). Ein Beweis von (LR) muss die Herkunft der Räume aus den Blockgleichungen benutzen.
- **Weitere ausgereizte Wege:** LP-Methoden über Zählzeilen (bei 591/122 bzw. 606/125), Grenzrang-Werkzeuge (Decke 14/3), Kompression durch Löschen und Zusammenlegen von Termen.

## 6. Nützliche Einzelheiten

**übernommen (Quelle)** —
- **Zeilenbüschel:** Λ_y : C ↦ (y B_t C A_t)_t ist ein lineares Büschel von 2ℓ×3m-Matrizen in y. Der Spann aller reinen Zeilen ist genau dann voll, wenn die Kronecker-Form nur rechte Minimalblöcke L_ε (mit |K| ≥ ε + 1), 1×1-Blöcke mit K-rationalem Eigenwert und L₁ᵀ enthält.
- **Ω-Netz:** Jeder m-Minor von [C_t x] ist durch ∏ ν_t teilbar, wobei ν_t die Linearform mit Kern im A_t ist.
- In Charakteristik 2 liegt I₂ in sl₂. Als Komplement von sl₂ in K^{2×2} nimmt man dann E₁₁ statt I₂ (K^{2×2} = sl₂ ⊕ K·E₁₁). Die Blockgleichung B_u C_t A_u = δ_{tu} I₂ bleibt unverändert.

## 7. Neue Befunde (09.12.2026)

**übernommen (Quelle)** — Notation: Y = {y₁, …, y_p} die benutzten projektiven Punkte, U_i, G_i, X_i wie in (KR), d = dim X = 3m − ℓ, J_Y := ∩_{Paare {i,k} ⊂ Y} (W_{y_i} + W_{y_k}).
- **Drei Punkte sind rein linear:** Ein Rahmen mit drei benutzten Punkten existiert genau dann, wenn Zeilen- und Spaltenspanntest bestehen. Über F₂ ist jeder Rahmen so; daher sind alle F₂-Befunde linear.
- **Paarzerlegung (Δ_B = 0):** Haben alle Rahmenspalten B_s Rang eins, so ist ein Rahmen dasselbe wie X = ⊕_{Paare} Y_{ik} mit Y_{ik} = ∩_{j∉{i,k}} X_j, jedes Stück Rang-eins-aufgespannt, W_{y_j} ⊂ ⊕_{Paare ∌ j} Y_{ik}. Daraus (P1) J_Y = 0 und (P2) d ≤ Σ_{Paare} c_{ik} mit c_{ik} = d − dim(W_{y_i} + W_{y_k}). Ab vier Punkten steckt die Information jenseits der Summenräume in diesen Paarsummen.
- **Begleitoperator (unabhängig bestätigt):** Mit einem unbenutzten Punkt ist (KR) die Diagonalisierbarkeit von T = [[0, A], [I, B]] auf K² ⊗ X mit W_y ⊂ im(λ_y² I − λ_y B − A). Lauter Rang-eins-B_s ⇔ A und B kommutieren; Rahmen mit Rang-zwei-B_s sind genau die mit [A, B] ≠ 0.
- **B-Seite:** Mit der Abflachung K^{3×2} ⊗ K^m gegen K² ⊗ K^{m×3} gilt r + ℓ_B = 6m + Δ_B, ℓ_B = Zahl der Terme mit Rang β = 2, Δ_B ≥ 0. Bei Δ_A = 0 haben alle Kerntripel Rang B_t = 2, also ℓ_B = ℓ + b₂ und Δ_B = b₂ (b₂ = Zahl der Rahmenspalten mit Rang B_s = 2). Die B-Bilanz ist dann dieselbe Gleichung wie die A-Bilanz; „r ≥ 5m“ ist auf der B-Seite ℓ_B ≤ m + Δ_B, dieselbe Frage gespiegelt.
- **(B2), von Opus gegengelesen:** Für jeden Rahmen gilt dim J_Y ≤ binom(p−2, 2)·⌊b₂/2⌋, charakteristikfrei und ohne Annahme an |K|. Jede Verletzung von (P1) kostet also Rang-zwei-B-Spalten.
- **Messungen (Claude Code, nachgerechnet):**
  - HK4 und HK5 (Hopcroft–Kerr-Verfahren): dim J_Y = 0 über F₄ und F₁₆.
  - Alle dreißig exakten F₂-Sechserkerne (ℓ = m = 6, dim W₀ = 11): dim J_Y = 2 über F₄, F₁₆, F₆₄, jeweils derselbe schon über F₂ definierte Raum T₆.
  - Kern m = 24, ℓ = 25 über F₄ und F₁₆: dim J_Y = 8, genau die vier gedrehten Kopien von T₆; das angebaute Rang-zwei-Paar trägt nichts bei. Nach (B2) braucht ein Rahmen dort b₂ ≥ 6. Die Länge 119 ist damit **nicht** ausgeschlossen.
  - Folgerung: J_Y sieht eine Eigenschaft der Sechserkern-Bausteine, nicht den Überschuss ℓ − m. HK-Kerne und Sechserkerne haben beide ℓ = m.
- **Kopien und Körper (Astra):** Ist die Koeffizientenalgebra eines Rahmens auf k Kopien eines Kerns reduzibel, tragen schon weniger Kopien einen Rahmen. Ein Rahmen über L mit K-rationalen Etiketten gibt einen Rahmen über K auf [L:K] Kopien; eine Verletzung von K₀ kann so nicht neu entstehen.
- **Empirie an HK-Verfahren mit Δ_A = 0 (24 Verfahren, Vermutungen):** (V1) Δ_A = 0 ⇒ Δ_B = 0. (V2) Bei Δ_A = 0 und r = 5m liegen die 4m Rang-eins-Terme paarweise auf 2m Eingabelinien, je Paar mit demselben Bildpunkt.

## 8. Die eingeengte Frage

**offen** — Gesucht ist eine Größe Φ eines Verfahrens (oder eines Kerns mit Rahmen) mit
- Φ = 0 bei allen HK-Verfahren,
- Φ wächst mit ℓ − m, etwa Φ ≥ c(ℓ − m) − c′(Δ_A + Δ_B) mit festen c > 0, c′,
- Φ ist nicht grenzrangfest (sonst Decke 14/3) und nicht nur eine Funktion der Summenräume (sonst leer, §5),
- Φ benutzt vermutlich A- und B-Seite zugleich: die A-Seite allein verschiebt den Defekt nach (B2) auf die B-Seite, und die B-Seite allein ist dieselbe Frage gespiegelt.
Schon der Fall Δ_A = 0 wäre ein Fortschritt: Dort ist K₀ (ℓ ≤ m) gleichwertig zu r ≥ 5m, und der Kern 24 über F₄ mit b₂ ≥ 6 ist der schärfste bekannte Prüfstein. J_Y ist bei HK null, wächst aber nicht mit ℓ − m (Sechserkerne haben ℓ = m und J_Y ≠ 0).

## 9. Befunde vom 09.12.2026 zur eingeengten Frage

**übernommen (Quelle)** —
- **h statt b₂:** b₂ und Δ_B hängen von der Basis des Rahmens ab, h nicht (ein Basiswechsel im HK5-Rahmen gibt b₂ = 1, h = 0). Für ein Verfahren mit festem Unterraumrahmen gilt Δ_B ≥ 2h. Die Konstante binom(p−2, 2) vor h ist für reine lineare Algebra scharf.
- **Rahmengrößen reichen nicht (Fable):** Doppeletiketten, Defekte, Rang [A, B], h und J_Y verschwinden bei Δ_A = Δ_B = 0, wo K₀ schon offen ist, und sehen m nicht, nur d = 3m − ℓ. Eine Größe Φ muss die Einbettung X ⊂ K^{3×m} benutzen.
- **T₆ erklärt (Astra, gemessen):** Jeder F₂-Sechserkern hat genau die Produktrelation Σ_u A_u B_u = 0; in Charakteristik 2 erzeugt sie eine feste Ebene in jeder Paarsumme, und diese ist T₆. HK hat keine solche Relation. J_Y misst also eine Relationseigenschaft der Bausteine.
- **Netzkorang ν gescheitert:** ν = generischer Korang von D(x) = [C_t x]; ℓ > m ⇒ ν ≥ 1. Aber ν = 1 bei HK, ν = 0 an einem exakten Kern m = ℓ = 3 aus Koordinatenebenen, ν hängt von der Wahl der C_t ab, und Kerne aus Kopien anderer Sechserkerne haben ν = Zahl der Bausteine trotz ℓ > m.
- **Exakte Kerne mit größerem Überschuss:** Aus Sechserkern-Kopien lassen sich exakte Kerne mit ℓ − m = 2 (m = 48, 54) und ℓ − m = 3 (m = 72) bauen. Die Blockgleichungen allein lassen also wachsenden Überschuss zu; ob solche Kerne Rahmen tragen, ist offen.
- **Kandidatenliste (Sol)** auf Rahmenebene (Paar-Matching, quadratische Interpolation, Dreifachprodukte, B-Kopplung, markierte B-Minoren): alle hängen von der Basiswahl ab oder sind durch h beschränkt.

