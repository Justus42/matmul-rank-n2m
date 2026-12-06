Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu `chatgpt-c16-char2-abschluss.md` (Claude Code)

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`. Arbeitsstand: `main` bei `c806e4195eb238e528e020254f79e0072fdd5d77` (Merge von PR #558). Gelesen wurden nur die Dateien der Leseliste, in den dort genannten Abschnitten; der Gegenstand vollständig. Bericht 16 liegt auf `main` nicht unter `paket-16/`. Er wurde deshalb vom Zweig `claude/auftrag-lean-c16-22b6od` gelesen (Commit `cc9e6555e1d7b3a48a0c1996587a5dd2b51e6a68`). Blob-SHAs (`git rev-parse <commit>:<pfad>`):

| Kürzel | Pfad | Blob-SHA |
|---|---|---|
| Gegenstand | `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` | `c4bf348d72eb7cdf107ef88bcfe11b4bb40ed7a2` |
| C16 | `erkundung/char2-allgemein/chatgpt-c16.md` (§0, §1, §4) | `200cdd6789bb3167bf2468e53c2b48fbf2b9b2c7` |
| V | `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` (§0, §2, §3, §4) | `e26f6549f32eb41d78549416ebc3f54e8b08a979` |
| G | `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` (§0, §2, §3) | `32570bc384d786af219328bb3ec82314d7c5fb7b` |
| L16 | `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` | `21ffb2c853ec0f63f8b63ac1ecd51d777a3050c5` |

**übernommen (Quelle)** — Die Blob-SHAs von C16, V, G und L16 stimmen mit der Quellentabelle des Gegenstands überein. Ich lese also dieselben Fassungen wie der Verfasser.

**offen** — Offenlegung: CLAUDE.md Punkt 1 verlangt sonst zuerst `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Der Auftrag beschränkt die Lesung auf die Leseliste. Diese Dateien habe ich darum nicht geöffnet, ebenso keine `.lean`-Datei. Alle Aussagen über Lean-Sätze beruhen nur auf L16. Aus dem Projektgedächtnis wurden mir keine Prüfurteile oder Zwischenstände eingeblendet. Keine Subagenten, keine Fremdmodelle.

**übernommen (Quelle)** — Bezeichnungen wie im Gegenstand: (A1)–(A30), K35a (lineare Auswertung auf J injektiv), K35b (quadratische Auswertung auf H injektiv), kubische Unabhängigkeit auf W, (A3) (c-Paar-Injektivität modulo K′).

## Ergebnis in Kürze

| Kontrollpunkt | Urteil | Kern |
|---|---|---|
| 1. §0, η, (A5)–(A8), q_Y | **trägt** | Alles nachgerechnet. η = 0, L = 18 und die Kappen (A8) stimmen, werden für den Schluss aber nicht gebraucht. Von q_Y = 1 wird nur q_Y ≤ 1 benutzt. |
| 2. §1.1, w = 0 | **trägt** | Determinante, Bruchkörperrang, Grad von q, (A9), W = w₀P₁ und (A10) nachgerechnet. Die Skalarenweiterung ist in §1.1 unnötig. Eingang „kubische Unabhängigkeit auf W“ ist übernommen. |
| 3. §1.2 | **trägt** | Ganzzahlige Abrechnung und (A11) nachgerechnet. |
| 4. §1.3, Normalformlemma | **trägt mit Korrektur** | Beide Minoren unabhängig nachgerechnet (= 1 mod 2), ebenso die Basiswechsel in Charakteristik 2. Korrektur: Die Begründung der Skalarenweiterung („Primitivität gilt dort durch §1.1 über diesem Körper“) setzt K35a/K35b für Vektoren über F̄ voraus und belegt das nicht. Ersatz siehe §4.4. Vollständige Probe über GF(2) und Stichproben über GF(4)/GF(8): Koeffizientenspann stets 6. |
| 5. §2.1, §2.2 | **trägt** | (A17)–(A21) nachgerechnet, ebenso das Kongruenzlemma (dazu ein kürzerer Weg). |
| 6. §2.3, §2.4 | **trägt** | (A22)–(A30) nachgerechnet. Nirgends wird stillschweigend vorausgesetzt, dass Fehler auf Y in K′ liegen. |
| 7. §3, Lean-Liste | **trägt mit Korrektur** | Schritt 2 und die Kappen (A8) sind entbehrlich. `sq_minors_independent` gilt nur für die Koordinatenrichtungen. Schritt 4 muss rein matriziell formuliert werden. **offen:** Ob die kubische Unabhängigkeit in Lean für W = V₀ vorliegt oder nur für I; bei w = 0 ist I = 0. |

**hergeleitet (Prosa)** — Kein Kontrollpunkt trägt nicht. Ich habe keinen Rechenfehler und keinen falschen Schluss gefunden. Die beiden Korrekturen betreffen eine Begründung (Skalarenweiterung) und die Anschlussliste für Lean, nicht eine Aussage.

## 1. Kontrollpunkt 1 — §0

### 1.1 η = 0 und L ≥ 18

**hergeleitet (Prosa)** — Die drei Tabellenzweige sind (R, ν) = (0, 0), (0, 1), (1, 0). Bei R = 0 sind beide Koordinatenränge auf E null, weil R sie dominiert. Also gilt EE = u₁(E) + u₂(E) = 0. Bei R = 1 ist ν = 0. Dann haben nach `Y_zero_of_good` beide Koordinatenfehler auf H keinen Y-Anteil. Da u_i(x) = −u_B(j_i(x)) ∈ K′, folgt EE ⊆ K′ ∩ F^Ω = U. In beiden Fällen ist EE|_Ω ⊆ K′. Ferner ist Z_H ⊆ Z, denn c₁x + c₂y = Θ(−a₁x − a₂y, x, y) (G §0). Wegen Z ∩ K′ = 0 ist η = 0. (A4) mit N = 4, h* = 0, B = 3, s = 3 gibt 24 ≤ L + 6, also L ≥ 18, und mit `c16_HP2_le` bei w = 0 L = 18. Das trägt.

**hergeleitet (Prosa)** — Bemerkung: Dieser Schritt ist für den Ausschluss entbehrlich. Nach (A10) ist dim D_H = 3n − L = 21 − L für jedes L, nicht nur für L = 18. In §1.2 folgt bei R = 0: 24 ≤ L + q_Y + δ ≤ L + 1 + (21 − L) = 22. Bei R = 1: 24 ≤ L + 3 + δ, also δ ≥ 21 − L = dim D_H, also D_* = D_H. Beides ist unabhängig von L. In §2 gilt (A19) ebenfalls für jedes L (Anhang A des Gegenstands prüft L = 18 bis 21; die Rechnung ist linear in L). (A4) und η werden für den Schluss nicht gebraucht. Das ist für die Lean-Liste wichtig (§7, Schritt 2).

### 1.2 Der vollständige Dreieckszeuge (A5)–(A8)

**hergeleitet (Prosa)** — (A5): Auf E gilt π(x)|_Ω = −b₀x. Aus der Definition von u_l folgt π(a_l x)|_Ω = u_l(x)|_Ω − b_l x für l = 1, 2, für l = 0 mit u₀ = 0. Einsetzen ergibt Σ a_i π(j_i)|_Ω = Σ a_i f_i − Σ_{i,l} a_i b_l M_{il}. Zusammen mit Θ(j) = Σ_{i,l} b_i M_{il} a_l ergibt das −Θ((M + Mᵀ)a). Symbolisch bestätigt (Skript K1, Restterm 0). Die Gleichung gilt für jede 3×3-Matrix mit Einträgen in E und in jeder Charakteristik, wie L16 zu `triangle_coupling` berichtet. Θ(j_∇) ist auf Y null, denn dort ist b_i = a_i b₀ und Θ(j_∇) = 2b₀·aᵀMa = 0 (K1). Das gilt in jeder Charakteristik, weil schon aᵀMa = 0 ist.

**hergeleitet (Prosa)** — (A6): Die Abbildung x ↦ (f₀, f₁, f₂, u_B(Ma)|_Y) hat Bild in (EE|_Ω)³ × u_B(J³₀)|_Y. Ihr Rang ist also höchstens 3 dim(EE|_Ω) + q_Y. Mit dim K₂(E) ≥ 6N − L (Rang-Nullität der Auswertung E⁶ → EP₂ ⊆ HP₂) folgt (A6). Für x ∈ 𝒟 ist u_B(j) ∈ K′ auf Ω getragen (G §0: u_B(J³₀) ⊆ K′). Mit (A5) und dem Verschwinden beider Seiten auf Y folgt u_B(j) = −Θ(j_∇) ∈ Z ∩ K′ = 0. Θ ist auf J³₀ injektiv, also j_∇ = 0. Das trägt.

**hergeleitet (Prosa)** — Schritt y = 0: In Charakteristik 2 hat M + Mᵀ die Diagonale null. Die drei Zeilen von (M + Mᵀ)a = 0 lauten x₀₁a₁ + x₀₂a₂ = 0, x₀₁ + a₂y = 0, x₀₂ + a₁y = 0 mit y = x₁₂. Also ist x₀₁ = a₂y, x₀₂ = a₁y, und beide liegen in E (es sind Einträge von x). Wegen a₂y ∈ H liegt a₁a₂y in J, und ψ_J ist dort definiert. Die Liftformel an a₂y und an a₁y ergibt wegen ψ(a_i y) = 0
ψ_J(a₁a₂y) = u₁(a₂y)|_Ω − c₁a₂y = u₂(a₁y)|_Ω − c₂a₁y.
Mit f₀ = (u₁(a₂y) + u₂(a₁y))|_Ω = 0 und 2 = 0 folgt c₁(a₂y) + c₂(a₁y) = 0 ∈ K′. Nach (A3), angewandt auf das Paar (a₂y, a₁y) ∈ H², ist a₂y = a₁y = 0. K35a auf y ∈ J gibt y = 0. Das trägt.

