Außerhalb der Stufen, ungeprüft, kein Status.

# Erzwingt Ersparnis eins über F₂ m ≥ 16? Zweiter Anlauf: das Netz der Rang-eins-Tensoren

**Auftragsnummer:** `fable-sechzehner-eins` (`erkundung/moonshots/auftrag-fable-sechzehner-eins.md`). **Autor:** Claude Code (Fable), eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 25.12.2026. **Lesestand:** `main` bei `9c1283566fc9221060b99831dcf5118061485c2a`.

## Tafel

**Der Satz „Länge 5m − 1 über F₂ erzwingt m ≥ 16“ ist nicht erreicht.** Auch die Klasse θ ≥ 1 ist nicht auf einmal ausgeschlossen, und weder λ = 0 noch τ = 0 ist gezeigt. Erreicht ist ein Werkzeug, das an keinem m und an keiner Straffheit hängt, und eine Übersetzung der Frage in dieses Werkzeug. Belegarten wie in den früheren Berichten: *hergeleitet* (Herleitung steht hier), *nachgerechnet* (Programm im Ordner `fable-sechzehner-eins/`), *übernommen (Fundstelle)*, *vermutet*. Nichts ist gegengelesen, kein Lean.

| Nr. | Aussage | Geltung | Belegart |
|---|---|---|---|
| N1 | **Kernsatz.** Für jeden Punkt ℓ ≠ 0 der Ebene (über jedem Erweiterungskörper) hat K(ℓ) = {ρ : ℓ ⊗ ρ ∈ D_φ} mindestens die Dimension **n − k − g − s**. Über F₂ ist das **2k + d + e**. | jedes Verfahren für ⟨3,2,m⟩ mit unabhängigen Produkten, jede Länge, straff oder nicht, generische Farbe φ | hergeleitet (§1); die Form 2k + d + e mit DIM und Lemma F (übernommen); nachgerechnet an 33 Verfahren, davon 22 mit θ ≥ 1 |
| N2 | **Transporter sind die linearen Syzygien des Netzes** M(ℓ): ρ ↦ (ℓᵀYρ)_Y. Ist k + g = 1 und M(ℓ) außerhalb endlich vieler Punkte injektiv, so ist n = 0. Bei k ≥ 1 ist M also an keinem Punkt injektiv. | wie N1 | hergeleitet (§1.3); die Gleichheit mit n nachgerechnet (33 Verfahren) |
| N3 | **Lage auf Y.** K⁰(ℓ) = {ρ : die Verfahrensrelation zu N = ℓρᵀ trägt nur auf Y-Stellen} hat in K(ℓ) höchstens die Kodimension θ + σ₃ − g − u. Im straffen Fall ist K⁰ = K. | wie N1; Kodimension mit S1 (übernommen) | hergeleitet (§1.4), nachgerechnet |
| N4 | **Monotonie und Additivität.** κ = dim K(ℓ) an generischem ℓ wächst mit dem Produktspann. Für jeden Teilraum U der Spalten gilt κ ≤ κ_sub(U) + κ_quot(U). Die Funktion g(U) = 2 dim U − dim V ∩ (F₂³ ⊗ U)³ ist submodular, und g(U) = k − k̄(U) mit der Ersparnis k̄(U) des Quotientenverfahrens. | jedes binäre Verfahren | hergeleitet (§2), nachgerechnet |
| N5 | **Gradidentität.** Ist der Kernmodul frei mit Graden δ₁, …, δ_κ, so gilt **Σ(δ_i − 1) = h\* + k + g − τ**, wobei τ die Sprünge von dim K längs Kurven zählt. Gleichwertig: Σ(δ_i + 1) = m − n − τ. | unter drei Voraussetzungen (§3.2), die an den acht Katalogverfahren erfüllt sind | hergeleitet unter den Voraussetzungen; an allen acht nachgerechnet |
| N6 | **Normalform bei h\* = 0** (Profile E₁₁, 14.7, 14.8): D_φ = (1 ⊗ 𝔾)⁻¹(S ⊗ 𝒢\*). Jeder Rang-eins-Tensor von D_φ ist ℓ ⊗ ρ mit 𝔾ρ ∈ ℓ ⊗ 𝒢\*. Bei ρ_H = 1 gibt es mindestens **n − 3 = d + e lineare Schnitte** X mit ℓ ⊗ X(ℓ) ∈ D_φ für alle ℓ, und für sie gilt G ∘ X = η(G) · id für jeden Transporter G. | k = 1, g = 0, h\* = 0 | hergeleitet (§4); der Fall k = 0 an Hopcroft–Kerr 6 nachgerechnet |
| N7 | **Binärer Grenzwert.** Für jede binäre Farbe c hat der Grenzraum 𝔇_c = lim_{φ→v_c} D_φ dieselbe Dimension wie D_φ, ist über F₂ definiert, liegt in V₀, enthält D_c und erfüllt den Kernsatz. | wie N1 | hergeleitet (§5); nicht nachgerechnet |
| N8 | **Befund an den vier Sparblöcken.** Der Träger U_T eines Keims ist gesättigt (j = 9, f = 17) und hat als Teilobjekt κ_sub = 2. Der Quotient ist ein optimales Verfahren der Breite m − 9 mit κ_quot = 2. In ihm bleiben m − 8 Ω-Produkte mit Klassenrang m − 9. | die Katalogverfahren der Breiten 16, 17, 18 | nachgerechnet (§6); die Zählung hergeleitet |
| N9 | **Paarungsformel.** Für jede Gruppenrelation x und jeden Transporter G (auch verdreht) sind die Gewichtssummen α^c_P affin in P, und **Σ_t x_t γ_t N_t = s⁻¹(a₁ + s²a₂)** mit ihren linearen Teilen a_c. τ = 0 heißt also a₁ = s²a₂. | jedes binäre Verfahren | hergeleitet (§8); an 110 Paaren nachgerechnet |
| V | **Vermutet:** (V1′) α^c_P = 0 für jede Gruppe, jede Gruppenrelation und jeden Transporter. Das ist stärker als V1 aus `opus-vh-ersparnis-eins.md`. | – | vermutet; 110 Paare, darunter drei Transporter mit Fehlervektoren auf Ω, kein Gegenbeispiel |

**Was das für die Frage heißt (§7).** Unter den Voraussetzungen von N5 ist „m ≥ 16 bei k = 1“ gleichwertig zu Σ δ_i + τ ≥ 11 − 2(d + e) für die 2 + d + e Erzeuger des Kernmoduls. Das ist eine Übersetzung, kein Fortschritt in der Sache: Die fehlende untere Schranke für die Grade habe ich nicht.

