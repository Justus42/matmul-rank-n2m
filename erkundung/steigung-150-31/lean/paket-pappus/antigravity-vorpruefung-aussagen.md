Außerhalb der Stufen, ungeprüft, kein Status.

# Vorprüfung der Pappus-Aussagen

Geprüft wurden ausschließlich die Aussagen (ohne Beweise, ohne Build, ohne Literatur) auf Grundlage der vier Dateien:

- `lean/MatMulRank/Definitions.lean` (`BilinearAlgorithm`, `tensorRank`)
- `erkundung/steigung-150-31/lean/paket-pappus/PappusAsymptotic.lean` (`rankSlope`, `tendsto_rankSlope`)
- `erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`
- `erkundung/steigung-150-31/lean/paket-pappus/PappusLift99Three.lean`

## Vorabprüfung der Grunddefinitionen

### 1. Format von `tensorRank K 3 2 m`

In `lean/MatMulRank/Definitions.lean` (Z. 41–46, 53–54):

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

Für `(n, l, m) = (3, 2, m)` ist `A : Matrix (Fin 3) (Fin 2) K` eine `(3×2)`-Matrix, `B : Matrix (Fin 2) (Fin m) K` eine `(2×m)`-Matrix und `A * B : Matrix (Fin 3) (Fin m) K` das gewöhnliche Mathlib-Matrixprodukt (`Mathlib.Data.Matrix.Mul`). Die Komponenten `alpha k` und `beta k` sind `K`-lineare Funktionale, `coeff k` feste `(3×m)`-Matrizen, sodass jeder Summand `(alpha k A * beta k B) • coeff k` ein bilinearer Rang-1-Term ist. Auch über endlichen Körpern (einschließlich `𝔽₂`) ist die punktweise Gleichheit `∀ A B, ...` für bilineare Abbildungen exakt gleichwertig zur Tensorgleichheit, weil bilineare Abbildungen durch ihre Werte auf Paaren von Basismatrizen eindeutig bestimmt sind. `tensorRank K 3 2 m` ist also exakt der Rang von `(3×2-Matrix) × (2×m-Matrix)`, d. h. `R(⟨3,2,m⟩)`, und kein anderes Format.

### 2. Bedeutung von `∃ a : K, a ≠ 0 ∧ a ≠ 1`

Da `[Field K]` in Mathlib `0 ≠ 1` garantiert (`Nontrivial K`), sind `0` und `1` stets zwei verschiedene Elemente von `K`. Die Existenz eines Elements `a : K` mit `a ≠ 0 ∧ a ≠ 1` ist daher logisch äquivalent dazu, dass `K` mindestens drei paarweise verschiedene Elemente besitzt (`|K| ≥ 3`, d. h. genau alle Körper außer `𝔽₂`).

### 3. Mögliche Entartung von `tensorRank`

`tensorRank K n l m` ist als `sInf` in `ℕ` definiert. In Mathlib gilt zwar die Konvention `sInf ∅ = 0`, doch die Menge `{r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}` ist niemals leer: Der Standard-Algorithmus (Schulmultiplikation) liefert für alle `K, n, l, m` einen gültigen `BilinearAlgorithm K n l m (n * l * m)` (Projektion einzelner Einträge als `alpha`/`beta`, Matrixeinheiten als `coeff`). Damit liefert `sInf` stets das echte Minimum der nichtleeren Menge; der Sonderfall `sInf ∅ = 0` tritt nie ein.

Für `n = 3, l = 2` und `m ≥ 1` kann `tensorRank K 3 2 m` außerdem nicht `0` sein: Bei `r = 0` ist die leere Summe über `Fin 0` gleich der Nullmatrix, während das Produkt der Matrixeinheiten `E_{0,0} * E_{0,0}` den `(0,0)`-Eintrag `1 ≠ 0` hat (da `[Field K]`). Obere Schranken werden also nicht durch eine Entartung auf `0` trivial wahr. (Für `m = 0` ist `tensorRank K 3 2 0 = 0`, was dem Nulltensor `⟨3,2,0⟩` entspricht.)

