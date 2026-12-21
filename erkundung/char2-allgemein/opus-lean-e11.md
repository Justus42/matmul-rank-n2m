Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11: die Räume HP_i des bewegten Rahmens in Lean (erster Abschnitt zu E₁₁)

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11.md`.
- **Lesestand:** `7d4aa64` (Merge von Pull Request #1866). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält. Hinzugefügt wurde er in `8395a7f`.
- **Verbrauch:** sechs Rechenblöcke, jeder unter dreißig Minuten:
  1. Werkzeugkette und Mathlib-Cache;
  2. `MovingSpaces` mit mehreren Übersetzungsläufen;
  3. `MovingFormal`;
  4. `MovingBudget`;
  5. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan;
  6. Wiederholung des Paketlaufs nach einer Kommentaränderung.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Kernrechnung in Lean, hier nur `rfl` für die Zahl der Monome), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Ein neues Paket `paket-e11` mit drei Modulen. Es importiert nur Mathlib und hängt nicht am Hauptbaum. Es formalisiert die Räume X·P_i des bewegten Rahmens **abstrakt**. Gegeben sind ein Körper K, eine kommutative K-Algebra A (in den Anwendungen F^r mit komponentenweisem Produkt) und drei Spalten a₀, a₁, a₂ ∈ A. Damit hängt nichts an m, am Profil oder an F₂. Die Sätze gelten für E₁₁, für C₁₂ und für die Profile bei m = 13 bis 15.

Erreicht (hergeleitet, in Lean):

1. **Räume und Dimensionen.** Definiert sind X·P₁, X·P_i, H = {h ∈ J : a_i h ∈ J}, die lineare Relationenmenge T, die formale Auswertung J ⊗ P₂ → J·P₂ und die Koszul-Abbildung T ⊗ P₁ → J ⊗ P₂. Bewiesen sind dim T + dim JP₁ = 3 dim J und, bei a₀ = 1, dim ker(T ⊗ P₁ → J ⊗ P₂) = dim H.
2. **Koszul-Schranke** (`koszul_bound`, a₀ = 1): dim JP₂ + 3 dim J ≤ 3 dim JP₁ + dim H. Das ist die obere Schranke aus `chatgpt-m15-frobenius-koszul.md` §1 vor dem Einsetzen der DIM-Identitäten. Mit ihnen folgt dim SP₁ ≤ 3m + d + e − 2g.
3. **Formale Seite auf H.** Formale Elemente von H ⊗ P_i sind Vektoren ternärer Formen vom Grad i. Ihr Auswertungsbild ist genau H·P_i (`map_fev`). Es gilt dim H·P_i + dim Rel_i = k · dim P_i, mit dim P_i = 1, 3, 6, 10. Dazu kommen Vielfache von Relationen, das Rang-zwei-Lemma (D·Q = B·R ⇒ D ∣ B) und das Annullatorverbot.
4. **Rahmeneingänge als Dimensionssätze.** E₁₁ bei (k_H, L) = (11, 21) (`e11_frame`), C₁₂-E1 bei (11, 20) (`c12_E1`), C₁₂-E2 bei (11, 21) (`c12_E2`, `c12_E2_cubic`). Die Voraussetzungen sind nur die Rahmendaten J, S = JP₁, C = SP₁ mit ihren Dimensionen, eine Basis von H und K35a. Das bestätigt in Lean die Lesart aus `opus-c12-eingaenge.md` (Teil 2, Punkt 1): Diese Budgets sind reine Dimensionsschranken.

Nicht erreicht: Astras Kubikbudget (§2 von `codex-astra-e11-c12-f2.md`) und die Reduktion auf (11, 21, 1, 1, 1). Begonnen habe ich davon nur die Teile, die als `e11_frame` und als C₁₂-Eingänge dastehen. Der nächste Abschnitt ist unten genau benannt.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `MovingSpaces.lean` | X·P₁, X·P_i, H, T, J ⊗ P₂, Koszul-Abbildung, Koszul-Schranke | `Mathlib` | 470 |
| `MovingFormal.lean` | Formen vom Grad i, formale Auswertung auf H, Dimensionsformel, Vielfache, Rang-zwei-Lemma, E1-Unabhängigkeit, Annullatorverbot | `YangBounds.MovingSpaces` | 367 |
| `MovingBudget.lean` | K35a, E₁₁ bei (11, 21), C₁₂-E1, C₁₂-E2 | `YangBounds.MovingFormal` | 321 |

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11` (Liste `char2-allgemein/lean`). Dazu kommen die beiden Pfade `erkundung/char2-allgemein/lean/paket-e11-module.txt` und `erkundung/char2-allgemein/lean/paket-e11/**` unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: drei Dateien kopiert.
- `lake build YangBounds.MovingSpaces YangBounds.MovingFormal YangBounds.MovingBudget`: „Build completed successfully (18255 jobs)“, ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die drei Module: `AXIOM-SUMMARY|theorems=153|nonstandard=0`. Davon entfallen 77 Sätze auf `MovingSpaces`, 51 auf `MovingFormal` und 25 auf `MovingBudget`, mitgezählt die automatisch erzeugten Hilfssätze. Jeder Satz hängt höchstens an `propext`, `Classical.choice` und `Quot.sound`. Die Hauptsätze (`koszul_bound`, `finrank_HP_add_Rel`, `e11_frame`, `c12_E1`, `c12_E2_cubic`) hängen an allen drei. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`. Die einzige Kernrechnung ist `rfl` für die Mächtigkeit von `Finset.Nat.antidiagonalTuple 3 i` bei i = 0, 1, 2, 3.

## Sätze im Wortlaut

Alle im Namensraum `YangBounds.MovingFrame`. Gemeinsame Variablen: `K` ein Körper, `A` eine kommutative `K`-Algebra und `a : Fin 3 → A`. `Pol` steht für `MvPolynomial (Fin 3) K`. Belegart: hergeleitet (Lean), wenn nicht anders vermerkt.

### `MovingSpaces.lean`

```lean
def mulP1 (X : Submodule K A) : Submodule K A := ⨆ i, X.map (LinearMap.mulLeft K (a i))
def HP (X : Submodule K A) : ℕ → Submodule K A
  | 0 => X
  | i + 1 => mulP1 a (HP X i)