**Benutzte Eingänge.**
- Wörterbuch (W0)–(W3), Satz 1, Satz 1′, Lemma S, Lemma H: `a10-a12/fable-beweisarchitektur.md` §§1–4 (übernommen).
- DIM (n = 3k + g + d + e) und Lemma F (s = 0 über F₂): `char2-allgemein/chatgpt-steigung-39-8.md` §1 und `a10-a12/opus-binaerer-schritt-m10-12.md` §1, über `moonshots/claude/fable-ersparnis-und-steigung.md` §3 (übernommen). N1 in der Form n − k − g − s braucht beides nicht.
- S1, S4 aus `moonshots/claude/opus-sechzehner-schlupf.md`; T1–T3 aus `opus-sechzehner-theta-karte.md`; R1, R2 und die μ-Abbildung aus `opus-vh-ersparnis-eins.md` (übernommen; laut `stand.yml` ist nur der erste gegengelesen). **An nicht gegengelesenen Werkzeugen hängen:** N3 (an R1, der Darstellung Y = Σ μ_t(Y)C_t), die Deutung von N9 als Paarung (an R1′) und die Einordnung in §7. Die Formel in N9 selbst und N1, N2, N4 hängen an keinem davon.
- **Nicht benutzt:** R₂(m) = 5m für 10 ≤ m ≤ 15 und die Fallanalysen dahinter. B-040, B-043, B-045, der Kopplungspreis 44/9 und ρ_H = 0 gehen in keinen Schluss ein. (IH_m) brauche ich nur in §2.2 für das Vorzeichen von k̄.
- **Die im Auftrag genannten neuen Werkzeuge** (Dots Sätze A und B, das Ein-Normalen-Lemma, Lemma P und Satz Z, die Kopplung über U_r) gehen in keinen Schluss ein. Was ich davon gelesen habe und warum es nicht trug, steht in §9.5.

**Wo es hängt (kurz, §9).** (1) Kernsatz, Monotonie und Additivität sind Zählaussagen. Zusammen mit Lemma S geben sie keine untere Schranke für m. (2) Eine Schranke für die Grade δ_i müsste die Fano-Ebene benutzen. Dafür habe ich kein Argument. (3) In der Klasse θ ≥ 1 hängt D_φ von φ ab, und im binären Grenzwert bleibt nur eine Einschließung. (4) Die Paarungsformel führt τ = 0 auf a₁ = s²a₂ zurück. Aus den Gruppengleichungen allein folgt das nicht.

---

## 0. Schreibweise

Wie in `fable-sechzehner-satz.md` und `opus-vh-ersparnis-eins.md` §0. Stellen t mit A_t ∈ F₂^{3×2}, B_t ∈ F₂^{2×m}, C_t ∈ F₂^{3×m}; R_t = B_tᵀJ; Farben v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂; ℓ_c(t) = A_t v_c, ρ_c(t) = R_t v_c; X = F₂^m, E = F₂³ ⊗ X; z(t), V, D_c, V₀, Ω, Y_c, σ₁, σ₂, σ₃, θ wie dort. K ist eine Erweiterung von F₂ mit einem Element s außerhalb aller benutzten Ausnahmemengen (in den Programmen GF(2¹⁶)). φ = (1, s), ψ = (0, 1); ℓ_φ = ℓ₁ + sℓ₂, ρ_φ = ρ₁ + sρ₂; D_φ ist der Spann der ℓ_φ(t) ⊗ ρ_φ(t). Syz = D_φ^⊥ ⊆ K^{3×m}, Dimension m + k + g. 𝒢 = 𝒢_φ ist der Raum der Transporter G: K^m → K³ mit Gρ_φ(t) ∈ K·ℓ_φ(t), n = dim 𝒢. Kos ist der Spann der [u]_×G; seine Dimension ist 3n − s. h\* = m + k + g − 3n + s. k = 5m − r.

Neu:
- **K(ℓ)** = {ρ : ℓ ⊗ ρ ∈ D_φ} für ℓ ∈ K̄³ ∖ 0, und κ = min_ℓ dim K(ℓ). Das Minimum wird an allgemeinem ℓ angenommen.
- **Das Netz** M(ℓ): K^m → Syz\*, M(ℓ)ρ = (Y ↦ ℓᵀYρ). Es ist linear in ℓ, also eine m × (m + k + g)-Matrix von Linearformen in drei Veränderlichen. K(ℓ) = ker M(ℓ).
- **𝔾**: K^m → K³ ⊗ 𝒢\*, ρ ↦ (G ↦ Gρ). S ⊆ K³ ⊗ K³ sind die symmetrischen Tensoren, also der Spann der ℓ ⊗ ℓ (Dimension 6).
- **Kernmodul**: die polynomialen Abbildungen ρ(ℓ), homogen vom Grad δ, mit ℓ ⊗ ρ(ℓ) ∈ D_φ für alle ℓ. Ein **linearer Schnitt** ist ein Element vom Grad 1, also eine lineare Abbildung X: K³ → K^m mit (1 ⊗ X)(S) ⊆ D_φ.

## 1. Der Kernsatz

### 1.1 Aussage und Herleitung

**Hergeleitet (N1).** Für jedes ℓ ≠ 0 ist dim K(ℓ) ≥ n − k − g − s.

- Es ist K(ℓ) = {ρ : ℓᵀYρ = 0 für alle Y ∈ Syz}.
- Für eine Koszul-Syzygie Y = [u]_×G ist ℓᵀYρ = det(ℓ, u, Gρ). Das verschwindet für alle u genau dann, wenn Gρ ∈ K·ℓ ist. Für festes ℓ sind das zwei lineare Bedingungen an ρ je Transporter, nicht drei. Alle Koszul-Syzygien zusammen geben an der Stelle ℓ höchstens 2n Bedingungen.
- Ein Komplement von Kos in Syz hat die Dimension h\*. Es gibt höchstens h\* weitere Bedingungen.
- Also dim K(ℓ) ≥ m − 2n − h\* = m − 2n − (m + k + g − 3n + s) = n − k − g − s. ∎

Der Schluss benutzt nur die Definitionen. Er gilt für jeden Körper, jede Länge und ohne Straffheit, und er gilt für jeden Punkt ℓ, auch über Erweiterungen.

**Hergeleitet (Form über F₂).** Mit s = 0 und n = 3k + g + d + e (übernommen) ist die Schranke 2k + d + e. Bei k = 1 und g = 0:

| Profile | d + e | n | κ ≥ |
|---|---:|---:|---:|
| 13.1, 14.1, 15.1 | 0 | 3 | 2 |
| D₁₁, E₁₁, B₁₂, C₁₂, 13.2, 13.3, 14.2, 14.3, 15.2, 15.3 | 1 | 4 | 3 |
| 14.7, 14.8, 15.9, 15.10 | 2 | 5 | 4 |

**Lesart.** D_φ hat die Dimension 2m − k − g und wird von Rang-eins-Tensoren aufgespannt, deren linke Faktoren nur 49 Punkte annehmen: die sieben binären Punkte (Y-Stellen) und die 42 Punkte ℓ₁ + sℓ₂ der Rahmen (Ω-Stellen). Der Kernsatz sagt: Sobald gespart wird, enthält D_φ über **jedem** Punkt der Ebene Rang-eins-Tensoren, und zwar mindestens einen 2k-dimensionalen Raum davon. Ein Raum derselben Dimension in allgemeiner Lage enthält über einem allgemeinen Punkt keinen (Gegenprobe 3).