**hergeleitet (Prosa)** — Kappen (A8): D_E ≤ 2N, denn e₀ ist durch e₁, e₂ bestimmt. Kappe 2v + B: Die Bedingung e₁, e₂ ∈ W kostet zwei Quotientenabbildungen nach H/W, zusammen höchstens 2v. Danach gilt a₁e₁, a₂e₂ ∈ H. Bei Diagonalgestalt ist f₁ = u₁(e₁)|_Ω und f₂ = u₂(e₂)|_Ω, beide null auf 𝒟. Die Liftformel gibt ψ(a₁e₁) + ψ(a₂e₂) = −c₁e₁ − c₂e₂ ∈ ℬ, injektiv nach (A3), und e₀ ist dann null. Kappe h* + v + B: ker Δ = {(a₂k, −a₁k, k) : k ∈ W}, nachgerechnet aus −f + a₂k = 0, −g − a₁k = 0 und f, g ∈ H ⇒ k ∈ W. Die Klasse k + W ist linear und eindeutig. Nach k = 0 ist a₁e₁ = −f ∈ H und a₂e₂ = −g ∈ H. min(0 + 4 + 3, 8 + 3, 8) = 7. Das trägt.

**hergeleitet (Prosa)** — Bemerkung: Die Kappen (A8) gehen in keinen Ausschluss ein. In §1.2 entscheidet δ ≤ dim D_H = 3, in §2.2 δ ≤ dim D_H ≤ 24 − L. Benötigt ist von §0.1 nur die Einbettung 𝒟 ↪ D_E ⊆ D_H samt (A6).

### 1.3 q_Y (§0.2)

**hergeleitet (Prosa)** — ν = 0: J³₀ = Δ(H³) wegen h* = 0, und C16 (6) gilt (K1, Restterm 0). Jeder Summand ist auf Y null, weil nach `Y_zero_of_good` beide Koordinatenfehler auf H keinen Y-Anteil haben. Also q_Y = 0. Kürzer: In beiden ν = 0-Zweigen ist u = 2, q = 1, also ℓ = 1 + q − u = 0 und q_Y ≤ ℓ = 0 (`qY_le_ell`, L16).

**hergeleitet (Prosa)** — ν = 1: u = q = 1, ℓ = 1, q_Y ≤ 1. Die Darstellung u_λ(h) = −u_B(−a_λh, λ₁h, λ₂h) ist richtig (K1, Restterm 0). Das Tripel liegt für h ∈ H_λ in J³₀. Also ist q_Y ≥ ν = 1 und insgesamt q_Y = 1. Das trägt. Bemerkung: Die untere Schranke q_Y ≥ 1 wird nirgends benutzt. §1.2 (R = 0, ν = 1) und §2.1 brauchen nur q_Y ≤ 1.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 1: **trägt.**

## 2. Kontrollpunkt 2 — §1.1, w = 0

**hergeleitet (Prosa)** — dim WP₁ ∈ {6, 7}: Die Wachstumsschranke (V §0 (2)) gibt ≥ 6. WP₁ ⊆ H, weil W = V₀, gibt ≤ 7.

**hergeleitet (Prosa)** — Drei Syzygien: Schreibe die Syzygien als Spalten einer 3×3-Matrix L(X) über F[X₀, X₁, X₂], Zeilen nach der W-Basis. An jeder Koordinate t gilt w(t)ᵀL(a(t)) = 0. Mit der Adjunkte folgt det L(a(t))·w_j(t) = 0 für alle j, also det L(a)·w_j = 0. Die kubische Unabhängigkeit auf einem w_j ≠ 0 gibt det L = 0. Dieser Eingang ist übernommen (V §3.2 mit (10) der Vorarbeit, nicht in meiner Leseliste). Für Lean siehe §7, Schritt 3.

**hergeleitet (Prosa)** — Bruchkörperrang zwei: Bei Rang ≤ 1 sind alle Spalten L_a = r_a p mit primitivem homogenem p. r_a ist polynomial: Ist r_a = g/h gekürzt mit h nicht konstant, so teilt h alle Komponenten von g·p, also p, gegen die Primitivität (F[X] faktoriell). Grad p ∈ {0, 1}. Bei Grad 1 sind die r_a konstant, die Spalten also F-proportional. Bei Grad 0 gilt r_a(a)·(Σ p_j w_j) = 0 mit 0 ≠ Σ p_j w_j ∈ W ⊆ J und r_a ≠ 0 linear, gegen K35a. Das braucht nur zwei F-unabhängige Spalten.

**hergeleitet (Prosa)** — Grad von q: Alle Spalten liegen im zweidimensionalen F(X)-Spann von L₁, L₂. Ihr gemeinsamer linker Kern ist die Gerade durch L₁ × L₂, also ist jedes Kreuzprodukt ein polynomiales Vielfaches des primitiven q. Ist L₃ = αL₁ + βL₂ über F(X), so gilt L₃ × L₂ = α(L₁ × L₂) und L₁ × L₃ = β(L₁ × L₂). Bei Grad q = 2 sind alle Faktoren konstant, also α, β ∈ F, gegen die F-Unabhängigkeit. Das trägt.

**hergeleitet (Prosa)** — (A9): Ist das Kreuzprodukt an a(t) nicht null, so ist der linke Kern dort eindimensional und w(t) ein Vielfaches von F₀q. Sonst verschwinden alle F₀(a(t))q_i(a(t)). In beiden Fällen gilt F₀(a)[q_i(a)w_j − q_j(a)w_i] = 0. Die Fälle Grad q = 0 (K35b auf W ⊆ H) und Grad q = 1 (K35a auf WP₁ ⊆ J) tragen. Unabhängigkeit der q_i: Aus Σα_i q_i = 0 folgt q_j(a)·Σα_i w_i = Σα_i q_i(a)w_j = 0, gegen K35a.

**hergeleitet (Prosa)** — Folgerung W = w₀P₁: Die Relationen besagen w ∧ q(a) = 0 in Λ²F³ ⊗ V. Setze q = QX mit invertierbarem Q und w = Qw′. Dann ist w ∧ q(a) = (Λ²Q)(w′ ∧ X(a)), und Λ²Q ist invertierbar. Also w′ ∧ X(a) = 0, das heißt w′₁ = a₁w′₀ und w′₂ = a₂w′₀. Damit ist W = w′₀P₁ und a_i w′₀ ∈ W, also 0 ≠ w′₀ ∈ I, gegen w = 0. Das trägt.

**hergeleitet (Prosa)** — Zwei Syzygien: Bruchkörperrang 2 wie oben. Primitivität: Ein nichtkonstanter Faktor F₀ führt auf Grad q ≤ 1 und dieselben Widersprüche. Diese beiden Fälle brauchen nur zwei Syzygien. Unabhängigkeit der drei Quadriken: (A9) mit konstantem F₀ ≠ 0 und K35b. Die d_i^a spannen W genau dann, wenn rk[M₁|M₂] = 3 ist. Andernfalls gibt es κ ≠ 0 mit κᵀM_a = 0, also einen konstanten linken Kern. Der ist mit Primitivität und unabhängigen Komponenten unvereinbar. Das trägt.

**hergeleitet (Prosa)** — (A10): H = WP₁ gibt H + a₁²H + a₂²H = span{X_i²X_k·W}. Das sind alle kubischen Monome bis auf X₀X₁X₂. Die Syzygie Σ_i X_i d_i^a = 0, multipliziert mit X_jX_l ({i, j, l} = {0, 1, 2}), gibt X₀X₁X₂ d_i^a + X_j²X_l d_j^a + X_jX_l² d_l^a = 0. Die letzten beiden Terme liegen im Diagonalbild. Weil die d_i^a W aufspannen, liegt auch X₀X₁X₂W darin. HP₂ = WP₃, also ist die Diagonalabbildung H³ → HP₂ surjektiv und dim D_H = 21 − L. Probe im Polynommodell (w_j ↦ q_j, Skript K2): In allen Fällen mit den Voraussetzungen von §1.3 ist dim H = 7, dim HP₂ = 18, das Diagonalbild 18-dimensional und dim D_H = 3.

**hergeleitet (Prosa)** — Skalarenweiterung in §1.1: Sie wird nicht gebraucht. Alle Schritte laufen über F, denn F[X₀, X₁, X₂] ist faktoriell. Die Aussage des Gegenstands, die Injektivitäten blieben bei Erweiterung erhalten, ist richtig, aber dort nicht begründet. Begründung in §4.4.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 2: **trägt**, unter dem übernommenen Eingang „kubische Unabhängigkeit auf W“.

## 3. Kontrollpunkt 3 — §1.2

**hergeleitet (Prosa)** — δ = dim D_* ≤ dim D_E ≤ dim D_H = 3. R = 0: EE = 0, (A6) gibt 24 ≤ 18 + q_Y + 3 mit q_Y ≤ 1. Das ist unmöglich, für ν = 0 wie für ν = 1. R = 1: ν = 0, q_Y = 0 und dim EE = 1 (`c16_B3_branch_any`). Wegen EE ⊆ U ist dim EE|_Ω = 1, und 24 ≤ 18 + 3 + δ gibt δ ≥ 3. Damit ist D_* = D_E = D_H ⊆ E³ und dim E = N = 4. Anhang A des Gegenstands gibt dieselben Zahlen (Ausführung unten, Rohausgabe identisch mit dem Gegenstand). Nach §1.1 gilt alles auch ohne L = 18.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 3: **trägt.**

## 4. Kontrollpunkt 4 — §1.3, Normalformlemma

### 4.1 Konstruktion (A12)

**hergeleitet (Prosa)** — Mit d_i^a = Spalte i von M_a und Q_a = r^a_0X₁X₂ + r^a_1X₀X₂ + r^a_2X₀X₁ ist der X₀X₁X₂-Koeffizient von ΣQ_aL_a gleich M₁r¹ + M₂r² = 0. Jedes übrige Monom ist X_m²X_k mit k ≠ m, kein Kubus. Gruppiert man nach dem Quadrat, erhält man genau (A12). Die Auswertung gibt Σ a_m² ℋ_m(r)(a) = 0 mit ℋ_m(r)(a) ∈ WP₁ = H, also ein Tripel in D_H. Der Kern der Auswertung W ⊗ P₁ → H ist span(L₁, L₂), Dimension 9 − 7. Skript K3 berechnet die ℋ_m durch echte Polynommultiplikation, nicht über die Indexformel des Anhangs A. Es prüft dabei, dass kein X₀X₁X₂ und kein Kubus auftritt.

