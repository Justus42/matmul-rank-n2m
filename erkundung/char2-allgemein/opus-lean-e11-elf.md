Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-elf: E₁₁ im Fall (11, 21) mit u = 2, formale Relationen, Raum D und symmetrische Matrix in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-elf`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-elf.md`.
- **Lesestand:** `339eed3` (Merge von Pull Request #1902). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält.
- **Verbrauch:** sieben von zehn Rechenblöcken, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`), Mathlib-Cache, Bau der siebzehn vorhandenen Module der Bauliste;
  2. Schritt 2(a) und der Anfang des Raums D (`e11_rel`, `eq_zero_of_onY`, `syzU_false`, `five_le_finrank_D`);
  3. Richtung von a × j, Endlichkeit der Richtungen, gemeinsame Richtung (`zero_or_point`, `dirs_finite`, `common_dir`) mit den Vektorlemmata;
  4. Eigenvektorschluss und dim D = 5 (`cross_smul`, `finrank_D`);
  5. symmetrische Matrix und Ausschluss von Rang zwei (`exists_sym`, `rank_ne_two`);
  6. Rang eins und erster Schritt von Rang drei (`rank_one`, `rank_three`);
  7. Bauliste, Workflow-Eintrag, Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan, Bericht.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Arithmetik in Lean mit `ring`, `linear_combination`, `omega`, `field_simp`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Im Rahmen der vorhandenen Pakete (`Slope.Moves alg M`, `Scaled M`, Profil `profileE11`) steht in Lean, für jeden Grundkörper `k` und F = `RatFunc k`, mit `k = dim HP₁ = 11` und `u = dim U = 2` (hergeleitet, ungeprüft):

1. **Schritt 2(a):** Für jede Familie `h`, die H aufspannt, gibt es eine Relation R ≠ 0 vom Rang mindestens zwei. Die formalen Relationen von Grad eins, zwei und drei auf H sind genau `F·R`, `P₁R` und `P₂R`. Kein Vektor ≠ 0 in S hat einen linearen Annullator (`e11_rel`, `no_annihilator`).
2. **Schritt 2(c), koordinatenfrei:** Der Raum D = {j ∈ J³ : a × j ∈ U³} hat Dimension fünf (`finrank_D`). Er ist größer als a·H (`five_le_finrank_D`). Alle Kreuzprodukte a × j mit j ∈ D sind Vielfache eines einzigen (`common_dir`, `cross_smul`).
3. **Schritt 2(d):** Es gibt eine symmetrische Matrix N ≠ 0 mit Einträgen in J und Spalten in D (`exists_sym`). Auf Y ist sie ein Vielfaches von a aᵀ (`sym_on_Y`). Die Abbildung x ↦ N x hat nicht Rang zwei (`rank_ne_two`). Bei Rang eins gibt es ein f ∈ J, f ≠ 0, das auf Y nur an Stellen mit a(t) parallel zu einem festen Vektor c trägt (`rank_one`). Bei Rang drei hat das Urbild von a·H Dimension mindestens zwei, und jede Koordinate von R verschwindet am gemeinsamen Nullpunkt x × y zweier unabhängiger Urbilder (`rank_three`).

Offen bleiben in §4 der Rest des Falls Rang drei (binärer und nichtbinärer Nullpunkt d, achter und neunter Absatz) und Schritt 2(b) (feste rechte Räume W_P). Der Sonderfall Rang eins führt in Astra §5 und ist nicht Teil dieses Pakets. Astra §5 und §6 habe ich nicht begonnen, weil u = 2 nicht ganz erledigt ist.

Abweichungen vom Prosaweg (Einzelheiten in der Zuordnung):
- **D ohne W_P.** Astra definiert D als festen Raum von Abbildungen W → F³ mit W_P ↦ F·P, gestützt auf 2(b). Ich nehme `Dtr M` = {j ∈ J³ : a × j ∈ U³}. Nach `mem_Dtr_iff` ist das gleichwertig mit j(t) ∥ a(t) an allen Y-Stellen t. Das ist Astras Bedingung W_P ↦ F·P, gelesen an den Y-Zeilen, aber über dem bewegten Körper F und ohne Festigkeit. Für dim D = 5, die Existenz von N, Rang zwei, Rang eins und den ersten Schritt von Rang drei reicht das. Die Festigkeit (2(b)) braucht erst der Rest von Rang drei („Ist d binär, sind x,y fest wählbar“, Ω-Stellen am ursprünglichen Pfadwert).
- **Richtung d.** Astra wählt Außenkoordinaten mit d als erstem Basisvektor. Ich arbeite ohne Koordinatenwechsel: j × d ∈ T(J) = a × H³ (`Tsp_eq_cross`), also j × d = a × g, und w = g × d ∈ T(H) mit Σ dᵢwᵢ = 0. Ist w = 0, so ist j = a·G + d ⊗ f (`zero_or_point`).
- **Eigenvektorschluss.** „Ein Basiswechsel mit mindestens drei Eigenrichtungen ist skalar“ steht als `quad_zero`: Eine binäre Quadrik β y² + δ x y − γ x², die an drei paarweise unabhängigen Punkten verschwindet, ist null. Den Fall „höchstens zwei Verhältnisse“ führe ich wie Astra auf das Annullatorverbot zurück, ohne Geraden durch d zu unterscheiden. Ich wähle eine Linearform, die bei e und an einer zweiten Verhältnisklasse verschwindet (`cross_smul`).
- **Matrix N über F.** `exists_sym` liefert N mit Einträgen in J ⊆ F⁵⁴. Astras Zusatz „feste Matrix von linearen Formen auf W“ steht nicht in Lean, aus demselben Grund wie oben.
- **Rang drei.** Aus der Relation (x·a) h_y = (y·a) h_x folgt in Lean nur: alle Koordinaten von R verschwinden bei x × y. Astras „R hat Rang zwei“ steckt im Beweis (R = c⁻¹ (β ℓ_x − α ℓ_y)), steht aber nicht als eigener Satz.
- **Hinweise der Bestandsaufnahme.** Die Koszul-Werkzeuge aus `lean/YangBounds/C425Koszul.lean` und Lemma F (`binaryCoeffs_baseChange`) habe ich nicht gebraucht. Schritt 2(a) folgt direkt aus `MovingFrame.e11_frame` (`paket-e11/MovingBudget.lean`, übernommen) mit den Daten aus `E11Bridge.e11_data` (übernommen). `k11_seven` und `sup_ker_eq` habe ich nicht benutzt. `sup_ker_eq` (`paket-e11-quadrik`) passt zum offenen Fall des nichtbinären Nullpunkts (Summe der D_P).

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-elf/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-elf-module.txt`.

| Datei | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Elf.lean` | Vektorlemmata in K³, Schritt 2(a), Raum D und dim D = 5, symmetrische Matrix, Rang eins, zwei, drei | `YangBounds.E11Quadrik` | 1404 |

Die Bauliste nennt achtzehn Dateien. Siebzehn davon sind unveränderte Dateien vorhandener Pakete, genau die Bauliste von `paket-e11-quadrik`. Neu ist nur `E11Elf.lean`. Unter `lean/` und in den vorhandenen Paketen habe ich nichts geändert.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-elf` (Liste `char2-allgemein/lean`). Dazu kommen der Name in der Paketliste der Matrix und die beiden Pfade (`…/paket-e11-elf-module.txt`, `…/paket-e11-elf/**`) unter `pull_request` und unter `push`. Sonst ist am Workflow nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow, auf dem Arbeitszweig mit den Dateien dieses Auftrags):**
- `erkundung_pakete.py stage`: achtzehn Dateien, siebzehn davon identisch vorhanden, eine kopiert.
- `lake build` der achtzehn Module: „Build completed successfully (18437 jobs)“. `E11Elf` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die achtzehn Module: `AXIOM-SUMMARY|theorems=946|nonstandard=0`. Auf `E11Elf` entfallen 92 Satzkonstanten, Hilfskonstanten von Lean eingeschlossen. Alle hängen höchstens von `propext`, `Classical.choice` und `Quot.sound` ab, einige Hilfskonstanten von keinem Axiom. Kein `sorryAx`, kein eigenes Axiom.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11Elf`. Im Abschnitt E₁₁ gilt `variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}` mit den Abkürzungen `F` = `RatFunc k`, `V` = `Fin 54 → RatFunc k`, `Hᴱ` = `Hsp (aVec M) (Jspace M)`, `HP₁ᴱ` = `mulP1 (aVec M) Hᴱ`. `Fintype.linearCombination F N x` ist N x = Σ_l x_l N_l (Spalte l ist `N l`, Eintrag (k, l) ist `N l k`). Die Vorspanndaten (a₀ = 1, S = J·P₁, dim J = 11, dim S = 21, dim C = 34, dim H = 4, dim T = 12, K35a) sind `E11Bridge.e11_data` (übernommen).

### Vektorlemmata in K³ (allgemein, `K` Körper)

```lean
/-- The cross product in `K³`. -/
def crs3 (v w : Fin 3 → K) : Fin 3 → K :=