def Hsp (J : Submodule K A) : Submodule K A := J ⊓ ⨅ i, J.comap (LinearMap.mulLeft K (a i))
def lin (a : Fin 3 → A) : (Fin 3 → A) →ₗ[K] A        -- (x_i) ↦ Σ a_i x_i
def Tsp : Submodule K (Fin 3 → A) := piU 3 J ⊓ LinearMap.ker (lin K a)
def eval2 : (Fin 6 → A) →ₗ[K] A                        -- Σ_k w_k x_k, w = (a₀², a₀a₁, a₀a₂, a₁², a₁a₂, a₂²)
def koszul : (Fin 3 → Fin 3 → A) →ₗ[K] (Fin 6 → A)     -- t ↦ (t₀₀, t₀₁+t₁₀, t₀₂+t₂₀, t₁₁, t₁₂+t₂₁, t₂₂)
def T3 : Submodule K (Fin 3 → Fin 3 → A) := piU 3 (Tsp a J)

theorem mulP1_sup (X Y : Submodule K A) : mulP1 a (X ⊔ Y) = mulP1 a X ⊔ mulP1 a Y
theorem le_mulP1 (h0 : a 0 = 1) (X : Submodule K A) : X ≤ mulP1 a X
theorem HP_sup (X Y : Submodule K A) (i : ℕ) : HP a (X ⊔ Y) i = HP a X i ⊔ HP a Y i
theorem HP_add (X : Submodule K A) (i j : ℕ) : HP a X (i + j) = HP a (HP a X i) j
theorem HP_monotone (h0 : a 0 = 1) (X : Submodule K A) : Monotone (HP a X)
theorem mulP1_Hsp_le (J : Submodule K A) : mulP1 a (Hsp a J) ≤ J
theorem HP_split {X J : Submodule K A} (g : A) (hJ : J = mulP1 a X ⊔ K ∙ g) (i : ℕ) :
    HP a J i = HP a X (i + 1) ⊔ HP a (K ∙ g) i