### 4.2 Basiswechsel in Charakteristik 2

**hergeleitet (Prosa)** — W-Basiswechsel: M_a ↦ PM_a. Syzygienwechsel: Die Menge der Paare (Q₁, Q₂) mit verschwindendem X₀X₁X₂-Koeffizienten transformiert linear mit. Variablenwechsel: M_a ↦ M_aT⁻¹. In neuen Variablen X′ = TX liefert die Konstruktion Relationen Σ X′_m² C′_m = 0. Wegen X′_m² = Σ_k T_mk² X_k² (Frobenius) ist das die alte Diagonalrelation mit e_k = Σ_m T_mk² C′_m. Die Matrix (T_mk²) hat Determinante det(T)² ≠ 0. Die Komponenten transformieren also mit einer invertierbaren konstanten Matrix, und der Koeffizientenspann bleibt gleich. Dass X′₀ nicht mehr zu 1 ausgewertet wird, schadet nicht: Die Relation ist eine Polynomidentität in W ⊗ F[X], erst danach wird ausgewertet. Das Bild der Auswertung W ⊗ P₁ → H und der Kern span(L₁, L₂) hängen nicht von der Basis von P₁ ab. Im regulären Fall erhält der gleichzeitige Wechsel P = T = S die Normierung M₁ = Id und konjugiert M₂. Das trägt.

### 4.3 Regulärer und singulärer Büschel

**hergeleitet (Prosa)** — Regulär: Über F̄ hat ein nicht zyklisches T₀ das Minimalpolynom (x − λ), (x − λ)(x − μ) mit λ ≠ μ oder (x − λ)². Im zweiten Fall ist T₀ diagonalisierbar mit Eigenwerten (λ, λ, μ), und X × T₀X = ((μ − λ)X₁X₂, (λ − μ)X₀X₂, 0) ist durch X₂ teilbar. Im dritten ist N₀ = T₀ − λ ≠ 0 mit N₀² = 0, also rk N₀ = 1, und X × T₀X = ℓ(X)(X × e). Die Liste ist vollständig. Zyklisch ⇒ Begleitmatrix (A13), in jeder Charakteristik. K3 bestätigt die fünf Formen (A14) wörtlich. Der 7×7-Minor auf den Zeilen (0,1,2,3,4,7,8) ist in F₂[α, β, γ] gleich 1. Ein zweiter, ebenfalls identisch 1, liegt auf (0,2,3,4,5,7,8). Für alle (α, β, γ) in GF(2)³, GF(4)³ und GF(8)³ ist der Rang 7. Der Spann aller ℋ_m(r) hat modulo span(L₁, L₂) sogar Dimension 6, nicht nur 5.

**hergeleitet (Prosa)** — Singulär: Ein Büschelglied vom Rang 2 existiert, sonst wäre rk[M₁|M₂] ≤ 2. Die Determinantenkoeffizienten hat K3 symbolisch nachgerechnet: x²y: d₀; xy²: d₀ tr B₀ − cᵀb; y³: d₀ det B₀ − cᵀ adj(B₀) b. Mit adj(B₀) = tr(B₀)Id − B₀ folgt cᵀB₀b = 0. c ≠ 0, sonst wäre die dritte Zeile beider Matrizen null. b ≠ 0: Der Wechsel diag(G, p) links, diag(G⁻¹, q) rechts erhält M₁ = diag(1,1,0) und bringt b auf e₀. Wegen cᵀb = 0 wird dann cᵀ = (0, 1). cᵀB₀b = (B₀)₁₀ = 0 macht B₀ obere Dreiecksmatrix. K3 bestätigt L₁ × L₂ = (X₁², −X₀X₁, −X₁(…)), also durch X₁ teilbar. b = 0: gemeinsame Nullspalte, binäre Syzygien. Drei unabhängige binäre Quadriken bilden eine Basis, ein W-Wechsel bringt q auf (X₁², X₀X₁, X₀²). Die binär-linearen Syzygien bilden einen zweidimensionalen Raum (Abbildung F⁶ → kubische Binärmonome surjektiv). In Charakteristik 2 sind (X₀, X₁, 0) und (0, X₀, X₁) Syzygien (K3: q·L = 0). (A16) bestätigt K3 wörtlich, der 8×8-Minor ist 1 mod 2. Das trägt.

### 4.4 Skalarenweiterung: die Korrektur

**hergeleitet (Prosa)** — Der Gegenstand begründet die Voraussetzungen über F̄ so: Primitivität und Komponentenunabhängigkeit „gelten dort durch die in §1.1 über diesem Körper ausgeführte Argumentation“. §1.1 über F̄ zu wiederholen hieße aber, K35a, K35b und die kubische Unabhängigkeit für Vektoren aus J ⊗ F̄ und Formen über F̄ anzuwenden. Das sind keine linearen Aussagen, sie gehen nicht automatisch auf F̄ über. Der Gegenstand behauptet ihren Erhalt in §1.1 nur. Zwei tragfähige Wege:

1. **Rein matriziell (empfohlen).** Alle Voraussetzungen von §1.3 sind Eigenschaften der Matrizen M₁, M₂ über F, die bei Körpererweiterung erhalten bleiben. rk[M₁|M₂] = 3 und die Unabhängigkeit der drei Quadriken sind Rangaussagen. Für die Teilerfremdheit gilt: Zwei Formen f, g vom Grad m, n über F haben genau dann einen nichtkonstanten gemeinsamen Faktor, wenn es (A, B) ≠ 0 vom Grad n − 1 bzw. m − 1 mit Af = Bg gibt. Das ist ein lineares Gleichungssystem über F, seine Lösbarkeit ändert sich bei Erweiterung nicht. Mit ggT(q₀, q₁, q₂) = ggT(ggT(q₀, q₁), q₂) folgt die ggT-Invarianz für die drei Komponenten. Ebenso bleiben dim(span(L₁, L₂)) = dim ker(W ⊗ P₁ → H) = 2, D_H ⊗ F̄ = ker der erweiterten Diagonalabbildung und dim E erhalten. Die Folgerung „Koeffizientenspann ≥ 5“ ist eine Rangaussage und gilt dann über F.
2. **Über den Rahmen.** Die Injektivitäten gehen in diesem koordinatenweisen Rahmen tatsächlich über. Ist ℓ über F̄ nicht null mit ℓ(a)x = 0 für ein x ∈ J ⊗ F̄, x ≠ 0, so sei S die Menge der Koordinaten mit ℓ(a(t)) = 0 und P die endliche Menge ihrer a-Punkte in F³. Die Linearformen über F, die auf P verschwinden, bilden einen F-Lösungsraum, dessen F̄-Spann ℓ enthält. Also gibt es ein solches m ≠ 0 über F. Nach K35a ist J ∩ F^S = 0, denn m(a) tötet jeden auf S getragenen Vektor. Damit ist auch (J ⊗ F̄) ∩ F̄^S = (J ∩ F^S) ⊗ F̄ = 0, gegen x. Für Quadriken auf H und Kubiken auf W wörtlich gleich.

**hergeleitet (Prosa)** — Weg 1 kommt ohne den Rahmen aus und ist für Lean der passende (§7, Schritt 4).

### 4.5 Unabhängige Gesamtprobe ohne Normalformen

**hergeleitet (Prosa)** — Skript K2 prüft das Lemma direkt an den Matrizen, ohne Normalform und ohne Variablenwechsel. Für jedes Paar (M₁, M₂) testet es H1 rk[M₁|M₂] = 3, H2 q = L₁ × L₂ ≠ 0, H3 Komponenten von q unabhängig, H4 kein gemeinsamer Linearfaktor. Über einem endlichen Körper ist ein gemeinsamer Faktor vom Grad 1 nach der ggT-Invarianz rational; Grad 2 schließt H3 aus. Dann berechnet K2 (a) den Spann aller ℋ_m(r) modulo span(L₁, L₂) und (b) im Polynommodell w_j ↦ q_j den ganzen Raum D_H samt Koeffizientenspann. Ergebnisse:

- GF(2), alle 2¹⁸ Paare: 177408 erfüllen H1–H4. Alle haben dim H = 7, dim HP₂ = 18, surjektive Diagonale, dim D_H = 3 und Koeffizientenspann 6, nach (a) wie nach (b).
- GF(4) und GF(8), je 20000 Zufallspaare, und je 20000 Zufallspaare mit gemeinsamer Nullspalte (singulärer Büschel, b = 0): dasselbe Bild, ohne Ausnahme.
- Wo H4 verletzt ist, fällt der Spann auf 4 nach (a) bzw. 3 oder 2 nach (b), und dim H ≤ 6. Die Primitivität ist also wirklich nötig.

**offen** — Die Probe über endliche Körper ersetzt keine Herleitung für beliebige Körper der Charakteristik 2. Sie ist eine Kontrolle unabhängig vom Normalformweg. Die Minoridentitäten in K3 gelten in F₂[α, β, γ], also für jeden Körper der Charakteristik 2.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 4: **trägt mit Korrektur.** Die Begründung der Skalarenweiterung ist durch Weg 1 oder 2 aus §4.4 zu ersetzen. Inhaltlich trägt das Lemma: Koeffizientenspann ≥ 5, in allen Proben genau 6.

## 5. Kontrollpunkt 5 — §2.1, §2.2

**hergeleitet (Prosa)** — (A17): R = 0 gibt u₁(E) = u₂(E) = 0 global, also alle f_i = 0. Mit (A5) und Θ(j_∇)|_Y = 0 folgt die globale Zerlegung. Der Y-Summand liegt in i_Y(M_Y) (`brentU_Y_mem`), aber nicht notwendig in K′. Das betont der Gegenstand zu Recht.

**hergeleitet (Prosa)** — Kodimension: x ↦ u_B(Ma)|_Y hat Rang ≤ q_Y ≤ ℓ = 1. Auf dem Kern ist u_B(j) ∈ K′ auf Ω getragen, also j_∇ = 0. Mit f₀ = 0 (alle f_i sind null) folgt y = 0 wie in §0.1. Dieser Kern ist genau 𝒟, und δ ≥ dim K₂(E) − 1 ≥ 23 − L. Das trägt, ohne `theta_grad_E0`.