### 4. Grenzwertaussage (`Tendsto`, Division bei `m = 0`, `rankSlope`, Brüche in `ℝ`)

In `PappusHeadline.lean` lautet die Konvergenzformulierung:

```lean
Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L)
```

- **Division bei `m = 0`:** In Lean/Mathlib ergibt `(tensorRank K 3 2 0 : ℝ) / (0 : ℝ)` den Konventionswert `0 / 0 = 0` in `ℝ`. Der Filter `atTop` auf `ℕ` betrachtet jedoch nur Endstücke `m ≥ N` (insbesondere `m ≥ 1`), sodass der Funktionswert bei `m = 0` weder die Konvergenz noch den Grenzwert `L` beeinflusst.
- **Eindeutigkeit von `L`:** Da `ℝ` ein Hausdorff-Raum ist, legt `Tendsto ... atTop (𝓝 L)` den Grenzwert `L` eindeutig fest. Ein `∃ L : ℝ, Tendsto ... ∧ P L` entspricht daher genau der Aussage, dass die Folge gegen einen Grenzwert `L` konvergiert und dieser `P L` erfüllt.
- **Reelle Brüche:** In Ungleichungen wie `626 / 129 ≤ L`, `L ≤ 79 / 16`, `1626 / 335 ≤ L`, `L ≤ 123 / 25` und `rankSlope K ≤ 54 / 11` hat die jeweils andere Seite den Typ `ℝ`. Lean elaboriert die Brüche daher als Division in `ℝ`, nicht als abgerundete Ganzzahldivision in `ℕ`.
- **Definition von `rankSlope`:** In `PappusAsymptotic.lean` (Z. 65–66, 74–75):

```lean
noncomputable def rankSlope (K : Type u) [Field K] : ℝ :=
  (rank_subadditive K).lim

theorem tendsto_rankSlope (K : Type u) [Field K] :
    Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 (rankSlope K)) :=
```

`rankSlope K` ist als Fekete-Infimum `(rank_subadditive K).lim` definiert; die Aussage `tendsto_rankSlope` (sowie `tendsto_rankSlope'` in `PappusHeadline.lean`, Z. 64–65) identifiziert `rankSlope K` mit dem (eindeutigen) Grenzwert `L` von `(tensorRank K 3 2 m : ℝ) / m` für `m → ∞`.

---

## Prüfung der sieben Aussagen

### 1. `ranks_13_to_16`

- **Englischer Satz:** „Over every field with at least three elements, R(⟨3,2,m⟩) = 64, 69, 74, 79 for m = 13, 14, 15, 16.“
- **Urteil:** **passt**
- **Lean-Zitat** (`erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`, Z. 28–30):
  ```lean
  theorem ranks_13_to_16 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
      tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧
        tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79 :=
  ```
- **Begründung:** Universell quantifiziert über jeden Körper `K` (in beliebigem Universum `u`) mit mindestens drei Elementen (`h : ∃ a : K, a ≠ 0 ∧ a ≠ 1`). Die Konjunktion behauptet exakt die vier Gleichungen `R(⟨3,2,m⟩) = 64, 69, 74, 79` für `m = 13, 14, 15, 16` über `MatMulRank.tensorRank`. Keine Abschwächung, keine Abweichung, keine Entartung.

### 2. `rank_16`

- **Englischer Satz:** „Over every field, R(⟨3,2,16⟩) = 79.“
- **Urteil:** **passt**
- **Lean-Zitat** (`erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`, Z. 34):
  ```lean
  theorem rank_16 (K : Type u) [Field K] : tensorRank K 3 2 16 = 79 :=
  ```
- **Begründung:** Quantifiziert ohne Zusatzannahme über jeden Körper `K` (einschließlich `𝔽₂`) und behauptet die exakte Gleichheit `tensorRank K 3 2 16 = 79` in `ℕ`. Entspricht dem englischen Satz genau.