theorem map_lin : (piU 3 J).map (lin K a) = mulP1 a J
theorem finrank_Tsp [FiniteDimensional K J] :
    finrank K (Tsp a J) + finrank K (mulP1 a J) = 3 * finrank K J
theorem map_eval2 : (piU 6 J).map (eval2 K a) = mulP1 a (mulP1 a J)
theorem map_koszul_le : (T3 a J).map (koszul K) ≤ piU 6 J ⊓ LinearMap.ker (eval2 K a)
theorem ker_koszul_shape (h0 : a 0 = 1) {t : Fin 3 → Fin 3 → A} (ht : t ∈ T3 a J)
    (hk : koszul K t = 0) :
    t 2 1 ∈ Hsp a J ∧ t = ![![0, -a 2 * t 2 1, a 1 * t 2 1], ![a 2 * t 2 1, 0, -t 2 1],
      ![-a 1 * t 2 1, t 2 1, 0]]
theorem finrank_ker_koszul (h0 : a 0 = 1) [FiniteDimensional K J] :
    finrank K ↥(T3 a J ⊓ LinearMap.ker (koszul K)) = finrank K (Hsp a J)
theorem koszul_bound (h0 : a 0 = 1) [FiniteDimensional K J] :
    finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J ≤
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J)
theorem koszul_bound_T (h0 : a 0 = 1) [FiniteDimensional K J] :
    finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K (Tsp a J) ≤
      6 * finrank K J + finrank K (Hsp a J)
```

Dazu `finrank_map_add_inf_ker` (Rang-Nullität auf einem Unterraum, auch für verschiedene Universen), `piU`, `finrank_piU`, die Instanzen `HP_finiteDimensional`, `mulP1_finiteDimensional` und Hilfssätze.

### `MovingFormal.lean`

```lean
abbrev Pdeg (i : ℕ) : Submodule K Pol := homogeneousSubmodule (Fin 3) K i
def fev (a : Fin 3 → A) (h : Fin k → A) : (Fin k → Pol) →ₗ[K] A      -- f ↦ Σ_j f_j(a) h_j
def Fdeg (i : ℕ) : Submodule K (Fin k → Pol) := piU k (Pdeg K i)
def Rel (i : ℕ) : Submodule K (Fin k → Pol) := Fdeg K k i ⊓ LinearMap.ker (fev K a h)
def RankTwo {k : ℕ} (R : Fin k → Pol) : Prop := ∀ ℓ : Pol, ¬ ∀ j, ∃ c : K, R j = C c * ℓ

theorem mulP1_eq_span_mul (b : Fin 3 → B) (W : Submodule K B) :
    mulP1 b W = Submodule.span K (Set.range b) * W
theorem HP_eq_pow_mul (b : Fin 3 → B) (X : Submodule K B) (i : ℕ) :
    HP b X i = Submodule.span K (Set.range b) ^ i * X
theorem Pdeg_succ (i : ℕ) : Pdeg K (i + 1) = mulP1 (X : Fin 3 → Pol) (Pdeg K i)
theorem finrank_Pdeg (i : ℕ) : finrank K (Pdeg K i) = (Finset.Nat.antidiagonalTuple 3 i).card
theorem finrank_Pdeg_zero : finrank K (Pdeg K 0) = 1      -- ebenso _one = 3, _two = 6, _three = 10

theorem map_fev (i : ℕ) :
    (Fdeg K k i).map (fev K a h) = HP a (Submodule.span K (Set.range h)) i
theorem finrank_HP_add_Rel (i : ℕ) :
    finrank K (HP a (Submodule.span K (Set.range h)) i) + finrank K (Rel K a h i) =
      k * finrank K (Pdeg K i)
theorem mulVec_mem_Rel {i j : ℕ} {p : Pol} (hp : p.IsHomogeneous j) {f : Fin k → Pol}
    (hf : f ∈ Rel K a h i) : mulVec p f ∈ Rel K a h (j + i)