### 1.2 Nachrechnung

**Nachgerechnet** (`kern.py`, Teil A). 33 Verfahren: Hopcroft–Kerr für m = 5 bis 8, die vier binären Sparblöcke (zwei 79er, 84er, 89er), der verdrehte Zeuge aus `opus-vh-ersparnis-eins/` und 24 Spaltungen (ein Produkt durch zwei mit derselben Summe ersetzt, links oder rechts, feste Saat). Für jedes: Brent, Unabhängigkeit der Produkte, alle Rahmenzahlen, dim K(ℓ) an drei Zufallspunkten, an den sieben binären Punkten und an je einem allgemeinen Punkt der sieben Fano-Geraden.

- Die Schranke hält überall.
- An den acht Katalogverfahren gilt Gleichheit: κ = 1, 2, 1, 1 bei Hopcroft–Kerr und κ = 4 bei allen vier Sparblöcken (Gegenprobe 2).
- 21 der 24 Spaltungen haben θ ≥ 1. Bei vier Spaltungen und beim Zeugen ist κ größer als die Schranke (zum Beispiel κ = 4 bei n − k − g = 3). Der Grund steht in §2.1.
- An den binären Punkten ist der Kern bei den Sparblöcken nur wenig größer als an allgemeinen Punkten (4 bis 6 gegen 4). Auf den sieben Fano-Geraden springt er bei den Sparblöcken nicht, bei Hopcroft–Kerr 7 und 8 auf einer bzw. drei Geraden um eins.

### 1.3 Transporter als lineare Syzygien

**Hergeleitet (N2).** Eine lineare Syzygie der Zeilen des Netzes ist ein Tripel (Y₁, Y₂, Y₃) ∈ Syz³ mit Σ_i ℓ_i · ℓᵀY_i = 0 für alle ℓ. Für festes ρ heißt das: Die Matrix ((Y_iρ)_j)_{ij} ist alternierend. Alternierende 3×3-Matrizen sind die [g]_×, und g hängt linear von ρ ab: g = Gρ. Also Y_i = [e_i]_×G, und Y_i ∈ Syz für alle i heißt G ∈ 𝒢. **Die linearen Syzygien des Netzes sind genau die Transporter**, ihre Zahl ist n.

**Hergeleitet (Folgerung).** Es sei k + g = 1, also M eine m × (m + 1)-Matrix von Linearformen. Wäre M(ℓ) außerhalb endlich vieler Punkte injektiv, so wäre der Kokern nach Hilbert–Burch ein verdrehtes Ideal, 0 → 𝒪(−1)^m → 𝒪^{m+1} → I_Z(m) → 0, und der Kern der transponierten Abbildung 𝒪^{m+1} → 𝒪(1)^m wäre 𝒪(−m). Er hat für m ≥ 2 keine Schnitte vom Grad 1, also wäre n = 0. Es ist aber n ≥ 3k + g ≥ 1. Das ist die qualitative Fassung von N1: **Bei Ersparnis ist der Entartungsort des Netzes die ganze Ebene.** N1 gibt dazu die Zahl.

**Nachgerechnet** (Teil A): Der Raum der linearen Syzygien, direkt als Kern von Syz³ → Quadriken ⊗ X\* gerechnet, hat an allen 33 Verfahren die Dimension n. Für einen Zufallsraum der Dimension von Syz ist er null (Gegenprobe 4).

### 1.4 Die Lage auf Y

**Hergeleitet (N3).** Zu N ∈ E gehört die Verfahrensrelation x(N) = (⟨C_t, N⟩)_t. Nach R1 aus `opus-vh-ersparnis-eins.md` (übernommen) ist Y = Σ_{t∈Ω} μ_t(Y) C_t für jede Syzygie Y, und 𝕄 = μ(Syz) ⊆ K^Ω. Daraus:

- ℓ ⊗ ρ ∈ D_φ genau dann, wenn x(ℓρᵀ)|_Ω auf 𝕄 senkrecht steht.
- K⁰(ℓ) := {ρ : ℓᵀC_tρ = 0 für alle t ∈ Ω} ⊆ K(ℓ). Für ρ ∈ K⁰(ℓ) ist die Relation zu ℓρᵀ eine Kombination von Y-Produkten allein: Der Tensor ℓ ⊗ id₂ ⊗ ρ liegt im Spann der Produkte mit linkem Rang eins.
- K(ℓ)/K⁰(ℓ) bettet in 𝕄^⊥ ∩ U_r^⊥ ein. Dabei ist U_r = {x ∈ K^Ω : Σ x_tC_t = 0}. Dieser Raum hat die Dimension u = dim V − Rang der z(t), t ∈ Y (der Kern von x ↦ Σ x_tC_t besteht aus den Funktionalen auf V, ausgewertet an den z(t)), und er schneidet 𝕄 trivial. Mit |Ω| = m + k + θ + σ₃ (S1, übernommen) ist dim(𝕄^⊥ ∩ U_r^⊥) = θ + σ₃ − g − u.
- Also **dim K⁰(ℓ) ≥ n − k − g − s − (θ + σ₃ − g − u)**. Nach T1 (übernommen, mit d_Ω ≤ d und q ≤ g + d aus derselben Quelle) ist der Abzug bei g = 0 gleich d_Ω + q.

Im straffen Fall ist der Abzug null: Für jeden Punkt ℓ gibt es einen mindestens (2k + d + e)-dimensionalen Raum von ρ, für die ℓ ⊗ id₂ ⊗ ρ von den Y-Produkten allein dargestellt wird. In den Profilen mit d = 1 (13.3, 14.3, 15.3, 14.7, 15.9) bleibt wegen d_Ω, q ≤ d = 1 mindestens 1 + e, also an jedem Punkt mindestens ein solches ρ ≠ 0.

**Nachgerechnet** (Teil A, Spalte `kappaY`): κ − (θ + σ₃ − g − u) ≤ dim K⁰ ≤ κ an allen 33 Verfahren, mit dim K⁰ = κ bei allen straffen.

## 2. Monotonie, Teilobjekte und Quotienten

### 2.1 Monotonie

**Hergeleitet.** Haben zwei Verfahren derselben Breite Produktspanne R ⊆ R′, so ist D_φ ⊆ D′_φ und K(ℓ) ⊆ K′(ℓ). **κ wächst mit dem Spann, n fällt.** Deshalb ist der Kernsatz nicht immer scharf: Eine Spaltung des 84ers hat noch κ ≥ 4, aber nur n − k − g = 3 (nachgerechnet, auch am Zeugen). Insbesondere hat die Hülle R̂ ⊇ R eines Spanns mit θ ≥ 1 mindestens das κ von R.

