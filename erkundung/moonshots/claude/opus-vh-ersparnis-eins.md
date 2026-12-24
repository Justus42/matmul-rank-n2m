Außerhalb der Stufen, ungeprüft, kein Status.

# (V-h) bei Ersparnis eins in der Klasse θ ≥ 1: Rahmen, Zählung und Hängepunkte

Claude Code, Auftrag `erkundung/moonshots/auftrag-opus-vh-ersparnis-eins.md`. Lesestand: `main` beim Start dieser Sitzung. Pfade sind relativ zur Wurzel des Repos. Die Programme stehen im gleichnamigen Ordner `erkundung/moonshots/claude/opus-vh-ersparnis-eins/`. `run.sh` dort ruft `pruefung.py` und `gegenproben.py` auf und vergleicht mit `referenz.txt` (etwa 10 s, braucht python3 mit numpy).

Kennzeichnung: **hergeleitet** heißt, die Herleitung steht hier. **Nachgerechnet** heißt, ein Programm des Ordners prüft es. **Übernommen** heißt, es kommt aus der genannten Fundstelle und wurde hier nicht neu kontrolliert. **Vermutet** heißt, es ist nicht belegt.

**Ergebnis in einem Satz.** Keines der sechs Profile ist ausgeschlossen. Ich führe (V-h) für k = 1 in der Klasse θ ≥ 1 auf zwei klar benannte Fragen über verdrehte Transporter (τ) und über Gruppenrelationen in 𝕄^⊥ (λ) zurück sowie auf eine Defektfrage (e_tot). Dafür beweise ich nichts Unbedingtes über die Profile. Unterwegs zeige ich: Nicht jedes binäre Verfahren hat nur farbunabhängige Transporter (Zeuge im Ordner). Fables Zählung (Aussage C) gilt ohne Straffheit mit einem Zusatzglied σ₃.

## Tafel

| Nr. | Aussage | Geltung | Belegart |
|---|---|---|---|
| R1 | **μ-Abbildung.** Für jede Syzygie Y ∈ Syz = D_φ^⊥ gibt es Zahlen μ_t(Y) mit A_tᵀ Y R_t φ = μ_t(Y) Jφ. Dabei gilt: μ_t = 0 außerhalb von Ω; **Y = Σ_t μ_t(Y) C_t**, also ist μ injektiv; **⟨Y, N(x)⟩ = Σ_t x_t μ_t(Y)** für jedes x ∈ K^Ω mit Σ x_t ℓ₁(t)ρ₁(t)ᵀ ∈ D_φ, insbesondere für jede Relation. 𝕄 = μ(Syz) ⊆ K^Ω hat Kodimension θ + σ₃ − g. | jedes binäre ⟨3,2,m⟩-Verfahren mit unabhängigen Produkten, jedes k, generische Farbe φ | hergeleitet (§2), nachgerechnet (R1a–R1d) |
| R1′ | **Koszul-Code.** Für G ∈ 𝒢_φ ist μ_t([u]_× G) = γ_t(G) · u·N_t mit G ρ_φ(t) = γ_t(G) ℓ_φ(t) und N_t = ℓ₁(t) × ℓ₂(t). Also **h\* = dim 𝒦^⊥ − dim 𝕄^⊥** in K^Ω, 𝒦 = μ(Kos). Bei g = 0 ist dim 𝕄^⊥ = u + d_Ω + q. | wie R1; der letzte Satz mit T1 (übernommen) | hergeleitet (§2.5), nachgerechnet (R1e) |
| R2 | **Zählung ohne Straffheit.** b = dim Λ ≥ **2k + 2l + σ₃ − e_tot**. θ fällt heraus. Im straffen Fall ist das Fables Aussage C. | jedes binäre Verfahren mit unabhängigen Produkten | hergeleitet (§3), nachgerechnet; Schranke wird beim 79er angenommen |
| R3 | **Farbunabhängiger Teil.** 𝒢₀ ⊗ K ⊆ 𝒢_φ, **n − n₀ ≤ 3θ**, und jede Gruppenrelation x ∈ Λ paart null mit allen Koszul-Syzygien [u]_× G, G ∈ 𝒢₀ ⊗ K. | jedes binäre Verfahren mit unabhängigen Produkten | hergeleitet (§4), nachgerechnet (R3, R4) |
| R4 | **Verdrehte Transporter gibt es.** Ein binäres ⟨3,2,17⟩-Verfahren der Länge 85 (k = 0, θ = 1) hat n = 3, aber n₀ = 1. Es gibt einen Transporter der Form G(φ) = φ₁G₁ + φ₂G₂ mit binären G₁, G₂ außerhalb von 𝒢₀ ⊗ K. Fables offene Frage 5 aus `fable-ersparnis-und-steigung.md` §10 ist damit für nicht minimale Verfahren verneint. | der Zeuge `zeuge-verdreht.json`; kein Zeuge mit k ≥ 1 gefunden | nachgerechnet (Brent-Identität, Teil D, Gegenproben 7, 8); Gradeins-Gleichungen hergeleitet (§5) |
| R5 | **Reduktion.** h\* ≥ b − λ − τ mit λ = dim(Λ_K ∩ 𝕄^⊥) und τ = Rang der Paarung Λ × 𝒦. Nach R3 ist τ ≤ min(b, 3(n − n₀)) ≤ 9θ. Zusammen mit R2: **h\* ≥ 2k + 2l + σ₃ − e_tot − λ − τ.** | jedes binäre Verfahren mit unabhängigen Produkten | hergeleitet (§6), nachgerechnet (R5) |
| R6 | **Bedingter Schluss.** Gilt in einem Verfahren der Klasse (k = 1, g = 0, θ ≥ 1) λ = τ = 0 und e_tot ≤ 2l + σ₃, so ist h\* ≥ 2. Dann fallen dort alle sechs Profile E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10. | k = 1, m ≤ 15, Klasse θ ≥ 1 | hergeleitet aus R5 |
| R7 | **Die sechs Profile.** Keines ist ausgeschlossen. Hängepunkte: H-τ (verdrehte Transporter auf dem Träger von Λ), H-λ (Gruppenrelationen in 𝕄^⊥) und H-e (e_tot > 2l + σ₃). Genaue Lage je Profil in §7. | k = 1, m ≤ 15 | hergeleitet |
| V1 | τ = 0 in jedem binären Verfahren: Gruppenrelationen paaren null mit **allen** Koszul-Syzygien, auch den verdrehten. | – | vermutet; 335 Verfahren, davon 115 mit verdrehten Transportern, kein Gegenbeispiel |
| V2 | λ = 0 in jedem binären Verfahren: Λ_K ∩ 𝕄^⊥ = 0, also N(Λ) ∩ D_φ = 0. | – | vermutet; dieselben 335 Verfahren, kein Gegenbeispiel |