theorem finrank_Pdeg_le_Rel {i : ℕ} {R : Fin k → Pol} (hR : R ∈ Rel K a h i) (hR0 : R ≠ 0)
    (j : ℕ) : finrank K (Pdeg K j) ≤ finrank K (Rel K a h (j + i))
theorem HP_budget {i : ℕ} {R : Fin k → Pol} (hR : R ∈ Rel K a h i) (hR0 : R ≠ 0) (j : ℕ) :
    finrank K (HP a (Submodule.span K (Set.range h)) (j + i)) + finrank K (Pdeg K j) ≤
      k * finrank K (Pdeg K (j + i))
theorem Rel_eq_of_finrank {i j : ℕ} {R : Fin k → Pol} (hR : R ∈ Rel K a h i) (hR0 : R ≠ 0)
    (hdim : finrank K (HP a (Submodule.span K (Set.range h)) (j + i)) + finrank K (Pdeg K j) =
      k * finrank K (Pdeg K (j + i))) :
    Rel K a h (j + i) = (Pdeg K j).map (byVec k R)
theorem dvd_of_mul_eq {k : ℕ} {D B : Pol} {Q R : Fin k → Pol} (hD : D.IsHomogeneous 1)
    (hD0 : D ≠ 0) (hR : ∀ j, (R j).IsHomogeneous 1) (hR2 : RankTwo R)
    (hQ : ∀ j, D * Q j = B * R j) : D ∣ B
theorem disjoint_E1 {R Q : Fin k → Pol} (hR : ∀ j, (R j).IsHomogeneous 1) (hR2 : RankTwo R)
    (hQ : ∀ j, (Q j).IsHomogeneous 2) (hQR : Q ∉ (Pdeg K 1).map (byVec k R)) :
    (Pdeg K 2).map (byVec k R) ⊓ (Pdeg K 1).map (byVec k Q) = ⊥
theorem finrank_E1 {R Q : Fin k → Pol} (hRrel : R ∈ Rel K a h 1) (hR0 : R ≠ 0)
    (hR2 : RankTwo R) (hQrel : Q ∈ Rel K a h 2) (hQR : Q ∉ (Pdeg K 1).map (byVec k R)) :
    finrank K ↥((Pdeg K 2).map (byVec k R) ⊔ (Pdeg K 1).map (byVec k Q)) =
        finrank K (Pdeg K 2) + finrank K (Pdeg K 1) ∧
      (Pdeg K 2).map (byVec k R) ⊔ (Pdeg K 1).map (byVec k Q) ≤ Rel K a h 3
theorem eq_zero_of_lin_annihilator {n : ℕ} {R : Fin k → Pol} (hRrel : R ∈ Rel K a h 1)
    (hR2 : RankTwo R) (hRel : Rel K a h (1 + n) ≤ (Pdeg K n).map (byVec k R)) {D : Pol}
    (hD : D.IsHomogeneous 1) (hD0 : D ≠ 0) {x : A}
    (hx : x ∈ HP a (Submodule.span K (Set.range h)) n) (hDx : aeval a D * x = 0) : x = 0
```

Dazu `fev_apply`, `mem_Fdeg`, `mem_Rel`, `mulVec`, `byVec`, `fev_mulVec`, `byVec_injective`, `map_byVec_le_Rel`, `finrank_map_byVec`, `irreducible_of_lin`, `eq_C_of_lin_mul`, `homogeneousComponent_mul_lin` und `map_aeval_Pdeg`. Die Zahlen 1, 3, 6, 10 sind nachgerechnet (`rfl`).

### `MovingBudget.lean`

```lean
def K35a (a : Fin 3 → A) (J : Submodule K A) : Prop :=
  ∀ j ∈ J, ∀ ℓ : Pol, ℓ.IsHomogeneous 1 → aeval a ℓ * j = 0 → ℓ = 0 ∨ j = 0

theorem rankTwo_of_K35a {J : Submodule K A} {k : ℕ} {h : Fin k → A} (hind : LinearIndependent K h)
    (hHJ : Submodule.span K (Set.range h) ≤ J) (hK : K35a a J) {R : Fin k → Pol}
    (hR : R ∈ Rel K a h 1) (hR0 : R ≠ 0) : RankTwo R