### 2.2 Quotienten und die Funktion g

**Hergeleitet.** Für einen Teilraum U ⊆ X der Dimension j sei f(U) = dim V ∩ (F₂³ ⊗ U)³. Das Quotientenverfahren 𝒜/U (B modulo U, wie im Beweis von Lemma S) hat die Breite m − j und die Länge r − 3j − f(U). Mit seiner Ersparnis k̄(U) = 5(m − j) − Länge ist

  **f(U) = 2j − k + k̄(U), also g(U) := 2j − f(U) = k − k̄(U).**

- g ist **submodular**: Für U₁, U₂ ist V ∩ (F₂³ ⊗ U₁)³ + V ∩ (F₂³ ⊗ U₂)³ ⊆ V ∩ (F₂³ ⊗ (U₁ + U₂))³, und der Schnitt der beiden Summanden ist V ∩ (F₂³ ⊗ (U₁ ∩ U₂))³. Also f(U₁ + U₂) + f(U₁ ∩ U₂) ≥ f(U₁) + f(U₂).
- g(0) = 0 und g(X) = k.
- In der kleinsten Breite mit Ersparnis ist k̄(U) ≤ 0 für 0 ≠ U ≠ X, also g(U) ≥ k, und g(U) ≥ k + 1 für Kodimension 1 und 2 (Ränge 6 und 11). Das ist Lemma S in anderer Schreibweise.
- **Gesättigt** heiße U mit g(U) = k. Dann ist 𝒜/U ein optimales Verfahren (k̄ = 0). Schneiden sich zwei gesättigte Teilräume nicht trivial, so sind Summe und Schnitt gesättigt.

Im straffen Fall ist D̄_φ das Bild von V₀, der Pfadraum des Quotienten ist wieder ein Produkt, und ḡ = dim V₀ ∩ (F₂³ ⊗ U) − f(U).

### 2.3 Additivität

**Hergeleitet.** Für jeden Teilraum U ist K(ℓ) ∩ U_K der Kern des Teilnetzes D_φ ∩ (K³ ⊗ U), und K(ℓ)/(K(ℓ) ∩ U_K) liegt im Kern K̄(ℓ) des Quotientenverfahrens. Also

  **κ ≤ κ_sub(U) + κ_quot(U).**

Mit N1 für 𝒜: Jede Zerlegung in Teilobjekt und Quotient muss zusammen mindestens 2k + d + e Kernrang aufbringen.

**Nachgerechnet** (Teil C, Gegenprobe 6): An den Trägern der Ω-Relationen der Sparblöcke gilt Gleichheit (§6). Für einen zufälligen neundimensionalen U im 79er ist f(U) = 2, κ_sub = 0 und der Quotient entartet (κ_quot = 7 = Breite).

## 3. Die Gradidentität

### 3.1 Befund

**Nachgerechnet** (`kern.py`, Teil B; alles binär, weil im straffen Fall D_φ = V₀ ⊗ K ist). Für die acht Katalogverfahren die Hilbert-Funktion des Kernmoduls bis Grad 5, die Grade einer freien Basis, die Sprünge τ = Σ_L (κ_L − κ) über die sieben Fano-Geraden und die Hilbert-Funktion der Zeilensyzygien:

| Verfahren | m | k | n | h\* | κ | Grade δ_i | τ | Σ(δ_i − 1) | h\* + k + g − τ |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| Hopcroft–Kerr 5 | 5 | 0 | 1 | 2 | 1 | 3 | 0 | 2 | 2 |
| Hopcroft–Kerr 6 | 6 | 0 | 2 | 0 | 2 | 1, 1 | 0 | 0 | 0 |
| Hopcroft–Kerr 7 | 7 | 0 | 1 | 4 | 1 | 4 | 1 | 3 | 3 |
| Hopcroft–Kerr 8 | 8 | 0 | 1 | 5 | 1 | 3 | 3 | 2 | 2 |
| 79er (beide) | 16 | 1 | 5 | 2 | 4 | 1, 2, 2, 2 | 0 | 3 | 3 |
| 84er | 17 | 1 | 5 | 3 | 4 | 2, 2, 2, 2 | 0 | 4 | 4 |
| 89er | 18 | 1 | 5 | 4 | 4 | 2, 2, 2, 3 | 0 | 5 | 5 |

- In allen acht Fällen ist der Kernmodul bis Grad 5 frei (die Hilbert-Funktion ist die eines freien Moduls mit den genannten Graden).
- In allen acht Fällen hat der Modul der Zeilensyzygien die Hilbert-Funktion n · (δ+1 über 2): Er ist frei auf den n Transportersyzygien aus N2.
- **Σ(δ_i − 1) = h\* + k + g − τ** in allen acht Fällen. Ohne τ wäre es bei Hopcroft–Kerr 7 und 8 falsch, mit h\* + 1 überall (Gegenprobe 5).

Die Zahlen n und h\* sind über F₂ gerechnet. Hopcroft–Kerr 6 hat dort n = 2 und h\* = 0 (wie in `opus-vh-ersparnis-eins.md` §9 vermerkt).

### 3.2 Herleitung unter Voraussetzungen

**Hergeleitet.** Auf der projektiven Ebene ist 0 → 𝒦 → 𝒪(−1)^m → 𝒪^{m+k+g} → 𝒬 → 0 exakt, mit Kerngarbe 𝒦 vom Rang κ. Ränge und erste Chern-Klassen sind additiv: −c₁(𝒦) = m − c₁(𝒬). Unter den drei Voraussetzungen

- (a) 𝒦 ist frei, 𝒦 = ⊕ 𝒪(−1 − δ_i), und der Kernsatz ist scharf (κ = n − k − g, s = 0),
- (b) die Zeilensyzygien werden von den n Transportersyzygien erzeugt, also (𝒬/Torsion)^∨ = 𝒪(−1)^n,
- (c) die Torsion von 𝒬 in Kodimension 1 hat die erste Chern-Klasse τ

ist c₁(𝒬) = n + τ, also Σ(δ_i + 1) = m − n − τ. Mit κ = n − k − g und h\* = m + k + g − 3n folgt Σ(δ_i − 1) = h\* + k + g − τ. ∎

Ohne (b) kommt ein Glied a ≥ 0 dazu (die Transportersyzygien erzeugen dann nur eine Untergarbe): Σ(δ_i − 1) = h\* + k + g − τ + a. Ohne (a) steht links −c₁(𝒦) − 2κ. Die Voraussetzungen habe ich nur an den acht Verfahren geprüft, nicht allgemein.

**Lesart.** h\* ist, bis auf k + g und die Sprünge, der gesamte Gradüberschuss der Rang-eins-Familien. Die 79er haben einen linearen Schnitt und drei quadratische, und das ist bei κ = 4 und h\* = 2 die einzige Möglichkeit neben (1, 1, 1, 4) und (1, 1, 2, 3).

