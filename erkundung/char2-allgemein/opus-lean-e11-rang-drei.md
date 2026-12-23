Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-rang-drei: E₁₁ im Fall (11, 21), Rang drei in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-rang-drei`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-rang-drei.md`.
- **Lesestand:** `b22a541` („Lagebild nachgeführt und neue Aufträge zu Restfall, Lean und nächster Breite“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Start stand `main` auf `a9e4a63` (Merge von Pull Request #1961).
- **Verbrauch:** fünf von zwölf Rechenblöcken, jeder unter dreißig Minuten.
  1. Werkzeugkette (Lean 4.36.0, `elan toolchain link`), Mathlib-Cache, Bau der achtzehn Module der Bauliste von `paket-e11-elf`, Lesen von Astra §4 und den Eingängen.
  2. Algebra: die Quartik aᵀB(a × a^[2]), `scalar_of_quartic`, `scalar_of_forall`, die kubische Spalte (`Cv_eq_zero`, `eigen_d`, `cross_zero`) und die Skalarität aus vier Fano-Punkten (`scalar_quad0` bis `scalar_quad6`).
  3. Kern des Schlusses (`core`) und die Zählung der lokalen Kerne (`count_quad`, `count_rel`).
  4. Übertragung auf den Rahmen (`hxy_indep`, `exists_basis`, `exists_rep`, `sup_ker_e11`, `rank_three_nonbinary`), dazu `normal_columns` und `exists_omega_place` für den binären Fall, Bauliste, Workflow-Eintrag, erster Paketlauf.
  5. Kubische Trennung und C_Y = S_Y (`sum_D_le_CY`, `CY_le`). Damit fällt die Summenannahme weg (`rank_three_nonbinary_false`, `rank_three_binary`, `rank_three_binary_point`). Danach der Paketlauf wie in Actions und der Bericht.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean oder von Hand;
  - *nachgerechnet*: Arithmetik in Lean mit `ring`, `linear_combination`, `omega`, `decide`, `field_simp`;
  - *übernommen*: aus der genannten Quelle, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Die Lean-Sätze stehen im Rahmen der vorhandenen Pakete, also mit `E11Rahmen.IsFrame alg c S T ν`, `Slope.Moves alg M`, `Scaled M` und dem Profil `profileE11`. Sie gelten für jeden Grundkörper `k` mit `(2 : k) = 0` und F = `RatFunc k`, bei `dim HP₁ = 11` und `u = 2`. Alles ist hergeleitet und ungeprüft.

1. **Algebraische Aussage aus Astra §4 Abs. 9.** Gilt aᵀ B (a × a^[2]) = 0 als Polynom in `MvPolynomial (Fin 3) K`, dann ist B skalar (`scalar_of_quartic`). Diese Aussage braucht weder Charakteristik zwei noch einen unendlichen Körper. Über einem unendlichen Körper reicht die Gleichung punktweise (`scalar_of_forall`).
2. **Nichtbinärer Nullpunkt, vollständig (`rank_three_nonbinary_false`).** Voraussetzungen:
   - N ist symmetrisch, und x ↦ N x hat Rang drei.
   - x, y sind unabhängig mit N x, N y ∈ a·H (`E11Elf.Dker`).
   - Der gemeinsame Nullpunkt d̃ = x̃ × ỹ in Rahmenkoordinaten ist nichtbinär, also d̃ × d̃^[2] ≠ 0.

   Daraus folgt ein Widerspruch. Es gibt keine Zusatzannahme. Die Summe Σ_P dim H_{Y_P} ≤ 19 ist selbst hergeleitet: Die kubische Trennung gibt Σ_P D_P ≤ dim (HP₃)_Y (`sum_D_le_CY`), und dim (HP₃)_Y ≤ 19 gilt wegen C_Y ⊆ K′_Y (`CY_le`).
3. **Reduktion von Rang drei auf den binären Nullpunkt (`rank_three_binary`, `rank_three_binary_point`).** Hat x ↦ N x Rang drei, dann gibt es Urbilder x, y wie in `E11Elf.rank_three`. Für jedes solche Paar ist x̃ × ỹ ein Vielfaches ≠ 0 eines der sieben binären Punkte.
4. **Binärer Nullpunkt, Vorarbeit.**
   - `normal_columns`: Ein h ∈ H, das an allen Ω-Stellen mit d · (ã × b̃)(t) ≠ 0 verschwindet, ist null. Das ist die Unabhängigkeit der Normalenspalten in der Form, die Astra §4 Abs. 8 braucht.
   - `exists_omega_place`: Es gibt eine solche Ω-Stelle t mit h_x(t) ≠ 0.

   Offen bleibt der Schluss h_x(t) = 0 an diesen Stellen. Das ist der Teil mit „c A(s,t)(A(s,t)|_{d⊥})ᵀ, Faktor vom Grad −1“. Dazu kommen Schritt 2(b) und „Urbild genau zweidimensional“.

Rang drei ist damit **nicht** ganz geschlossen. Der binäre Nullpunkt ist offen, Einzelheiten unter „Nächster Schritt“. Astra §5 (Rang eins) habe ich deshalb nach dem Auftrag nicht begonnen.

### Abweichungen vom Prosaweg

- **Kein Koordinatenwechsel auf R = (X, Y, 0, 0).**
  - Astra wählt eine H-Basis, in der R = (X, Y, 0, 0) ist. Ich nehme eine Basis b von H mit b₀ = h_x und b₁ = h_y (`exists_basis`, `hxy_indep`).
  - Die Relation (x·a) h_y = (y·a) h_x ist dann die lokale Relation rr_P = (Lf ỹ P, −Lf x̃ P, 0, 0) an jedem binären Punkt P.
  - Jedes j ∈ J³ = (HP₁)³ schreibe ich als j(t) = Σ_m b_m(t) L_m ã(t) mit konstanten 3 × 3-Matrizen L_m (`exists_rep`).
- **„Wähle eine Basis der Ebene, deren jeder Vektor an mindestens sechs Punkten in D_P liegt“.**
  - In Lean steht stattdessen ein Zählschluss: Σ_P dim K_P ≤ 9 für die lokalen Kerne K_P ⊆ F⁴. Dann gibt es ein „gutes Quadrupel“, also vier Punkte außerhalb einer Fano-Geraden, an denen K_P = F·rr_P gilt (`count_quad`).
  - An vier Punkten in allgemeiner Lage verschwinden die Eigenrichtungsbedingungen, und das erzwingt Skalarität (`scalar_of_quad`, statt „sechs feste Fano-Punkte“).
  - Die Bedingung „⨆ K_P = ⊤“ und „jeder lokale Kernvektor mit γ₂ = γ₃ = 0 ist Vielfaches von rr_P“ (`count_rel`) ersetzt Astras „Die Projektion von D_P auf diese ist überall voll im lokalen Kern“.
- **Summe 19 und Schnitt null.** Astra: „Ihre Summe der Dimensionen ist 19 und ihr Schnitt null, weil S=HP₂, C=HP₃ und S_Y=C_Y“. In Lean gilt:
  - Schnitt null über `sup_ker_e11`. Das ist eine Abschrift von `E11Quadrik.sup_ker_eq` mit 19 statt 16.
  - Summe ≤ 19 über `sum_D_le_CY` (Kubiken trennen die sieben Punkte, je ein Produkt dreier Fano-Geraden) und `CY_le`.
  - `CY_le` geht über ℓ = g + d + q − u = q − 1 ≤ 0 (`Slope.Brent.ell_eq`, `qOm_le`, übernommen). Daraus folgt M_Y = 0. Die Brent-Zerlegung Fʳ = K′ + span{bᵢ q_k} gibt auf Y, wo bᵢ = aᵢ b₀ gilt, C_Y ⊆ K′_Y + b₀ K′_Y. Wegen M_Y = 0 bleibt C_Y ⊆ K′_Y, und dim K′_Y = 21 − u = 19 (`E11Elf.finrank_SY`).
  - Astras dΩ = 1 tritt so nicht ausdrücklich auf.
- **Matrix N.** `rank_three_nonbinary_false` braucht nur die Symmetrie von N, nicht hN (Spalten in D). hN geht erst über `E11Elf.rank_three` in `rank_three_binary` ein.
- **Widerspruch.** Astra: „Nach Abziehen der entsprechenden H-Anteile bleiben nur Zeilen proportional zu R. Dies widerspricht dim D=5.“ In Lean folgt a × j = 0 für alle Zeilen von N, also N x ∈ Dker für alle x. Das gibt Rang ≤ dim Dker = 4 < 5 ≤ dim D. Der Widerspruch läuft über `E11Elf.five_le_finrank_D` und `sym_pair`.

## Paket und Bau

- **Paket.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11RangDrei.lean` (neu, 1678 Zeilen, Modul `YangBounds.E11RangDrei`, englische Kommentare, Kopfzeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
- **Bauliste.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`. Sie enthält die achtzehn Pfade der Bauliste von `paket-e11-elf` und dazu das neue Modul.
- **Workflow.** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag:
  - `package: paket-e11-rang-drei`, `listdir: char2-allgemein/lean`;
  - der Paketname in der Matrixliste;
  - je Auslöser (`pull_request`, `push`) die zwei Pfade der Bauliste und des Paketordners.

  Sonst ist nichts an Workflows und nichts unter `lean/` geändert. Vorhandene Pakete sind unverändert.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `python3 ../.github/scripts/erkundung_pakete.py stage …-module.txt .. modules.txt`: neunzehn Dateien, alle `IDENTICAL, kept` oder `COPIED`.
2. `lake build $(cat modules.txt)`: „Build completed successfully (18439 jobs).“ Das neue Modul baut ohne Warnung.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=1052|nonstandard=0`.

Die kopierten Dateien unter `lean/YangBounds/` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit.

## Achsenliste

Der Achsen-Scan erfasst 106 Sätze des Moduls `YangBounds.E11RangDrei`, die Hilfssätze `_proof_…` eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Insgesamt hat die Bauliste 1052 Sätze und 0 nichtstandardmäßige. Es gibt kein `sorryAx` und keine eigenen Axiome.

Benannte Sätze und Definitionen des Moduls:

`CY_le Cv Cv_eq_fc Cv_eq_zero Dloc_eq_zero_of_empty IsScal IsScal.mulVec Lf_crs3_left Lf_crs3_right Lf_mulVec Lf_ne_of_nb Lf_smul Qe_qcr aeval_quartic binary_point bpt_ne_zero core count_quad count_rel cross_eval cross_zero crs3_add_smul crs3_eq crs3_jv crs3_mulVec crs3_smul_smul cub cub_bpt cub_mem cub_smul eigen_d eval_quartic exists_basis exists_omega_place exists_quad exists_rep exists_three exists_two_cover finrank_comap_of_le finrank_iSup_le' hxy_indep idem_ratio jv lf_mem lin_zero nFun nFun_bpt nFun_smul nPol normal_columns prj23 prj23_apply prj23_surj qcr quad quartic rank_three_binary rank_three_binary_point rank_three_nonbinary rank_three_nonbinary_CY rank_three_nonbinary_false sTu_ne_of_mem scalar_of_forall scalar_of_quad scalar_of_quartic scalar_quad0 … scalar_quad6 sepLines sum_D_le_CY sum_le_of_disj sup_ker_e11 vander zero_or_one`

## Sätze im Wortlaut

Namensraum `YangBounds.E11RangDrei`. Im Abschnitt `E11Frame` gelten diese Variablen:
- `{k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54} {c S T ν}`;
- die Abkürzungen F = `RatFunc k`, V = `Fin 54 → F`, ã = `E11Rahmen.aT …`, Hᴱ = `Hsp (aVec M) (Jspace M)`, HP₁ᴱ = `mulP1 (aVec M) (Jspace M)`, Dᴱ = `E11Quadrik.Dloc …`.

Wo K steht, ist K ein beliebiger Körper.

Definitionen:

```lean
def nPol : Fin 3 → MvPolynomial (Fin 3) K :=
  ![X 1 * X 2 ^ 2 - X 2 * X 1 ^ 2, X 2 * X 0 ^ 2 - X 0 * X 2 ^ 2, X 0 * X 1 ^ 2 - X 1 * X 0 ^ 2]

def quartic (B : Matrix (Fin 3) (Fin 3) K) : MvPolynomial (Fin 3) K :=
  ∑ i, ∑ j, X i * C (B i j) * nPol j

def nFun (x : Fin 3 → K) : Fin 3 → K :=
  ![E11Quadrik.N0 x, E11Quadrik.N1 x, E11Quadrik.N2 x]

def Cv (L₀ L₁ : Matrix (Fin 3) (Fin 3) K) (x y v : Fin 3 → K) (i : Fin 3) : K :=
  crs3 v (L₀ *ᵥ v) i * E11Quadrik.Lf x v + crs3 v (L₁ *ᵥ v) i * E11Quadrik.Lf y v

def IsScal (L : Matrix (Fin 3) (Fin 3) K) : Prop :=
  L 0 1 = 0 ∧ L 0 2 = 0 ∧ L 1 0 = 0 ∧ L 1 2 = 0 ∧ L 2 0 = 0 ∧ L 2 1 = 0 ∧ L 1 1 = L 0 0 ∧
    L 2 2 = L 0 0

def quad : Fin 7 → Fin 4 → Fin 7 :=
  ![![2, 4, 5, 6], ![1, 3, 5, 6], ![0, 3, 4, 6], ![1, 2, 3, 4], ![0, 2, 3, 5], ![0, 1, 4, 5],
    ![0, 1, 2, 6]]

def jv (A : Fin 3 → Fin r → K) (b : Fin 4 → Fin r → K) (L : Fin 4 → Matrix (Fin 3) (Fin 3) K)
    (t : Fin r) : Fin 3 → K :=
  ∑ m, b m t • (L m *ᵥ fun i => A i t)

def sepLines : Fin 7 → Fin 3 → Fin 7 :=
  ![![0, 3, 4], ![1, 3, 5], ![2, 4, 5], ![0, 1, 4], ![0, 2, 3], ![1, 2, 3], ![0, 1, 2]]

def cub (i : Fin 7) (v : Fin 3 → K) : K :=
  E11Quadrik.Lf (E11Quadrik.bpt K (sepLines i 0)) v *
    E11Quadrik.Lf (E11Quadrik.bpt K (sepLines i 1)) v *
      E11Quadrik.Lf (E11Quadrik.bpt K (sepLines i 2)) v
```

Hauptsätze und Bausteine:

```lean
theorem scalar_of_quartic {B : Matrix (Fin 3) (Fin 3) K} (h : quartic B = 0) :
    ∀ i j, B i j = if i = j then B 0 0 else 0
```

```lean
theorem scalar_of_forall [Infinite K] {B : Matrix (Fin 3) (Fin 3) K}
    (h : ∀ x : Fin 3 → K, ∑ i, ∑ j, x i * B i j * nFun x j = 0) :
    ∀ i j, B i j = if i = j then B 0 0 else 0
```

```lean
theorem Cv_eq_zero [Infinite K] {L₀ L₁ : Matrix (Fin 3) (Fin 3) K} {x y : Fin 3 → K}
    (hC : ∀ k i, Cv L₀ L₁ x y (E11Quadrik.bpt K k) i = 0) (hd : nFun (crs3 x y) ≠ 0)
    (v : Fin 3 → K) (i : Fin 3) : Cv L₀ L₁ x y v i = 0
```

```lean
theorem eigen_d [Infinite K] {L₀ L₁ : Matrix (Fin 3) (Fin 3) K} {x y : Fin 3 → K}
    (hC : ∀ v i, Cv L₀ L₁ x y v i = 0) (hd : crs3 x y ≠ 0) :
    crs3 (crs3 x y) (L₀ *ᵥ crs3 x y) = 0 ∧ crs3 (crs3 x y) (L₁ *ᵥ crs3 x y) = 0
```

```lean
theorem cross_zero [Infinite K] {L₀ L₁ : Matrix (Fin 3) (Fin 3) K} {x y : Fin 3 → K}
    (hC : ∀ v i, Cv L₀ L₁ x y v i = 0) (hd : crs3 x y ≠ 0) {a : Fin 3 → K} {h₀ h₁ : K}
    (hrel : E11Quadrik.Lf y a * h₀ = E11Quadrik.Lf x a * h₁) (i : Fin 3) :
    crs3 a (L₀ *ᵥ a) i * h₀ + crs3 a (L₁ *ᵥ a) i * h₁ = 0
```

```lean
theorem scalar_of_quad {L : Matrix (Fin 3) (Fin 3) K} (l : Fin 7)
    (h : ∀ m, crs3 (E11Quadrik.bpt K (quad l m)) (L *ᵥ E11Quadrik.bpt K (quad l m)) = 0) :
    IsScal L
```

```lean
theorem exists_quad (i j : Fin 7) : ∃ l, ∀ m, quad l m ≠ i ∧ quad l m ≠ j
```

```lean
theorem core [Infinite K] (A : Fin 3 → Fin r → K) {x y : Fin 3 → K}
    (hnb : nFun (crs3 x y) ≠ 0) (b : Fin 4 → Fin r → K)
    (hrel : ∀ t, E11Quadrik.Lf y (fun i => A i t) * b 0 t =
      E11Quadrik.Lf x (fun i => A i t) * b 1 t)
    (L : Fin 4 → Matrix (Fin 3) (Fin 3) K) (Ys : Fin 7 → Finset (Fin r))
    (hY : ∀ p, ∀ t ∈ Ys p, ∃ s : K, s ≠ 0 ∧ (fun i => A i t) = s • E11Quadrik.bpt K p)
    (hD : ∀ p, ∀ t ∈ Ys p, crs3 (fun i => A i t) (jv A b L t) = 0)
    (hgood : ∃ l : Fin 7, ∀ m, ∀ γ : Fin 4 → K,
      (∀ t ∈ Ys (quad l m), ∑ n, γ n * b n t = 0) → γ 2 = 0 ∧ γ 3 = 0)
    (hall : ∀ p, ∀ γ : Fin 4 → K, (∀ t ∈ Ys p, ∑ n, γ n * b n t = 0) → γ 2 = 0 → γ 3 = 0 →
      γ 0 * E11Quadrik.Lf x (E11Quadrik.bpt K p) + γ 1 * E11Quadrik.Lf y (E11Quadrik.bpt K p) = 0)
    (t : Fin r) : crs3 (fun i => A i t) (jv A b L t) = 0
```

```lean
theorem count_quad (Ks : Fin 7 → Submodule K (Fin 4 → K)) (rr : Fin 7 → Fin 4 → K)
    (hr : ∀ p, rr p ∈ Ks p) (hr0 : ∀ p, rr p ≠ 0) (hsum : ∑ p, finrank K (Ks p) ≤ 9) :
    ∃ l, ∀ m, Ks (quad l m) = K ∙ rr (quad l m)
```

```lean
theorem count_rel (Ks : Fin 7 → Submodule K (Fin 4 → K)) (rr : Fin 7 → Fin 4 → K)
    (hr : ∀ p, rr p ∈ Ks p) (hr0 : ∀ p, rr p ≠ 0) (hr23 : ∀ p, rr p 2 = 0 ∧ rr p 3 = 0)
    (hsum : ∑ p, finrank K (Ks p) ≤ 9) (htop : ⨆ p, Ks p = ⊤) (p₀ : Fin 7) {γ : Fin 4 → K}
    (hγ : γ ∈ Ks p₀) (h2 : γ 2 = 0) (h3 : γ 3 = 0) : γ ∈ K ∙ rr p₀
```

```lean
theorem crs3_mulVec (P : Matrix (Fin 3) (Fin 3) K) (u v : Fin 3 → K) :
    crs3 (P *ᵥ u) (P *ᵥ v) = (P.adjugate)ᵀ *ᵥ crs3 u v
```

```lean
theorem Lf_mulVec (P : Matrix (Fin 3) (Fin 3) K) (x u : Fin 3 → K) :
    E11Quadrik.Lf x (Pᵀ *ᵥ u) = E11Quadrik.Lf (P *ᵥ x) u
```

```lean
theorem Lf_ne_of_nb {x y : Fin 3 → K} (hnb : nFun (crs3 x y) ≠ 0) (p : Fin 7) :
    ¬ (E11Quadrik.Lf x (E11Quadrik.bpt K p) = 0 ∧ E11Quadrik.Lf y (E11Quadrik.bpt K p) = 0)
```

```lean
theorem hxy_indep (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V}
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) :
    LinearIndependent F
      ![Fintype.linearCombination F N x 0, Fintype.linearCombination F N y 0]
```

```lean
theorem exists_basis {H : Submodule F V} (dH : finrank F H = 4) {u v : V} (hu : u ∈ H)
    (hv : v ∈ H) (huv : LinearIndependent F ![u, v]) :
    ∃ b : Fin 4 → V, LinearIndependent F b ∧ Submodule.span F (Set.range b) = H ∧
      b 0 = u ∧ b 1 = v
```

```lean
theorem exists_rep (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {b : Fin 4 → V}
    (hb : Submodule.span F (Set.range b) = Hᴱ) {j : Fin 3 → V} (hj : j ∈ piU 3 (Jspace M)) :
    ∃ L : Fin 4 → Matrix (Fin 3) (Fin 3) F,
      ∀ t, (fun i => j i t) = ∑ m, b m t • (L m *ᵥ fun i => ã i t)
```

```lean
theorem sTu_ne_of_mem (hs : Scaled M) {i : Fin 7} {t : Fin 54}
    (ht : t ∈ E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i))) :
    E11Quadrik.sTu S i ≠ 0
```

```lean
theorem sup_ker_e11 (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    (hsT : ∀ i, E11Quadrik.sTu S i ≠ 0)
    (hpts : ∀ i, E11Sieben.framePt S (E11Quadrik.fano i) ∈ E11Sieben.pts (aVec M) (Yset M))
    (hsum : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤ 19) :
    (⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker
      (onSet (E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i))))) =
      Hᴱ
```

```lean
theorem rank_three_nonbinary (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M)
    (hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) ≠ 0)
    (hsum : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤ 19) : False
```

```lean
theorem normal_columns (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {h : V} (hh : h ∈ Hᴱ) {d : Fin 3 → F} (hd : d ≠ 0)
    (hΩ : ∀ t, t ∉ Yset M →
      ∑ i, d i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t ≠ 0 → h t = 0) :
    h = 0
```

```lean
theorem exists_omega_place (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V}
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) {d : Fin 3 → F} (hd : d ≠ 0) :
    ∃ t, t ∉ Yset M ∧ ∑ i, d i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t ≠ 0 ∧
      Fintype.linearCombination F N x 0 t ≠ 0
```

```lean
theorem cub_bpt (h2 : (2 : K) = 0) (i q : Fin 7) :
    cub i (E11Quadrik.bpt K q) = if q = i then 1 else 0
```

```lean
theorem cub_smul (i : Fin 7) (s : K) (v : Fin 3 → K) : cub i (s • v) = s ^ 3 * cub i v
```

```lean
theorem sum_le_of_disj (Ys : Fin 7 → Finset (Fin r))
    (hdisj : ∀ i j, i ≠ j → ∀ t ∈ Ys i, t ∉ Ys j) (W : Fin 7 → Submodule K (Fin r → K))
    (hW : ∀ i, ∀ w ∈ W i, onSet (Ys i) w = w) (C : Submodule K (Fin r → K))
    (hC : ∀ i, W i ≤ C) : ∑ i, finrank K (W i) ≤ finrank K C
```

```lean
theorem zero_or_one {z : K} (h : z * z = z) : z = 0 ∨ z = 1
```

```lean
theorem idem_ratio {p q : K} (hp : p ≠ 0) (h : p * q ^ 2 - q * p ^ 2 = 0) :
    (q / p) * (q / p) = q / p ∧ q = (q / p) * p
```

```lean
theorem binary_point {v : Fin 3 → K} (hv : nFun v = 0) (h0 : v ≠ 0) :
    ∃ p : Fin 7, ∃ μ : K, μ ≠ 0 ∧ v = μ • E11Quadrik.bpt K p
```

```lean
theorem lf_mem (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    {X : Submodule F V} {v : V} (hv : v ∈ X) (n : Fin 3 → F) :
    (fun t => E11Quadrik.Lf n (fun i => ã i t) * v t) ∈ mulP1 (aVec M) X
```

```lean
theorem cub_mem (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) {h : V}
    (hh : h ∈ Hᴱ) (i : Fin 7) :
    (fun t => cub i (fun l => ã l t) * h t) ∈
      mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))
```

```lean
theorem sum_D_le_CY (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) :
    ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤
      finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
        (onSet (Yset M)))
```

```lean
theorem rank_three_nonbinary_CY (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M)
    (hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) ≠ 0)
    (hCY : finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
      (onSet (Yset M))) ≤ 19) : False
```

```lean
theorem CY_le (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
      (onSet (Yset M))) ≤ 19
```

```lean
theorem rank_three_nonbinary_false (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M)
    (hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) ≠ 0) : False
```

```lean
theorem rank_three_binary (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ E11Elf.Dtr M) (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3) :
    (∃ x y : Fin 3 → F, crs3 x y ≠ 0 ∧ Fintype.linearCombination F N x ∈ E11Elf.Dker M ∧
      Fintype.linearCombination F N y ∈ E11Elf.Dker M) ∧
    ∀ x y : Fin 3 → F, crs3 x y ≠ 0 → Fintype.linearCombination F N x ∈ E11Elf.Dker M →
      Fintype.linearCombination F N y ∈ E11Elf.Dker M →
        nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) = 0
```

```lean
theorem rank_three_binary_point (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) :
    ∃ p : Fin 7, ∃ μ : F, μ ≠ 0 ∧
      crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y) = μ • E11Quadrik.bpt F p
```

## Zuordnung zu den Prosaschritten

Quelle: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §4, Abs. 8 und 9, und §2, sowie der „Nächste Schritt“ in `erkundung/char2-allgemein/opus-lean-e11-elf.md`.

| Prosaschritt | Lean | Belegart |
|---|---|---|
| §4 Abs. 9: „Die Identität aᵀB(a×a^[2])=0 zwingt B skalar (Koeffizienten von Xᵢ³Xⱼ und Xᵢ²XⱼXₖ)“ | `quartic`, `nPol`, `lin_zero`, `aeval_quartic`, `scalar_of_quartic`, `eval_quartic`, `scalar_of_forall` | hergeleitet. `scalar_of_quartic` vergleicht nicht alle Koeffizienten. Es setzt die Quartik auf fünf Geraden ein (a = (1, X, 0), (1, 0, X), (0, 1, X), (1, 1, X), (1, X, 1) in K[X]) und liest dort lineare Polynome ab (`lin_zero`), nachgerechnet mit `linear_combination`. `scalar_of_forall` geht über `MvPolynomial.funext` (unendlicher Körper). |
| §4 Abs. 9: „In binären Koordinaten ist dies B(a×a^[2]) für eine konstante Matrix B“; „Bei d ist das linke Kreuzprodukt null und d×d^[2]≠0. Also ist die kubische Spalte identisch null“ | `qcr`, `Qe_qcr`, `Cv`, `Cv_eq_fc`, `Cv_eq_zero`. Die Spalte verschwindet an den sieben binären Punkten, ist also nach `E11Quadrik.fc_eq` eine Kombination B·(v × v^[2]). Wegen vᵀ·Cv(v) = 0 ist B skalar (`scalar_of_forall`). Bei d̃ folgt B = 0. Dazu `exists_three`, `vander`. | hergeleitet; `E11Quadrik.fc`, `fc_eq`, `n0c`/`n1c`/`n2c`, `Qe` übernommen aus `paket-e11-quadrik` |
| §4 Abs. 9: „Der quadratische Vektor im Kreuzprodukt ist folglich a mal einer Linearform, die bei d verschwindet“ | `eigen_d`, `cross_zero`, `crs3_add_smul` | hergeleitet |
| §4 Abs. 9: „Für jedes Element von D ist die Wirkung auf diesen freien Koordinaten skalar je Koordinate, da eine lineare Abbildung mit sechs festen Fano-Punkten skalar ist“ | `quad`, `scalar_quad0` … `scalar_quad6`, `scalar_of_quad` (vier Punkte außerhalb einer Fano-Geraden genügen), `exists_quad` | hergeleitet; die sieben Fälle nachgerechnet (`linear_combination`, Koeffizienten vorab außerhalb von Lean mit sympy bestimmt und in Lean geprüft) |
| §4 Abs. 9: „Mit R=(X,Y,0,0) in passender H-Basis haben die D_P höchstens Dimension drei“; „Wähle eine Basis der Ebene, deren jeder Vektor an mindestens sechs Punkten in D_P liegt“ | `exists_two_cover`, `count_quad`, `prj23`, `finrank_iSup_le'`, `count_rel` (Zählung statt Basiswahl, siehe Abweichungen) | hergeleitet; Zählungen nachgerechnet (`omega`, `decide`) |
| §4 Abs. 9: „Die Projektion von D_P auf diese ist überall voll im lokalen Kern. Somit verschwindet …“ bis „Dies widerspricht dim D=5.“ | `crs3_eq`, `jv`, `crs3_jv`, `crs3_smul_smul`, `core` | hergeleitet |
| §4 Abs. 9: „Ihre Summe der Dimensionen ist 19 und ihr Schnitt null, weil S=HP₂, C=HP₃ und S_Y=C_Y“, Teil Schnitt | `sup_ker_e11`, `Dloc_eq_zero_of_empty`, `sTu_ne_of_mem` | hergeleitet; Beweis folgt `E11Quadrik.sup_ker_eq` (übernommen, Abschrift mit 19 statt 16) |
| §2 „Kubiken trennen die sieben Punkte linear“ (in §4 als „C=HP₃“) | `sepLines`, `cub`, `cub_bpt`, `cub_smul`, `lf_mem`, `cub_mem`, `sum_le_of_disj`, `sum_D_le_CY` | hergeleitet; `cub_bpt` nachgerechnet (`fin_cases`, `linear_combination h2`); `E11Rahmen.aT_mul_mem`, `E11Quadrik.aT_on_Yc`, `E11Quadrik.pts_subset_fano`, `E11Quadrik.framePt_inj` übernommen |
| §4 Abs. 9 „S_Y=C_Y“, Teil Summe ≤ 19 | `CY_le` | hergeleitet; `Slope.Brent.ell_eq`, `Slope.Brent.qOm_le`, `decomp_Kprime_sup_span`, `aVec_mul_mem_Kprime` (aus `lean/YangBounds`), `E11Rahmen.b_eq_on_Y`, `E11Elf.finrank_SY`, `E11Elf.J_eq_HP1`, `E11Bridge.e11_data`, `E11Bridge.profile_components` übernommen |
| Übertragung in den Rahmen (Rahmenkoordinaten ã, a = Sᵀã) | `crs3_mulVec`, `Lf_mulVec`, `nFun_smul`, `nFun_bpt`, `bpt_ne_zero`, `Lf_ne_of_nb`, `hxy_indep`, `exists_basis`, `exists_rep`, `cross_eval`, `finrank_comap_of_le`, `Lf_smul` | hergeleitet; `E11Rahmen.aVec_eq`, `E11Rahmen.isUnit_det_SF`, `E11Quadrik.mulP1_aT_eq`, `MovingFrame.map_lin`, `E11Elf.sym_pair`, `E11Elf.mem_Dker_iff`, `E11Elf.mem_Dtr_iff`, `E11Elf.five_le_finrank_D`, `E11Sieben.sum_local_ge` übernommen |
| §4 Abs. 9 als Ganzes | `rank_three_nonbinary` (mit Summenannahme), `rank_three_nonbinary_CY` (mit dim C_Y ≤ 19), `rank_three_nonbinary_false` (ohne Zusatzannahme) | hergeleitet |
| §4 Abs. 8, erster Teil, mit Abs. 9: „Bleibt ein nichtbinärer Nullpunkt d“, also bleibt nur der binäre | `rank_three_binary`, `zero_or_one`, `idem_ratio`, `binary_point`, `rank_three_binary_point` | hergeleitet; `E11Elf.rank_three`, `E11Elf.e11_rel`, `E11Elf.exists_span_H` übernommen |
| §4 Abs. 8: „im Widerspruch zur Unabhängigkeit der zwölf Normalenspalten“ (Form: h verschwindet an den Ω-Stellen mit Rohgerade nicht durch d ⇒ h = 0) | `normal_columns`, `exists_omega_place` | hergeleitet; `MovingFrame.cross`, `E11Rahmen.bT`, `E11Rahmen.crossT_on_Y`, `E11Rahmen.nMap_injOn` übernommen |
| §4 Abs. 8: „Die Urbildmenge ist genau zweidimensional wegen Eindeutigkeit von R. Ist d binär, sind x,y fest wählbar.“ | nicht formalisiert | – |
| §4 Abs. 8: „Auf einer Ω-Stelle mit Rohgerade nicht durch d ist M … c A(s,t)(A(s,t)|_{d⊥})ᵀ … Faktor c vom Grad −1 null. Damit trägt h_x auf Ω nur auf Geraden durch d“ | nicht formalisiert | – |
| Schritt 2(b), feste rechte Räume W_P (§4 Abs. 2) | nicht formalisiert | – |

## Nächster Schritt (genau benannt)

Der nichtbinäre Nullpunkt ist geschlossen (`rank_three_nonbinary_false`). Nach `rank_three_binary_point` bleibt für Rang drei nur dieser Fall: Der Nullpunkt d̃ = x̃ × ỹ ist ein Vielfaches eines binären Punkts P. Dafür fehlt:

1. **Lokales Modell an Ω-Stellen.** Dies ist der erste Satz des binären Falls. Der Auftrag fragt: „Für j ∈ D ist j(t) an jeder Ω-Stelle t durch den linken Wert bestimmt“.
   - `Dtr` sagt an Ω-Stellen nur a × j ∈ U³. Dazu braucht es eine Darstellung des linken Werts A(t) an Ω als Matrix linear in den inneren Variablen (s, t) und des rechten Pfadwerts. Astra benutzt das in §2 als „X = A_t(1,z)ᵀ“ und „a×b proportional zur binären Normalen N_t mal λ⁻²“.
   - In den vorhandenen Paketen steht davon nur `E11Rahmen.bT` mit `crossT_on_Y`. Das ist die Y-Seite, an Ω fehlt dieselbe Aussage. Erster Lean-Satz: An jeder Ω-Stelle t ist (ã × b̃)(t) ein Vielfaches ≠ 0 der binären Normalen der Rohgeraden an t, mit einem Faktor in F.
   - Dafür braucht es aus `paket-e11-rahmen` die Darstellung von b̃ an Ω. Ein Ansatz ist `E11Rahmen.nMap` (die Normalenabbildung) zusammen mit der Rahmenbedingung `IsFrame`.
2. **Schritt 2(b) oder Ersatz: x, y fest wählbar.**
   - Ist d binär, dann sind x, y nach Astra konstant, also binäre Vektoren. In Lean hieße das: x̃, ỹ ∈ k³ bis auf einen gemeinsamen Skalar aus F.
   - Möglicher Ersatz ohne W_P: Man zeigt, dass das Urbild {x : N x ∈ a·H} genau zweidimensional ist („Eindeutigkeit von R“, `E11Elf.e11_rel` gibt R bis auf Skalar). Dann ist das Urbild durch d bestimmt, also gleich d^⊥. Für d binär ist d^⊥ über k definiert.
3. **Der Grad-(−1)-Schluss.**
   - An einer Ω-Stelle t mit d · (ã × b̃)(t) ≠ 0 hat N(t) auf d^⊥ die Form c A (A|_{d⊥})ᵀ.
   - Die drei quadratischen Produkte der beiden eingeschränkten Koordinaten haben keinen gemeinsamen Teiler. Daraus folgt c = 0, also h_x(t) = 0 an jeder solchen Stelle.
   - Mit `exists_omega_place` ist das ein Widerspruch, denn dieser Satz liefert genau so eine Stelle mit h_x(t) ≠ 0. Damit wäre Rang drei geschlossen.
   - Für den Teilerschluss brauchen die Einträge eine Darstellung als Polynome in (s, t). Das führt zurück auf Punkt 1.
4. Erst danach kommt Astra §5 (Rang eins) mit `E11Elf.rank_one` als Eingang, dann Astra §6 (u ≤ 1).

## Technisches

- **Verkettete Taktiken.** `first | linear_combination h2 | linear_combination 2 * h2 | …` nach `fin_cases … <;> simp … <;> norm_num` erzeugt Warnungen der Linter für unerreichte Taktiken. Ein einzelnes `linear_combination h2` reichte für alle 49 Fälle von `cub_bpt`.
- **`simp_all` bei Quotienten.** `simp_all` mit Hypothesen der Form `v 1 / v 0 = 0` und `v 1 = 0 * v 0` läuft in die Rekursionsgrenze. Stattdessen `simp [E11Quadrik.bpt, r1, r2, mul_comm]` mit den gezielten Gleichungen.
- **`induction … using Submodule.span_induction` in einem `have`.** Steht die Induktion in einem `have` mitten im Beweis, dann nimmt sie Hypothesen über die Induktionsvariable in den Induktionsmotiv auf, und die Induktionshypothesen werden Implikationen. Abhilfe: die Aussage als eigenes `have … : ∀ w ∈ span …, …` vor dem Kontext formulieren.
- **Kopien unter `lean/YangBounds/`.** Eine alte Kopie von `E11RangDrei.lean` unter `lean/YangBounds/` lässt den Schritt `stage` scheitern („differs“). Vor dem Paketlauf löschen.
- **Veraltete Namen.**
  - `if_pos`, `if_neg` und `push_neg` sind veraltet. Statt `if_pos` und `if_neg` geht `simp only [h, ↓reduceIte]`, statt `push_neg` geht `push Not at h`.
  - `Finset.card_eq_zero.1 (by omega)` braucht die Fallunterscheidung vorher.
- **Bezeichner.** `x̃` ist kein gültiger Lean-Bezeichner. Ich nehme `xt`, `yt`.

## Dateien

- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11RangDrei.lean` (neu)
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (neu)
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag, Paketname, zwei Pfade je Auslöser)
- `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md` (dieser Bericht)
- `versuche/V-E11T-LEAN-e11-rang-drei.md` (neu)

## Gelesen

- `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15 und die übrigen);
- `versuche/V-E11*.md`, besonders `V-E11E-LEAN-e11-elf.md`;
- der Auftrag;
- `erkundung/char2-allgemein/opus-lean-e11-elf.md` (Zuordnung, „Nächster Schritt“);
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–4;
- die Lean-Dateien der Bauliste, soweit benutzt: `E11Elf`, `E11Quadrik`, `E11Sieben`, `E11Rahmen`, `E11Bridge`, `E11Kubik`, `MovingSpaces`;
- aus `lean/YangBounds` die Dateien `SlopeSixteen.lean` (`ell_eq`, `brent_sum_top`), `SlopePairSpace.lean` (`qOm_le`), `K327Decomp.lean` (`decomp_Kprime_sup_span`) und `S4BedingterAusschluss.lean` (`aVec_mul_mem_Kprime`), alle nur gelesen;
- der Workflow `erkundung-n2n.yml`.