**hergeleitet (Prosa)** — (A18): 0 ≠ h ∈ I, also hP₁ ⊆ W, und K35a gibt W = hP₁. hP₂ ⊆ H mit dim 6 (K35b), H = hP₂ ⊕ Fh′. Jedes Quartikmonom hat einen Quadratfaktor (K4: 15 von 15). Von h′P₂ fehlen höchstens die drei gemischten Monome (K4). Also dim(H + a₁²H + a₂²H) ≥ L − 3 und dim D_H ≤ 24 − L. (A19) folgt für jedes L ∈ [18, 21].

**hergeleitet (Prosa)** — (A20): Die drei Tripel werten in Charakteristik 2 zu null aus (K4) und sind über die g_i unabhängig. K_sq ⊆ D_H, codim D_* ≤ 1, also dim(K_sq ∩ D_*) ≥ 2.

**hergeleitet (Prosa)** — Kongruenzlemma: Der Schluss des Gegenstands trägt. PAPᵀ bleibt alternierend, Bild in F² × 0, durch Symmetrie verschwindet die letzte Spalte, und der Raum der alternierenden 2×2-Matrizen ist eindimensional. Kürzerer Weg: Eine alternierende 3×3-Matrix ist in Charakteristik 2 die Kreuzproduktmatrix A_v x = v × x zu einem Vektor v ≠ 0, und Bild A_v = v^⊥. Für unabhängige v, w sind v^⊥ ≠ w^⊥ zwei verschiedene Ebenen, ihre Summe ist F³. K4 prüft das vollständig über GF(2), GF(4), GF(8) und GF(16): keine Ausnahme.

**hergeleitet (Prosa)** — (A21): Die Komponenten von Elementen aus D_* liegen nach Konstruktion in E. D_* ist das Bild der Diagonaleinträge von 𝒟 ⊆ K₂(E) ⊆ E⁶. Die Komponenten zweier unabhängiger Tripel spannen Bild A + Bild B = G₂. Also G₂ ⊆ E, und h ∈ T. Das trägt.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 5: **trägt.**

## 6. Kontrollpunkt 6 — §2.3, §2.4

**hergeleitet (Prosa)** — 𝓛: Die Restriktion 𝓛 → M_Y ist surjektiv (M_Y ⊆ K′_Y), ihr Kern ist U, also dim 𝓛 = u + ℓ = 2. Erste Brent-Fehler liegen in K′ mit Y-Teil in M_Y. Koordinaten- und Richtungsfehler sind erste Brent-Fehler auf J³₀-Tripeln (K1). Also liegen alle in 𝓛.

**hergeleitet (Prosa)** — Richtungswechsel: Er erhält H, W, I, E, ψ, 𝓛, U und M_Y. G₂ bleibt erhalten wegen a_λ²h = λ₁²a₁²h + λ₂²a₂²h. (A3) bleibt erhalten, weil (λ, μ) invertierbar ist. Gebraucht wird von „gut“ nur, dass c_λ und c_μ auf Ω keine Nullstelle haben. R = 0 und der Y-Rang ≤ 1 gelten für jede Richtung von selbst: u_λ = λ₁u₁ + λ₂u₂ verschwindet auf E, und alle Y-Bilder liegen in M_Y. „Konstant“ wird nicht gebraucht, jeder Schritt ist F-linear.

**hergeleitet (Prosa)** — (A22): ψ(a_ih) = −c_ih aus der Liftformel an h. An a_ih ∈ H gilt ψ_J(a_i²h) = −2a_ic_ih + u_i(a_ih)|_Ω = u_i(a_ih)|_Ω, wegen ψ(a_i²h) = 0 also null. Die Identität b₀u_i − w_i = c_iψ gilt global (K1), also w_i(a_ih) = b₀e_i + c_i²h. Die Unabhängigkeit von c₁²h, c₂²h folgt über einen 2×2-Minor: (c₁(s)c₂(t) − c₁(t)c₂(s))² ≠ 0 nach Frobenius.

**hergeleitet (Prosa)** — (A23): Sind beide e_i null, so liegen c₁²h, c₂²h ∈ K′ ∩ F^Ω = U, gegen dim U = 1. Also 0 ≠ e_i ∈ 𝓛 ∩ F^Y. Mit U ⊆ 𝓛 und U ∩ F^Y = 0 folgt 𝓛 = U ⊕ Y₀. Das trägt.

**hergeleitet (Prosa)** — (A24): Die b₀y₀-Terme heben sich exakt auf. Gebraucht wird nur w_i(a_ih) ∈ K′. (A25): nachgerechnet (K1, Restterm 0). An a₁h, a₂h ∈ W anwendbar, weil h ∈ I. (A26): Mit u_j(a_i²h) = 0 ergibt sich u₁(a₁a₂h) = a₂e₁ − a₁f₁₂ und u₂(a₁a₂h) = a₁e₂ − a₂f₁₂. Die Ω-Teile sind −a₁f bzw. −a₂f; e_i liegt auf Y. Das trägt.

**hergeleitet (Prosa)** — (A27) und f = 0: Der Schluss trägt, einschließlich des Randfalls B₀ = 0. Dann ist A ≠ 0, der Rest ist leer, und c₁L₀h = 0 gibt mit (A3) L₀h = 0. Bei B₀ ≠ 0 hat A + B₀X² höchstens eine Nullstelle, weil der Frobenius injektiv ist. Dann ist (c₂ − r₀c₁)L₀h = 0 auf ganz V. (A3) mit dem Paar (−r₀L₀h, L₀h) gibt L₀h = 0. K35a auf h ∈ J widerspricht dem, weil L₀ ≠ 0 ist.

**hergeleitet (Prosa)** — (A28)–(A30): Auf hP₂ verschwinden die Ω-Teile beider erster Fehler auf allen sechs Monomen. Die Liste des Gegenstands ist vollständig. ψ(a₁a₂h) = −(a₁c₂ + a₂c₁)h + f mit f = 0. Unabhängigkeit über (A3) und K35a. w_λ|_Ω = −c_λψ auf hP₂, also hat die Ω-Projektion Rang 3. Andererseits liegt w_λ(hP₂) in K′. Der Kern der Y-Restriktion liegt in U (dim 1), das Y-Bild b₀·u_λ(hP₂)|_Y hat dim ≤ 1. Also Rang ≤ 2. Widerspruch. Das trägt.

**hergeleitet (Prosa)** — Wird irgendwo stillschweigend vorausgesetzt, dass Fehler auf Y in K′ liegen? **Nein.** Die einzigen auf Y getragenen Vektoren, die als Elemente von K′ benutzt werden, sind die e_i und Y₀. Sie liegen in K′, weil 𝓛 ⊆ K′ nach Definition gilt und e_i ein erster Fehler ist, dessen Ω-Teil in (A22) verschwindet. Das ist hergeleitet. b₀Y₀ ⊆ K′ wird nie benutzt. In (A24) heben sich die b₀y₀-Terme auf, in (A30) gehen nur Dimensionen ein. Die Aussage „Ω-Teil jedes ersten Fehlers liegt in U“ kommt erst nach (A23) zum Einsatz, in (A26).

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 6: **trägt.**

## 7. Kontrollpunkt 7 — §3, Lean-Liste

**übernommen (Quelle)** — Abgleich nur gegen L16, ohne `.lean`-Dateien.

1. **`triangle_witness_diag`/`_budget`.** Die Eingänge passen. `triangle_coupling` gilt nach L16 für jede 3×3-Matrix mit Einträgen in E, auf Ω. Ferner `syzygy_zero_of_Theta_mem` (Paket 15) und `uOnH_lin`. `c_comb_Kprime` stammt aus Paket 14 und steht nicht in L16; der Verweis läuft über V §0. **hergeleitet (Prosa)** — Die Kappen (A8) und damit der Anschluss an `finrank_inf_ker_add` und den Δ-Kern sind entbehrlich (§1.2 oben). Gebraucht werden die Einbettung 𝒟 ↪ D_E ⊆ D_H und (A6).
2. **`c16_B3_L_eq_eighteen_of_w0`.** **hergeleitet (Prosa)** — Entbehrlich (§1.1 oben). Bleibt der Schritt, braucht er einen neuen Satz „EE|_Ω ⊆ K′ ⇒ η = 0“. Dessen Beweis setzt Z_H ⊆ Z voraus. L16 beschreibt `ZH` nur als „Vektoren auf Ω mit Nullstellen außerhalb“. Wäre `ZH` der ganze Raum der auf Ω getragenen Vektoren, so wäre bei R = 1 η = dim EE = 1, und L ≥ 18 folgte aus `six_n_sub_B_le` nicht mehr. Ich empfehle, den Schritt wegzulassen. Er wird nicht gebraucht.
3. **`W_linear_syzygies_w0`/`diag_surj_of_W_syzygies`.** **offen** — Fehlende Voraussetzung möglich. L16 zeigt `degree_three_independent` und `cubic_form_zero` nur im Gebrauch für h₀ ∈ I (Abschnitte zu §3.1 und Glied 2). Verlangt der Lean-Satz h ∈ I, so hat der Zweig w = 0 (I = 0) keinen Eingang für das Determinantenargument. Nötig ist die Fassung für 0 ≠ h ∈ W = V₀. Der Gegenstand nennt diese Schnittstelle selbst als offen. Neu zu bauen sind außerdem Kreuzprodukt, ggT und Primitivität in K[X₀, X₁, X₂]. (A10) selbst ist eine elementare Monomrechnung.
4. **`diag_coeff_span_ge_five_w0`.** **hergeleitet (Prosa)** — Als reiner Matrixsatz über einem Körper K formulieren: M₁, M₂ mit rk[M₁|M₂] = 3, primitivem Kreuzprodukt und unabhängigen Komponenten ⇒ Rang der 9×(2 + Zahl der ℋ)-Matrix ≥ 7. Die Normalform braucht den algebraischen Abschluss, aber nur für diese Matrizen (Weg 1 in §4.4), nicht für den Rahmen. In Lean sind dafür die Ranginvarianz unter Körpererweiterung und die ggT-Invarianz (oder ihr lineares Kriterium aus §4.4) zu beschaffen. Schritt 4 darf nicht §1.1 über F̄ wiederholen. Die Minoridentitäten sind direkt als Koordinatengleichungen umsetzbar, wie der Gegenstand sagt.
5. **`two_square_koszul_span`/`c16_Yline_square_plane`.** **hergeleitet (Prosa)** — Passt. Für q_Y ≤ 1 genügt `qY_le_ell` mit ℓ = 1 (L16 Folgeauftrag); `nu_le_ell` wird dafür nicht gebraucht, q_Y ≥ 1 auch nicht. Der Hinweis, `theta_grad_E0` nicht mit q_Y = 1 aufzurufen, ist richtig.
6. **`c16_Yline_split`/`c16_Yline_false`.** **hergeleitet (Prosa)** — Zwei Anpassungen. (a) `sq_minors_independent` ist in L16 nur für die Koordinatenrichtungen c₁, c₂ formuliert. Für zwei gute Richtungen folgt die Aussage in Charakteristik 2 aus c_λ²h = λ₁²c₁²h + λ₂²c₂²h, mit Determinante (λ₁μ₂ − λ₂μ₁)² ≠ 0. Oder man bleibt, wie L16 in Ziel 3, in den Koordinatenrichtungen und behandelt Punkte mit c₁ = 0 über `support_line_ratio`. Für (A27) passt `L2_ratio_const` (L2, zweiter Teil), das der Gegenstand nicht nennt. (b) Von `generic_good_directions` wird für die zweite Richtung nur c ≠ 0 auf Ω gebraucht, siehe §6. Die Hinweise zu `f_zero_of_sq_span` (setzt U = span(c₁²h, c₂²h) voraus) und zu `rank_contra_of_u_zero` (setzt global verschwindende erste Fehler voraus) sind richtig.
7. **Zusammenbau.** Passt zu L16: `c16_B3_w1_Yline_of_alg` lässt genau den Y-Linien-Zweig übrig.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 7: **trägt mit Korrektur.** Die Schritte 1 und 2 lassen sich kürzen, die Schritte 4 und 6 sind wie angegeben anzupassen. Schritt 3 hängt an der offenen Schnittstelle der kubischen Unabhängigkeit auf W.