## 4. Normalformen bei kleinem h\*

### 4.1 h\* = 0

**Hergeleitet (N6).** Ist h\* = 0, so ist Syz = Kos, also D_φ = Kos^⊥ = {T : (1 ⊗ G)T ∈ S für alle G ∈ 𝒢} = (1 ⊗ 𝔾)⁻¹(S ⊗ 𝒢\*). Daraus:

- Ein Rang-eins-Tensor ℓ ⊗ ρ liegt genau dann in D_φ, wenn 𝔾ρ ∈ ℓ ⊗ 𝒢\* ist. **Die Stellen eines solchen Verfahrens sind in der Farbe φ durch nichts weiter eingeschränkt als durch ihren linken Punkt und ein Gewicht γ_t ∈ 𝒢\*.**
- Bei k = 1 und g = 0 ist m = 3n − 1. Das Bild Π von 𝔾 hat in K³ ⊗ 𝒢\* die Kodimension ρ_H ≥ 1. Es sei ρ_H = 1, also 𝔾 injektiv und Π = ker π mit π ∈ K³\* ⊗ 𝒢, gelesen als π̂: K³ → 𝒢. Dann ist K(ℓ) ≅ π̂(ℓ)^⊥ ⊆ 𝒢\*, Dimension n − 1 (oder n, wo π̂(ℓ) = 0 ist).
- Für jedes η ∈ 𝒢\* mit η ⊥ im π̂ ist X_η(ℓ) = 𝔾⁻¹(ℓ ⊗ η) ein **linearer Schnitt**. Es gibt mindestens n − 3 = d + e davon: mindestens einen bei E₁₁, mindestens zwei bei 14.7 und 14.8.
- Für einen solchen Schnitt ist G ∘ X_η = η(G) · id für jeden Transporter G. X_η ist also injektiv, und ein Transporter mit η(G) = 1 ist eine Retraktion von X_η.
- Ist π̂ injektiv, so ist die Kerngarbe 𝒪(−2)^{d+e} ⊕ Ω¹(−1): d + e lineare Schnitte und drei quadratische mit einer Relation. Die quadratischen sind ρ_u(ℓ) = 𝔾⁻¹(ℓ ⊗ η_u(ℓ)), wobei η_u(ℓ) linear in ℓ ist und auf im π̂ ≅ K³ die Linearform ℓ × u ist. Die Garbe ist dann nicht frei; die Zählung Σ(δ_i + 1) = m − n aus §3.2 gilt als Aussage über c₁ weiter.

**Nachgerechnet** nur der Fall k = 0: Hopcroft–Kerr 6 hat h\* = 0, n = 2, 𝔾 bijektiv und zwei lineare Schnitte (Grade 1, 1). Ein Verfahren mit k = 1 und h\* = 0 gibt es nicht zum Rechnen.

**Einordnung.** π ist die lineare H-Relation des bewegten Rahmens (ρ_H = 3n − k_H), und Lemma D aus `a10-a12/fable-beweisarchitektur.md` §8 gewinnt aus ihr U₀ ⊆ S ∩ F^Ω. Die Normalform selbst ist also nicht neu. Neu ist nach meinem Lesestand die Lesart als Familie von Rang-eins-Tensoren über allen Punkten und die Zahl d + e der linearen Schnitte.

### 4.2 h\* = 1

**Hergeleitet.** Ist h\* = 1 und 𝔾 bijektiv (m = 3n, also ρ_H = 0; das ist die Lage k_H = 15 bei 15.9 und 15.10), so ist Syz = Kos ⊕ ⟨Y₀⟩. Y₀ gibt auf den Rang-eins-Tensoren ℓ ⊗ ρ mit 𝔾ρ = ℓ ⊗ η den Wert η(Q(ℓ)) mit einer quadratischen Abbildung Q: K³ → 𝒢, und K(ℓ) ≅ Q(ℓ)^⊥. Die Kerngarbe ist der verdrehte Syzygienmodul der n Komponenten von Q. Lineare Schnitte gibt es genau n − dim⟨Bild von Q⟩ viele. Sind die fünf Komponenten von Q unabhängig, so gibt es keinen.

Q ist die „eindeutige primitive Quadrik“ aus `char2-allgemein/chatgpt-m15-theta.md` und `fable-m15-q-merkmal.md` (übernommen, nur die Benennung abgeglichen). Für h\* ≤ 1 ist die Kernfamilie also vollständig durch 𝒢, π und Q beschrieben. Die Farbe φ steckt darin, dass 𝒢, π, Q über K definiert sind und nicht über F₂.

## 5. Der binäre Grenzwert

**Hergeleitet (N7).** D_φ ist eine über F₂(s) definierte Familie von Teilräumen. Für jede binäre Farbe c (s → 0, s → ∞, s → 1) hat sie einen Grenzraum 𝔇_c ⊆ F₂³ ⊗ X: das Bild von D_φ ∩ 𝒪^{3m} modulo der Uniformisierenden, 𝒪 der Bewertungsring an der Stelle. Es gilt:

- dim 𝔇_c = dim D_φ = 2m − k − g, und 𝔇_c ist über F₂ definiert.
- D_c ⊆ D_c^+ ⊆ 𝔇_c ⊆ V₀ mit D_c^+ = D_c + Spann der P_t ⊗ ρ_c(t) für t ∈ Y_c. In der Farbe c tragen alle r Stellen an den sieben binären Punkten: Eine Y_c-Stelle hat ℓ_φ = (w·φ)P, und im Grenzwert bleibt P ⊗ ρ_c(t).
- In erster Ordnung ist 𝔇_c ⊇ D_c + (pr_{c′} + pr_{c″})(V^{(c)}) mit V^{(c)} = {z ∈ V : z_c = 0}. Gleichheit gilt, wenn kein z ≠ 0 in V^{(c)} mit z_{c′} + z_{c″} ∈ D_c existiert, insbesondere bei σ₂ = 0.
- **Der Kernsatz gilt für 𝔇_c**: Für jedes ℓ über dem Abschluss von F₂ ist dim{ρ : ℓ ⊗ ρ ∈ 𝔇_c} ≥ n − k − g − s. (Man sättigt K_φ(ℓ) im Gitter und reduziert.)
- Die Grenzwerte der Transporter bilden einen n-dimensionalen binären Raum 𝒢_c von Abbildungen G mit Gρ_c(t) ∈ ⟨ℓ_c(t)⟩ bzw. ∈ ⟨P_t⟩ für t ∈ Y_c, und 𝔇_c ⊆ {T : (1 ⊗ G)T ∈ S für G ∈ 𝒢_c} mit Kodimension h\*.

Damit hat jedes binäre Verfahren, auch mit θ ≥ 1, drei **binäre** Räume 𝔇₁, 𝔇₂, 𝔇₃ der Dimension 2m − k − g in V₀, jeder mit Kernrang ≥ 2k + d + e und mit n Transportern seiner Farbe. Im straffen Fall sind alle drei gleich V₀. Ich habe diesen Abschnitt nicht nachgerechnet; ein Programm für den Grenzwert höherer Ordnung fehlt.