theorem finrank_HP_single_le (g : A) (i : ℕ) :
    finrank K (HP a (K ∙ g) i) ≤ finrank K (Pdeg K i)
theorem finrank_HP_single_one {J : Submodule K A} (hK : K35a a J) {g : A} (hg : g ∈ J)
    (hg0 : g ≠ 0) : finrank K (HP a (K ∙ g) 1) = 3

theorem e11_frame (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1)
    (hK : K35a a (mulP1 a (Submodule.span K (Set.range h))))
    (dJ : finrank K (mulP1 a (Submodule.span K (Set.range h))) = 11)
    (dS : finrank K (mulP1 a (mulP1 a (Submodule.span K (Set.range h)))) = 21)
    (dC : finrank K (mulP1 a (mulP1 a (mulP1 a (Submodule.span K (Set.range h))))) = 34) :
    ∃ R ∈ Rel K a h 1, R ≠ 0 ∧ RankTwo R ∧
      Rel K a h 1 = (Pdeg K 0).map (byVec 4 R) ∧
      Rel K a h 2 = (Pdeg K 1).map (byVec 4 R) ∧
      Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ∧
      ∀ D : Pol, D.IsHomogeneous 1 → D ≠ 0 →
        ∀ x ∈ mulP1 a (mulP1 a (Submodule.span K (Set.range h))), aeval a D * x = 0 → x = 0

theorem c12_E1 (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1) (g : A)
    (J : Submodule K A) (hJ : J = mulP1 a (Submodule.span K (Set.range h)) ⊔ K ∙ g)
    (hK : K35a a J)
    (d1 : finrank K (HP a (Submodule.span K (Set.range h)) 1) = 11)
    (d2 : finrank K (HP a (Submodule.span K (Set.range h)) 2) = 20)
    (dS : finrank K (mulP1 a J) = 23) (dC : finrank K (mulP1 a (mulP1 a J)) = 37) :
    finrank K (HP a (Submodule.span K (Set.range h)) 3) = 31 ∧
      finrank K (HP a (K ∙ g) 1) = 3 ∧
      HP a (Submodule.span K (Set.range h)) 2 ⊓ HP a (K ∙ g) 1 = ⊥ ∧
      finrank K (HP a (K ∙ g) 2) = 6 ∧
      HP a (Submodule.span K (Set.range h)) 3 ⊓ HP a (K ∙ g) 2 = ⊥ ∧
      ∃ R ∈ Rel K a h 1, ∃ Q ∈ Rel K a h 2, R ≠ 0 ∧ RankTwo R ∧
        Q ∉ (Pdeg K 1).map (byVec 4 R) ∧
        Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ⊔ (Pdeg K 1).map (byVec 4 Q)

theorem c12_E2 (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1) (g : A)
    (J : Submodule K A) (hJ : J = mulP1 a (Submodule.span K (Set.range h)) ⊔ K ∙ g)
    (hK : K35a a J)
    (d1 : finrank K (HP a (Submodule.span K (Set.range h)) 1) = 11)
    (d2 : finrank K (HP a (Submodule.span K (Set.range h)) 2) = 21)
    (dS : finrank K (mulP1 a J) = 23) :
    ∃ R ∈ Rel K a h 1, R ≠ 0 ∧ RankTwo R ∧
      Rel K a h 2 = (Pdeg K 1).map (byVec 4 R) ∧
      finrank K (HP a (Submodule.span K (Set.range h)) 3) ≤ 34 ∧
      finrank K (HP a (K ∙ g) 1) = 3 ∧
      finrank K ↥(HP a (Submodule.span K (Set.range h)) 2 ⊓ HP a (K ∙ g) 1) = 1 ∧
      (finrank K (HP a (Submodule.span K (Set.range h)) 3) = 34 →
        Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ∧
        ∀ D : Pol, D.IsHomogeneous 1 → D ≠ 0 →
          ∀ x ∈ HP a (Submodule.span K (Set.range h)) 2, aeval a D * x = 0 → x = 0)