Die Belege zu V1 und V2 haben eine klare Grenze: Alle Testverfahren mit verdrehten Transportern haben k ≤ 0. In der Klasse, um die es geht (k = 1, θ ≥ 1), habe ich kein einziges Verfahren, weder als Beispiel noch als Gegenbeispiel.

## 0. Schreibweise und Eingänge

**Übernommen** aus `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` §0 und §2, `fable-sechzehner-satz.md` und `fable-ersparnis-und-steigung.md` §3:

- K = F₂(φ) bzw. hier GF(2¹⁶), φ = (1, s) generisch, ψ = (0, 1), det(ψ, φ) = 1.
- Produkte (A_t, B_t, C_t) mit A_t ∈ F₂^{3×2}, B_t ∈ F₂^{2×m}, C_t ∈ F₂^{3×m}. R_t = B_tᵀ J, J = [[0,1],[1,0]]. ℓ_u(t) = A_t u, ρ_u(t) = R_t u. Farben v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂.
- D_c = span{ℓ_c(t) ⊗ ρ_c(t)}, V = span z(t), z(t) = (ℓ_c(t) ⊗ ρ_c(t))_c, V₀ = Σ D_c, D_φ = span{ℓ_φ(t) ⊗ ρ_φ(t)}. Ω sind die Stellen mit Linksrang 2. θ, σ₁, σ₂, σ₃, g, e₀ wie in S1.
- dim V = r − 3m = 2m − k (W1, unabhängige Produkte), dim D_φ = dim V − g, also dim Syz = m + k + g.
- **S1:** |Ω| = m + k + θ + σ₃, σ₂ = θ + g − e₀. **S4:** bei k = 1, m ≤ 15 ist g = 0. **T1** (`opus-sechzehner-theta-karte.md` §1): θ + σ₃ = g + u + d_Ω + q.
- Transporter 𝒢_φ = {G ∈ K^{3×m} : G ρ_φ(t) × ℓ_φ(t) = 0 für alle t}, n = dim 𝒢_φ. Koszul-Syzygien [u]_× G. h\* = dim Syz − dim Kos (Fables Definition; h\* = m + k + g − 3n + s).
- Profile (k, g, d, e, h\*, n) aus `erkundung/char2-allgemein/chatgpt-f2-architektur.md` §1: E₁₁ = (1,0,1,0,0,4), C₁₂ = (1,0,1,0,1,4), 14.7 = (1,0,1,1,0,5), 14.8 = (1,0,2,0,0,5), 15.9 = (1,0,1,1,1,5), 15.10 = (1,0,2,0,1,5). Dass sie bei θ ≥ 1 liegen, steht in T3 der Theta-Karte.

**Neu hier:**