## 6. Befund an den Sparblöcken: Teilobjekt und Quotient

**Nachgerechnet** (`kern.py`, Teil C). Für jede der drei Ω-Relationen T der vier Sparblöcke: U_T (Spann der rechten Werte), j = dim U_T, f(U_T), der Kernrang des Teilnetzes und des Quotienten, die Ω-Stellen außerhalb von T und der Rang ihrer Klassen modulo V₀ + F₂³ ⊗ U_T.

| Verfahren | \|T\| | j | f(U_T) | k̄ | κ_sub | κ_quot | Breite des Quotienten | Ω-Stellen außerhalb, Klassenrang |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 79er | 9 | 9 | 17 | 0 | 2 | 2 | 7 | 8, 7 |
| 79er | 9 | 9 | 17 | 0 | 2 | 2 | 7 | 8, 7 |
| 79er (codex) | 9 | 9 | 17 | 0 | 2 | 2 | 7 | 8, 7 |
| 79er (codex) | 12 | 14 | 25 | −2 | 2 | 2 | 2 | 5, 0 |
| 79er (codex) | 13 | 13 | 25 | 0 | 3 | 1 | 3 | 4, 3 |
| 84er | 9 | 9 | 17 | 0 | 2 | 2 | 8 | 9, 8 |
| 84er | 9 | 9 | 17 | 0 | 2 | 2 | 8 | 9, 8 |
| 89er | 9 | 9 | 17 | 0 | 2 | 2 | 9 | 10, 9 |
| 89er | 10 | 10 | 19 | 0 | 2 | 2 | 8 | 9, 8 |

Dazu bei den drei anderen Blöcken die dritte Relation mit U_T = X (16, 18, 19 Stellen; κ_sub = 4, Quotient leer).

Was man sieht:

- κ = 4 = κ_sub + κ_quot in jeder Zeile (Gleichheit in N4).
- **Der Träger eines Keims ist ein gesättigtes Teilobjekt der Breite 9 mit Kernrang 2.** Das ist der Kernrang eines Objekts mit Ersparnis eins und d + e = 0, also der Wert der Blöcke mit drittem Körperelement.
- **Der Quotient ist ein optimales Verfahren der Breite m − 9 mit Kernrang 2.** Hopcroft–Kerr 7 hat nur Kernrang 1. Der Quotient der 79er ist also ein anderes optimales Verfahren für ⟨3,2,7⟩.
- Im Quotienten bleiben m − 8 Ω-Produkte, ihr Klassenraum hat aber nur die Dimension m − 9. Eine Stelle hat dort Klasse null, oder zwei haben dieselbe Klasse.

**Hergeleitet (die Zählung).** Ist T eine minimale Relation eines straffen, punktdirekten Verfahrens mit k = 1 in der kleinsten Breite mit Ersparnis und ist j = |T|, so ist U_T gesättigt (f ≥ j + |T| − 1 = 2j − 1 nach der Zählung aus Lemma R3, und f ≤ 2j − 1 nach Lemma S). Außerhalb von T liegen m + 1 − j Ω-Stellen. Der Klassenraum des Quotienten hat die Dimension (m − j) + k̄ + ḡ = m − j bei ḡ = 0. **Der Spann des optimalen Quotienten enthält also ein Ω-Produkt mehr, als eine straffe Basis hat.**

**Lesart.** In dieser Zerlegung ist 16 = 9 + 7: Der Keim braucht neun Spalten, und der Rest lebt in einem optimalen Verfahren der Breite sieben, das ein überzähliges Ω-Produkt und Kernrang 2 trägt. Bei der Relation mit 13 Stellen ist es 13 + 3. Einen Satz „der Rest braucht mindestens 16 − j Spalten“ habe ich daraus nicht gewonnen (§9.2). Die zweite Relation ist im Quotienten keine Relation unter den Ω-Stellen einer straffen Basis, also greifen (G), (L) und (S) dort nicht unmittelbar.

## 7. Die Frage in dieser Sprache

**Übernommen.** m − 8k = h\* + 2g + 3(d + e) bei s = 0, und bei k = 1, m ≤ 15 ist g = 0 (S4).

**Hergeleitet (bedingt).** Unter den Voraussetzungen (a)–(c) aus §3.2 ist bei k = 1, g = 0

  m = 5 + 2(d + e) + Σ δ_i + τ,

also **m ≥ 16 ⇔ Σ_{i=1}^{2+d+e} δ_i + τ ≥ 11 − 2(d + e)**.

| d + e | Erzeuger | nötig für m ≥ 16 | kleinster bekannter Fall |
|---:|---:|---|---|
| 0 | 2 | δ₁ + δ₂ + τ ≥ 11 | über F₂ keiner bekannt; die rationalen 64er hätten δ₁ + δ₂ + τ = 8 |
| 1 | 3 | δ₁ + δ₂ + δ₃ + τ ≥ 9 | keiner bekannt |
| 2 | 4 | δ₁ + … + δ₄ + τ ≥ 7 | 79er: 1 + 2 + 2 + 2 |

Die Zahl 8 für die 64er ist aus m = 13, n = 3 umgerechnet, nicht gemessen. Die sechs Profile mit h\* ≤ 1 aus `opus-vh-ersparnis-eins.md` hätten Σ(δ_i − 1) + τ − a ≤ 2. Für h\* = 0 und 1 sagt §4 genauer, wie die Familie aussieht.

**Einordnung.** Über F₂ kostet ein gespartes Produkt in dieser Sprache Grad: Zwei Familien von Rang-eins-Tensoren müssten zusammen Grad 11 haben (statt 8 über größeren Körpern), oder es braucht vier Familien, von denen höchstens eine linear ist. Warum, sagt die Übersetzung nicht. Der einzige Ort, an dem F₂ in das Netz eingeht, sind die 49 Punkte der Stellen und die Binarität der Werte; eine Gradschranke müsste von dort kommen.

## 8. Die Paarung von Gruppenrelationen mit verdrehten Transportern

**Übernommen** (`opus-vh-ersparnis-eins.md` §§4–6): Für G ∈ 𝒢 und t ∈ Ω ist Gρ_φ(t) = γ_t ℓ_φ(t), und die Paarung einer Gruppenrelation x ∈ Λ mit [u]_×G ist u · Σ_t x_tγ_tN_t. τ = 0 (V1 dort) heißt, dass diese Summe immer verschwindet. Für farbunabhängige G ist das dort gezeigt.

**Hergeleitet (N9).** Es sei G ein beliebiger Transporter und x ∈ Λ.

