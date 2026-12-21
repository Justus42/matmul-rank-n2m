Außerhalb der Stufen, ungeprüft, kein Status.

# Das Kubik-Lemma über F_q: Moore-Quartiken über F₃

Auftrag `opus-kubik-fq` (`erkundung/char2-allgemein/auftrag-opus-kubik-fq.md`). Claude Code (Opus). Lesestand: `main` bei [`60575ad`](https://github.com/Justus42/matmul-rank-n2m/commit/60575ad1a861d9fc5be5e3cef1a6b4f3876be4af), dem ersten Commit mit der Auftragsdatei (gemergt in `420610e`). Programme und Ausgaben liegen in `erkundung/char2-allgemein/opus-kubik-fq/`. Der gescheiterte Teil steht in `versuche/V-KFQ-kubik-lemma-ueber-fq.md`.

Belegarten: **hergeleitet** (eigene Herleitung hier), **nachgerechnet** (Programm in diesem Ordner), **übernommen** (Quelle genannt, nicht neu geprüft).

## 1. Ergebnis

| Aussage | Belegart | Bedingung |
|---|---|---|
| G_ij(α + τβ) = (τ − τ^q)(α_iβ_j − α_jβ_i) für G_ij = X_i^q X_j − X_i X_j^q, alle α, β ∈ F_q³ | hergeleitet, nachgerechnet (q = 2, 3, 4, 5) | τ^q ≠ τ |
| q + 1 ist der kleinste Grad einer Form, die auf ganz P²(F_q) verschwindet; in diesem Grad sind es genau die drei G_ij | nachgerechnet (q = 2, 3, 4, 5) | – |
| J_q P_{q+1} ⊂ S mit J₀ = J, J₁ = H, J₂ = W, J₃ = I, J_{k+1} = {h ∈ J_k : a₁h, a₂h ∈ J_k} | hergeleitet | nur Definitionen |
| **3 dim J_q − dim J_{q+1} ≤ u_S ≤ g + 2d − q_Y** über F_q; für q = 3: **3w − w′ ≤ u_S ≤ g + 2d − q_Y** | hergeleitet | F_q-rationale linke Faktoren; übernommen: Θ injektiv auf J³₀, Lean `first_budget` |
| Keine Dimensionsidentität für w; vorhanden in Lean: w ≥ 3s − 3n + dim HP₁, also w ≥ s − 2v | übernommen (Lean `finrank_HP1_le`), hergeleitet (Folgerung) | – |
| **R_{F₃}(⟨3,2,m⟩) ≥ 3303m/680 ≈ 4,8574 m**, über 1626/335 ≈ 4,8537 und 165/34 ≈ 4,8529 | hergeleitet, Zertifikat exakt nachgerechnet | Lemma oben und übernommene Lean-Zeilen |
| Kein exakter ternärer Rang bis m = 80; bei (17, 83) überstehen 12 DIM-Profile | nachgerechnet | Profilarithmetik, keine Zerlegungen |
| Gegenprobe an acht ternären Verfahren: Lemma gilt, ist aber überall leer (s = w = 0) | nachgerechnet | – |

Die Steigung 3303/680 ist nicht 39/8. Es fehlt eine Schranke, die w nahe an s bringt (§6).

## 2. Eingänge

**Übernommen.**
- Definitionen von J, H, W, I, S = JP₁, C, Ω, Y, P_j, Θ und Δ aus `chatgpt-restprofile-9-11.md` §0 und `chatgpt-steigung-39-8.md` §1. Dort sind auch DIM1 x = v + g + 2d + 2e + h* und DIM2 5s = 3m − 8x + 10g + 15d + 15e + 5h* angegeben, nach `slope_dimension_identities` und `koszul_defects_nonneg` (Lean, ohne Annahme an die Charakteristik).
- Θ(j) = Σ b_i j_i ist auf J³₀ injektiv (`lean/YangBounds/K327Decomp.lean`, wie in `chatgpt-steigung-39-8.md` §1 zugeordnet).
- `lean/YangBounds/SlopeBrentImage.lean`, `first_budget`: u_S + q_Y ≤ g + 2d unter `Moves alg M` und `Scaled M`, ohne Annahme an die Charakteristik. Dabei ist u_S = dim(S ∩ U) (`SlopePairSpace.lean`, `USp`). Wegen S ⊂ K′ ist das dim(S ∩ F^Ω).
- `lean/YangBounds/Slope558.lean`, `slope_1626_moving` (2 ≠ 0), mit den Zeilen
  - h7: bE + EE + q_Y ≤ 2(g + 2d),
  - h11: 2s + bE + aS + 2EE ≤ 6(g + 2d),
  - h15: 5s ≤ 6bE + 6v + q_Y + 3EE.
- `lean/YangBounds/SlopeFifteen.lean`: `Isp` ist genau I = {h ∈ W : a₁h, a₂h ∈ W}. `finrank_HP1_le` lautet dim HP₁ + 3s ≤ 3n + w. `inner_space_bound` lautet n + 3 + 3s ≤ 3n + w für n ≥ 2. `cube_mul_mem_J` lautet I P₃ ⊂ J.

Alle genannten Lean-Sätze liegen im Hauptbaum `lean/`. Ob jeder davon in einem geprüften Endsatz steckt, habe ich nicht verfolgt. Lean habe ich nicht gebaut.

## 3. Frage 1: Identität, Rahmen, Einbettung

### 3.1 Die Moore-Identität

**Hergeleitet.** Seien α, β ∈ F_q³ und v = α + τβ mit τ^q ≠ τ. Weil die Einträge von α, β in F_q liegen, gilt v_i^q = α_i + τ^q β_i. Damit
G_ij(v) = (α_i + τ^qβ_i)(α_j + τβ_j) − (α_i + τβ_i)(α_j + τ^qβ_j) = (τ − τ^q)(α_iβ_j − α_jβ_i).
Der Faktor τ − τ^q hängt nicht von der Stelle ab. Es ist bis aufs Vorzeichen die Moore-Determinante der Spalten (X_i, X_j). Für q = 2 ist G_ij = X_iX_j(X_i + X_j), und τ − τ² = τ(1 + τ). Das ist die Identität (1) des binären Lemmas.

**Nachgerechnet** (`moore.py`, Ausgabe `moore-ausgabe.txt`):
- Die Identität gilt für alle q⁶ Paare (α, β) und je sechs zufällige τ außerhalb F_q, für q = 2, 3, 4, 5. Es gibt null Abweichungen.
- Die Formen vom Grad D, die auf allen q² + q + 1 Punkten von P²(F_q) verschwinden, haben für D ≤ q die Dimension 0 und für D = q + 1 die Dimension 3.

**Hergeleitet.** Jede Identität dieser Art, F(α + τβ) = κ(τ)·(α × β)_k für alle α, β, ergibt bei β = 0, dass F auf allen F_q-Punkten verschwindet. Nach der Rechnung oben hat F dann mindestens den Grad q + 1. Ein Gegenstück niedrigeren Grades gibt es also nicht.

### 3.2 Rahmen

**Hergeleitet aus den Lean-Definitionen.** In `brent_slope_lengths` (`Slope558.lean`) entsteht der Rahmen aus einer Zerlegung über K = F₃ in drei Schritten:
1. Basiswechsel nach RatFunc K und Streichen der Nullterme.
2. `frame_gen` (`FamFrame.lean`). Das ist `changeBasis` mit festen Matrizen S, T, also α_k(A) ↦ α_k(S A T), und danach `scaleAlg`, eine Stellenskalierung.
3. `exists_moving_frame` (`SlopeFrame.lean`) mit der Scherung T = [[1, z], [0, 1]].

Die linke Koeffizientenmatrix an einer Stelle t ist also μ_t·S′[α_t | β_t]D. Dabei sind S′ und D gemeinsame invertierbare Matrizen, μ_t ein Stellenskalar und [α_t | β_t] über F₃. Die erste Spalte ist proportional zu S′(φα_t + ψβ_t) mit φ = D₁₁ + zD₁₂ und ψ = D₂₁ + zD₂₂ (erste Spalte plus z mal zweite Spalte, wie `shearedA`), also proportional zu S′(α_t + τβ_t) mit τ = ψ/φ. τ ist nicht konstant in z, also τ ∉ F₃ und τ³ ≠ τ.

Nach Normierung ist a(t) = S′(α_t + τβ_t)/λ_t. Daraus folgt:
- G_ij ∘ S′⁻¹ ausgewertet bei a(t) ergibt (τ − τ³)(α_t × β_t)_k / λ_t⁴.
- Die bewegte Normale a × b ist cof(S′)·det(D)·(α_t × β_t) mal einem Stellenskalar ≠ 0 auf Ω.
- Auf Y ist [α_t | β_t] vom Rang eins, also v_t proportional zu einem F₃-Punkt, und G verschwindet dort.

Wie über F₂ haben die drei Quartikenmultiplikatoren und die drei Normalenkomponenten auf jedem Raum X³ denselben Rang: Feste invertierbare Mischung und Stellenfaktoren ≠ 0 ändern den Rang nicht.

### 3.3 Einbettung und Tiefe

**Hergeleitet.** Für k ≥ 1 gilt J_k P₁ ⊂ J_{k−1}, denn h, a₁h, a₂h ∈ J_{k−1}. Induktiv folgt J_k P_k ⊂ J und J_k P_{k+1} ⊂ JP₁ = S. Für Formen vom Grad q + 1 braucht man also X = J_q:
- q = 2: X = W (W P₃ ⊂ S, wie im binären Lemma),
- q = 3: X = I (I P₄ ⊂ S),
- allgemein: q Stufen unter J, also q − 1 Stufen unter H.

Lean hat die Vorstufe I P₃ ⊂ J (`cube_mul_mem_J`) und I P₄ ⊂ K′ (`quart_mul_mem_Kprime`). I P₄ ⊂ S ist schärfer.

### 3.4 Das Lemma

**Hergeleitet.** Es gilt ΘΔ(f, g, k) = b₀(a₁f + a₂g) + b₁(−f + a₂k) + b₂(−g − a₁k) = −N₂f + N₁g − N₀k, mit N = a × b = (a₁b₂ − a₂b₁, a₂b₀ − b₂, b₁ − a₁b₀). Für (f, g, k) ∈ J_q³ (q ≥ 1) liegen die Komponenten von Δ in J, und ihre gewichtete Summe ist null. Also gilt Δ(J_q³) ⊂ J³₀. Der Kern von Δ auf J_q³ ist {(a₂k, −a₁k, k) : k ∈ J_q, a₁k, a₂k ∈ J_q} ≅ J_{q+1}. Θ ist auf J³₀ injektiv. Daher hat die Normalenabbildung auf J_q³ den Rang 3j_q − j_{q+1}, und die Quartikenmultiplikate von J_q haben denselben Rang. Sie liegen nach §3.3 in S und verschwinden auf Y. Mit `first_budget` folgt

  **3 j_q − j_{q+1} ≤ u_S ≤ g + 2d − q_Y**,  für q = 3: **3w − w′ ≤ u_S ≤ g + 2d − q_Y**, w′ = dim J₄.

Wegen j_{q+1} ≤ j_q ist die schwache Form 2w + q_Y ≤ g + 2d.

Das Lemma braucht F₃ nur bei den linken Faktoren. Rechte Faktoren und Ausgaben sind beliebig, wie über F₂ (Fable §6). Der Satz ist nicht in Lean.

## 4. Frage 2: Ungleichung und Dimensionsidentität

**Hergeleitet.** DIM1 und DIM2 enthalten n und s, aber kein w. h* = ρ_J − (3n − s) ist der Koszul-Defekt der J-Stufe, und ρ_J = 3m − dim S kommt über Brent. Auf der H-Stufe gilt analog:
- Es ist ρ_H := dim H³₀ = 3n − dim HP₁, und Δ(W³) ⊂ H³₀ hat den Rang 3s − w.
- Also w = 3s − ρ_H + h*₂ mit h*₂ ≥ 0, das heißt w ≥ 3s − 3n + dim HP₁. Das ist genau Lean `finrank_HP1_le`.

Eine Dimensionsidentität für w bräuchte eine Formel für dim HP₁ aus Brent, so wie dim S = r − 3m − g für J. Die gibt es im Repo nicht. In `lean/YangBounds/` (`SlopeDimensions.lean`, `SlopeFifteen.lean`, `SlopeSixteen*.lean`) und unter `erkundung/steigung-bauplan/` (Pakete c und f) habe ich nur gefunden:
- die obige Ungleichung,
- `inner_space_bound` (w ≥ s − 2v + 3 bei n ≥ 2),
- `inner_dim_le_one` (w ≤ 1 bei s ≤ 4) und `HP2_le_of_inner`. Diese beiden sind obere Schranken und helfen hier nicht.

Mit dim HP₁ ≥ n ergibt sich nur

  **N1: w ≥ s − 2v** (hergeleitet; Lean mit +3 bei n ≥ 2).

Zusammen mit dem Lemma: 2(s − 2v) + q_Y ≤ g + 2d.

**Zusätzlich hergeleitet, mit Prosa-Eingängen:** Für eine Relation (h₀, h₁, h₂) ∈ H³₀ gibt ψ angewandt auf h₀ + a₁h₁ + a₂h₂ = 0 mit der Liftidentität aus `chatgpt-restprofile-9-11.md` (2):

  c₁h₁ + c₂h₂ ∈ ℬ + a₁ℬ + a₂ℬ + u₁(H)|_Ω + u₂(H)|_Ω.

(h₁, h₂) ↦ c₁h₁ + c₂h₂ ist injektiv (übernommen, ebenda §0), und h₀ ist durch h₁, h₂ bestimmt. In zwei guten Richtungen gerechnet, mit ε ≤ g + 2d aus (3) der Quelle (übernommen, Prosa), folgt ρ_H ≤ 3B + 2(g + 2d). Damit gilt N2: w ≥ 3s − 3B − 2(g + 2d). Fable §4 ist der Sonderfall g = d = 0: Dort ist HP₁ direkt, und s = 0 wird erzwungen. Für N2 setze ich bE (Lean) = B (Prosa). Das habe ich nur aus `finrank_HE_add_bE_n` (dim ker ψ|_H + bE = n) abgelesen.

## 5. Frage 3: Steigung über F₃

**Hergeleitet, Zertifikat exakt nachgerechnet** (`lp_steigung.py`, Ausgabe `lp_steigung-ausgabe.txt`). Normiere m = 1 und minimiere x = 5r − 24m über alle nichtnegativen Profile. Nebenbedingungen sind DIM1, DIM2, h7, h11, h15, das Lemma und N1:

| Variante | Zeilen | Steigung |
|---|---|---|
| A | Lean-Zeilen von `slope_1626_moving` | 1626/335 ≈ 4,85373 (Kontrolle) |
| B0 | nur DIM, Lemma (ohne q_Y), N1 | 29/6 ≈ 4,8333, unter 165/34 |
| **Bq** | **A, Lemma 2w + q_Y ≤ g + 2d, N1** | **3303/680 ≈ 4,85735** |
| Cq | Bq und N2 (Prosa) | 277/57 ≈ 4,85965 |
| D | A und Lemma mit der Hypothese w = s | 39/8 = 4,875 |

Zertifikat für Bq, alles im Rahmen von §3.2:

  21/136·h11 + 7/272·h15 + 7/272·(Lemma) + 11/272·(N1) + 13/136·(DIM2), mit DIM1 eingesetzt,

ergibt 272x ≥ 78m + 65g + 518e + 194h* + 63EE + 42aS + 3w, also x ≥ 39m/136. Mit x = 5r − 24m folgt **680 r ≥ 3303 m**. Weil `brent_slope_lengths` jede Zerlegung über F₃ auf einen solchen Rahmen gleicher oder kleinerer Länge bringt, gilt R_{F₃}(⟨3,2,m⟩) ≥ 3303m/680. Das hängt an:
1. dem Lemma §3.4 (hier hergeleitet, nicht gegengelesen, nicht in Lean),
2. der Injektivität von Θ und den Lean-Zeilen aus §2 (übernommen).

Die Prosa-Budgets u_S ≤ d + q, q ≤ g + d aus `chatgpt-steigung-39-8.md` werden nicht gebraucht, weil `first_budget` sie ersetzt. h7 und w ≤ s werden im Zertifikat nicht gebraucht.

**Vergleich (übernommen):** Ivanov gibt bei Q = 3 die Steigung 4,44. B-043 gibt 165/34 über jedem Körper und 1626/335 bei 2 ≠ 0. 3303/680 liegt über beiden.

**Ganzzahlig, nachgerechnet** (`ilp_laengen.py`, Ausgabe `ilp_laengen-ausgabe.txt`). Für 12 ≤ m ≤ 80 habe ich die kleinste Länge bestimmt, für die ein ganzzahliges Profil die Zeilen erfüllt, mit N1 + 3 bei n ≥ 2.
- Die Lemma-Zeilen heben sie gegenüber dem Maximum aus Yang + 7 (B-040), ⌈1626m/335⌉ und den Lean-Zeilen allein um eins, bei m = 28, 35, 42, 48, 49, 55, 56, 62, 63, 69, 70, 76, 77.
- Sie erreichen nirgends die obere Schranke 5m − ⌊2m/25⌋ (B-043, Körper mit mehr als zwei Elementen).
- Einen ternären exakten Rang, den es über jedem Körper nicht gibt, liefert das also bis m = 80 nicht.
- Bei (m, r) = (17, 83) überstehen 12 der 50 Profile, die A übersteht, darunter das A-Profil (6,0,0,0,1,6,0). Das binäre Argument dagegen (3n ≤ m, Fable §4) habe ich für Charakteristik 3 nicht geprüft.
- Bei m = 14 reproduzieren die Zeilen die Länge 69.

## 6. Woran es hängt

**Hergeleitet aus der LP-Tabelle** (`lp_steigung-ausgabe.txt`, Schwelle). Über F₂ sitzt das Lemma auf W, und s steht direkt in DIM2. Über F₃ sitzt es eine Stufe tiefer, und die einzige Brücke ist die Kernzählung w ≥ s − 2v. Eine Schranke w ≥ s − λv mit kleinerem λ hebt die Steigung stetig an: λ = 1 gibt 345/71 ≈ 4,859, λ = 1/2 gibt 180/37 ≈ 4,865, λ = 0 gibt 39/8. Gebraucht würde eine untere Schranke für dim HP₁ (gleichwertig eine obere für ρ_H) in den Profilgrößen, also eine Brent-Identität der H-Stufe wie dim S = r − 3m − g für J. Über ψ gibt es eine Prosa-Schranke (N2, 277/57). Eine Schranke mit λ = 0 müsste HP₁ fast direkt machen, dim HP₁ ≥ n + 2v. Das gilt bisher nur bei g = d = 0.

**Allgemeines q** (nachgerechnet, LP mit Gleitkomma, nur q = 3 mit exaktem Zertifikat). Die Kernzählung gibt j_q ≥ s − (2^{q−1} − 2)v. Damit ergibt sich:
- q = 5: ≈ 4,85440; q = 7: ≈ 4,85389, beides knapp über 1626/335.
- q = 4: ≈ 4,85452; q = 8: ≈ 4,85303, beides knapp über 165/34. Hier wurden die Lean-Zeilen der Charakteristik 2 aus `slope_165_moving` verwendet.
- q = 2: 39/8, das binäre Ergebnis.

Der Gewinn verschwindet mit wachsendem q.

## 7. Gegenprobe an ternären Verfahren

**Nachgerechnet** (`gegenprobe_f3.py`, Ausgabe `gegenprobe_f3-ausgabe.jsonl`). Rahmen über GF(3⁹) mit zufälligen M ∈ GL₃, G ∈ GL₂ und τ = G₁₀/G₀₀ ∉ F₃, drei Startwerte. Verfahren mit Koeffizienten, die modulo 3 sinnvoll sind:
- `katalog-export/bausteine/3x2x3-r15-z-hk3`, `…4-r20-z-hk4`, `…5-r25-z-hk5`,
- `3x2x13-r64-z2-q13` bis `3x2x16-r79-z2-q16` (Z[1/2], 1/2 ↦ 2),
- `3x2x25-r123-gf3-gf3_25`.

Geprüft je Lauf:
- Brent vor und nach dem Rahmenwechsel, DIM1, DIM2, dim A = d,
- die Moore-Identität an jeder Stelle, Quartiken null auf Y, I P₄ ⊂ S,
- Quartikbild von I in S ∩ F^Ω,
- die Ränge auf I³, W³ und H³ (Normalen gleich Quartiken gleich 3 dim J_k − dim J_{k+1}),
- Quartikbild von W in SP₁,
- die Kette 3w − w′ ≤ u_S ≤ d + q ≤ g + 2d.

Alle Prüfungen sind wahr, mit gleichen Werten über die drei Startwerte. **Die Ungleichung ist aber überall leer:** In allen acht Verfahren ist s = w = w′ = u_S = g = d = 0 (n = 0, 1, 3 oder 6). Nicht leer ist nur die Ersatzprobe auf H³. Dort haben Normalen und Moore-Quartiken in jedem Verfahren denselben Rang 3n − s (3, 9 oder 18). Das prüft Identität, Stellenfaktor und Θ-Injektivität an echten ternären Daten, aber nicht die Einbettung in S. Ein ternäres Verfahren mit w > 0 habe ich nicht gebaut.

## 8. Reproduktion

```
cd erkundung/char2-allgemein/opus-kubik-fq
python3 moore.py                      # Identität und Mindestgrad
python3 lp_steigung.py                # LP-Varianten, Zertifikate, allgemeines q
python3 ilp_laengen.py 80             # ganzzahlige Längen, Profile bei (17, 83)
cd ../..
B=katalog-export/bausteine
for s in 1 2 3; do python3 char2-allgemein/opus-kubik-fq/gegenprobe_f3.py $s \
  $B/3x2x3-r15-z-hk3.json $B/3x2x4-r20-z-hk4.json $B/3x2x5-r25-z-hk5.json \
  $B/3x2x13-r64-z2-q13.json $B/3x2x14-r69-z2-q14.json $B/3x2x15-r74-z2-q15.json \
  $B/3x2x16-r79-z2-q16.json $B/3x2x25-r123-gf3-gf3_25.json; done
```

Python 3 mit numpy und scipy (nur für LP und ILP). Laufzeit zusammen unter 20 Sekunden. `gf.py` ist die Körperarithmetik.

## 9. Was ich nicht getan habe

- Lean nicht gebaut und das Lemma §3.4 nicht formalisiert. Eine Formalisierung läge nahe, weil `Isp`, `cube_mul_mem_J`, `first_budget` und die Injektivität von Θ schon vorhanden sind. Neu wäre die Moore-Identität für F₃-rationale linke Faktoren im bewegten Rahmen.
- Die übernommenen Lean-Sätze nicht an der Quelle auf Vollständigkeit ihrer Annahmen geprüft, außer den gelesenen Signaturen. Bei `frame_gen` habe ich nur `changeBasis` und `scaleAlg` gelesen.
- N2 und damit 277/57 hängen an Prosa-Budgets und an der Gleichsetzung bE = B. Beides nicht gegengelesen.
- Keine Profilfilter jenseits der genannten Zeilen bei (17, 83), keine Brent-Suche, kein Status, keine Einreichung.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen, Rechenblöcke unter einer Minute.