- 𝒢₀ = {G ∈ F₂^{3×m} : G ρ_c(t) × ℓ_c(t) = 0 für alle t und c = 1, 2, 3}, die **farbunabhängigen** Transporter, n₀ = dim 𝒢₀. **Verdreht** heißt ein Verfahren mit n > n₀.
- Gruppen (P, c): die Ω-Stellen mit ℓ_c(t) = P. G_{P,c} = span{ρ_c(t) : t ∈ (P, c)}. Λ = {x ∈ F₂^Ω : Σ_{t ∈ (P,c)} x_t ρ_c(t) = 0 für alle (P, c)}, b = dim Λ. e_c = Σ_P dim G_{P,c} − dim Σ_P P ⊗ G_{P,c}, e_tot = Σ e_c. X′ = Σ_{P,c} G_{P,c}, l = m − dim X′. (Für straffe Verfahren sind das Fables Größen aus `fable-sechzehner-satz.md` §§2–3.)
- N(x) = Σ_t x_t ℓ₁(t) ρ₂(t)ᵀ, N_t = ℓ₁(t) × ℓ₂(t).

**Nicht benutzt:** R₂(m) = 5m für m ≥ 10, die bestehenden Ausschlüsse von E₁₁, C₁₂ und 14.7, Fremdmodelle. (IH_m) habe ich nicht gebraucht, weil nichts bis zu einer Stelle kam, an der sie gegriffen hätte.

## 1. Was das Ziel genau verlangt

In der Klasse k = 1, g = 0 ist h\* = m + 1 − 3n + s. Die sechs Profile haben h\* ∈ {0, 1}. **Hergeleitet:** h\* ≥ 2 in der Klasse θ ≥ 1 schließt alle sechs aus, und nur diese, denn 13.3, 14.3 und 15.3 haben h\* ≥ 2. Für E₁₁, 14.7, 14.8 (h\* = 0) reicht schon **ein** Element von 𝒦^⊥ außerhalb von 𝕄^⊥ (R1′), für C₁₂, 15.9, 15.10 (h\* = 1) braucht man zwei.

Die Werkzeuge der straffen Welt fallen hier aus: In jeder Basis gilt σ₁ ≥ θ ≥ 1 (S2). Fables Beweis von (5) braucht farbunabhängige Transporter und Relationen mit Träger in Ω (`fable-sechzehner-satz.md` §7, Absatz zu (V-h)). Mein Plan war, beides ohne Straffheit zu bekommen: die Relationen durch Zählen (R2), die Paarung durch die μ-Abbildung (R1, R3). Es fehlt der verdrehte Teil (R4).

## 2. Die μ-Abbildung

### 2.1 Definition

**Hergeleitet.** Für Y ∈ K^{3×m} und eine Stelle t sei M_t = A_tᵀ Y R_t ∈ K^{2×2}. Dann ist ℓ_u(t)ᵀ Y ρ_w(t) = uᵀ M_t w. Ist Y eine Syzygie, also Y ⊥ D_φ, so gilt φᵀ M_t φ = 0. Die Vektoren w mit φᵀ w = 0 bilden die Gerade K · Jφ, denn φᵀ J φ = 2φ₁φ₂ = 0. Also gibt es genau eine Zahl μ_t(Y) mit

  **M_t φ = μ_t(Y) · Jφ.**

Mit ψ = e₂ ist ψᵀ J φ = 1, also μ_t(Y) = ℓ_ψ(t)ᵀ Y ρ_φ(t). Das ist linear in Y.

### 2.2 μ verschwindet außerhalb von Ω

**Hergeleitet.** Hat A_t Rang ≤ 1, so ist A_t = a wᵀ. Dann ist M_t φ = w · (aᵀ Y R_t φ) und φᵀ M_t φ = (wᵀφ)(aᵀ Y R_t φ) = 0. Für A_t ≠ 0 ist w ein binärer Vektor ≠ 0, also wᵀφ ≠ 0 bei generischem φ. Es folgt aᵀ Y R_t φ = 0, M_t φ = 0, μ_t(Y) = 0. Bei A_t = 0 ist M_t = 0.

### 2.3 Rekonstruktion und Injektivität

**Hergeleitet.** Die Brent-Gleichungen lauten Σ_t (A_t)_{ia} (B_t)_{bj} (C_t)_{i′j′} = δ_{ab} δ_{ii′} δ_{jj′}. Multipliziere mit Y_{ij} und summiere über i, j:

  Σ_t (A_tᵀ Y B_tᵀ)_{ab} C_t = δ_{ab} Y.

Wegen B_tᵀ = R_t J ist A_tᵀ Y B_tᵀ = M_t J. Also Σ_t (uᵀ M_t J w) C_t = (uᵀ w) Y für alle u, w. Setze w = Jφ: Σ_t (uᵀ M_t φ) C_t = (uᵀ J φ) Y, also Σ_t μ_t(Y) (uᵀ J φ) C_t = (uᵀ J φ) Y. Wähle u mit uᵀ J φ ≠ 0:

  **Y = Σ_t μ_t(Y) C_t.**

Insbesondere ist μ auf Syz injektiv. Mit 2.2 liegt das Bild in K^Ω.

### 2.4 Die Paarungsformel

**Hergeleitet.** Es ist ⟨Y, ℓ₁(t) ρ₂(t)ᵀ⟩ = (M_t)₁₂ und μ_t(Y) = (M_t)₂₁ + s (M_t)₂₂. Aus φᵀ M_t φ = (M_t)₁₁ + s((M_t)₁₂ + (M_t)₂₁) + s² (M_t)₂₂ = 0 folgt

  (M_t)₁₂ − μ_t(Y) = s⁻¹ (M_t)₁₁ = s⁻¹ ⟨Y, ℓ₁(t) ρ₁(t)ᵀ⟩.

