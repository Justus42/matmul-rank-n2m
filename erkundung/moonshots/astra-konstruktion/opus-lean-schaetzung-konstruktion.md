Außerhalb der Stufen, kein Status.

# Lean-Schätzung für Astras Konstruktion (K) und den Grenzwert n + p (G)

**Autor.** Claude Code (Opus), Effort medium. Keine Subagenten, keine Fremdmodell-Anfrage, kein Lean- oder Mathlib-Bau. Ins Projektgedächtnis ist nichts eingeblendet worden.

**Lesestand.** `main` bei `7e0c7c09d51a41a1ee9364d90771d7f4464460a4` (nach Merge von #1584), `stufe17` bei `8b2ee0288343be4470f21c7d3177c7a513337194`. Mathlib im Quelltext bei `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, der Revision aus `lean/lake-manifest.json` auf `stufe17` (Lean `v4.36.0`). Zeilennummern zu Mathlib beziehen sich auf diese Revision.

**Gelesen.** `CLAUDE.md`, Auftrag, `PROTOKOLL.md` (Kopf, Abschnitte 1–3 in Auszügen), Schluss von `LOG.md`; `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §1; `begleitchat-pruefung.md`; `opus-gegenlesung-astra-konstruktion.md` samt Anhang A; `lean/MatMulRank/Definitions.lean`; auf `stufe17`: `lean/palomarPlusOne/OVERVIEW.md`, Kopf von `lean/palomarPlusOne/formalization.yaml`, `lean/comparatorPlusOne.json`, `lean/MatMulRank/ChallengePlusOne.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/Basic.lean` (Rang-Lemmata), Ausschnitte von `lean/YangBounds/Upper4x2x5.lean` und `ThreeThreeEquality.lean`; aus `erkundung/` die Pakete `format-npm/lean/paket-stapleton/PlusOneConsequences.lean` und `n2n/lean/paket-buendel-astra/BundleSymmetric.lean`. `versuche/` enthält zu dieser Konstruktion nichts.

## Kurzfassung

| Frage | Antwort in einem Satz |
|---|---|
| 1. Aussagen | (K) als Ungleichung mit Binomialkoeffizienten, (G) als `Tendsto … (𝓝 (n + p))` wie in `ChallengePappus`; die B-044-Endsätze reichen für alle Paare in (G), sobald eine Vertauschung R(n,p,m) = R(p,n,m) vorliegt; die gibt es im Hauptbaum nicht (zyklische Symmetrie: nicht gefunden, allgemeine Transposition nur in `erkundung/`). |
| 2. Mathlib | Homogene Teile, `pderiv` mit Produktregel, Homogenität der Ableitung und das Verschwinden homogener Polynome samt Körperschwelle stehen in Mathlib; Monombasis mit `finrank` = Binomialkoeffizient und multivariate Interpolation: nicht gefunden, aus vorhandenen Bausteinen kurz zusammensetzbar. |
| 3. Weg | Eine einzige abstrakte Interpolationsaussage pro Grad (Auswertungen spannen den Dualraum von P_e auf, daraus Dualbasis) ersetzt Lagrange-Polynome; Koordinaten über eine beliebige Basis von P_d und die Projektion `homogeneousComponent d`; Binomialformeln braucht man nur für die Gestalt der Aussage und für den Quotienten N_{d+1}/N_d; für (G) Fekete statt Restklassenrechnung. |
| 4. Schätzung | (K) etwa 400–700 Zeilen, (G) zusätzlich etwa 250–450, Körperschwelle q ≥ d + 1 zusätzlich etwa 15–40; kritischer Pfad Interpolation → Zusammenbau → (K) → obere Hälfte von (G). |

---

## 1. Aussagen

### 1.1 (K)

**hergeleitet.** Mit N_e = C(e + np − 1, e) (Monome vom Grad e in np Variablen) und N_{d+1} = C(d + np, d + 1). Die Voraussetzungen `1 ≤ n`, `1 ≤ p` halten die natürliche Subtraktion `d + n * p - 1` sauber; für np = 0 ist die Aussage ohnehin leer.

```lean
/-- **Product-rule construction**: `R_K(⟨n, p, N_d⟩) ≤ n N_d + p N_{d+1}`, where
`N_e = C(e + np − 1, e)` is the number of monomials of degree `e` in `n p` variables.
Range: all `n, p ≥ 1` and all `d`. Field: every infinite field `K`. -/
theorem rank_le_product_rule (K : Type u) [Field K] [Infinite K] (n p d : ℕ)
    (hn : 1 ≤ n) (hp : 1 ≤ p) :
    tensorRank K n p ((d + n * p - 1).choose d) ≤
      n * (d + n * p - 1).choose d + p * (d + n * p).choose (d + 1) := by
  sorry
```

Variante mit Körperschwelle (Frage 4, optional), dieselbe Folgerung:

```lean
theorem rank_le_product_rule_card (K : Type u) [Field K] (n p d : ℕ)
    (hn : 1 ≤ n) (hp : 1 ≤ p) (hK : Infinite K ∨ d + 1 ≤ Nat.card K) :
    tensorRank K n p ((d + n * p - 1).choose d) ≤
      n * (d + n * p - 1).choose d + p * (d + n * p).choose (d + 1) := by
  sorry
```

**hergeleitet.** Die Oder-Form ist lesbarer als Mathlibs Kardinalform `(d + 1 : Cardinal) ≤ #K`; im Beweis übersetzt man sie in diese (für `Infinite K` über `Cardinal.natCast_le_aleph0`, für endliches K über `Cardinal.mk_fintype`/`Nat.card`). Die Gegenlesung (`opus-gegenlesung-astra-konstruktion.md` §1) zeigt, dass q ≥ d + 1 die scharfe Schwelle der Konstruktion ist, nicht der Wahrheit der Ungleichung.

Eine Alternative ohne Binomialkoeffizienten wäre N_e := `Module.finrank K (MvPolynomial.homogeneousSubmodule (Fin n × Fin p) K e)`. Sie spart den Baustein B6 (§4), macht die Aussage aber schwerer lesbar und hängt an einer Mathlib-Definition mehr. Für (G) braucht man die Binomialform ohnehin (§3.4). Empfehlung: Binomialform.

### 1.2 (G)

**hergeleitet.** Vorbild ist `MatMulRank.ChallengePappus` (`limit_bounds`, `stufe17`), die schon `Filter.Tendsto` und `𝓝` über ℝ benutzt. Zwei Aussagen, eine allgemeine obere und der Grenzwert:

```lean
open Filter Topology

/-- Upper slope over an infinite field: for every `ε > 0`, eventually
`R_K(⟨n, p, m⟩) ≤ (n + p + ε) m`. Range: all `n, p`. Field: every infinite field. -/
theorem rank_slope_upper (K : Type u) [Field K] [Infinite K] (n p : ℕ) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ m : ℕ in atTop, (tensorRank K n p m : ℝ) ≤ ((n + p : ℕ) + ε) * m := by
  sorry

/-- **Limit slope `n + p`**: `R_K(⟨n, p, m⟩) / m → n + p`.
Range: `min(n, p) ≥ 2` and `max(n, p) ≥ 4`, or `(n, p) = (3, 3)`. Field: every infinite field. -/
theorem rank_slope_tendsto (K : Type u) [Field K] [Infinite K] (n p : ℕ)
    (h : (2 ≤ min n p ∧ 4 ≤ max n p) ∨ (n = 3 ∧ p = 3)) :
    Tendsto (fun m : ℕ => (tensorRank K n p m : ℝ) / m) atTop (𝓝 ((n + p : ℕ) : ℝ)) := by
  sorry
```

**hergeleitet (Wahl der Form).** `Tendsto` ist kürzer und eindeutiger als eine ε-M-Form, und sie hat im Repo einen Vorläufer mit Comparator-Lauf. Die ε-Form `∀ ε > 0, ∃ M, ∀ m ≥ M, |R/m − (n+p)| < ε` wäre topologiefrei, aber länger und fehleranfälliger (Division durch m = 0, Betrag). Wer die Statement-Datei topologiefrei halten will, nimmt nur `rank_slope_upper` in ε-Form und stellt die exakte Untergrenze (n + p)·m ≤ R daneben; das ist dieselbe Information. Die Division durch `m = 0` ist in Lean 0 und stört den Grenzwert nicht (so auch in `ChallengePappus`).

### 1.3 Reichen die B-044-Endsätze?

**übernommen (Quelle: `lean/palomarPlusOne/OVERVIEW.md` und `ChallengePlusOne.lean` auf `stufe17`).** Die Endsätze von B-044 gelten über jedem Körper:

| # | Name | Aussage | Bereich |
|---|---|---|---|
| 1 | `MatMulRank.yang_plus_one_all` | `(n + 2) * m + n - 2 ≤ tensorRank K n 2 m` | `4 ≤ n ≤ m` |
| 2 | `MatMulRank.stapleton_plus_one_all` | `(n + p) * m + n - 1 ≤ tensorRank K n p m` | `4 ≤ n ≤ m`, `3 ≤ p` |
| 3 | `MatMulRank.plus_one_bundle` | `(n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m` | `4 ≤ n ≤ m`, `2 ≤ p` |
| 4 | `MatMulRank.three_three_plus_one_ge_five` | `6 * m + 2 ≤ tensorRank K 3 3 m` | `5 ≤ m` |

**hergeleitet (Fallunterscheidung für (G)).** Gebraucht wird nur (n + p)·m ≤ R(⟨n,p,m⟩) für alle großen m.

- n ≥ 4, p ≥ 2: Satz 3 mit (n, p, m) für m ≥ n.
- n ∈ {2, 3}, p ≥ 4: Satz 3 mit (p, n, m) für m ≥ p; die innere Dimension n ≥ 2 ist zulässig. Dafür braucht man **R(⟨n,p,m⟩) = R(⟨p,n,m⟩)**.
- (3, 3): Satz 4 für m ≥ 5.

Damit sind alle Paare von (G) gedeckt. Die Substitution R(n,p,m) ≥ R(n,p−1,m) + m aus der Literaturwache (§4.2 dort) wird nicht gebraucht.

**hergeleitet (Symmetrie).** ⟨p,n,m⟩ entsteht aus ⟨n,p,m⟩ durch zweimal zyklisch (⟨n,p,m⟩ → ⟨p,m,n⟩ → ⟨m,n,p⟩) und einmal Transposition (⟨a,b,c⟩ → ⟨c,b,a⟩). Mit der Definition `BilinearAlgorithm` (zwei Linearformen und eine Ausgabematrix) ist die Transposition direkt. Die zyklische Abbildung muss die Ausgabe dualisieren:

- neue linke Form auf p×m: `beta t`;
- neue rechte Form auf m×n: `Y ↦ ∑ i j, coeff t i j * Y j i` (Spurpaarung mit `coeff t`);
- neue Ausgabe in p×n: Eintrag (k, i) gleich `alpha t (Matrix.single i k 1)`.

Die Korrektheit folgt aus `correct (Matrix.single i k 1) B`, auf das die Spurpaarung mit Y angewandt wird: tr(E_{ik}·B·Y) = (B·Y)_{k i}. Im Hauptbaum fehlt das.

### 1.4 Vorhandene Lemmata im Repo

| Baustein | Fundstelle | Reichweite |
|---|---|---|
| Spaltenblöcke, Subadditivität | `YangBounds.BilinearAlgorithm.appendColumns`, `YangBounds.tensorRank_le_add_columns` in `lean/YangBounds/Upper3x2x9.lean` (`stufe17`) | allgemeine `n l m₁ m₂`; nicht auf `main` unter `lean/` |
| Subadditivität in Challenge-Form, Fekete | `MatMulRank.Pappus.rank_subadditive`, `tendsto_rankSlope` in `lean/YangBounds/PappusAsymptotic.lean`; `rank_add_columns` in `PappusHopcroftKerr.lean` | nur ⟨3,2,m⟩; Verallgemeinerung auf (n, p) ist Umbenennung |
| Brücke der Rangdefinitionen | `MatMulRank.tensorRank_eq_yangBounds` (`lean/MatMulRank/Solution.lean:63`) | allgemein |
| Rang-Grundlemmata | `YangBounds.tensorRank_le`, `tensorRank_attained`, `le_tensorRank_iff`, `tensorRank_le_mul` (`lean/YangBounds/Basic.lean`) | allgemein |
| Transposition | `YangBounds.Transponiert444.transp` (`lean/YangBounds/Transponiert444.lean`) | nur innere Dimension 2 |
| Transposition, allgemein | `MatMulRank.BilinearAlgorithm.transp`, `tensorRank_transpose` in `erkundung/format-npm/lean/paket-stapleton/PlusOneConsequences.lean` | jede innere Dimension; liegt nur in `erkundung/`, ohne Status, etwa 25 Zeilen |
| Vertauschung bei p = 2 | `tensorRank_swap_two` in `erkundung/n2n/lean/paket-buendel-astra/BundleSymmetric.lean` | R(n,2,m) = R(m,2,n), nur `erkundung/` |
| Zyklische Symmetrie | nicht gefunden | — |
| Umindizieren `Fintype`-Index → `Fin r` | nicht gefunden | — |
| Polynom-Vorlage | `ThreeThreeEquality.lean` (B-044-Kette) benutzt `pderiv`, `homogeneousComponent`, `IsHomogeneous.sum_X_mul_pderiv` | Stil- und Importvorlage |

**Was fehlt:** zyklische Symmetrie und Vertauschung (n, p); allgemeine Transposition im Hauptbaum; Umindizieren; die ganze Polynom-Seite (§3).

## 2. Mathlib-Bestand

**übernommen (Quelle: Mathlib-Quelltext bei `fc4f59e5`).** Ein Bau war nicht verlangt und ist nicht erfolgt; die Namen sind nur im Quelltext nachgesehen.

### 2.1 Homogene Polynome

- `MvPolynomial.homogeneousSubmodule σ R n` (`Mathlib/RingTheory/MvPolynomial/Homogeneous.lean:87`), `mem_homogeneousSubmodule` (:98).
- `homogeneousSubmodule_eq_finsupp_supported` (:104): gleich `AddMonoidAlgebra.supported _ R {d | d.degree = n}`.
- `homogeneousSubmodule_fg` (:109, `[Finite σ]`), daraus `FiniteDimensional`.
- `homogeneousSubmodule_mul` (:115), `IsHomogeneous.mul` (:227), `homogeneousSubmodule_one_eq_span_X` (:119).
- `homogeneousComponent` (:535) als Linearabbildung auf dem ganzen Ring, `homogeneousComponent_mem` (:544), `homogeneousComponent_of_mem` (:588), `homogeneousComponent_eq_self` (:593).
- **Monombasis und `finrank` = Binomialkoeffizient: nicht gefunden.** Bausteine dafür:
  - `AddMonoidAlgebra.supportedEquivFinsupp` (`Mathlib/Algebra/MonoidAlgebra/Module.lean:172`, über `to_additive`) und `Finsupp.supportedEquivFinsupp` (`Mathlib/LinearAlgebra/Finsupp/Supported.lean:196`);
  - `Module.finrank_finsupp_self` (`Mathlib/LinearAlgebra/Dimension/Constructions.lean:248`);
  - `Finsupp.degree` (`Mathlib/Data/Finsupp/Weight.lean:215`), `Finsupp.degree_eq_sum` (:222);
  - `Finset.card_finsuppAntidiag_nat_eq_choose` und `…_multichoose` (`Mathlib/Algebra/Order/Antidiag/FinsuppEquiv.lean:72, 76`): `#(s.finsuppAntidiag n) = (#s + n - 1).choose n`;
  - `Nat.multichoose_eq` (`Mathlib/Data/Nat/Choose/Basic.lean:415`), `Nat.succ_mul_choose_eq`, `Nat.choose_succ_right_eq` (:212).

### 2.2 Formale Ableitungen

- `MvPolynomial.pderiv` (`Mathlib/Algebra/MvPolynomial/PDeriv.lean:60`), eine `Derivation`; also linear.
- Produktregel `pderiv_mul` (:109); `pderiv_X` (:91), `pderiv_X_self` (:96), `pderiv_X_of_ne` (:99), `pderiv_C` (:85), `pderiv_C_mul` (:117), `coeff_pderiv` (:120).
- Homogenität: `MvPolynomial.IsHomogeneous.pderiv` (`Mathlib/RingTheory/MvPolynomial/EulerIdentity.lean:47`): Grad `n - 1` (natürliche Subtraktion; bei n = 0 ist die Ableitung ohnehin 0).
- Euler: `IsHomogeneous.sum_X_mul_pderiv` (:73); für die Konstruktion nicht nötig.

### 2.3 Verschwinden über (großen) Körpern

- `MvPolynomial.funext` (`Mathlib/Algebra/MvPolynomial/Funext.lean:82`, `[IsDomain R] [Infinite R]`), `funext_iff` (:87), `funext_set` (:56).
- Für homogene Polynome mit Körperschwelle (`Homogeneous.lean`):
  - `IsHomogeneous.eq_zero_of_forall_eval_eq_zero_of_le_card` (:481), Voraussetzung `n ≤ #R`;
  - `IsHomogeneous.funext_of_le_card` (:496);
  - `IsHomogeneous.eq_zero_of_forall_eval_eq_zero` (:505, `[Infinite R]`) und `IsHomogeneous.funext`.
- **hergeleitet.** Die `_le_card`-Fassung ist genau die Schwelle e ≤ q für P_e, also q ≥ d + 1 für e = d + 1. Damit kostet die Körperschwelle fast nichts zusätzlich.

### 2.4 Auswertungen spannen den Dualraum auf

- **Punktmengen mit Auswertungsbasis („unisolvent“), multivariate Interpolation: nicht gefunden.** Mathlib hat `Lagrange` nur für eine Variable.
- Bausteine (`Mathlib/LinearAlgebra/Dual/Lemmas.lean`):
  - `FiniteDimensional.mem_span_of_iInf_ker_le_ker` (:385): Liegt der gemeinsame Kern einer beliebig indizierten Familie L im Kern von K, so ist K im Spann. Keine Endlichkeit des Index nötig, daher direkt für alle Punkte von K^{np} verwendbar.
  - `mem_span_of_iInf_ker_le_ker` (:400) mit `[Finite ι]`.
  - `Submodule.span_eq_top_of_ne_zero` (:369, braucht `IsReflexive` und `Projective` des Quotienten).
  - `span_flip_eq_top_iff_linearIndependent` (:1074).
- Basisauswahl: `exists_linearIndependent` (`Mathlib/LinearAlgebra/LinearIndependent/Lemmas.lean:799`).
- Dualbasen (`Mathlib/LinearAlgebra/Dual/Basis.lean`):
  - `Basis.dualBasis` (:132), `dualBasis_apply` (:153), `Basis.sum_dual_apply_smul_coord` (:112);
  - `Module.DualBases` (:221) mit `lc_coeffs` (:274) und `DualBases.basis` (:278);
  - `Module.evalEquiv` für den Rückweg aus dem Bidual.

## 3. Weg

### 3.1 Abstrakte Interpolationsaussage statt Lagrange-Polynome

**hergeleitet.** Beide Produktsorten (a·f_k ∈ P_{d+1} und a·D_b f ∈ P_d) sind Fälle derselben Aussage:

> **(I_e)** Ist e ≤ #K, so gibt es Punkte x : Fin N → (Fin n × Fin p → K) und Elemente ℓ : Fin N → P_e mit N = finrank P_e und h = Σ_j eval(x_j, h) • ℓ_j für jedes h ∈ P_e.

Beweis in vier Schritten:

1. Die Auswertungen ev_x, eingeschränkt auf P_e, haben den gemeinsamen Kern 0 (`IsHomogeneous.eq_zero_of_forall_eval_eq_zero_of_le_card`).
2. Also spannen sie den Dualraum auf (`FiniteDimensional.mem_span_of_iInf_ker_le_ker`, angewandt auf jede Koordinatenform).
3. `exists_linearIndependent` liefert daraus eine Basis des Dualraums aus Auswertungen. Ihre Länge ist finrank (Dual) = finrank P_e.
4. Die Prädualbasis ℓ (über `Basis.dualBasis` und `Module.evalEquiv`, oder direkt über `Module.DualBases`) gibt die Entwicklung.

Das ist genau „Rang ≤ dim über die Dualbasis aus Auswertungen“. Lagrange-Polynome, Vandermonde-Determinanten und konkrete Punktmengen fallen weg.

Eine noch abstraktere Form („bilinearer Rang der Multiplikation P_1 × P_{e−1} → P_e ist höchstens dim P_e“) wäre dieselbe Rechnung. Als eigene Aussage über bilineare Abbildungen müsste man aber einen zweiten Rangbegriff neben `BilinearAlgorithm` einführen und wieder zurückübersetzen. Das lohnt nicht. (I_e) direkt im Zusammenbau zu benutzen ist kürzer.

### 3.2 Koordinaten ohne Monombasis

**hergeleitet.** Mit m := finrank P_d nimmt man eine beliebige Basis b : Basis (Fin m) K P_d (`Module.finBasisOfFinrankEq`) und eine Koordinatenabbildung auf dem ganzen Ring:

- crd : MvPolynomial → (Fin m → K), g ↦ b.equivFun ⟨homogeneousComponent d g, _⟩.
- crd ist linear. Auf P_d gibt es die Koordinaten zurück, außerhalb ignoriert es die anderen Grade. Damit braucht man im Zusammenbau keine Zugehörigkeitsbeweise für Teilräume, nur am Ende für Σ_k A_{ik} f_k ∈ P_d.
- Eingaben: f_k(B) := Σ_μ B k μ • b μ und a(A) := Σ A_{ik} X_{ik}, beide linear.
- Ausgabe: (A·B) i μ = crd(Σ_k A_{ik} f_k) μ.

Die Binomialform von m kommt erst ganz am Ende über finrank P_d = C(d + np − 1, d) hinein (Baustein B6).

### 3.3 Zusammenbau

**hergeleitet.**

- **Identität (1).** D_i(a f) − a·D_i(f) = Σ_k A_{ik} f_k folgt aus `pderiv_mul`, `pderiv_X` und Linearität (`Finset.sum` über k).
- **Terme.** Indexmenge ι = (Fin N_{d+1} × Fin p) ⊕ (Fin N_d × Fin n), mit |ι| = p·N_{d+1} + n·N_d.
  - Klasse I, (j, k): links A ↦ eval π_j (a A), rechts B ↦ eval π_j (f_k B), Ausgabe Zeile i = crd(pderiv (i,k) ℓ_j).
  - Klasse II, (j, b): links A ↦ eval κ_j (a A), rechts B ↦ eval κ_j (D_b f), Ausgabe = −(Zeile b gleich crd u_j, sonst 0).
- **Korrektheit.** (I_{d+1}) wird auf a·f_k angewandt, danach `pderiv` (linear); (I_d) wird auf a·D_b f angewandt. Der Rest ist Summenumordnung. Für d = 0 ist D_b f = 0; eine kurze Fallunterscheidung oder `IsHomogeneous.pderiv` mit Grad 0 − 1 = 0 deckt das ab.
- **Umindizieren.** Ein Hilfslemma macht aus einer Zerlegung über einen `Fintype`-Index der Mächtigkeit r einen `BilinearAlgorithm … r` (über `Fintype.equivFin`).

### 3.4 Binomialformeln: wo sie nicht zu umgehen sind

**hergeleitet.** Für (K) braucht man finrank P_e = C(e + np − 1, e) nur wegen der Gestalt der Aussage. Für (G) braucht man den Quotienten:

> N_{d+1}·(d + 1) = N_d·(d + np), also p·N_{d+1}/N_d = p + p(np − 1)/(d + 1) → p.

Das folgt aus `Nat.succ_mul_choose_eq` in wenigen Zeilen, sobald N in Binomialform steht. Ein Weg ohne Dimensionsformel ist mir nicht eingefallen. Man bräuchte sonst eine eigene Wachstumsaussage für finrank P_e, und die wäre länger als B6.

**offen.** Wie zäh die Brücke `AddMonoidAlgebra.supported {d | d.degree = e}` ↔ `Finset.univ.finsuppAntidiag e` in Lean ist (Coercions zwischen `Set`, `Finset` und Subtyp, `Finsupp.degree` gegen Summe), lässt sich ohne Bau nicht sagen. Das ist der unsicherste Posten der Schätzung.

### 3.5 (G) über Fekete statt Restklassen

**hergeleitet.**

- Subadditivität in m (`tensorRank_le_add_columns`) und `Subadditive.tendsto_lim` (`Mathlib/Analysis/Subadditive.lean:155`) geben die Existenz des Grenzwerts L = lim R(m)/m über jedem Körper. Das Muster steht wörtlich in `PappusAsymptotic.lean` für ⟨3,2,m⟩.
- Obere Hälfte: `Subadditive.lim_le_div` (:109) bei m = N_d gibt L ≤ n + p·N_{d+1}/N_d. Mit §3.4 folgt L ≤ n + p.
- Untere Hälfte: §1.3 gibt (n + p)·m ≤ R für große m. Mit `le_of_tendsto` (wie `le_rankSlope` in `PappusAsymptotic.lean`) folgt L ≥ n + p.
- Eine Restklassenrechnung R(kN + s) ≤ k·R(N) + nps entfällt. `Subadditive.apply_mul_add_le` (:115) stünde bereit, falls man `rank_slope_upper` direkt statt über Fekete beweisen will.

## 4. Schätzung

**hergeleitet (Schätzung, kein Bau).** Zeilen einschließlich Docstrings, im Stil der Dateien auf `stufe17`. Vergleichsgrößen:

- `Upper3x2x9.lean`: 133 Zeilen, davon `appendColumns` mit Beweis etwa 25.
- `PappusAsymptotic.lean`: 113 Zeilen, Fekete-Muster.
- `PappusHopcroftKerr.lean`: 133 Zeilen.
- `PlusOneConsequences.lean`: Transposition etwa 25 Zeilen.
- `Upper4x2x5.lean`: 263 Zeilen, überwiegend `decide`, für die Polynomseite kein guter Vergleich.
- `ThreeThreeEquality.lean`: 411 Zeilen, mit `pderiv` und Euler.
- `SolutionPlusOne.lean`: 105 Zeilen.

### 4.1 (K) allein

| Baustein | Inhalt | Zeilen |
|---|---|---|
| B1 | Umindizieren `Fintype`-Index → `Fin r` | 25–40 |
| B2 | Polynom-Plumbing: a(A), f_k(B), crd, endliche Dimension von P_e, ∂ bildet P_{e+1} nach P_e ab | 60–100 |
| B3 | Identität (1) | 30–50 |
| B4 | Interpolationsaussage (I_e) mit Körperschwelle `e ≤ #K` | 80–130 |
| B5 | Zusammenbau und Korrektheitsbeweis | 120–220 |
| B6 | finrank P_e = C(e + np − 1, e) | 50–120 |
| B7 | Aussage, Brücke `tensorRank_eq_yangBounds`, Umschreiben von m | 15–30 |
| **Summe (K)** | | **380–690** |

**Kritischer Pfad:** B4 → B5 → B7. B1, B3 und B6 sind unabhängig und parallel machbar. Die Risiken liegen in B5 (Summenumordnung mit Matrixindizes) und B6 (§3.4, offen).

### 4.2 (G) zusätzlich

| Baustein | Inhalt | Zeilen |
|---|---|---|
| G1 | Transposition allgemein (aus `erkundung/` übernehmbar) | 25–40 |
| G2 | Zyklische Symmetrie und daraus R(n,p,m) = R(p,n,m) | 80–140 |
| G3 | Subadditivität in Challenge-Form für (n, p) und Fekete-Grenzwert | 25–40 |
| G4 | Quotient N_{d+1}(d+1) = N_d(d+np) | 10–25 |
| G5 | Obere Hälfte: L ≤ n + p (reelle Abschätzung, Wahl von d) | 50–90 |
| G6 | Untere Hälfte: Fallunterscheidung über die B-044-Sätze 3 und 4 samt Vertauschung, dann `le_of_tendsto` | 40–80 |
| G7 | Aussagen `rank_slope_upper`, `rank_slope_tendsto` | 15–30 |
| **Summe (G) zusätzlich** | | **245–445** |

**Kritischer Pfad:** (K) → G4 → G5 → G7. G1/G2 und G6 laufen parallel.

**Abhängigkeit.** Die Lösungsdatei für (G) importiert die B-044-Kette, also `MatMulRank.SolutionPlusOne` oder die `YangBounds`-Endsätze. Sie gehört deshalb auf `stufe17` oder hinter einen Merge von `stufe17`. Für (K) allein reichen `Definitions.lean`, die Brücke und `YangBounds/Basic.lean`.

### 4.3 Körperschwelle q ≥ d + 1 (optional)

**hergeleitet.** +15–40 Zeilen. B4 wird ohnehin mit `e ≤ #K` geführt (§2.3). Dazu kommen nur die Übersetzung von `Infinite K ∨ d + 1 ≤ Nat.card K` in die Kardinalform und die zweite Aussage. Für (G) bringt die Schwelle nichts: Bei festem F_q braucht die Konstruktion q ≥ d + 1, also beschränktes d, und gibt dann keine Steigung n + p. Nach Astra §6 ist die Steigung über F_q für p = 2 und n ≥ 5 sogar echt größer (übernommen, Quelle: `astra-steigung-n2m.md` §6).

### 4.4 Gesamt

| Umfang | Zeilen |
|---|---|
| (K) | 380–690 |
| (K) + (G) | 625–1135 |
| (K) + (G) + Schwelle | 640–1175 |

Für einen Vergleich: das ist etwa die Größenordnung von zwei bis drei mittleren Dateien der B-044-Kette, deutlich unter `SlopeFifteen.lean` (1520 Zeilen).

## 5. Offen

- B6: Aufwand der Brücke zwischen `supported {d | d.degree = e}` und `finsuppAntidiag` (§3.4).
- Ob `FiniteDimensional.mem_span_of_iInf_ker_le_ker` mit einem Index vom Typ `Fin n × Fin p → K` ohne Universumsprobleme greift. Nach der Signatur (`ι : Type*`) sollte es gehen; nicht gebaut.
- Ob `Module.finBasisOfFinrankEq` oder `Module.finBasis` für P_d (als Teilmodul-Subtyp) die Instanzen ohne Handarbeit findet; nicht gebaut.
- Status der B-044-Sätze und Merge-Lage von `stufe17` habe ich nicht beurteilt. Ich habe nur die Aussagen und Bereiche aus den Lean-Dateien übernommen.