theorem c12_E2_cubic (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1) (g : A)
    (J : Submodule K A) (hJ : J = mulP1 a (Submodule.span K (Set.range h)) ⊔ K ∙ g)
    (hK : K35a a J)
    (d1 : finrank K (HP a (Submodule.span K (Set.range h)) 1) = 11)
    (d2 : finrank K (HP a (Submodule.span K (Set.range h)) 2) = 21)
    (dS : finrank K (mulP1 a J) = 23) (dC : finrank K (mulP1 a (mulP1 a J)) = 37) :
    finrank K (HP a (Submodule.span K (Set.range h)) 3) = 34 ∧
      ∃ R ∈ Rel K a h 1, R ≠ 0 ∧ RankTwo R ∧
        Rel K a h 2 = (Pdeg K 1).map (byVec 4 R) ∧
        Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ∧
        ∀ D : Pol, D.IsHomogeneous 1 → D ≠ 0 →
          ∀ x ∈ HP a (Submodule.span K (Set.range h)) 2, aeval a D * x = 0 → x = 0
```

Dazu `span_range_single`, `exists_rel_of_finrank`, `HP_single_eq_map` (g·P_i ist das Bild von P_i unter p ↦ p(a)·g) und `aeval_lin_mul_mem`.

## Zuordnung zu den Prosaschritten

Quellen der Gliederung (übernommen als Gliederung, nicht als gegeben):
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1, 2, 4 (Astra);
- `erkundung/a10-a12/opus-c12-eingaenge.md` A, E1–E3;
- `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §1.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Astra §1: S = JP₁, C = SP₁, H = {h ∈ J : P₁h ⊆ J}; „P_i vor Auswertung die vollen Polynomräume“ | `mulP1`, `HP`, `Hsp`, `Pdeg`, `fev`, `Rel`, `map_fev` | hergeleitet. Die Räume sind abstrakt gefasst (K-Algebra A, drei Spalten). Die Übersetzung zu den Hauptbaum-Räumen `Jspace`, `S8.f0N`, `Fam.subP1` steht noch aus (siehe „Nächster Abschnitt“). |
| ChatGPT §1: ρ = dim T = 3m − dim S | `finrank_Tsp` | hergeleitet. |
| ChatGPT §1 und Astra §2: Der Kern von T ⊗ P₁ → J ⊗ P₂ besteht aus alternierenden Matrizen; Rangverlust dim H | `ker_koszul_shape`, `finrank_ker_koszul` | hergeleitet. Gebraucht wird nur a₀ = 1. Die Gleichheit ist in beiden Richtungen bewiesen (Einbettung H → Kern über die alternierende Matrix von h). |
| ChatGPT §1: dim SP₁ ≤ 6m − 3ρ + n | `koszul_bound`, `koszul_bound_T` | hergeleitet, in der Form dim JP₂ + 3 dim J ≤ 3 dim JP₁ + dim H. Die DIM-Identitäten (n = 3k+g+d+e, dim S = 2m−k−g) sind **nicht** eingesetzt. Sie sind übernommen und nicht in Lean. Die untere Schranke 3m ≤ dim SP₁ (Lemma F) ist nicht Gegenstand dieses Pakets. |
| Opus E1/E2: J = HP₁ + Kg ⇒ S = HP₂ + gP₁, C = HP₃ + gP₂ | `HP_split` | hergeleitet, für jedes i. |
| Astra §2, Opus E1: dim H ⊗ P_i − dim HP_i = dim Kern | `finrank_HP_add_Rel`, `finrank_Pdeg_*` | hergeleitet. Die Zahlen 1, 3, 6, 10 sind nachgerechnet (`rfl`). |
| Opus E1/E2/E3: P_jR liegt im Kern und hat Dimension dim P_j | `mulVec_mem_Rel`, `finrank_Pdeg_le_Rel`, `HP_budget`, `Rel_eq_of_finrank` | hergeleitet. |
| Opus E1 und Astra §4: AQ = BR, A linear, rk R ≥ 2 ⇒ A ∣ B | `dvd_of_mul_eq` | hergeleitet über Faktorialität von K[x₀,x₁,x₂]. „rk R ≥ 2“ ist als `RankTwo` gefasst: R ist kein Vektor von Vielfachen einer Form. Daraus folgt R̄ ≠ 0 modulo jeder Linearform. |
| K35a ⇒ rk R ≥ 2 | `rankTwo_of_K35a` | hergeleitet. Voraussetzung ist eine Basis h von H mit H ⊆ J. K35a ist als `K35a` gefasst: ℓ(a)·j = 0 mit ℓ linear und j ∈ J zwingt ℓ = 0 oder j = 0. Die Eigenschaft selbst ist übernommen (Astra §1). |
| Opus E1: P₂R + P₁Q direkt, Dimension 6 + 3 | `disjoint_E1`, `finrank_E1` | hergeleitet. Wie Opus E1, mit dem zusätzlichen Schritt „B′ hat Grad eins“: homogene Komponente vom Grad eins, `homogeneousComponent_mul_lin`. |
| Opus E1 (11, 20): dim HP₃ = 31, S = HP₂ ⊕ gP₁, C = HP₃ ⊕ gP₂, Kern genau P₂R + P₁Q | `c12_E1` | hergeleitet. Wie in Opus E1 ohne den Erzeugungssatz für quadratische Relationen. Zusätzlich folgen dim gP₁ = 3 und dim gP₂ = 6. |
| Opus E2 (11, 21): Kern im Grad zwei = P₁R, dim(gP₁ ∩ HP₂) = 1, dim HP₃ ≤ 34 | `c12_E2` | hergeleitet. dim gP₁ = 3 folgt aus K35a mit g ≠ 0; g ≠ 0 folgt aus dim S = 23. |
| Opus E2: Form D mit Dg ∈ HP₂, gDP₁ ⊆ HP₃, C/HP₃ ≤ 3, also dim HP₃ = 34 und Kern genau P₂R; kein Annullator in HP₂ | `c12_E2_cubic` | hergeleitet. Die Schranke C/HP₃ ≤ 3 folgt aus einer Dimensionszählung über p ↦ p(a)·g auf P₂ mit D·P₁ im Urbild von HP₃. Die Isomorphie P₂/(DP₁) ≅ C/HP₃ aus der Prosa ist nicht formalisiert; sie wird nicht gebraucht. |
| Astra §4 erster Absatz (E₁₁, k = 11): J = HP₁ mit einer Relation R; Kerne in Grad zwei und drei sind die Vielfachen von R (24 − 21 = 3, 40 − 34 = 6); kein Nichtnullvektor in S hat einen linearen Annullator | `e11_frame` | hergeleitet, mit dim J = 11, dim S = 21, dim C = 34 (m = 11: 2m − 1 = 21, 3m + 1 = 34) als Voraussetzungen. |
| Astra §2: Kubikbudget 3m+1 ≥ dim HP₃ + 6G − 3(m−11−t) ≥ L − u + 12 + 6G − 3(m−11−t), Tabelle der (k, L, u) | — | **nicht formalisiert** (nächster Abschnitt). |