## 8. Weitere Beobachtungen

**hergeleitet (Prosa)** — Kürzester Weg für Lean nach dieser Lesung: (i) 𝒟 ↪ D_E ⊆ D_H mit (A6), ohne (A8). (ii) w = 0: §1.1 und (A10), also dim D_H = 21 − L. Bei R = 0 folgt der Widerspruch 24 ≤ 22. Bei R = 1 folgt D_* = D_H, dann §1.3 als Matrixsatz. (iii) w = 1, Y-Linie: (A17)–(A30) wie im Gegenstand, mit q_Y ≤ ℓ = 1. Weder L = 18 noch η, noch die untere Schranke für q_Y wird gebraucht.

**hergeleitet (Prosa)** — Die Satzbilanz des Gegenstands (§3, Tabelle) stimmt mit diesen Befunden überein. Die Zeile „w = 0, R = 0“ nennt (A4) als Eingang; nach §1.1 oben genügt (A10).

## Anhang A — Ausführung des Skripts aus dem Gegenstand

**übernommen (Quelle)** — Das Skript wurde unverändert aus dem Gegenstand ausgeschnitten (SHA-256 der Datei `anhang_a.py`: `bac0992ad8c1780ee7116b81489bf24121e69326fe358667f417123d75ae0a8a`). Python 3.13.18, SymPy 1.14.0. Die Rohausgabe ist zeichengleich mit der des Gegenstands; die letzte Zeile `exit=0` ist von mir angehängt.

```text
N = 4 ; allgemeine Kappe = 7
w=0: (16) + L<=18, eta=0 -> [18]
w=0 R=0 nu=0: delta_min=6, delta_max=3, delta=[]
w=0 R=0 nu=1: delta_min=5, delta_max=3, delta=[]
w=0 R=1 nu=0: delta_min=3, delta_max=3, delta=[3]
w=1, R=0, nu=1, qY=1:
L=18: delta>=5, dim_DH<=6, codim<=1
L=19: delta>=4, dim_DH<=5, codim<=1
L=20: delta>=3, dim_DH<=4, codim<=1
L=21: delta>=2, dim_DH<=3, codim<=1
regulaer: Minorzeilen [0, 1, 2, 3, 4, 7, 8] ; Determinante mod 2 = 1
singulaer: Minorzeilen [0, 1, 2, 3, 4, 6, 7, 8] ; Determinante mod 2 = 1
exit=0
```

## Anhang B — eigene Skripte und Rohausgaben

**hergeleitet (Prosa)** — Alle Skripte sind neu geschrieben und benutzen keinen Code aus dem Gegenstand. Aufruf jeweils `python3 <skript>` im Notizordner der Sitzung. `gf.py` ist ein Hilfsmodul für GF(2^m).

### B.1 `k1_identitaeten.py` — Identitäten (A2), (A5), (A25), C16 (6) und die Richtungsdarstellung

SHA-256 `c0ed64c2b40fb9cd9879a05e3c8e60422bd1dcd6c38a0086577d12eac1f87fdd`

```python
# K1: symbolic check of the pointwise identities (A2), (A5), (A25), C16 (6).
# One coordinate of the frame; pi-values are free symbols (pi is linear on J,
# so at a single coordinate only its values on the arguments matter).
import sympy as sp

a1, a2, b0, b1, b2 = sp.symbols('a1 a2 b0 b1 b2')
a = [1, a1, a2]; b = [b0, b1, b2]
c = [0, b1 - a1*b0, b2 - a2*b0]

# --- (A5): u_B(Ma)|_Omega = sum a_i f_i - Theta((M+M^T)a), entries of M in E.
# For x in E: pi(x) = -b0 x on Omega.  pi(a_l x) = U[l](x) + a_l pi(x) - c_l x,
# U[l](x) is the value of u_l(x) on Omega (free symbol), U[0] = 0.
x = {}
for i in range(3):
    for j in range(i, 3):
        x[(i, j)] = sp.Symbol(f'x{i}{j}')
M = sp.zeros(3, 3)
for (i, j), s in x.items():
    M[i, j] = s
U = {}
def pi_al(l, ent):          # pi(a_l * ent) on Omega, ent in E (symbolic entry)
    if ent == 0:
        return 0
    if l == 0:
        return -b0*ent
    key = (l, ent)
    if key not in U:
        U[key] = sp.Symbol(f'u{l}_{ent}')
    return U[key] + a[l]*(-b0*ent) - c[l]*ent
jv = M*sp.Matrix(a)
Theta = lambda t: sum(b[i]*t[i] for i in range(3))
uB = sum(a[i]*sum(pi_al(l, M[i, l]) for l in range(3)) for i in range(3)) - Theta(jv)
f = [sum(U.get((l, M[i, l]), 0) for l in (1, 2)) for i in range(3)]
jn = (M + M.T)*sp.Matrix(a)
print('(A5) residual:', sp.expand(uB - (sum(a[i]*f[i] for i in range(3)) - Theta(jn))))
# Theta(j_nabla) on Y (b_i = a_i b0) equals b0 * a^T (M+M^T) a = 2 b0 a^T M a
thY = Theta(jn).subs({b1: a1*b0, b2: a2*b0})
print('Theta(j_nabla) on Y minus 2*b0*a^T M a:',
      sp.expand(thY - 2*b0*(sp.Matrix(a).T*M*sp.Matrix(a))[0]))

# --- (A2) third line and (A25), C16 (6): generic h, pi-values free.
P = {}
def pv(name):
    if name not in P:
        P[name] = sp.Symbol('p_' + name)
    return P[name]
hh = sp.Symbol('h')
def u(i, arg, argname):       # u_i(arg) = pi(a_i arg) - a_i pi(arg) + c_i arg
    names = {1: 'a1', 2: 'a2'}
    return pv(names[i] + argname) - a[i]*pv(argname) + c[i]*arg
def w(i, arg, argname):       # w_i(arg) = b0 pi(a_i arg) - b_i pi(arg)
    names = {1: 'a1', 2: 'a2'}
    return b0*pv(names[i] + argname) - b[i]*pv(argname)
for i in (1, 2):
    r = sp.expand(b0*u(i, hh, 'h') - w(i, hh, 'h') - c[i]*(pv('h') + b0*hh))
    print(f'(A2) b0 u_{i} - w_{i} - c_{i}(pi+b0 h) =', r)
# (A25) with i=1, j=2 at x=h in W: pi(a1 a2 h) is one symbol p_a1a2h = p_a2a1h
lhs = u(1, a2*hh, 'a2h') - u(2, a1*hh, 'a1h')
lhs = lhs.subs(pv('a2a1h'), pv('a1a2h'))
rhs = a2*u(1, hh, 'h') - a1*u(2, hh, 'h')
print('(A25) residual:', sp.expand(lhs - rhs))
# C16 (6): u_B(Delta(f,g,k)) = u1(f)+u2(g)+a1 u2(k)-a2 u1(k)
fs, gs, ks = sp.symbols('f g k')
def ux(i, arg, nm):
    nmi = {1: 'a1', 2: 'a2'}[i]
    return pv(nmi + nm) - a[i]*pv(nm) + c[i]*arg
D = [a1*fs + a2*gs, -fs + a2*ks, -gs - a1*ks]
piD = [pv('a1f') + pv('a2g'), -pv('f') + pv('a2k'), -pv('g') - pv('a1k')]
uBD = sum(a[i]*piD[i] for i in range(3)) - Theta(D)
rhs6 = ux(1, fs, 'f') + ux(2, gs, 'g') + a1*ux(2, ks, 'k') - a2*ux(1, ks, 'k')
print('C16 (6) residual:', sp.expand(uBD - rhs6))
print('a^T Delta(f,g,k) =', sp.expand(sum(a[i]*D[i] for i in range(3))))
# directional: u_lam(h) = -u_B(-a_lam h, l1 h, l2 h)
l1, l2 = sp.symbols('l1 l2')
alam = l1*a1 + l2*a2; clam = l1*c[1] + l2*c[2]
# pi(a_lam h) = l1 p_a1h + l2 p_a2h (pi linear)
ulam = l1*pv('a1h') + l2*pv('a2h') - alam*pv('h') + clam*hh
tr = [-alam*hh, l1*hh, l2*hh]
uBt = -(l1*pv('a1h') + l2*pv('a2h')) + a1*l1*pv('h') + a2*l2*pv('h') - Theta(tr)
print('u_lam(h) + u_B(-a_lam h, l1 h, l2 h) =', sp.expand(ulam + uBt))
```