1. **Fehlervektoren.** Setze e_t = Gρ₂(t) − γ_tℓ₂(t). Dann ist Gρ₁(t) = γ_tℓ₁(t) + s·e_t und Gρ₃(t) = γ_tℓ₃(t) + (1 + s)·e_t. G ist auf t farbunabhängig genau bei e_t = 0.
2. **Gruppen.** Für eine Gruppe (P, c) seien α^c_P = Σ x_tγ_t und E^c_P = Σ x_te_t über die Stellen der Gruppe. G auf die Gruppengleichung angewandt gibt α¹_P·P = s·E¹_P, α²_P·P = E²_P, α³_P·P = (1 + s)·E³_P. Die Fehlersummen jeder Gruppe liegen also auf der Geraden ihres Punktes.
3. **Summe der Fehler.** Aus Σ_t x_t ℓ_φ ⊗ ρ_φ = 0 folgt Σ_t x_tγ_t ℓ_φ ⊗ ℓ_φ = 0. Die Diagonale davon ist Σ_P (α¹_P + s²α²_P)P = 0. Mit 2. ist das s(1 + s)·Σ_t x_te_t = 0, also **Σ_t x_te_t = 0** und Σ_P α^c_P P = 0 für jede Farbe.
4. **Affinität.** Die Relationen unter den sieben Punkten sind die affinen Funktionen. Also α^c_P = a_c(P) + b_c mit Linearformen a_c und Konstanten b_c.
5. **Formel.** Mit Σ_P a(P) P ⊗ P = ι(a) (dem zu a gehörigen diagonalfreien symmetrischen Tensor) wird aus 3.

  **Σ_t x_tγ_tN_t = s⁻¹ (a₁ + s² a₂), und (1 + s)a₁ + s(1 + s)a₂ + s·a₃ = 0.**

Also ist τ = 0 gleichwertig zu **a₁ = s²a₂** (und dann a₃ = (1 + s)²a₂) für alle x und G. Für farbunabhängige G sind alle α^c_P = 0.

**Nachgerechnet** (`kern.py`, Teil D): Schritte 2 bis 5 an 15 Verfahren der Breiten 16 und 17 (Sparblöcke, Zeuge, zehn Spaltungen), 110 Paare (x, G). Die Formel gilt in allen. In allen ist sogar a_c = 0 und α^c_P = 0. Nur ein Verfahren (`3x2x16-r79+R14`) hat Transporter mit e_t ≠ 0 auf Ω, nämlich drei. Beim Zeugen aus `opus-vh-ersparnis-eins/` sitzen die Fehler ganz außerhalb von Ω.

**Vermutet (V1′).** α^c_P = 0 für alle Gruppen, alle x ∈ Λ und alle Transporter. Gleichwertig nach 2.: Die Fehlersumme jeder Gruppe verschwindet. V1′ ist stärker als V1. Die Belege haben dieselbe Grenze wie bei Opus: kein Testverfahren mit k = 1 und θ ≥ 1, und nur drei Transporter mit Fehlern auf dem Träger von Λ.

**Was die Formel leistet.** Sie ersetzt die Tautologie aus `versuche/V-VH-ersparnis-eins.md` Nr. 1 durch eine Bedingung an drei Linearformen. Ein Nullbeweis muss zeigen, dass die Gewichtssummen der Gruppen nicht affin vom Punkt abhängen können. Dafür habe ich kein Argument: Die Gruppengleichungen sind in den Schritten 2 bis 5 schon vollständig benutzt.

## 9. Wo es hängt

### 9.1 Zählen reicht nicht

Kernsatz, Monotonie, Additivität und Lemma S zusammen schließen kein Profil aus. Ich habe geprüft:

- **Spann der Kernfamilie.** Über drei Punkten in allgemeiner Lage sind die ℓ_i ⊗ K(ℓ_i) direkt, also 3κ ≤ dim D_φ. Das ist schwächer als die bekannten Filter (Q0, 3n ≤ m + k + g).
- **Lemma S an einem linearen Schnitt.** Ein binärer linearer Schnitt X vom Rang 3 gibt dim D_φ ∩ (K³ ⊗ im X) ≥ 6 bei j = 3. Die Quotientenrechnung gibt dim D_φ ∩ (K³ ⊗ U) = 2j − 1 + k̄ + ḡ. Also braucht der Quotient der Breite m − 3 ein ḡ ≥ 1 − k̄, und das ist ab Breite 8 nicht ausgeschlossen. Der 79er hat einen solchen Schnitt.
- **Fette Punkte.** Die Zählung Σ (κ_P + 1 über 2) gegen (m + 1 über 2) greift nicht, weil der Entartungsort nach N2 nicht endlich ist.
- **Geradenbüschel.** Auf einer Fano-Geraden hat das eingeschränkte Büschel eine Kronecker-Form. Jede Ω-Stelle der Geraden ist ein Kernschnitt vom Grad 1 des Büschels, und die Sprünge an den drei binären Punkten sind durch den regulären Teil beschränkt. Die Summe über die sieben Geraden gibt nur m + 3 ≥ 7 − Σ z_L.

### 9.2 Der Schluss 9 + 7

Nötig wäre: „Ein optimales binäres Verfahren, dessen Spann ein überzähliges Ω-Produkt enthält und das aus einem Verfahren mit Ersparnis eins durch einen gesättigten Träger der Dimension j entsteht, hat mindestens die Breite 16 − j.“ Im Quotienten hat die zweite Relation eine Stelle mit Klasse null oder zwei mit gleicher Klasse. Sie ist dort eine Gruppenrelation mit Defekt an höchstens zwei Gruppen. Für solche Relationen fehlt mir die Entsprechung von (L), und die Aufzählung wäre wieder die der Paare aus `opus-sechzehner-keimpaare.md`, nur anders geordnet.

### 9.3 Die Klasse θ ≥ 1

- D_φ hängt von φ ab; binär sind nur der gemeinsame Teil E^Y aus N3 und die drei Grenzräume aus N7.
- N3 gibt in den Profilen mit d = 1 an jedem Punkt ein ρ mit Y-getragener Relation. E^Y ist der Raum der affinen Familien ζ(P) + ζ₀ in den sieben Räumen der Y-Pfade (Lemma H) zusammen mit den Paaren. Eine Schranke habe ich daraus nicht gewonnen.
- Im binären Grenzwert sieht jede Farbe nur sieben Punkte. Die Y-Zählung an einem Punkt (Y-Stellen der Klasse c₀ liegen in {(a, b) ∈ 𝒦_{c′}(P) × 𝒦_{c″}(P) : a + b ∈ 𝒦_{c₀}(P)}) gibt keine Schranke, solange die drei Farbräume zusammenfallen dürfen.

### 9.4 λ = 0 und τ = 0

- λ: Eine Gruppenrelation in 𝕄^⊥ wäre ein binäres N(x), das für jede Farbe in D_φ liegt. Der Raum dieser binären N enthält E^Y und ist um höchstens θ + σ₃ − g − u größer. Mehr habe ich nicht.
- τ: §8. Offen bleibt a₁ = s²a₂.