Eine Anmerkung zur Probe (hergeleitet): Bei E₁₁ mit (11, 21) gilt in der Koszul-Schranke Gleichheit, 34 + 33 = 63 + 4. Im Sinn von `chatgpt-m15-frobenius-koszul.md` §1 ist das der Fall d + e = 2g: Die Grad-zwei-Relationen auf J werden von den linearen erzeugt. Das passt zu `e11_frame`. Gebraucht wird es dort nicht.

## Nächster Abschnitt (genau benannt)

1. **Brücke zum Hauptbaum.** Zu zeigen ist, dass die abstrakten Räume die Rahmenräume sind. Für `alg : BilinearAlgorithm K 3 2 m r` im bewegten Rahmen mit `aVec alg 0 = 1` sind das
   - `Fam.subP1 alg X = mulP1 (aVec alg) X`;
   - `S4BedingterAusschluss.Jspace alg` als J;
   - `Hsp (aVec alg) (Jspace alg) = S8.f0N alg` (H);
   - `Slope.Brent.HP2 alg = HP (aVec alg) (S8.f0N alg) 2`.

   Außerdem die Rahmenaussagen aus Astra §1 als Lean-Sätze über diese Räume: dim S = 2m − 1, dim C = 3m + 1, dim H = 4 und K35a. Im Hauptbaum stehen dazu `syzygy_dimension`, `decomp_finrank_Kprime` und die Sätze aus `SlopeQuadratic.lean`. Welche der vier Aussagen dort schon allgemein stehen, habe ich nicht geprüft.