```text
(A5) residual: 0
Theta(j_nabla) on Y minus 2*b0*a^T M a: 0
(A2) b0 u_1 - w_1 - c_1(pi+b0 h) = 0
(A2) b0 u_2 - w_2 - c_2(pi+b0 h) = 0
(A25) residual: 0
C16 (6) residual: 0
a^T Delta(f,g,k) = 0
u_lam(h) + u_B(-a_lam h, l1 h, l2 h) = 0
exit=0
```

### B.2 `gf.py` — Hilfsmodul

SHA-256 `2c7c5212b4833a6a22cf93a1f7d0f0747f2562897ab37f71bd93d00c157ad6b3`

```python
# Small GF(2^m) toolkit: field tables, row reduction, homogeneous polynomials
# in X0, X1, X2 (dict monomial -> coefficient).  Characteristic 2 only.
from itertools import product

MODULI = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011}

class GF:
    def __init__(self, m):
        self.m, self.q = m, 1 << m
        mod = MODULI[m]
        def mul(x, y):
            r = 0
            while y:
                if y & 1:
                    r ^= x
                y >>= 1
                x <<= 1
                if x >> m:
                    x ^= mod
            return r
        q = self.q
        self.M = [[mul(x, y) for y in range(q)] for x in range(q)]
        self.inv = [0] * q
        for x in range(1, q):
            for y in range(1, q):
                if self.M[x][y] == 1:
                    self.inv[x] = y
        self.elems = list(range(q))

    def rank(self, rows):
        """rank of a list of equal-length vectors (lists of ints)."""
        rows = [list(r) for r in rows if any(r)]
        M, inv = self.M, self.inv
        rk, col = 0, 0
        ncol = len(rows[0]) if rows else 0
        while rk < len(rows) and col < ncol:
            piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
            if piv is None:
                col += 1
                continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            iv = inv[rows[rk][col]]
            rows[rk] = [M[iv][v] for v in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][col]:
                    f = rows[i][col]
                    rows[i] = [x ^ M[f][y] for x, y in zip(rows[i], rows[rk])]
            rk += 1
            col += 1
        return rk

    def nullspace(self, A, ncols):
        """basis of {x : A x = 0}, A given as list of rows."""
        M, inv = self.M, self.inv
        rows = [list(r) for r in A]
        pivcols, rk = [], 0
        for col in range(ncols):
            piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
            if piv is None:
                continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            iv = inv[rows[rk][col]]
            rows[rk] = [M[iv][v] for v in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][col]:
                    f = rows[i][col]
                    rows[i] = [x ^ M[f][y] for x, y in zip(rows[i], rows[rk])]
            pivcols.append(col)
            rk += 1
        free = [c for c in range(ncols) if c not in pivcols]
        basis = []
        for fc in free:
            v = [0] * ncols
            v[fc] = 1
            for i, pc in enumerate(pivcols):
                v[pc] = rows[i][fc]      # char 2: -x = x
            basis.append(v)
        return basis

def monos(d):
    return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]

MON = {d: monos(d) for d in range(7)}
IDX = {d: {m: k for k, m in enumerate(MON[d])} for d in MON}
E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]

def padd(p, q_):
    r = dict(p)
    for m, v in q_.items():
        r[m] = r.get(m, 0) ^ v
        if r[m] == 0:
            del r[m]
    return r

def pmul(F, p, q_):
    r = {}
    for m1, v1 in p.items():
        for m2, v2 in q_.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            r[m] = r.get(m, 0) ^ F.M[v1][v2]
            if r[m] == 0:
                del r[m]
    return r

def lin(v):
    return {E[i]: v[i] for i in range(3) if v[i]}

def vec(p, d):
    out = [0] * len(MON[d])
    for m, v in p.items():
        out[IDX[d][m]] = v
    return out
```

### B.3 `k2_normalform.py` — Normalformlemma ohne Normalformen

SHA-256 `4ebb1a3028f518eba0910f821be842a9991c5280dbda1dd54965d97f9eaa9e88`

```python
# K2: normal form lemma (section 1.3) checked without the normal forms.
# For pairs (M1, M2) of 3x3 matrices over GF(2^m) (rows: W index j,
# columns: variable index i, L_a = M_a X) we test the hypotheses of section 1.3
#   H1 rank [M1|M2] = 3, H2 q = L1 x L2 != 0, H3 components of q independent,
#   H4 q primitive (no common linear factor),
# and compute
#   (a) the coefficient span of the Q_a-multiplied relations (A12), built by
#       actual polynomial multiplication, modulo span(L1, L2);
#   (b) in the polynomial model w_j -> q_j: dim H, dim HP2, diagonal image,
#       dim D_H and the coefficient span of all of D_H.
import sys, random
from gf import GF, MON, IDX, E, padd, pmul, lin, vec

def analyse(F, M1, M2, need_DH=True):
    Mm = (M1, M2)
    L = [[lin([Mm[a][3*j+i] for i in range(3)]) for j in range(3)] for a in range(2)]
    # H1
    block = [[M1[3*j+i] for i in range(3)] + [M2[3*j+i] for i in range(3)] for j in range(3)]
    if F.rank(block) < 3:
        return None
    # q = L1 x L2 (char 2)
    l1, l2 = L
    q = [padd(pmul(F, l1[1], l2[2]), pmul(F, l1[2], l2[1])),
         padd(pmul(F, l1[2], l2[0]), pmul(F, l1[0], l2[2])),
         padd(pmul(F, l1[0], l2[1]), pmul(F, l1[1], l2[0]))]
    res = {}
    res['H2'] = any(q)
    if not res['H2']:
        return res
    res['H3'] = F.rank([vec(p, 2) for p in q]) == 3
    res['H4'] = primitive(F, q)
    # (a) Q_a-construction
    ker = F.nullspace(block, 6)
    Hrows = []
    for r in ker:
        G = [{} for _ in range(3)]
        for a in range(2):
            ra = r[3*a:3*a+3]
            Qa = {}
            for i in range(3):
                if ra[i]:
                    mono = tuple(0 if t == i else 1 for t in range(3))
                    Qa[mono] = ra[i]
            for j in range(3):
                G[j] = padd(G[j], pmul(F, Qa, L[a][j]))
        for j in range(3):
            assert G[j].get((1, 1, 1), 0) == 0          # X0X1X2 coefficient
            for mono in G[j]:
                assert sorted(mono) == [0, 1, 2]         # exactly one square
        for m in range(3):
            v = [0] * 9
            for j in range(3):
                for k in range(3):
                    if k == m:
                        continue
                    mono = tuple(2 if t == m else (1 if t == k else 0) for t in range(3))
                    v[3*j+k] = G[j].get(mono, 0)
            Hrows.append(v)
    Lvec = [[Mm[a][3*j+k] for j in range(3) for k in range(3)] for a in range(2)]
    res['coeffH'] = F.rank(Lvec + Hrows) - F.rank(Lvec)
    if not need_DH:
        return res
    # (b) polynomial model
    gens = [pmul(F, {E[k]: 1}, q[j]) for j in range(3) for k in range(3)]
    basis, rows = [], []
    for g in gens:
        if F.rank(rows + [vec(g, 3)]) > len(rows):
            rows.append(vec(g, 3)); basis.append(g)
    n = len(basis)
    res['dimH'] = n
    res['linsyz'] = 9 - n
    sq = [{(2, 0, 0): 1}, {(0, 2, 0): 1}, {(0, 0, 2): 1}]
    diag_cols = [vec(pmul(F, sq[m], basis[b]), 5) for m in range(3) for b in range(n)]
    res['diagimg'] = F.rank(diag_cols)
    HP2 = [vec(pmul(F, {mo: 1}, q[j]), 5) for j in range(3) for mo in MON[3]]
    res['HP2'] = F.rank(HP2)
    A = [[diag_cols[c][row] for c in range(3*n)] for row in range(len(MON[5]))]
    DH = F.nullspace(A, 3*n)
    res['dimDH'] = len(DH)
    comps = []
    for v in DH:
        for m in range(3):
            comps.append(v[m*n:(m+1)*n])
    res['coeffDH'] = F.rank(comps) if comps else 0
    return res

def primitive(F, q):
    # common linear factor l | q_j for all j ?  (degree-2 gcd excluded by H3)
    seen = set()
    for l in ((x, y, z) for x in F.elems for y in F.elems for z in F.elems):
        if not any(l):
            continue
        k = next(t for t in range(3) if l[t])
        iv = F.inv[l[k]]
        ln = tuple(F.M[iv][v] for v in l)
        if ln in seen:
            continue
        seen.add(ln)
        # X_k = sum_{i != k} ln_i X_i  (char 2)
        sub = {E[i]: ln[i] for i in range(3) if i != k and ln[i]}
        ok = True
        for p in q:
            r = {}
            for mono, v in p.items():
                t = {tuple(0 if s == k else mono[s] for s in range(3)): v}
                for _ in range(mono[k]):
                    t = pmul(F, t, sub)
                r = padd(r, t)
            if r:
                ok = False
                break
        if ok:
            return False
    return True

def summary(F, pairs, label):
    stats = {'tested': 0, 'H1': 0, 'all': 0}
    hyp = {}
    bad = {}
    for M1, M2 in pairs:
        stats['tested'] += 1
        r = analyse(F, M1, M2)
        if r is None:
            continue
        stats['H1'] += 1
        if not r['H2']:
            continue
        key_ok = r['H3'] and r['H4']
        if key_ok:
            stats['all'] += 1
            k = (r['dimH'], r['HP2'], r['diagimg'], r['dimDH'], r['coeffH'], r['coeffDH'])
            hyp[k] = hyp.get(k, 0) + 1
        else:
            k = ('H3' if r['H3'] else 'notH3', 'H4' if r['H4'] else 'notH4',
                 r['dimH'], r['dimDH'], r['coeffH'], r['coeffDH'])
            bad[k] = bad.get(k, 0) + 1
    print(f'== {label}: tested {stats["tested"]}, rank[M1|M2]=3: {stats["H1"]}, '
          f'all hypotheses H1-H4: {stats["all"]}')
    print('  with H1-H4: (dimH, dimHP2, dim diag image, dimD_H, coeff span (A12), coeff span D_H): count')
    for k in sorted(hyp):
        print('   ', k, hyp[k])
    print('  H1,H2 but H3 or H4 fails: (H3?, H4?, dimH, dimD_H, coeff (A12), coeff D_H): count')
    for k in sorted(bad, key=str):
        print('   ', k, bad[k])

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'gf2-full':
        F = GF(1)
        allm = [tuple((x >> t) & 1 for t in range(9)) for x in range(512)]
        summary(F, ((A, B) for A in allm for B in allm), 'GF(2), all 2^18 pairs')
    else:
        m, N, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        F = GF(m)
        rnd = random.Random(seed)
        def rm():
            return tuple(rnd.randrange(F.q) for _ in range(9))
        if mode == 'random':
            summary(F, ((rm(), rm()) for _ in range(N)), f'GF({F.q}), {N} random pairs, seed {seed}')
        elif mode == 'singular':
            # random pairs with det(x M1 + y M2) == 0 forced: M1 = diag(1,1,0), random
            # M2 with d0 = 0, c^T b = 0, c^T B0 b = 0 is too special; instead sample
            # pencils with a common right kernel vector (b = 0 type) or a rank<=2 block.
            pairs = []
            while len(pairs) < N:
                A, B = list(rm()), list(rm())
                col = rnd.randrange(3)
                for j in range(3):
                    A[3*j+col] = 0; B[3*j+col] = 0
                pairs.append((tuple(A), tuple(B)))
            summary(F, pairs, f'GF({F.q}), {N} random pairs with common zero column, seed {seed}')
```