### 9.5 Die neuen Werkzeuge des Auftrags

Gelesen habe ich `chatgpt-14-3-acht.md` ganz, `chatgpt-m15-k0-zwei.md` §§0–2 und von `opus-gegenlesung-dot-143.md`, `fable-m15-q-merkmal.md` und `opus-14-8-kopplung.md` nur die Tafeln und Eingänge. **Die übrigen Teile habe ich nicht gelesen.**

- **Sätze A und B** sind Aussagen über die Hüllen R ⊗ R ⊗ M_{R,c} eines festen Kopplungsmodells ℰ: X → A ⊗ M. Sie sind in a = dim M parametrisiert, brauchen aber den vollen Normalenspann und das Budget Σ dim M_{R,c} ≤ 6a. Beides kommt aus der Profilanalyse. Ich habe keinen Weg gefunden, ℰ und das Budget ohne Profil zu gewinnen. Die Rolle von S ⊗ M bei Dot ist dieselbe wie die von S ⊗ 𝒢\* in §4.
- **Das Ein-Normalen-Lemma** benutzt bei k_H = 15 genau die Zerlegung Syz = Kos ⊕ ⟨Q⟩ aus §4.2 und die Primitivität von Q. Es ist eine Aussage über eine nicht verschwindende Bewegung W_G(v) eines Transporters, also über die φ-Abhängigkeit von 𝒢. Im Netz wäre das die Aussage, dass die Kerngarbe über der Farbgeraden nicht in einer Richtung allein variiert. Übertragen habe ich es nicht.
- **Lemma P, Satz Z, Kopplung über U_r**: U_r ist der Raum aus N3. Über die Benennung hinaus habe ich nichts verbunden.

## 10. Lean

**Einfach** (lineare Algebra über einem Körper an einem gewöhnlichen Verfahren, einige hundert Zeilen je Punkt):
- N1: zwei Bedingungen je Transporter an festem ℓ, dann Dimensionszählung. Braucht Syz, Kos und h\* als Dimensionen; die Räume gibt es abstrakt in `erkundung/char2-allgemein/lean/` (Pakete zu E₁₁ und m = 19, nur Namen gelesen).
- N2 ohne die Hilbert–Burch-Folgerung: alternierende 3×3-Matrizen.
- N4: Monotonie, Additivität, Submodularität; f(U) = 2j − k + k̄ ist Lemma S als Gleichung (`paket-k5-k7/K5Restrict.lean` hat die Ungleichung).
- N9: endliche Algebra mit sieben Punkten; die Identität Σ_P a(P)P ⊗ P = ι(a) per `decide`.

**Schwer:**
- N5: erste Chern-Klassen oder Hilbert-Polynome von Garben auf der Ebene gibt es in Mathlib nicht in brauchbarer Form. Man müsste über Hilbert-Funktionen in jedem Grad zählen, und die Voraussetzungen (a)–(c) sind selbst offen.
- N2, Hilbert–Burch-Folgerung, und N7 (Grenzwert über einem Bewertungsring).

**Für den F₂-Eintrag ändert der Bericht nichts.** Er ersetzt keine Fallanalyse. Die Schätzung aus `lean-machbarkeit/opus-f2-lean-plan-zwei.md` bleibt, wie sie ist.

## 11. Programme

Ordner `fable-sechzehner-eins/`, Python 3, nur Standardbibliothek. `sh run.sh` ruft `kern.py` und `gegenproben.py` auf, vergleicht mit `referenz.txt` und endet mit Rückgabecode 0, auch mit `PYTHONSAFEPATH=1` und aus einem fremden Arbeitsordner (beides probiert). Ein Lauf dauert unter einer Sekunde.

| Datei | Inhalt |
|---|---|
| `gfk.py` | lineare Algebra über GF(2¹⁶) (Modul wie in `opus-vh-ersparnis-eins/gf.py`, Primitivität beim Laden geprüft) und über F₂ |
| `verfahren.py` | Laden, Brent, Unabhängigkeit, Spaltungen, alle Rahmenzahlen an der Farbe (1, s), das Netz |
| `kern.py` | Teil A: N1, N2, N3 an 33 Verfahren. Teil B: N5 an den acht straffen. Teil C: §6. Teil D: N9 |
| `gegenproben.py` | sieben Gegenproben: gekipptes Bit, um eins verschärfte Schranke, Zufallsraum statt D_φ, Zufallsraum statt Syz, Gradidentität mit h\* + 1 und ohne τ, zufälliger Teilraum statt Relationsträger, binäre statt generischer Farbe |

Grenzen: Ränge über GF(2¹⁶) an einem festen s und wenigen Zufallspunkten; ein unglücklicher Punkt könnte einen Kern zu groß zeigen, nicht zu klein. Teil B rechnet nur straffe Verfahren und nur bis Grad 5. Für Verfahren mit θ ≥ 1 habe ich den Kernmodul nicht gerechnet. Kein Testverfahren hat k = 1 und θ ≥ 1.

## 12. Gelesen, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md`, der Auftrag, die Liste von `versuche/` und daraus `V-SZ-sechzehner-satz.md`, `V-SS-sechzehner-schlupf.md`, `V-VH-ersparnis-eins.md`. Ganz: `moonshots/claude/fable-sechzehner-satz.md`, `opus-sechzehner-schlupf.md`, `opus-sechzehner-theta-karte.md`, `opus-vh-ersparnis-eins.md`, `fable-ersparnis-und-steigung.md`, `a10-a12/fable-beweisarchitektur.md`, `char2-allgemein/chatgpt-14-3-acht.md`. In Teilen: wie in §9.5, dazu `stand.yml` (die Einträge zu f2-sechzehner-\*, f2-14-7, f2-14-8, f2-m15-\*, f2-steigung-44-9) und die Programme `fable-sechzehner-satz/gf2.py`, `relation.py`, `opus-vh-ersparnis-eins/gf.py`, `rahmen.py`. **Nicht gelesen:** `opus-sechzehner-keimpaare.md`, `opus-sechzehner-defekt.md`, `chatgpt-sechzehner-defekt-m15.md`; die straffe Seite kenne ich nur über `stand.yml`. Von `PROTOKOLL.md` nur die Überschriften; `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` nicht (der Auftrag liegt außerhalb der Stufen).

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Der Abgleich mit dem Bestand ist nur eine Textsuche (nach Kernbündel, generischem Kern, Entartungsort, Hilbert–Burch; ein Treffer in `gemini-kanal-obstruktion-b11.md` zu einem 2×3-Fall). Wo ich „neu nach meinem Lesestand“ schreibe, ist das keine Aussage über den ganzen Bestand. Der Kernsatz kann im bewegten Rahmen unter anderem Namen stehen.

**Verbrauch.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Alle Rechenblöcke unter einer Minute.

**Gescheiterte Wege.** `versuche/V-SE-sechzehner-eins.md`.