Summiert mit Gewichten x_t:

  **⟨Y, N(x)⟩ − Σ_t x_t μ_t(Y) = s⁻¹ ⟨Y, Σ_t x_t ℓ₁(t) ρ₁(t)ᵀ⟩.**

Die rechte Seite verschwindet für alle Y ∈ Syz genau dann, wenn Σ x_t ℓ₁ ρ₁ᵀ ∈ D_φ. Für jede Relation (Pfadsummen null in allen drei Farben) ist die Summe sogar 0. Ich hatte die Formel zuerst nur für Relationen hergeleitet, über Polarisieren. Gegenprobe 4 zeigt, dass die Bedingung nicht leer ist: Bei Ω-Stellen, deren Farbe-eins-Tensor nicht in D_φ liegt, scheitert die Formel für x = e_t. Liegen alle Ω-Tensoren in D_φ (zum Beispiel bei e₀ = 0), so gilt sie Stelle für Stelle. In Teil B und C von `pruefung.py` ist sie bei 183 von 335 Verfahren nicht stellenweise trivial.

### 2.5 Der Raum 𝕄 und der Koszul-Code

**Hergeleitet.** 𝕄 = μ(Syz) ⊆ K^Ω hat Dimension m + k + g, also Kodimension |Ω| − m − k − g = θ + σ₃ − g (S1). Bei g = 0 ist das nach T1 gleich u + d_Ω + q. Direkt aus der Definition: 𝕄^⊥ = {x ∈ K^Ω : Σ x_t ℓ_ψ(t) ρ_φ(t)ᵀ ∈ D_φ}.

Die binären Hüllsyzygien V₀^⊥ liegen in Syz, weil D_φ ⊆ V₀ ⊗ K. Für sie ist v_cᵀ M_t v_c = 0 für c = 1, 2, 3, also (M_t)₁₁ = (M_t)₂₂ = 0 und (M_t)₁₂ = (M_t)₂₁ = μ_t. Ihr Bild 𝕄₀ ist also binär, hat Dimension 3m − dim V₀ und in 𝕄 die Kodimension dim V₀ − dim D_φ = e₀. Folglich ist 𝕄^⊥ ⊆ 𝕄₀^⊥ ⊗ K mit Kodimension e₀ und dim 𝕄₀^⊥ = |Ω| − 3m + dim V₀ = σ₁.

Für G ∈ 𝒢_φ und t ∈ Ω ist ℓ_φ(t) ≠ 0, also G ρ_φ(t) = γ_t(G) ℓ_φ(t). Dann ist [u]_× G eine Syzygie, und

  μ_t([u]_× G) = ℓ_ψᵀ (u × G ρ_φ) = γ_t(G) det(ℓ_ψ, u, ℓ_φ) = γ_t(G) · u · (ℓ_φ × ℓ_ψ) = **γ_t(G) · u · N_t**,

denn (ℓ₁ + s ℓ₂) × ℓ₂ = ℓ₁ × ℓ₂ in Charakteristik 2. Der Koszul-Code 𝒦 = μ(Kos) ist also das Produkt der Gewichtsvektoren γ(G) mit den drei Normalenkoordinaten. Da μ injektiv ist:

  **h\* = dim 𝕄 − dim 𝒦 = dim 𝒦^⊥ − dim 𝕄^⊥.**

**Nachgerechnet** (`pruefung.py`, R1a–R1e): an allen 344 Verfahren der Teile A–D, für jede Syzygie einer Basis von Syz, jede Pfadrelation und jeden Transporter einer Basis von 𝒢_φ.

## 3. Die Zählung ohne Straffheit

**Hergeleitet.** Die Abbildung F₂^Ω → ⊕_{(P,c)} G_{P,c}, x ↦ (Σ_{t ∈ (P,c)} x_t ρ_c(t)), hat den Kern Λ. Ihr Bild liegt im Kern der Summenabbildung ⊕ G_{P,c} → X′, denn ρ₁ + ρ₂ + ρ₃ = 0 an jeder Stelle. Die Summenabbildung ist surjektiv. Also

  b ≥ |Ω| − Σ_{P,c} dim G_{P,c} + (m − l).   (3.1)

Weiter ist Σ_P dim G_{P,c} = dim D_c^Ω + e_c mit D_c^Ω = Σ_P P ⊗ G_{P,c} ⊆ D_c ∩ (F₂³ ⊗ X′).

**Behauptung:** V₀ + F₂³ ⊗ X′ = F₂^{3×m}. Sonst gäbe es ein binäres Y ≠ 0, das auf V₀ und auf F₂³ ⊗ X′ senkrecht steht. Es ist eine Hüllsyzygie, und für t ∈ Ω ist Y ρ_φ(t) = 0, weil ρ_φ(t) ∈ X′ ⊗ K. Also μ_t(Y) = 0 auf Ω und nach 2.2 überall, nach 2.3 also Y = 0. Widerspruch.