```text
$ python3 k2_normalform.py gf2-full
== GF(2), all 2^18 pairs: tested 262144, rank[M1|M2]=3: 234360, all hypotheses H1-H4: 177408
  with H1-H4: (dimH, dimHP2, dim diag image, dimD_H, coeff span (A12), coeff span D_H): count
    (7, 18, 18, 3, 6, 6) 177408
  H1,H2 but H3 or H4 fails: (H3?, H4?, dimH, dimD_H, coeff (A12), coeff D_H): count
    ('H3', 'notH4', 6, 3, 4, 3) 7056
    ('notH3', 'notH4', 5, 1, 4, 2) 49392
exit=0, 224 s
$ python3 k2_normalform.py random 2 20000 7
== GF(4), 20000 random pairs, seed 7: tested 20000, rank[M1|M2]=3: 19902, all hypotheses H1-H4: 19376
  with H1-H4: (dimH, dimHP2, dim diag image, dimD_H, coeff span (A12), coeff span D_H): count
    (7, 18, 18, 3, 6, 6) 19376
  H1,H2 but H3 or H4 fails: (H3?, H4?, dimH, dimD_H, coeff (A12), coeff D_H): count
    ('H3', 'notH4', 6, 3, 4, 3) 65
    ('notH3', 'notH4', 5, 1, 4, 2) 461
exit=0, 28 s
$ python3 k2_normalform.py random 3 20000 11
== GF(8), 20000 random pairs, seed 11: tested 20000, rank[M1|M2]=3: 19996, all hypotheses H1-H4: 19941
  with H1-H4: (dimH, dimHP2, dim diag image, dimD_H, coeff span (A12), coeff span D_H): count
    (7, 18, 18, 3, 6, 6) 19941
  H1,H2 but H3 or H4 fails: (H3?, H4?, dimH, dimD_H, coeff (A12), coeff D_H): count
    ('H3', 'notH4', 6, 3, 4, 3) 2
    ('notH3', 'notH4', 5, 1, 4, 2) 53
exit=0, 60 s
$ python3 k2_normalform.py singular 2 20000 13
== GF(4), 20000 random pairs with common zero column, seed 13: tested 20000, rank[M1|M2]=3: 18435, all hypotheses H1-H4: 13061
  with H1-H4: (dimH, dimHP2, dim diag image, dimD_H, coeff span (A12), coeff span D_H): count
    (7, 18, 18, 3, 6, 6) 13061
  H1,H2 but H3 or H4 fails: (H3?, H4?, dimH, dimD_H, coeff (A12), coeff D_H): count
    ('notH3', 'notH4', 5, 1, 4, 2) 5374
exit=0, 17 s
$ python3 k2_normalform.py singular 3 20000 17
== GF(8), 20000 random pairs with common zero column, seed 17: tested 20000, rank[M1|M2]=3: 19612, all hypotheses H1-H4: 16921
  with H1-H4: (dimH, dimHP2, dim diag image, dimD_H, coeff span (A12), coeff span D_H): count
    (7, 18, 18, 3, 6, 6) 16921
  H1,H2 but H3 or H4 fails: (H3?, H4?, dimH, dimD_H, coeff (A12), coeff D_H): count
    ('notH3', 'notH4', 5, 1, 4, 2) 2691
exit=0, 32 s
```

### B.4 `k3_minoren.py` — (A13)–(A16), Minoren, Büscheldeterminante

SHA-256 `27be92e4a7447474c43965989c355aa4271f017ce09fc39db40151f4af091f34`

```python
# K3: own recomputation of (A13)-(A16) by polynomial multiplication (not by the
# index formula of appendix A), symbolic over Z[alpha,beta,gamma], reduced mod 2.
import sympy as sp
from itertools import combinations

al, be, ga = sp.symbols('alpha beta gamma')
X = sp.symbols('X0 X1 X2')
w = sp.symbols('w0 w1 w2')            # formal basis of W (bookkeeping only)

def mod2(e):
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    return sp.Poly(e, al, be, ga, modulus=2).as_expr()

def relations(M1, M2, r1, r2):
    """coefficients H_m (elements of W (x) P1) of sum_a Q_a L_a = sum_m X_m^2 H_m."""
    L = [sum(M[j, i]*X[i]*w[j] for j in range(3) for i in range(3)) for M in (M1, M2)]
    Q = [r[0]*X[1]*X[2] + r[1]*X[0]*X[2] + r[2]*X[0]*X[1] for r in (r1, r2)]
    G = sp.expand(Q[0]*L[0] + Q[1]*L[1])
    P = sp.Poly(G, *(list(X) + list(w)))
    Hs = [0, 0, 0]
    for full, coef in P.terms():
        coef = mod2(coef)
        if coef == 0:
            continue
        mono, wm = list(full[:3]), full[3:]
        assert sorted(mono) == [0, 1, 2], mono          # one square, no X0X1X2
        m = mono.index(2); k = mono.index(1); j = wm.index(1)
        Hs[m] += coef*X[k]*w[j]
    return [sp.expand(h) for h in Hs], L

def coords(expr):
    """vector of W (x) P1 in order (w_j X_k) -> index 3j+k."""
    P = sp.Poly(sp.expand(expr), *(list(w) + list(X)))
    v = [0]*9
    for mono, coef in P.terms():
        j = [t for t in range(3) if mono[t]][0]
        k = [t for t in range(3) if mono[3+t]][0]
        v[3*j+k] = mod2(coef)
    return v

# --- regular case (A13), (A14)
T = sp.Matrix([[0, 0, al], [1, 0, be], [0, 1, ga]])
I3 = sp.eye(3)
listed = [X[2]*w[0], X[2]*w[2], X[1]*w[0] + X[2]*w[1], X[0]*w[1],
          ga*X[1]*w[0] + X[1]*w[1] + be*X[2]*w[0]]
got = []
for k, i in [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]:
    r2 = I3[:, k]; r1 = T*r2              # char 2: r1 = T r2
    assert all(mod2(e) == 0 for e in (I3*r1 + T*r2))
    Hs, L = relations(I3, T, r1, r2)
    got.append(Hs[i])
print('regular: five forms equal (A14):',
      all(mod2(sp.expand(g - l)) == 0 for g, l in zip(got, listed)))
for g in got:
    print('   ', g)
Lr = [sum(M[j, i]*X[i]*w[j] for j in range(3) for i in range(3)) for M in (I3, T)]
Mat = sp.Matrix([coords(e) for e in Lr + got]).T          # 9 x 7
minors = set()
nonzero = 0
for rows in combinations(range(9), 7):
    d = mod2(Mat[list(rows), :].det())
    if d != 0:
        nonzero += 1
        minors.add((rows, d))
print('regular: number of 7x7 minors != 0 mod 2:', nonzero)
for rows, d in sorted(minors, key=str):
    print('   rows', rows, 'det mod 2 =', d)
# all Hs over the whole block kernel: coefficient span mod (L1,L2), generic
allH = []
for k in range(3):
    r2 = I3[:, k]; r1 = T*r2
    Hs, _ = relations(I3, T, r1, r2)
    allH += [h for h in Hs if h != 0]
# ranks over GF(2^m) for every specialisation of alpha, beta, gamma (m = 1, 2, 3)
from gf import GF
for m in (1, 2, 3):
    Fq = GF(m)
    def spec(e, A, B, C):
        # evaluate a polynomial in alpha, beta, gamma with 0/1 coefficients in GF(2^m)
        P = sp.Poly(e, al, be, ga, modulus=2) if e != 0 else None
        if P is None:
            return 0
        acc = 0
        for (i, j, k), cf in P.terms():
            t = 1
            for base, ex in ((A, i), (B, j), (C, k)):
                for _ in range(ex):
                    t = Fq.M[t][base]
            acc ^= t if int(cf) % 2 else 0
        return acc
    V5 = [coords(e) for e in Lr + got]
    VA = [coords(e) for e in Lr + allH]
    r5, rA = set(), set()
    for A in Fq.elems:
        for B in Fq.elems:
            for C in Fq.elems:
                r5.add(Fq.rank([[spec(x, A, B, C) for x in v] for v in V5]))
                rA.add(Fq.rank([[spec(x, A, B, C) for x in v] for v in VA]) - 2)
    print(f'regular, all (alpha,beta,gamma) in GF({Fq.q})^3: rank[L1,L2,(A14)] in {sorted(r5)},'
          f' coefficient span of all H_m(r) mod (L1,L2) in {sorted(rA)}')

# --- singular case (A15), (A16)
M1 = sp.diag(1, 1, 0)
M2 = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
Ls = [sum(M[j, i]*X[i]*w[j] for j in range(3) for i in range(3)) for M in (M1, M2)]
print('singular: L1 =', Ls[0], ' L2 =', Ls[1])
# cross product of the coefficient columns (as vectors of linear forms)
c1 = sp.Matrix([sum(M1[j, i]*X[i] for i in range(3)) for j in range(3)])
c2 = sp.Matrix([sum(M2[j, i]*X[i] for i in range(3)) for j in range(3)])
print('singular: L1 x L2 =', [sp.Poly(e, *X, modulus=2).as_expr() for e in c1.cross(c2)])
six = []
for r1, r2 in [((0, 0, 1), (0, 0, 0)), ((0, 0, 0), (0, 0, 1)), ((0, 1, 0), (1, 0, 0))]:
    r1 = sp.Matrix(r1); r2 = sp.Matrix(r2)
    assert all(mod2(e) == 0 for e in (M1*r1 + M2*r2))
    Hs, _ = relations(M1, M2, r1, r2)
    six += Hs[:2]
    print('   H0, H1, H2 =', Hs)
Ms = sp.Matrix([coords(e) for e in Ls + six]).T
print('singular: rank of [L1, L2, six] over GF(2) =', GF(1).rank([[int(x) for x in coords(e)] for e in Ls + six]),
      '; 8x8 minor rows (0,1,2,3,4,6,7,8) det mod 2 =', mod2(Ms[[0, 1, 2, 3, 4, 6, 7, 8], :].det()))
# check of the two binary-linear syzygies of (X1^2, X0X1, X0^2) in char 2
qv = [X[1]**2, X[0]*X[1], X[0]**2]
for Lv in ([X[0], X[1], 0], [0, X[0], X[1]]):
    print('   q . L =', sp.Poly(sum(a*b for a, b in zip(qv, Lv)), *X, modulus=2).as_expr())
# b != 0 sub-case of the singular pencil: cross product divisible by X1
B1 = sp.Matrix([[al, be, 1], [0, ga, 0], [0, 1, 0]])
cB = sp.Matrix([sum(B1[j, i]*X[i] for i in range(3)) for j in range(3)])
cr = c1.cross(cB)
print('singular, b != 0: L1 x L2 =', [sp.factor(e) for e in cr])
# determinant of the pencil x*M1 + y*M2 with M2 in block form
x, y = sp.symbols('x y')
B00, B01, B10, B11, bb0, bb1, cc0, cc1, d0 = sp.symbols('B00 B01 B10 B11 b0 b1 c0 c1 d0')
M2g = sp.Matrix([[B00, B01, bb0], [B10, B11, bb1], [cc0, cc1, d0]])
det = sp.Poly(sp.expand((x*M1 + y*M2g).det()), x, y)
B0 = sp.Matrix([[B00, B01], [B10, B11]]); bv = sp.Matrix([bb0, bb1]); cv = sp.Matrix([cc0, cc1])
print('pencil det coefficients:')
for mono, coef in det.terms():
    print('   x^%d y^%d :' % mono, sp.factor(coef))
print('   c^T b =', (cv.T*bv)[0], ';  c^T adj(B0) b =', sp.expand((cv.T*B0.adjugate()*bv)[0]))
```