/-- `v ∥ w`: all `2 × 2` minors vanish. -/
def Par (v w : Fin 3 → K) : Prop := ∀ i l, v i * w l = v l * w i

/-- A vector orthogonal to `a` and `e` is parallel to `a × e` (`v × (a × e) = a(v·e) − e(v·a)`). -/
theorem par_of_perp {v a e : Fin 3 → K} (hva : ∑ i, v i * a i = 0) (hve : ∑ i, v i * e i = 0) :
    Par v (crs3 a e) := by

/-- `(a × e) ∥ (b × e)` with `e ≠ 0` forces `det(a, e, b) = 0`, since
`(a × e) × (b × e) = −det(a, e, b) e`. -/
theorem det_zero_of_par_crs {a b e : Fin 3 → K} (h : Par (crs3 a e) (crs3 b e)) (he : e ≠ 0) :
    ∑ i, a i * crs3 e b i = 0 := by

/-- **A `2 × 2` matrix with three pairwise independent eigenvectors is scalar.** In the form
used: the binary quadric `β y² + δ x y − γ x²` (the eigen condition `det(Bv, v) = 0` for
`B = [[α, β], [γ, α + δ]]`) vanishes at three pairwise independent points, so `β = δ = γ = 0`. -/
theorem quad_zero {x y : Fin 3 → K} (h01 : x 0 * y 1 - x 1 * y 0 ≠ 0)
    (h02 : x 0 * y 2 - x 2 * y 0 ≠ 0) (h12 : x 1 * y 2 - x 2 * y 1 ≠ 0) {β δ γ : K}
    (he : ∀ k, β * y k ^ 2 + δ * (x k * y k) - γ * x k ^ 2 = 0) : β = 0 ∧ δ = 0 ∧ γ = 0 := by