Folglich hat V₀ ∩ (F₂³ ⊗ X′) in V₀ die Kodimension 3l. Die Summenabbildung ⊕ D_c → V₀ hat einen Kern der Dimension σ₂. Eingeschränkt auf ⊕ (D_c ∩ F₂³ ⊗ X′) → V₀ ∩ (F₂³ ⊗ X′) ist ihr Kern höchstens σ₂-dimensional. Also

  Σ_c dim (D_c ∩ F₂³ ⊗ X′) ≤ dim V₀ − 3l + σ₂ = Σ_c dim D_c − 3l = 2m − k + θ − 3l.

Eingesetzt in (3.1) mit |Ω| = m + k + θ + σ₃:

  **b ≥ (m + k + θ + σ₃) − (2m − k + θ − 3l) − e_tot + m − l = 2k + 2l + σ₃ − e_tot.**

θ fällt heraus. Im straffen Fall (θ = σ₃ = 0) ist das Fables Aussage C (`fable-sechzehner-satz.md` §3, dort über dim V₀ = 2m − k). Gruppenrelationen sind Pfadrelationen (Σ_P P ⊗ Σ_{(P,c)} x_t ρ_c = 0), also echte Relationen.

**Nachgerechnet:** an allen Testverfahren. Die Schranke wird angenommen, zum Beispiel beim 79er mit b = 2 = 2k (Gegenprobe 6), und in 40 der 335 Verfahren der Teile B und C.

**Folgerung (hergeleitet).** In der Klasse k = 1 ist b ≥ 2 + 2l + σ₃ − e_tot. Fables Vorbehalt, Relationen mit Träger in Ω kenne er nur im straffen Fall, trifft damit nur noch den Defekt e_tot.

## 4. Der farbunabhängige Teil

### 4.1 𝒢₀ ⊗ K ⊆ 𝒢_φ

**Hergeleitet.** Für G ∈ 𝒢₀ und t ∈ Ω ist G R_t v_c = λ_c A_t v_c für c = 1, 2, 3. Aus v₃ = v₁ + v₂ und der Unabhängigkeit von A_t v₁, A_t v₂ folgt λ₁ = λ₂ = λ₃ =: γ_t, also **G R_t = γ_t A_t**, und G ρ_φ ∥ ℓ_φ. Hat A_t Rang 1, so verschwindet ℓ_c für genau eine Farbe c₀. Die beiden anderen ρ_c spannen K² auf, und G bildet beide auf Vielfache von a ab; also auch ρ_φ. Bei A_t = 0 ist nichts zu zeigen. Das gilt K-linear weiter.

### 4.2 n − n₀ ≤ 3θ

**Hergeleitet.** Mit φ = (1, s) ist ℓ_φ ⊗ ρ_φ = (1 + s) ℓ₁ρ₁ + (s + s²) ℓ₂ρ₂ + s ℓ₃ρ₃, denn ℓ₁ρ₂ + ℓ₂ρ₁ = ℓ₃ρ₃ + ℓ₁ρ₁ + ℓ₂ρ₂. Sei π_φ : ∏ D_c → K^{3×m} die entsprechende Linearkombination; dann ist D_φ = π_φ(V). Für G ∈ 𝒢_φ setze β_G(d) = alt((1 ⊗ G) π_φ(d)) ∈ Λ²K³ ≅ K³. Auf z(t) ist β_G = ℓ_φ × G ρ_φ = 0, also faktorisiert β_G über (∏ D_c ⊗ K)/(V ⊗ K), einen Raum der Dimension θ. G ↦ β_G ist linear mit Werten in einem Raum der Dimension 3θ. Liegt G im Kern, so ist β_G null auf jedem Faktor D_c; die Koeffizienten 1 + s, s + s², s sind ≠ 0, also (1 ⊗ G) D_c ⊆ Sym² für jede Farbe, und das ist das binäre Gleichungssystem von 𝒢₀. Sein Lösungsraum über K ist 𝒢₀ ⊗ K. Also **n − n₀ ≤ 3θ**. Bei θ = 0 sind alle Transporter farbunabhängig; das deckt den straffen Fall.

### 4.3 Gruppenrelationen paaren null mit 𝒢₀

**Hergeleitet.** Sei G ∈ 𝒢₀ und x ∈ Λ (auch K-Kombinationen). Für jede Farbe ist

  Σ_t x_t γ_t ℓ_c(t) ⊗ ℓ_c(t) = Σ_t x_t ℓ_c(t) ⊗ G ρ_c(t) = Σ_P P ⊗ G(Σ_{t ∈ (P,c)} x_t ρ_c(t)) = 0.

