Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Fables Punktsatz (Dreigeradenfall)

Quelle: Antigravity, Gemini 4 Neon, Reasoning-Stufe hoch, 12.12.2026; gelesen am Commit a5496c5f. Die Befehlszeilen der Sitzung sind weggelassen; der Text ist unverändert.

**Urteil: trägt.** (Kein fehlerhafter Schritt; eine kleine Auslassung in der Klassifikation — der Typ `(1; 0, 0, 0)` — ist wegen `V_c = W₁ + W₂ + W₃` ohnehin ausgeschlossen.)

Bezug: [fable-dichte-bloecke-codes.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md) (§2, Z. 67–71, und §3 „Punktsatz“, Z. 96–101, Stand Commit `a5496c5f109476f95cb09bcdb898197a7651236e`).

---

### 1. Ist die Klassifikation der Dreiunterraumsysteme richtig wiedergegeben?

**Ja** (über jedem Körper `K`, einschließlich `F₂` und beliebiger Charakteristik).

Ein endliches Dreiunterraumsystem `(V; W₁, W₂, W₃)` (Darstellung des `D₄`-Köchers mit injektiven Abbildungen `W_i → V`) zerfällt eindeutig in direkte Summanden aus genau **9** unzerlegbaren Isomorphietypen (5 bis auf Permutation der drei Geraden):

- `(1; 0, 0, 0)` (1 Typ): `V = K`, `W₁ = W₂ = W₃ = 0`,
- `(1; 1, 0, 0)` und Permutationen (3 Typen): 1D-Unterraum in genau einem `W_i`,
- `(1; 1, 1, 0)` und Permutationen (3 Typen, **Kanten**): 1D-Unterraum in genau zwei `W_i`,
- `(1; 1, 1, 1)` (1 Typ, **Triade**): 1D-Unterraum in allen drei `W_i`,
- `(2; 1, 1, 1)` (1 Typ): `V = K²` mit drei paarweise verschiedenen Geraden `W₁ = ⟨u⟩`, `W₂ = ⟨v⟩`, `W₃ = ⟨u + v⟩`.

Da `V_c` nach §2 der Spann der Spalten am Punkt `c` ist, gilt `V_c = W₁ + W₂ + W₃`. Damit kann `(1; 0, 0, 0)` nicht als Summand auftreten (und würde (B1) ohnehin um 2 verletzen). Die übrigen vier Familien entsprechen genau Fables Aufzählung (wobei `(1; 1, 0, 0)` bis auf Permutation der drei Indizes steht).

---

### 2. Verletzen `(1; 1, 0, 0)` und `(2; 1, 1, 1)` (B1) tatsächlich je um eins?

**Ja.** Da die Spalten auf jeder der drei Geraden durch `c` linear unabhängig sind, entspricht die Abbildung `e_t ↦ b_t = a_t ⊗ η_t` (nach Basiswahl in den `W_i`) der kanonischen linearen Abbildung

`Φ : W₁ ⊕ W₂ ⊕ W₃ → V_c ⊗ x_c^⊥`, `(w₁, w₂, w₃) ↦ w₁ ⊗ η₁ + w₂ ⊗ η₂ + w₃ ⊗ η₃`.

Dabei ist `dim(x_c^⊥) = 2`, und für drei verschiedene Geraden durch `c` sind `η₁, η₂, η₃ ∈ x_c^⊥ \ {0}` paarweise linear unabhängig; also bilden `η₁, η₂` eine Basis von `x_c^⊥` und `η₃ = α η₁ + β η₂` mit `α, β ≠ 0`. Bedingung (B1) heißt `coker Φ = 0`, und `Φ` ist additiv bezüglich direkter Summen von Dreiunterraumsystemen. Die Kodimension `dim(coker Φ) = 2 dim V − dim(im Φ)` auf den einzelnen unzerlegbaren Typen lautet:

- **`(1; 1, 0, 0)`:** `dim(V ⊗ x_c^⊥) = 2`, `im Φ = ⟨v ⊗ η₁⟩` hat Dimension 1. Verletzung: `2 − 1 = 1`. (Analog für die beiden Permutationen.)
- **`(2; 1, 1, 1)`:** `dim(V ⊗ x_c^⊥) = 4`. Das Bild wird aufgespannt von `u ⊗ η₁`, `v ⊗ η₂` und `(u + v) ⊗ (α η₁ + β η₂) = α(u ⊗ η₁) + β(u ⊗ η₂) + α(v ⊗ η₁) + β(v ⊗ η₂)`. Weil `α, β ≠ 0` (über jedem Körper `K`), kommen die Basisvektoren `u ⊗ η₂` und `v ⊗ η₁` nur im dritten Vektor mit nichtverschwindenden Koeffizienten vor; die drei Vektoren sind also linear unabhängig. Daher `dim(im Φ) = 3` und Verletzung: `4 − 3 = 1`.
- **Kante `(1; 1, 1, 0)`:** `im Φ = ⟨v ⊗ η₁, v ⊗ η₂⟩ = V ⊗ x_c^⊥`, also `dim(coker Φ) = 0`, `dim(ker Φ) = 0`. (Analog für die Permutationen.)
- **Triade `(1; 1, 1, 1)`:** `im Φ = ⟨v ⊗ η₁, v ⊗ η₂, v ⊗ η₃⟩ = V ⊗ x_c^⊥`, also `dim(coker Φ) = 0`, `dim(ker Φ) = 1`.

---

### 3. Schluss für (B1) und `δ_c`

Wegen der Additivität von `coker Φ` gilt `dim(coker Φ) = 0` genau dann, wenn kein Summand der Typen `(1; 1, 0, 0)` (oder Permutationen) und `(2; 1, 1, 1)` auftritt — also genau dann, wenn `(V_c; W₁, W₂, W₃)` direkte Summe aus Kanten und Triaden ist.

Skaliert man die drei paarweise unabhängigen `η_i` so, dass `η₁ + η₂ + η₃ = 0` gilt, ergibt `w₁ ⊗ η₁ + w₂ ⊗ η₂ + w₃ ⊗ (−η₁ − η₂) = (w₁ − w₃) ⊗ η₁ + (w₂ − w₃) ⊗ η₂ = 0` unmittelbar `w₁ = w₂ = w₃ ∈ W₁ ∩ W₂ ∩ W₃`, also stets `ker Φ ≅ W₁ ∩ W₂ ∩ W₃`. Unter (B1) folgt somit

`δ_c = dim Dep_c = |Ω_c| − 2 dim V_c = dim(ker Φ) = dim(W₁ ∩ W₂ ∩ W₃)`,

was auf einer direkten Summe aus Kanten (Schnitt 0) und Triaden (Schnitt 1D) exakt die Anzahl der Triaden ist. Der gesamte Schritt im Dreigeradenfall trägt ohne Reparatur.