/-- `a · (e × g) = (a × e) · g`. -/
theorem dot_crs3 (a e g : Fin 3 → K) :
    ∑ i, crs3 e g i * a i = ∑ i, crs3 a e i * g i := by

/-- With `e · v = e · w = 0` and `e_r ≠ 0`, the minor at `(r + 1, r + 2)` decides `v ∥ w`. -/
theorem par_of_minor {v w e : Fin 3 → K} {r : Fin 3} (hr : e r ≠ 0)
    (hv : ∑ i, e i * v i = 0) (hw : ∑ i, e i * w i = 0)
    (hm : v (r + 1) * w (r + 2) = v (r + 2) * w (r + 1)) : Par v w := by

/-- `x × y = 0` with `x ≠ 0` gives `y ∈ K·x`. -/
theorem eq_smul_of_crs3 {x y : Fin 3 → K} (hx : x ≠ 0) (h : crs3 x y = 0) : ∃ μ : K, y = μ • x := by

/-- The antisymmetric differences of a `3 × 3` matrix (column `l` is `N l`, entry `(k, l)` is
`N l k`). -/
def anti {A : Type*} [AddCommGroup A] [Module K A] : (Fin 3 → Fin 3 → A) →ₗ[K] (Fin 3 → A) where

theorem crs3_smul_self (x : Fin 3 → K) (μ : K) : crs3 x (μ • x) = 0 := by
```

Dazu `par_symm`, `par_trans`, `sum_rot`, `crs3_single`, `crs3_anti`, `fin3_cases` (Hilfssätze, im Paket).

### Schritt 2(a): formale Relationen (Astra §4, erster Absatz)

```lean
/-- In the case `k = 11`: `J = H·P₁`. -/
theorem J_eq_HP1 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    HP₁ᴱ = Jspace M := by