Mit ℓ₃ ⊗ ℓ₃ − ℓ₁ ⊗ ℓ₁ − ℓ₂ ⊗ ℓ₂ = ℓ₁ ⊗ ℓ₂ + ℓ₂ ⊗ ℓ₁ folgt Σ x_t γ_t (ℓ₁ ⊗ ℓ₂ + ℓ₂ ⊗ ℓ₁) = 0. Die Abbildung a ∧ b ↦ a ⊗ b + b ⊗ a von Λ²K³ nach K³ ⊗ K³ ist auch in Charakteristik 2 injektiv. Also Σ_t x_t γ_t N_t = 0, und nach 2.4 und 2.5

  ⟨[u]_× G, N(x)⟩ = Σ_t x_t μ_t([u]_× G) = u · Σ_t x_t γ_t N_t = 0.

Hier wird die Gruppenbedingung wirklich gebraucht, nicht nur die Pfadbedingung.

**Nachgerechnet** (R3, R4): Rang der Paarung Λ × Kos(𝒢₀) ist 0, 𝒢₀ ⊆ 𝒢_φ und n₀ ≤ n ≤ n₀ + 3θ an allen Testverfahren.

## 5. Verdrehte Transporter

### 5.1 Der Zeuge

**Nachgerechnet** (Teil D, Gegenproben 1, 7, 8). `zeuge-verdreht.json` entsteht aus dem binären ⟨3,2,17⟩-Verfahren der Länge 84 (`erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json`), indem ein Produkt (A, B, C) durch zwei Produkte mit derselben Summe ersetzt wird. Die Suche in `pruefung.py` ist deterministisch und reproduziert die Datei. Daten: m = 17, r = 85, k = 0, |Ω| = 18, θ = 1, σ = (2, 0, 0), g = 0, e₀ = 1, **n = 3, n₀ = 1**, h\* = 8, b = 2. Der Raum der Gradeins-Transporter (5.2) hat Dimension 4, die farbkonstanten Paare (G, G′) mit G, G′ ∈ 𝒢₀ machen davon nur 2 aus. Für das gewählte Paar liegt G₁ + s G₂ für vier Werte von s in 𝒢_φ und nicht in 𝒢₀ ⊗ K. Vertauscht man die Rollen (G₂ + s G₁), liegt es nicht in 𝒢_φ (Gegenprobe 7). G₁ verletzt die farbunabhängigen Gleichungen (Gegenprobe 8).

**Folgerung.** Farbunabhängigkeit der Transporter ist keine Eigenschaft aller binären Verfahren. Fables offene Frage 5 („Warum die Blöcke im ersten Rahmen farbunabhängige Transporter haben, weiß ich nicht.“) hat also keine Antwort, die nur die Brent-Identität benutzt. Eine Antwort muss Minimalität oder Ersparnis verwenden. Bei θ = 0 folgt sie aus 4.2.

### 5.2 Gradeins-Transporter

**Hergeleitet.** G(φ) = φ₁ G₁ + φ₂ G₂ mit binären G₁, G₂ ist genau dann für jedes φ ein Transporter, wenn die vier Koeffizienten des kubischen Ausdrucks ℓ_φ × G(φ) ρ_φ verschwinden:

- φ₁³: ℓ₁ × G₁ρ₁ = 0 (G₁ ist Transporter der Farbe 1),
- φ₂³: ℓ₂ × G₂ρ₂ = 0 (G₂ ist Transporter der Farbe 2),
- φ₁²φ₂: ℓ₁ × G₂ρ₁ + ℓ₁ × G₁ρ₂ + ℓ₂ × G₁ρ₁ = 0,
- φ₁φ₂²: ℓ₂ × G₁ρ₂ + ℓ₂ × G₂ρ₁ + ℓ₁ × G₂ρ₂ = 0.

Die Summe aller vier ist die Bedingung „G₁ + G₂ ist Transporter der Farbe 3“. `rahmen.deg1_transporters` benutzt diese Fassung: Farbe 1, Farbe 2, Farbe 3 für G₁ + G₂ und die Kopplung ℓ₁ × G₂ρ₁ + ℓ₂ × G₁ρ₂ + ℓ₃ × G₁ρ₃ = 0, die nach Einsetzen von ℓ₃ = ℓ₁ + ℓ₂, ρ₃ = ρ₁ + ρ₂ und der ersten Gleichung die dritte Zeile ist.

In den Familien von `pruefung.py` haben 74 der 115 verdrehten Verfahren einen verdrehten Gradeins-Transporter. Bei den übrigen ist die Verdrehung von höherem Grad in s.

### 5.3 Warum 4.3 hier nicht greift

**Hergeleitet.** Das Argument von 4.3 braucht, dass G ρ_c(t) für **jede** Farbe ein Vielfaches von ℓ_c(t) ist; dann ist das Gewicht γ_t für alle Farben dasselbe, und die Gruppensummen töten die Paarung. Ein verdrehter Transporter erfüllt die Bedingung nur für die generische Farbe φ. Für G(φ) = φ₁G₁ + φ₂G₂ ist G₁ nur Transporter der Farbe 1, G₂ nur der Farbe 2 (5.2). Die Gruppensummen der Farbe 1 sehen G₁, die der Farbe 2 sehen G₂, und die Paarung Σ_t x_t γ_t(G(φ)) N_t mischt beide über die Kopplungsgleichung. Ein Nullbeweis müsste die Lage der Gruppen zueinander verwenden. Der Versuch, ihn aus der Brent-Identität zu holen, ergab eine Tautologie (§8, Weg 2).