2. **Astras Kubikbudget (§2).**
   - (a) Das Kreuzprodukt a× auf H³ ist injektiv, sein Bild liegt in T. Das braucht die Aussage „kein h ≠ 0 in H mit P₁h ⊆ H“ (Astra §1, übernommen).
   - (b) Daraus folgt 0 ≤ t = 3k − L − 12 ≤ m − 11.
   - (c) λ⁻¹Z₄ ⊆ HP₃ mit Rang zwölf über Y. Das braucht die binäre Normalenrechnung (p′ + zq′) × (p′ + zq′)^[2] = z(1+z)(p′ × q′).
   - (d) Die Projektion der formalen quadratischen Relationen auf ein G-dimensionales Komplement von HP₁. Die Schranke 3m + 1 ≥ dim HP₃ + 6G − 3(m − 11 − t) bauen die Sätze `koszul_bound`, `finrank_HP_add_Rel` und `HP_split` dieses Pakets schon in Teilen ab.
   - (e) Die Tabelle der (k, L, u), Programmteil `budgets` in Astras `test.py`. Danach folgen §4, §6 und §7 bis (11, 21, 1, 1, 1) und ChatGPTs vier Schritte.

## Technisches

- **Unterräume von Funktionsräumen in Untertypen.** Ich hatte zuerst T als Unterraum von `Fin 3 → ↥J` und die Koszul-Abbildung auf `Fin 3 → ↥T` angesetzt. Das bricht die Instanzen: `AddGroup` des Kerns und `finrank_range_add_finrank_ker` schlagen fehl, wie in V-M11R. Abhilfe hier: Alle formalen Räume sind Unterräume von Umgebungsräumen `Fin n → A` oder `Fin 3 → Fin 3 → A` (`piU`, `T3`). Rang–Nullität geht über `finrank_map_add_inf_ker`.
- `LinearMap.rank_map_add_rank_inf_ker` verlangt dasselbe Universum für Quelle und Ziel. Für `fev : (Fin k → Pol) → A` braucht es die `lift`-Fassung.
- Definitionen, deren Typ K nur über die Algebra-Instanz enthält (`lin`, `eval2`, `koszul`, `fev`, `Rel`), nehmen K als explizites Argument. Sonst bleibt `Algebra ?K A` stecken.
- dim P_i geht über `homogeneousSubmodule_eq_finsupp_supported`, `basisRestrictSupport` und eine Bijektion auf `Finset.Nat.antidiagonalTuple 3 i`.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11/MovingSpaces.lean`
- `erkundung/char2-allgemein/lean/paket-e11/MovingFormal.lean`
- `erkundung/char2-allgemein/lean/paket-e11/MovingBudget.lean`
- `erkundung/char2-allgemein/lean/paket-e11-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11L-LEAN-e11-raeume.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen `V-M11R-LEAN-m11-rest.md`, `V-E11-C12-pfadraeume.md` und `V-RB-LEAN-rahmenbruecke.md` (Technisches);
- der Auftrag und `opus-lean-m11-rest.md`;
- `erkundung/a10-a12/opus-c12-eingaenge.md` ganz;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–4 (Anfang);
- `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §§1–3 (Anfang);
- im Hauptbaum `lean/YangBounds/SlopeQuadratic.lean` (Anfang) und die Definitionen `subP1`, `Jspace`, `Kprime`;
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

Nicht gelesen: `chatgpt-e11-f2-letzter-datensatz.md`, `codex-astra-e11-u2-luecke.md`, `opus-gegenlesung-frobenius-koszul.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