/-- A family spanning `H` (four vectors). -/
theorem exists_span_H (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    ∃ h : Fin 4 → V, Submodule.span F (Set.range h) = Hᴱ := by

/-- **Step 2(a)** (Astra §4, first paragraph): for every family `h` spanning `H`, there is a
linear relation `R ≠ 0` of rank two, the formal relations of degree one, two and three are
exactly `K·R`, `P₁R`, `P₂R`, and no nonzero vector of `S = J·P₁` has a linear annihilator. -/
theorem e11_rel (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (h : Fin 4 → V)
    (hh : Submodule.span F (Set.range h) = Hᴱ) :
    LinearIndependent F h ∧
    ∃ R ∈ MovingFrame.Rel F (aVec M) h 1, R ≠ 0 ∧ MovingFrame.RankTwo R ∧
      MovingFrame.Rel F (aVec M) h 1 = (MovingFrame.Pdeg F 0).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel F (aVec M) h 2 = (MovingFrame.Pdeg F 1).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel F (aVec M) h 3 = (MovingFrame.Pdeg F 2).map (MovingFrame.byVec 4 R) ∧
      ∀ D : MvPolynomial (Fin 3) F, D.IsHomogeneous 1 → D ≠ 0 →
        ∀ x ∈ mulP1 (aVec M) (Jspace M), aeval (aVec M) D * x = 0 → x = 0 := by

/-- No nonzero vector of `S = J·P₁` has a linear annihilator (case `k = 11`). -/
theorem no_annihilator (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {D : MvPolynomial (Fin 3) F}
    (hD : D.IsHomogeneous 1) (hD0 : D ≠ 0) {x : V} (hx : x ∈ mulP1 (aVec M) (Jspace M))
    (hDx : aeval (aVec M) D * x = 0) : x = 0 := by

/-- **`J → J_Y` is injective** (Astra §2, "J→J_Y ist injektiv nach K35a"): a nonzero `f ∈ J`
vanishing on `Y` would give three independent vectors `aᵢf` in `U`, but `u ≤ 2`. -/
theorem eq_zero_of_onY (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {f : V} (hf : f ∈ Jspace M) (hY : onSet (Yset M) f = 0) :
    f = 0 := by
```

### Raum D, untere Schranke (Astra §4, dritter Absatz)

`Dtr` und `Dker` vollständig:

```lean
def Dtr : Submodule F (Fin 3 → V) :=
  piU 3 (Jspace M) ⊓ (piU 3 (R328.Usp M)).comap (MovingFrame.cross F (aVec M))

def Dker : Submodule F (Fin 3 → V) :=
  piU 3 (Jspace M) ⊓ LinearMap.ker (MovingFrame.cross F (aVec M))
```

```lean
/-- `T(J) = a × H³` (both have dimension `12`). -/
theorem Tsp_eq_cross (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (piU 3 Hᴱ).map (MovingFrame.cross F (aVec M)) = Tsp (aVec M) (Jspace M) := by

/-- **`SyzU` fails in the case `(11, 21)` with `u = 2`.** The argument of
`E11KZehn.k10_excluded` (Astra §3, last two paragraphs) applies verbatim: `SyzU` and `ℓ₀ = 0`
kill every linear relation on `H`, but `dim T(H) = 3 · 4 − 11 = 1`. -/
theorem syzU_false (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    (hU : E11KZehn.SyzU M) : False := by

/-- `CrossU` fails in the case `(11, 21)` with `u = 2`. -/
theorem not_crossU (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ¬ E11KZehn.CrossU M := fun hC =>
  syzU_false hm hs hP hk hu (E11KZehn.syzU_of_crossU hm hs hP hC)

variable (M) in
/-- Astra's space `D` (§4, third paragraph): triples `j ∈ J³` with `a × j ∈ U³`. By
`mem_Dtr_iff` these are the `j ∈ J³` with `j(t) ∥ a(t)` on `Y`, i.e. the maps `W → F³` with
`W_P ↦ F·P`. -/
def Dtr : Submodule F (Fin 3 → V) :=

/-- `CrossU` fails in the case `(11, 21)` with `u = 2`. -/
theorem not_crossU (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ¬ E11KZehn.CrossU M := fun hC =>
  syzU_false hm hs hP hk hu (E11KZehn.syzU_of_crossU hm hs hP hC)

variable (M) in
/-- Astra's space `D` (§4, third paragraph): triples `j ∈ J³` with `a × j ∈ U³`. By
`mem_Dtr_iff` these are the `j ∈ J³` with `j(t) ∥ a(t)` on `Y`, i.e. the maps `W → F³` with
`W_P ↦ F·P`. -/
def Dtr : Submodule F (Fin 3 → V) :=

variable (M) in
/-- The kernel of `a×` on `J³`: the triples `a·h`, `h ∈ H`. -/
def Dker : Submodule F (Fin 3 → V) :=

/-- `j ∈ J³` lies in `D` iff `a × j` vanishes on `Y`. -/
theorem mem_Dtr_iff (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {j : Fin 3 → V} (hj : j ∈ piU 3 (Jspace M)) :
    j ∈ Dtr M ↔ ∀ i, onSet (Yset M) (MovingFrame.cross F (aVec M) j i) = 0 := by

/-- `dim (a·H) = 4`. -/
theorem finrank_Dker (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) : finrank F (Dker M) = 4 := by

/-- **`D` is larger than four-dimensional** (Astra §4, third paragraph): `dim D ≥ 5` in the
case `(11, 21)` with `u = 2`. -/
theorem five_le_finrank_D (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    Dker M < Dtr M ∧ 5 ≤ finrank F (Dtr M) := by
```

### dim D = 5 (Astra §4, vierter und fünfter Absatz)

```lean
/-- **Rank two from a missing linear annihilator.** If no nonzero vector of `W` has a linear
annihilator and `x ∈ W³` is a nonzero `a`-syzygy, its components span at least two
dimensions. -/
theorem two_le_finrank_span {W : Submodule F V}
    (hW : ∀ D : MvPolynomial (Fin 3) F, D.IsHomogeneous 1 → D ≠ 0 →
      ∀ v ∈ W, aeval (aVec M) D * v = 0 → v = 0)
    {x : Fin 3 → V} (hx : ∀ i, x i ∈ W) (hsum : ∑ i, aVec M i * x i = 0) (hx0 : x ≠ 0) :
    2 ≤ finrank F (Submodule.span F (Set.range x)) := by

/-- **The components of `a × j` span `U`** (Astra §4, fourth paragraph): for `j ∈ D` outside
`a·H`, otherwise `a · (a × j) = 0` would contradict the missing linear annihilator. -/
theorem span_cross_eq_U (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {j : Fin 3 → V} (hj : j ∈ Dtr M) (hc : MovingFrame.cross F (aVec M) j ≠ 0) :
    Submodule.span F (Set.range (MovingFrame.cross F (aVec M) j)) = R328.Usp M := by

/-- **The direction `d` is unique up to a scalar** (Astra §4, fourth paragraph, "Die eine
konstante Relation zwischen den drei Komponenten"): the constant relations `Σ dᵢ (a × j)ᵢ = 0`
form a line. -/
theorem finrank_dirs (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {j : Fin 3 → V} (hj : j ∈ Dtr M) (hc : MovingFrame.cross F (aVec M) j ≠ 0) :
    finrank F (LinearMap.ker (Fintype.linearCombination F (MovingFrame.cross F (aVec M) j))) =
      1 := by

/-- Constant vectors. -/
def cst (d : Fin 3 → F) : Fin 3 → V := fun i _ => d i

/-- A triple with `x × d = 0` is `d ⊗ f`. -/
theorem eq_smul_of_cross_cst {x : Fin 3 → V} {d : Fin 3 → F} {i0 : Fin 3} (hi0 : d i0 ≠ 0)
    (hx : MovingFrame.cross F x (cst d) = 0) (i : Fin 3) (t : Fin 54) :
    x i t = d i * ((d i0)⁻¹ * x i0 t) := by

/-- **The direction `d` is a zero of the relation or a point of `a(Y)`** (Astra §4, fourth
paragraph, "Also ist d ein binärer Punkt oder R(d)=0"). Let `j ∈ J³` with `(a × j)_Y = 0` and
`a × j ≠ 0`, and let `d ≠ 0` be constant with `Σ dᵢ (a × j)ᵢ = 0`. Then the linear relation on
`H` vanishes at `d` (a nonzero `w ∈ T(H)` with `Σ dᵢwᵢ = 0`), or `d ∥ a(t)` for a `t ∈ Y`.
Coordinate-free proof: `j × d ∈ T(J) = a × H³`, say `j × d = a × g`; `w = g × d ∈ T(H)` and
`Σ dᵢwᵢ = 0`. If `w = 0`, then `g = d ⊗ G`, `j = a G + d ⊗ f` with `G ∈ H`, `f ∈ J`, and
`a × j = f · (a × d)`; then `f` vanishes on `Y` unless `d ∥ a(t)` there, and `J → J_Y` is
injective. -/
theorem zero_or_point (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {j : Fin 3 → V} (hj : j ∈ piU 3 (Jspace M))
    (hY : ∀ i, onSet (Yset M) (MovingFrame.cross F (aVec M) j i) = 0)
    (hc : MovingFrame.cross F (aVec M) j ≠ 0) {d : Fin 3 → F} (hd0 : d ≠ 0)
    (hd : ∑ i, d i • MovingFrame.cross F (aVec M) j i = 0) :
    (∃ w ∈ Tsp (aVec M) Hᴱ, w ≠ 0 ∧ ∑ i, d i • w i = 0) ∨
      ∃ t ∈ Yset M, ∀ i, d i = d 0 * aVec M i t := by

/-- `dim T(H) = 1`: in the case `k = 11` there is exactly one linear relation on `H`. -/
theorem finrank_Tsp_H (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    finrank F (Tsp (aVec M) Hᴱ) = 1 := by

/-- **A nonzero relation has at most one projective zero** (Astra §3, "eine Kombination hat
höchstens einen projektiven Nullpunkt", here for arbitrary points): by K35a. -/
theorem zero_unique (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {w : Fin 3 → V} (hw : w ∈ Tsp (aVec M) Hᴱ) (hw0 : w ≠ 0)
    {d d' : Fin 3 → F} (hd0 : d ≠ 0) (hd : ∑ i, d i • w i = 0) (hd' : ∑ i, d' i • w i = 0) :
    ∃ μ : F, d' = μ • d := by

/-- **Finitely many directions** (Astra §4, fourth paragraph, "Nur endlich viele projektive d
sind möglich"): there is a vector `d₀` (a zero of the relation on `H`, or `0`) such that the
direction `d` of every `j ∈ J³` with `(a × j)_Y = 0`, `a × j ≠ 0` is a multiple of `d₀` or
parallel to `a(t)` for a `t ∈ Y`. -/
theorem dirs_finite (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    ∃ d₀ : Fin 3 → F, ∀ j ∈ piU 3 (Jspace M),
      (∀ i, onSet (Yset M) (MovingFrame.cross F (aVec M) j i) = 0) →
      MovingFrame.cross F (aVec M) j ≠ 0 → ∀ d : Fin 3 → F, d ≠ 0 →
      ∑ i, d i • MovingFrame.cross F (aVec M) j i = 0 →
      (∃ μ : F, d = μ • d₀) ∨ ∃ t ∈ Yset M, ∀ i, d i = d 0 * aVec M i t := by

/-- **One common direction** (Astra §4, fifth paragraph, "wegen des unendlichen Körpers …
endliche Vereinigung linearer Unterräume"): there is `e ≠ 0` with `Σ eᵢ (a × j)ᵢ = 0` for every
`j ∈ D`. -/
theorem common_dir (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ e : Fin 3 → F, e ≠ 0 ∧ ∀ j ∈ Dtr M, ∑ i, e i • MovingFrame.cross F (aVec M) j i = 0 := by

/-- **Two elements of `D` with a common direction have proportional cross products**
(Astra §4, fifth paragraph: "Ein Basiswechsel mit mindestens drei Eigenrichtungen ist skalar").
Let `c = a × j ≠ 0`, `c' = a × j'` with `j, j' ∈ D` and `e · c = e · c' = 0`, `e ≠ 0`, `e_r ≠ 0`.
Then `c_{r+1}, c_{r+2}` is a basis of `U`, and `c'_{r+1}, c'_{r+2}` are given by a constant
`2 × 2` matrix `B`. At a point `t` with `a(t) × e ≠ 0`, both `c(t)` and `c'(t)` are parallel to
`a(t) × e`, so `(c_{r+1}(t), c_{r+2}(t))` is an eigenvector of `B`. Three pairwise independent
such eigenvectors make `B` scalar. If there are no three, a nonzero `u ∈ U` and a nonzero linear
form vanishing at `e` (through a second class `s'`, or arbitrary) give `ℓ(a)·u = 0`, against the
missing linear annihilator. -/
theorem cross_smul (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {e : Fin 3 → F} (he : e ≠ 0) {j j' : Fin 3 → V} (hj : j ∈ Dtr M) (hj' : j' ∈ Dtr M)
    (hc : MovingFrame.cross F (aVec M) j ≠ 0)
    (hej : ∑ i, e i • MovingFrame.cross F (aVec M) j i = 0)
    (hej' : ∑ i, e i • MovingFrame.cross F (aVec M) j' i = 0) :
    ∃ β : F, MovingFrame.cross F (aVec M) j' = β • MovingFrame.cross F (aVec M) j := by

/-- **`dim D = 5`** (Astra §4, fifth paragraph, "Also gibt es nur eine Klasse bis auf
Skalierung"): in the case `(11, 21)` with `u = 2`, `D = a·H ⊕ F·j₁`. -/
theorem finrank_D (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    finrank F (Dtr M) = 5 := by
```

### Symmetrische Matrix und ihr Rang (Astra §4, sechster bis achter Absatz)

```lean
/-- On `Y` an element of `D` is parallel to `a`: `jₖ(t) = aₖ(t) j₀(t)`. -/
theorem col_on_Y (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {x : Fin 3 → V} (hx : x ∈ Dtr M) {t : Fin 54} (ht : t ∈ Yset M)
    (k : Fin 3) : x k t = aVec M k t * x 0 t := by

/-- `dim S_Y = 21 − u = 19`. -/
theorem finrank_SY (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    finrank F ((mulP1 (aVec M) (Jspace M)).map (onSet (Yset M))) = 19 := by

/-- The triples in `J³` orthogonal to `a` on `Y` form a space of dimension `33 − 19 = 14`. -/
theorem finrank_K0 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    finrank F ↥(piU 3 (Jspace M) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (MovingFrame.lin F (aVec M)))) = 14 := by

/-- **Step 2(d), existence** (Astra §4, sixth paragraph): there is a nonzero symmetric matrix `N`
of elements of `J` with all columns in `D`. The antisymmetric differences of `N ∈ D³` are
orthogonal to `a` on `Y`; the source has dimension `15`, the target `14`. -/
theorem exists_sym (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ Dtr M) ∧ ∀ k l, N l k = N k l := by

/-- **On `Y` the matrix is a multiple of `a aᵀ`** (Astra §4, sixth paragraph, "Auf W_P ist M
ein Vielfaches von PPᵀ"). -/
theorem sym_on_Y (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M)
    (hsym : ∀ k l, N l k = N k l) {t : Fin 54} (ht : t ∈ Yset M) (k l : Fin 3) :
    N l k t = N 0 0 t * aVec M k t * aVec M l t := by

/-- `N x` on `Y`, first component: `N₀₀ · (a · x)`. -/
theorem Nx_on_Y (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M)
    (hsym : ∀ k l, N l k = N k l) {t : Fin 54} (ht : t ∈ Yset M) (z : Fin 3 → F) :
    Fintype.linearCombination F N z 0 t = N 0 0 t * ∑ l, z l * aVec M l t := by

/-- Elements of `a·H`: `y = a·y₀` with `y₀ ∈ H`. -/
theorem mem_Dker_iff (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {y : Fin 3 → V} (hy : y ∈ Dker M) :
    y 0 ∈ Hᴱ ∧ ∀ k, y k = aVec M k * y 0 := by

/-- **Rank two is impossible** (Astra §4, seventh paragraph): for a symmetric `N` with columns
in `D`, the map `x ↦ N x` does not have rank two. Its image meets `a·H` in some `a h ≠ 0`; on `Y`
all values are carried where `a · x₀ = 0` (`x₀` spanning the kernel), so `(x₀ · a) h ∈ J`
vanishes on `Y`, against K35a. -/
theorem rank_ne_two (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M) (hsym : ∀ k l, N l k = N k l) :
    finrank F (LinearMap.range (Fintype.linearCombination F N)) ≠ 2 := by

/-- Symmetry of `N`: `xᵀ (N y) = yᵀ (N x)`. -/
theorem sym_pair {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l) (x y : Fin 3 → F) :
    ∑ k, x k • Fintype.linearCombination F N y k =
      ∑ k, y k • Fintype.linearCombination F N x k := by

/-- **Rank one** (Astra §4, seventh paragraph, the remaining special case): if `x ↦ N x` has
rank one, there is a nonzero `f ∈ J` and a nonzero constant vector `c` such that on `Y` the
function `f` is carried only at places `t` where `a(t)` is parallel to `c`. -/
theorem rank_one (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M) (hsym : ∀ k l, N l k = N k l)
    (h1 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 1) :
    ∃ c : Fin 3 → F, c ≠ 0 ∧ ∃ f ∈ Jspace M, f ≠ 0 ∧
      ∀ t ∈ Yset M, f t ≠ 0 → ∀ k, c k = c 0 * aVec M k t := by

/-- **Rank three, first step** (Astra §4, eighth paragraph): if `x ↦ N x` has rank three, the
preimage of `a·H` has dimension at least two; for two independent `x, y` in it the relation
`(x·a) h_y = (y·a) h_x` is a nonzero linear `H`-relation, so every coordinate of `R` vanishes at
the common zero `x × y` of `x` and `y`. -/
theorem rank_three (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M) (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    (h : Fin 4 → V) (R : Fin 4 → MvPolynomial (Fin 3) F)
    (hR : MovingFrame.Rel F (aVec M) h 1 = (MovingFrame.Pdeg F 0).map (MovingFrame.byVec 4 R))
    (hh : Submodule.span F (Set.range h) = Hᴱ) :
    2 ≤ finrank F ((Dker M).comap (Fintype.linearCombination F N)) ∧
    ∃ x y : Fin 3 → F, crs3 x y ≠ 0 ∧ Fintype.linearCombination F N x ∈ Dker M ∧
      Fintype.linearCombination F N y ∈ Dker M ∧ ∀ j, eval (crs3 x y) (R j) = 0 := by
```

## Zuordnung zu den Prosaschritten

Quelle: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §4 und Schritt 2 im Abschnitt „Nächster Schritt (genau benannt)“ von `erkundung/char2-allgemein/opus-lean-e11-quadrik.md`.

| Prosaschritt | Lean | Belegart |
|---|---|---|
| §4 Abs. 1: J = HP₁, eine Relation R, Kerne in Grad zwei und drei sind P₁R, P₂R (24 − 21 = 3, 40 − 34 = 6), kein linearer Annullator auf S (Schritt 2(a)) | `J_eq_HP1`, `e11_rel`, `no_annihilator` | hergeleitet; Kern ist `MovingFrame.e11_frame` (übernommen aus `paket-e11`) |
| §2 „J → J_Y injektiv nach K35a“ | `eq_zero_of_onY` (über u ≤ 2: f ≠ 0 auf Y null gäbe drei unabhängige aᵢf in U) | hergeleitet |
| §4 Abs. 2: feste rechte Räume W_P (Schritt 2(b)) | nicht formalisiert; ersetzt durch `Dtr`, `mem_Dtr_iff` | – |
| §4 Abs. 3: D enthält a·H, ist größer als vierdimensional; sonst Widerspruch wie am Ende von §3 | `Dker`, `finrank_Dker`, `Tsp_eq_cross`, `syzU_false`, `not_crossU`, `five_le_finrank_D` | hergeleitet; `syzU_false` folgt dem Beweis von `E11KZehn.k10_excluded` (übernommen), mit dim T(H) = 1 statt null |
| §4 Abs. 4: Komponenten von a × j spannen U; eine konstante Relation d; endlich viele d; d binär oder R(d) = 0 | `two_le_finrank_span`, `span_cross_eq_U`, `finrank_dirs`, `zero_or_point`, `finrank_Tsp_H`, `zero_unique`, `dirs_finite` | hergeleitet, koordinatenfrei (siehe Abweichungen) |
| §4 Abs. 5: gemeinsame Richtung wegen des unendlichen Körpers; drei Eigenrichtungen ⇒ skalar; dim D = 5 | `common_dir` (mit `Submodule.exists_forall_notMem_of_forall_ne_top`, Mathlib), `quad_zero`, `cross_smul`, `finrank_D` | hergeleitet |
| §4 Abs. 6: symmetrische M ≠ 0 mit Spalten in D; antisymmetrische Differenzen senkrecht zu a auf Y; 33 − 19 = 14 < 15; auf W_P Vielfaches von PPᵀ (Schritt 2(d)) | `col_on_Y`, `finrank_SY` (dim S_Y = 21 − u), `finrank_K0`, `anti`, `exists_sym`, `sym_on_Y` | hergeleitet; Dimensionen nachgerechnet (`omega`) |
| §4 Abs. 7: Rang zwei unmöglich | `Nx_on_Y`, `mem_Dker_iff`, `rank_ne_two` | hergeleitet |
| §4 Abs. 7: Rang eins ist der Sonderfall (j ∈ J, auf Y an einem Punkt getragen) | `rank_one` | hergeleitet |
| §4 Abs. 8, erster Teil: Urbild von H mindestens zweidimensional; (x·a)h_y = (y·a)h_x; Nullpunkt d gemeinsam von x, y | `sym_pair`, `rank_three` | hergeleitet |
| §4 Abs. 8, Rest: Urbild genau zweidimensional; binäres d, Ω-Stellen, Widerspruch zu den zwölf Normalenspalten | nicht formalisiert | – |
| §4 Abs. 9: nichtbinäres d, D_P, aᵀB(a × a^[2]) = 0 ⇒ B skalar | nicht formalisiert | – |

## Nächster Schritt (genau benannt)

Der Fall Rang drei aus Astra §4 ist zu schließen. Er zerfällt nach `rank_three` in zwei Teile. Dort ist d = x × y ≠ 0, R(d) = 0, und N x, N y liegen in a·H.

1. **Nichtbinärer Nullpunkt d (§4 Abs. 9), zuerst die rein algebraische Aussage.** Satz in K³ über `MvPolynomial (Fin 3) K`, falls nötig mit `(2 : K) = 0`: Ist B eine konstante 3 × 3-Matrix und gilt aᵀ B (a × a^[2]) = 0 als Polynom in a, so ist B skalar. Beweis über die Koeffizienten von Xᵢ³Xⱼ und Xᵢ²XⱼXₖ, nachrechenbar mit `ring`/`linear_combination`. Danach folgt die Kette D_P ⊆ Annullatoren, Summe 19, Schnitt null. Dafür passen `E11Quadrik.sup_ker_eq` und `Dloc` aus `paket-e11-quadrik`. Daraus folgt die Wirkung auf der freien Ebene: „skalar je Koordinate, da eine lineare Abbildung mit sechs festen Fano-Punkten skalar ist“. Am Ende steht ein Widerspruch zu `finrank_D`.
2. **Binärer Nullpunkt d (§4 Abs. 8).** Hier braucht man Schritt 2(b) oder einen Ersatz dafür, dass x, y fest wählbar sind. Dazu kommt die Ω-Seite: an einer Ω-Stelle mit Rohgerade nicht durch d die Form c A(s,t)(A(s,t)|_{d⊥})ᵀ und der Widerspruch zur Unabhängigkeit der zwölf Normalenspalten aus §2 (Z₄). Erster Lean-Satz: Für j ∈ D und eine Ω-Stelle t ist j(t) nicht frei, sondern durch den linken Wert an t bestimmt. Diese Aussage über Ω-Stellen fehlt in `Dtr`, weil `Dtr` nur die Y-Stellen kennt.
3. Danach erst der Sonderfall Rang eins (Astra §5) mit `rank_one` als Eingang, dann Astra §6 (u ≤ 1). Für die Programmteile dort (117 Paare, 651 und 1834 Flachs) ist zuerst ein Zertifikatszuschnitt zu benennen.

## Technisches

- `rw` findet `x ∈ LinearMap.ker f` nicht, wenn das Ziel `x ∈ ↑(ker f)` lautet. Zuerst `SetLike.mem_coe` umschreiben oder `change` benutzen.
- `finrank_eq_one_iff'` auf eine Gleichung `finrank … = 1` aus einem Satz mit vielen Hypothesen läuft in einen whnf-Abbruch. Erst `have h1 : finrank F … = 1 := …`, dann anwenden.
- `simp only [hyk]` mit `hyk k : y k = a k * y 0` schleift (k = 0). Stattdessen die Summe mit `Finset.sum_congr` und `rw [hyk k]` je Summand umformen.
- `p.coeff 0` statt `coeff 0 p`: Nach `open MvPolynomial` ist `coeff` als Bezeichner nicht sichtbar.
- Lineare Algebra über `RatFunc k`: die unendliche Vereinigung von Unterräumen über `Submodule.exists_forall_notMem_of_forall_ne_top`. Die Instanz `Infinite (RatFunc k)` kommt aus `E11Quadrik.infinite_ratFunc` (übernommen).
- `SetLike.exists_of_lt` und `if_pos` sind veraltet: `IsConcreteLE.exists_of_lt`, `↓reduceIte`.

## Dateien

- `erkundung/char2-allgemein/lean/paket-e11-elf/E11Elf.lean` (neu)
- `erkundung/char2-allgemein/lean/paket-e11-elf-module.txt` (neu)
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag, Paketname, zwei Pfade je Auslöser)
- `erkundung/char2-allgemein/opus-lean-e11-elf.md` (dieser Bericht)
- `versuche/V-E11E-LEAN-e11-elf.md` (neu)

## Gelesen

`CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15 und die übrigen), `versuche/V-E11*.md` (alle neun), der Auftrag, `erkundung/char2-allgemein/opus-lean-e11-quadrik.md`, `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–5, `erkundung/bestandsaufnahme-werkzeuge-f2.md` Teil B (Ränge 4, 15, 16), die Lean-Dateien der Bauliste, soweit benutzt (`MovingFormal`, `MovingBudget`, `E11Bridge`, `E11Cubic`, `E11KZehn`, `E11Sieben`, `E11Quadrik`), und der Workflow `erkundung-n2n.yml`.