## 6. Die Reduktion

**Hergeleitet.** Λ_K ⊆ K^Ω. Da 𝕄^⊥ ⊆ 𝒦^⊥ (weil 𝒦 ⊆ 𝕄), ist

  𝒦^⊥ ⊇ 𝕄^⊥ + (Λ_K ∩ 𝒦^⊥),  dim 𝒦^⊥ ≥ dim 𝕄^⊥ + dim(Λ_K ∩ 𝒦^⊥) − dim(Λ_K ∩ 𝕄^⊥).

Es ist dim(Λ_K ∩ 𝒦^⊥) = b − τ, τ der Rang der Paarung Λ × 𝒦; nach 2.4 ist das die Paarung ⟨Kos, N(x)⟩. Mit R1′:

  **h\* ≥ b − τ − λ,  λ = dim(Λ_K ∩ 𝕄^⊥).**

Nach 4.3 paart Λ null mit Kos(𝒢₀ ⊗ K). Der Koszul-Raum ist Kos(𝒢₀ ⊗ K) + Kos(Komplement), das Komplement hat Dimension n − n₀, also τ ≤ 3(n − n₀) ≤ 9θ, und τ ≤ b ohnehin. Mit R2:

  **h\* ≥ 2k + 2l + σ₃ − e_tot − λ − τ.**

λ hat eine zweite Lesart: Nach 2.5 ist x ∈ 𝕄^⊥ genau dann, wenn Σ x_t ℓ_ψ ρ_φᵀ ∈ D_φ. Für x ∈ Λ_K ist das nach 2.4 dasselbe wie N(x) ∈ D_φ. Also ist **b − λ die Dimension des Bildes von N(Λ) in K^{3×m}/D_φ**. So rechnet `rahmen.img_dim`.

**Nachgerechnet** (R5): an allen Testverfahren; in keinem war τ oder λ von 0 verschieden (V1, V2).

**Probe am straffen Fall (hergeleitet).** Bei θ = σ₃ = 0 ist n = n₀ (4.2), also τ = 0, und σ₁ = 0, also λ = 0. Dann gibt §6 h\* ≥ b ≥ 2k + 2l − e_tot. Das ist Fables (5) zusammen mit Aussage C, punktdirekt also h\* ≥ 2k.

## 7. Die sechs Profile

In der Klasse k = 1, g = 0, θ ≥ 1, m ≤ 15 gilt nach §6

  h\* ≥ 2 + 2l + σ₃ − e_tot − λ − τ,  τ ≤ min(b, 3(n − n₀)),  n − n₀ ≤ 3θ.

Ein Profil fällt, sobald die rechte Seite größer als sein h\* ist. Dafür reicht in jedem der sechs Profile **λ = τ = 0 und e_tot ≤ 2l + σ₃ + (1 − h\*)**, bei h\* = 0 also e_tot ≤ 2l + σ₃ + 1, bei h\* = 1 e_tot ≤ 2l + σ₃. Die Bedingung aus R6 deckt beide Fälle.

| Profil | m | h\* | n | Ausschluss braucht | Lage |
|---|---|---|---|---|---|
| E₁₁ | 11 | 0 | 4 | b − λ − τ ≥ 1 | offen. Hängt an H-τ (bis zu 9θ verdrehte Koszul-Richtungen), H-λ und H-e (e_tot ≥ 2 + 2l + σ₃ ließe b = 0 zu). |
| C₁₂ | 12 | 1 | 4 | b − λ − τ ≥ 2 | offen. Wie E₁₁; H-e schon bei e_tot ≥ 1 + 2l + σ₃. |
| 14.7 | 14 | 0 | 5 | b − λ − τ ≥ 1 | offen. Wie E₁₁. Bei n = 5 lässt τ ≤ 3(n − n₀) bis zu 15 zu; die Schranke ist leer, solange n₀ nicht bekannt ist. |
| 14.8 | 14 | 0 | 5 | b − λ − τ ≥ 1 | offen. Wie 14.7. σ₃ ≥ 0 hilft nur, wenn σ₃ ≥ e_tot − 1 − 2l. |
| 15.9 | 15 | 1 | 5 | b − λ − τ ≥ 2 | offen. Wie C₁₂. |
| 15.10 | 15 | 1 | 5 | b − λ − τ ≥ 2 | offen. Wie C₁₂. |

**Hergeleitet, warum die Zählung allein nicht reicht.** n ≤ 5 erlaubt bis zu fünf verdrehte Transporter, also bis zu 15 verdrehte Koszul-Richtungen gegen b ≥ 2 + 2l + σ₃ − e_tot Gruppenrelationen. Ohne Aussage über die Verdrehung (V1 oder eine Schranke für n − n₀ in der Klasse) kann R5 kein Profil ausschließen. Die Bedingung n = n₀ würde τ = 0 liefern. Bei θ ≥ 1 kenne ich sie nicht.