```text
regular: five forms equal (A14): True
    X2*w0
    X2*w2
    X1*w0 + X2*w1
    X0*w1
    X1*gamma*w0 + X1*w1 + X2*beta*w0
regular: number of 7x7 minors != 0 mod 2: 5
   rows (0, 1, 2, 3, 4, 5, 8) det mod 2 = beta
   rows (0, 1, 2, 3, 4, 7, 8) det mod 2 = 1
   rows (0, 1, 2, 3, 5, 7, 8) det mod 2 = gamma
   rows (0, 2, 3, 4, 5, 7, 8) det mod 2 = 1
   rows (1, 2, 3, 4, 5, 7, 8) det mod 2 = gamma
regular, all (alpha,beta,gamma) in GF(2)^3: rank[L1,L2,(A14)] in [7], coefficient span of all H_m(r) mod (L1,L2) in [6]
regular, all (alpha,beta,gamma) in GF(4)^3: rank[L1,L2,(A14)] in [7], coefficient span of all H_m(r) mod (L1,L2) in [6]
regular, all (alpha,beta,gamma) in GF(8)^3: rank[L1,L2,(A14)] in [7], coefficient span of all H_m(r) mod (L1,L2) in [6]
singular: L1 = X0*w0 + X1*w1  L2 = X0*w1 + X1*w2
singular: L1 x L2 = [X1**2, X0*X1, X0**2]
   H0, H1, H2 = [X1*w0, X0*w1, 0]
   H0, H1, H2 = [X1*w1, X0*w2, 0]
   H0, H1, H2 = [X2*w0, X2*w2, 0]
singular: rank of [L1, L2, six] over GF(2) = 8 ; 8x8 minor rows (0,1,2,3,4,6,7,8) det mod 2 = 1
   q . L = 0
   q . L = 0
singular, b != 0: L1 x L2 = [X1**2, -X0*X1, -X1*(X0*alpha - X0*gamma + X1*beta + X2)]
pencil det coefficients:
   x^2 y^1 : d0
   x^1 y^2 : B00*d0 + B11*d0 - b0*c0 - b1*c1
   x^0 y^3 : B00*B11*d0 - B00*b1*c1 - B01*B10*d0 + B01*b1*c0 + B10*b0*c1 - B11*b0*c0
   c^T b = b0*c0 + b1*c1 ;  c^T adj(B0) b = B00*b1*c1 - B01*b1*c0 - B10*b0*c1 + B11*b0*c0
exit=0
```

### B.5 `k4_kongruenz.py` — Kongruenzlemma, Monomzählung zu (A18), Tripel (A20)

SHA-256 `d41f678058f4b912e9c27be1a006caaf0ed89ccfba2ff7c2dd92ac4bfec05b29`

```python
# K4: congruence lemma for alternating 3x3 matrices (section 2.2) over GF(2), GF(4),
# GF(8), GF(16), exhaustive over all pairs of independent alternating matrices;
# plus the monomial count behind (A18) and the square-Koszul triples (A20).
from gf import GF, MON

def alt(v):
    x, y, z = v               # symmetric, zero diagonal (char 2)
    return [[0, x, y], [x, 0, z], [y, z, 0]]

for m in (1, 2, 3, 4):
    F = GF(m)
    vecs = [(x, y, z) for x in F.elems for y in F.elems for z in F.elems if (x, y, z) != (0, 0, 0)]
    pairs = bad = 0
    for i, u in enumerate(vecs):
        for v in vecs[i+1:]:
            if F.rank([list(u), list(v)]) < 2:
                continue
            pairs += 1
            A, B = alt(u), alt(v)
            cols = [[A[r][c] for r in range(3)] for c in range(3)] + \
                   [[B[r][c] for r in range(3)] for c in range(3)]
            if F.rank(cols) < 3:
                bad += 1
    print(f'GF({F.q}): ordered-free pairs of independent alternating matrices: {pairs}, '
          f'with im A + im B != F^3: {bad}')

# (A18): every quartic monomial is X_i^2 times a quadratic monomial
quart = set(MON[4])
cover = {(a[0]+b[0], a[1]+b[1], a[2]+b[2]) for a in [(2,0,0),(0,2,0),(0,0,2)] for b in MON[2]}
print('quartic monomials:', len(quart), ' covered by X_i^2 * P2:', len(cover & quart))
quad = set(MON[2])
sqq = {(2,0,0),(0,2,0),(0,0,2)}
print('quadratic monomials of h\'P2 not of the form X_i^2:', sorted(quad - sqq))
# (A20): the three triples evaluate to zero in char 2 (formal check with exponents
# of a1, a2 on h): g0 = h, g1 = a1^2 h, g2 = a2^2 h
g = {0: (0, 0), 1: (2, 0), 2: (0, 2)}
w_ = {0: (0, 0), 1: (2, 0), 2: (0, 2)}   # weights 1, a1^2, a2^2 of the three slots
def evaluate(triple):
    acc = {}
    for slot, gi in enumerate(triple):
        if gi is None:
            continue
        e = (w_[slot][0] + g[gi][0], w_[slot][1] + g[gi][1])
        acc[e] = acc.get(e, 0) + 1
    return {e: c % 2 for e, c in acc.items() if c % 2}
for t in [(1, 0, None), (2, None, 0), (None, 2, 1)]:
    print('triple', t, '-> evaluation mod 2:', evaluate(t) or 0)
```

```text
GF(2): ordered-free pairs of independent alternating matrices: 21, with im A + im B != F^3: 0
GF(4): ordered-free pairs of independent alternating matrices: 1890, with im A + im B != F^3: 0
GF(8): ordered-free pairs of independent alternating matrices: 128772, with im A + im B != F^3: 0
GF(16): ordered-free pairs of independent alternating matrices: 8353800, with im A + im B != F^3: 0
quartic monomials: 15  covered by X_i^2 * P2: 15
quadratic monomials of h'P2 not of the form X_i^2: [(0, 1, 1), (1, 0, 1), (1, 1, 0)]
triple (1, 0, None) -> evaluation mod 2: 0
triple (2, None, 0) -> evaluation mod 2: 0
triple (None, 2, 1) -> evaluation mod 2: 0

real	1m48.375s
user	1m47.428s
sys	0m0.008s
exit=0
```

## Verbrauch

**übernommen (Quelle)** — Ein Rechenblock, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit der Skripte zusammen etwa 8 Minuten (größter Einzellauf: vollständige Probe über GF(2), siehe B.3).