### 3. `rank_lt_five_mul` und `rank_lt_five_mul_of_third`

- **Englischer Satz:** „R(⟨3,2,m⟩) < 5m for every field and m ≥ 16, and for fields with at least three elements and m ≥ 13.“
- **Urteil:** **passt**
- **Lean-Zitate** (`erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`, Z. 40–41 und Z. 48–49):
  ```lean
  theorem rank_lt_five_mul (K : Type u) [Field K] (m : ℕ) (hm : 16 ≤ m) :
      tensorRank K 3 2 m < 5 * m := by
  ```
  ```lean
  theorem rank_lt_five_mul_of_third (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
      (m : ℕ) (hm : 13 ≤ m) : tensorRank K 3 2 m < 5 * m := by
  ```
- **Begründung:** Beide Teilaussagen des englischen Satzes sind exakt abgebildet: strikte Ungleichung `<` in `ℕ` zwischen `tensorRank K 3 2 m` und `5 * m` für alle natürlichen Zahlen `m ≥ 16` über beliebigen Körpern bzw. für alle `m ≥ 13` über Körpern mit mindestens drei Elementen. Da `tensorRank` nicht auf `0` entarten kann, ist die strikte Ungleichung inhaltlich echt.

### 4. `rank_25_bounds`

- **Englischer Satz:** „Over fields with at least three elements, 122 ≤ R(⟨3,2,25⟩) ≤ 123.“
- **Urteil:** **passt**
- **Lean-Zitat** (`erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`, Z. 57–58):
  ```lean
  theorem rank_25_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
      122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123 :=
  ```
- **Begründung:** Quantifiziert über alle Körper mit mindestens drei Elementen und formuliert beide Schranken `122 ≤ tensorRank K 3 2 25` und `tensorRank K 3 2 25 ≤ 123` exakt in `ℕ`. Keine Abweichung und keine Trivialität.

### 5. `slope_bounds`

- **Englischer Satz:** „Over every field, R(⟨3,2,m⟩)/m converges to a limit L with 626/129 ≤ L ≤ 79/16.“
- **Urteil:** **passt**
- **Lean-Zitat** (`erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`, Z. 118–120):
  ```lean
  theorem slope_bounds (K : Type u) [Field K] :
      ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
        626 / 129 ≤ L ∧ L ≤ 79 / 16 :=
  ```
- **Begründung:** Über jeden Körper `K` existiert ein (wegen der Hausdorff-Eigenschaft von `ℝ` eindeutiger) reeller Grenzwert `L` der Quotienten `(tensorRank K 3 2 m : ℝ) / m` für `m → ∞` (der Wert bei `m = 0` ist für `atTop` unerheblich), und `L` liegt im reellen Intervall `[626/129, 79/16]` (reelle Division, keine `ℕ`-Division). Entspricht dem englischen Satz vollständig und eigenständig (ohne Rückgriff auf `rankSlope`).

### 6. `slope_bounds_of_third`

- **Englischer Satz:** „Over fields with at least three elements, the limit satisfies L ≤ 123/25, and 1626/335 ≤ L if 2 ≠ 0.“
- **Urteil:** **passt**
- **Lean-Zitat** (`erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean`, Z. 126–128):
  ```lean
  theorem slope_bounds_of_third (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
      ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
        626 / 129 ≤ L ∧ ((2 : K) ≠ 0 → 1626 / 335 ≤ L) ∧ L ≤ 123 / 25 :=
  ```