**Hängepunkte, genau.**

- **H-τ.** Zu zeigen: Für x ∈ Λ und jeden Transporter G ist Σ_t x_t γ_t(G) N_t = 0. Für G ∈ 𝒢₀ ⊗ K stimmt es (4.3). Für verdrehte G fehlt ein Argument (5.3). Im Zeugen und in 115 verdrehten Testverfahren gilt es. In Vorversuchen (nicht im Ordner) saß die Verdrehung meist an den gespaltenen Stellen und nicht auf dem Träger von Λ; Teil C setzt die Spaltungen deshalb absichtlich in den Träger.
- **H-λ.** Zu zeigen: N(Λ) ∩ D_φ = 0. Im straffen Fall ist σ₁ = 0, also 𝕄₀^⊥ = 0 und nach 2.5 auch 𝕄^⊥ = 0, λ = 0. In der Klasse θ ≥ 1 liegt 𝕄^⊥ zwar in 𝕄₀^⊥ ⊗ K (Kodimension e₀), aber das binäre 𝕄₀^⊥ hat Dimension σ₁ ≥ θ ≥ 1 und kann Λ schneiden.
- **H-e.** Zu zeigen: e_tot ≤ 2l + σ₃ in der Klasse. Für straffe Verfahren gibt es unter (IH_m) e_tot ≤ 1 (`opus-sechzehner-schlupf.md`, Tafel); ohne Straffheit kenne ich keine Schranke. P3 (`chatgpt-sechzehner-flaggenpilot.md`, 4D_G + 3e_tot ≥ 24k) geht in die falsche Richtung.

## 8. Wege, die nicht trugen

Abbruchregel nach drei Anläufen je Weg. Die gescheiterten Wege stehen auch in `versuche/V-VH-ersparnis-eins.md`.

1. **Aufgefüllte Spanne als Testmaterial** (HK-Blöcke plus zufällige Rang-eins-Produkte). Alle 160 hatten n = n₀, meist n = 0. Für Fragen zur Verdrehung sind sie leer. Ersetzt durch Spaltungen eines Produkts in zwei, die die Brent-Identität erhalten.
2. **Nullpaarung der verdrehten Koszul-Syzygien aus der Brent-Identität.** Ich habe G R_t auf Ω in einen Teil γ_t A_t und einen Rest η_t (Jφ)ᵀ zerlegt und die Brent-Identität wie in 2.3 kontrahiert. Heraus kam der Paarungsausdruck selbst, also eine Tautologie. H-τ bleibt.
3. **Bündel- und Gradbild.** Syz als Kern eines Bündelmorphismus über der φ-Geraden betrachten und die Verdrehung über Grade begrenzen. Ich kam zu keiner Schranke für n − n₀, die besser als 3θ wäre. Nicht ausgearbeitet, abgebrochen.
4. **Hülle.** R̂ hat Länge r + θ, also k̂ = k − θ ≤ 0, und alle Schranken sind dort leer. Das deckt sich mit `versuche/V-SS-sechzehner-schlupf.md` Nr. 2.

## 9. Programme

`erkundung/moonshots/claude/opus-vh-ersparnis-eins/`:

- `gf.py`: lineare Algebra über GF(2¹⁶) (Modul x¹⁶ + x¹² + x³ + x + 1; `pruefung.py` prüft, dass x primitiv ist) und über F₂.
- `rahmen.py`: Laden, Brent-Prüfung, alle Rahmengrößen, μ, Λ, Pfadrelationen, Paarungsrang, Gradeins-Transporter, Spaltung.
- `pruefung.py`: Teil A Grundmaterial (HK5–8 und die binären 79er, 84er, 89er aus `verfahren/` und `erkundung/steigung-fuenf/pappus/`); Teil B 175 zufällige Spaltungen; Teil C 160 Spaltungen im Träger von Λ; Teil D der Zeuge. Jede Prüfung S1, R1a–R1e, R2–R5 je Verfahren; feste Saaten.
- `gegenproben.py`: acht absichtlich falsche Eingaben oder Behauptungen, die alle erkannt werden (umgedrehtes Bit, doppeltes Produkt, falsche Normierung von μ, x außerhalb der Bedingung von 2.4, vertauschte C-Faktoren, um eins verschärfte Schranke R2, vertauschte Rollen im Zeugen, Farbunabhängigkeit im Zeugen).
- `run.sh`: POSIX, Rückgabecode 0, auch mit PYTHONSAFEPATH=1; etwa 10 s.

Eine Beobachtung nebenbei: HK6 hat über F₂ n = n₀ = 2 und h\* = 0, in Fables Tabelle (`fable-ersparnis-und-steigung.md` §5, rational gerechnet) n = 0 und h\* = 6. Das ist eine Körperabhängigkeit, kein Widerspruch.

## 10. Verbrauch und Offenlegung

Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke unter einer Minute. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