- **Begründung:** Über jedem Körper mit mindestens drei Elementen formuliert die Aussage die Existenz des (eindeutigen) Grenzwerts `L` von `R(⟨3,2,m⟩)/m`, die obere Schranke `L ≤ 123 / 25` sowie die bedingte untere Schranke `(2 : K) ≠ 0 → 1626 / 335 ≤ L`. Wichtig: `(2 : K) ≠ 0` ist ausdrücklich in `K` getypt (also Charakteristik `≠ 2`, nicht triviales `(2 : ℕ) ≠ 0` oder `(2 : ℝ) ≠ 0`). Die Lean-Aussage enthält zusätzlich die unbedingte untere Schranke `626 / 129 ≤ L` sowie die explizite Konvergenzaussage – sie sagt also sogar geringfügig mehr als der englische Satz, nicht weniger und nichts anderes.

### 7. `rankSlope_upper_54_11` und `rank99_bounds_of_third`

- **Englischer Satz:** „Over fields with at least three elements, L ≤ 54/11, and 477 ≤ R(⟨3,2,99⟩) ≤ 486.“
- **Urteil:** **passt**
- **Lean-Zitate** (`erkundung/steigung-150-31/lean/paket-pappus/PappusLift99Three.lean`, Z. 57–58 und Z. 43–44):
  ```lean
  theorem rankSlope_upper_54_11 (K : Type u) [Field K]
      (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : rankSlope K ≤ 54 / 11 := by
  ```
  ```lean
  theorem rank99_bounds_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
      477 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486 := by
  ```
- **Begründung:** Beide Sätze gelten für jeden Körper mit mindestens drei Elementen (`(K : Type*)` bindet wie `(K : Type u)` ein beliebiges Universum). `rank99_bounds_of_third` entspricht wörtlich `477 ≤ R(⟨3,2,99⟩) ≤ 486`. `rankSlope_upper_54_11` formuliert `rankSlope K ≤ 54 / 11` (mit reeller Division `54 / 11` in `ℝ`). Im Unterschied zu `slope_bounds` und `slope_bounds_of_third` steht `Tendsto` hier nicht direkt im Satz selbst; die Bedeutung als Schranke `L ≤ 54/11` für den Grenzwert `L` ergibt sich aus dem Zusammenspiel mit `tendsto_rankSlope` in `PappusAsymptotic.lean` (Z. 74–75) bzw. `tendsto_rankSlope'` in `PappusHeadline.lean` (Z. 64–65) und der Eindeutigkeit von Grenzwerten in `ℝ`. In diesem Verbund deckt das Paar den englischen Satz genau ab.

---

## Offene Fragen (nach Abbruchregel nicht weiterverfolgt)

1. **Namensbindung über Importe:** Nur die vier angegebenen Dateien wurden gelesen; es wurde nicht geprüft, ob importierte Module (`YangBounds.*`) die Bezeichner `tensorRank` oder `rankSlope` irgendwo überschatten (die Namespaces `MatMulRank.Pappus` / `MatMulRank.Pappus.Headline`, die Kommentare und die Verwendung von `tensorRank_eq_yangBounds` deuten auf `MatMulRank.tensorRank` aus `lean/MatMulRank/Definitions.lean` hin, wurden aber nicht durch einen Build verifiziert).
2. **Eigenständige Grenzwert-Formulierung für Punkt 7:** Anders als `slope_bounds` und `slope_bounds_of_third` in `PappusHeadline.lean` liegt `rankSlope_upper_54_11` in `PappusLift99Three.lean` und bezieht sich auf die Hilfsdefinition `rankSlope K` statt direkt auf `∃ L : ℝ, Tendsto ...`. Offen bleibt, ob eine entsprechende Headline-Version ohne `rankSlope` gewünscht ist.
3. **Mathlib-Definition von `Subadditive.lim`:** Die genaue Implementierung von `Subadditive.lim` in der vom Projekt verwendeten Mathlib-Version wurde nicht gelesen (insbesondere der Ausschluss von `m = 0` im Infimum); indirekt wird sie durch die Signatur von `tendsto_rankSlope` bestätigt.
4. **Build, Beweise und Axiome:** Gemäß Auftrag wurden weder Beweise noch `#print axioms`-Ausgaben geprüft und kein Lean-Build ausgeführt.
