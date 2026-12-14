Außerhalb der Stufen, ungeprüft, kein Status.

# Bauplan: Lean-Erkundungspaket für R_K(⟨n,2,n⟩) ≥ n² + 3n − 2, n ≥ 5, jeder Körper

Gegenstand ist der Beweisvorschlag `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md` (im Folgenden „die Prosa“). Diese Sitzung liefert nur den Bauplan. Lean-Code schreibt sie nicht.

**Lesestand.** `main` auf Commit `9d96d6e`. Gelesen habe ich nur:
- `CLAUDE.md` und die Prosa;
- die Gegenlesungen `erkundung/n2n/claude/gegenlesung-525-gemeinsamer-kern.md` (Zweig `claude/gracious-wozniak-kx7x8x`, PR #1116) und `erkundung/n2n/claude/nachtrag-allgemeiner-gemeinsamer-kern.md` (Zweig `claude/nachtrag-allgemeiner-kern`, PR #1117). Beide Gegenlesungen sind noch nicht auf `main`;
- unter `lean/YangBounds/`: `Statements.lean`, `YangN4Haupt.lean`, `YangN4Lemma13.lean`, `Lemma13Prime.lean`, `SatzC444Kern.lean` und `SatzC444Generisch.lean`;
- zum Nachschlagen von Namen und Signaturen außerdem `SatzA444.lean`, `SatzB444.lean` (Lemma V′, `IsSymm`), `Basic.lean`, `YangN3Teil1.lean`, `YangN3Teil2.lean` und `YangN3Teil3.lean`. `Transponiert444.lean` war nicht nötig;
- als Muster `.github/workflows/erkundung-pakete.yml`, `.github/scripts/erkundung_pakete.py`, `erkundung/steigung-150-31/lean/paket-a9-module.txt` und die Dateiliste von `paket-kernsatz/`.

Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md`, `LOG.md` und `erkundung/n2n/begleitchat-lesenotiz-*.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Eine lokale Lean-Installation gibt es in dieser Sitzung nicht. Kein Satz dieses Plans ist gebaut.

## 0. Kurzfassung

Fast alles liegt schon in `lean/YangBounds/` und ist allgemein genug:
- **Rangbudget und Sternabschätzung.** Yangs Ungleichung (1) (`ineq1`), Lemma 8′, Lemma 14 und `lemma13Prime` sind für beliebiges `d` formuliert. `lemma13Prime` mit `e = d − 2` ist genau die Ungleichung (4) der Prosa, mit `s = sDim` an der Stelle von δ.
- **Gemeinsamer Kern.** `exists_common_kernel_of_sDim_eq_zero` liefert den Kernvektor y_* aus `s = 0`.
- **Symmetrie und Satz C.** Die Konstruktion von E und μ (Lemma V′), der algebraische Kern von Satz C (`satzC_kern`) und der generische Punkt mit Ableitung (`SatzC444Generisch`) gibt es nur für `Fin 4` und `Var 3`. Sie müssen auf `Fin (d+1)` und `Var d` verallgemeinert werden. Das ist zum größten Teil mechanisch.

Neu zu schreiben sind rund 1 300 Zeilen in fünf Lean-Dateien und eine Aussagen-Datei, verteilt auf vier Etappen.

Der Weg über den algebraischen Abschluss (`main_algClosed`, `satzA_exists`) taugt für Satz C nicht. Dort gibt es keine Ableitung, die die Koeffizienten festhält und (Dp)·v ≠ 0 erfüllt. Das Paket nimmt deshalb den generischen Punkt aus `SatzC444Generisch`. Er funktioniert über jedem Körper, auch über endlichen. Yangs Satz 2 braucht das Paket nicht: Der Fall r < n² + 3n − 3 fällt in derselben Ungleichungskette heraus, wie der Nachtrag in §1.6 bemerkt.

## 1. Zielsätze in Lean

### 1.1 Aussagen-Datei

Die Aussagen-Datei heißt `SquareStatements.lean`. Ihre Signaturen brauchen nur `YangBounds.Basic` (`tensorRank`, `BilinearAlgorithm`). Den Beweis holt sie aus dem Paketmodul `YangBounds.SquareEnd`, das nur Mathlib und `lean/YangBounds` importiert.

```lean
module

public import YangBounds.Basic
public import YangBounds.SquareEnd

@[expose] public section

namespace YangBounds
namespace Square

universe u

/-- For every field `K` and every `n ≥ 5`: `R_K(⟨n,2,n⟩) ≥ n² + 3n − 2`, one more than
Yang's Theorem 2 (`(n + 2) * n + (n - 3)`). -/
theorem square_rank_ge (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    (n + 2) * n + (n - 2) ≤ tensorRank K n 2 n

/-- The same bound for every single algorithm. -/
theorem square_rank_ge_algorithm (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) {r : ℕ}
    (alg : BilinearAlgorithm K n 2 n r) : (n + 2) * n + (n - 2) ≤ r

/-- `R_K(⟨5,2,5⟩) ≥ 38`. -/
theorem rank_five_two_five_ge (K : Type u) [Field K] : 38 ≤ tensorRank K 5 2 5

end Square
end YangBounds
```

Die Form `(n + 2) * n + (n − 2)` steht bewusst neben Yangs `(n + 2) * m + (n − 3)` aus `yang_theorem_two`. So sieht man auf einen Blick, dass der Satz genau ein Produkt mehr verlangt. Wegen n ≥ 5 ist die natürliche Subtraktion harmlos, und es gilt (n + 2)·n + (n − 2) = n² + 3n − 2.

### 1.2 Zwischensätze mit Signatur

Diese Zwischensätze stehen in den Paketdateien. Durchgehend gilt n = d + 1, so wie in `YangN4Haupt`. Die Objekte `SN1`, `SN2`, `Fq`, `Lq`, `Hq`, `Kbar`, `emb` und `eA` sind die aus `YangN4Haupt`.

```lean
-- SquareEquality.lean: equality step (prose §1.4) for normalized decompositions, any field
theorem arith_square (d q ρ rL rH s r : ℕ) (hd : 4 ≤ d)
    (hq : q + (d + 2) * (d + 1) = r) (hr : r + 3 ≤ (d + 1) * (d + 1) + 3 * (d + 1))
    (hI : d * (d + 1) + rH ≤ rL + d * q)
    (h13 : d * ρ + 2 * s + (d - 2) * rL ≤ 2 * rH)
    (h8 : d ≤ rL) (h14 : d ≤ ρ) : s = 0 ∧ ρ = d

theorem exists_common_kernel {K : Type u} [Field K] {d r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) (h1 : SN1 alg) (h2 : SN2 alg)
    (hd : 4 ≤ d) (hr : r + 3 ≤ (d + 1) * (d + 1) + 3 * (d + 1)) :
    ∃ y : Fin (d + 1) → K, y ≠ 0 ∧ ∀ i, Fq alg i y = 0

-- SquareSymm.lean: E and μ (prose §2.1), generalisation of SatzB444.lemmaV'
def IsSymmSq {K : Type u} [Field K] {d r : ℕ} (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) :
    Prop :=
  ∃ (e : (Fin (d + 1) → K) ≃ₗ[K] (Fin (d + 1) → K)) (μ : Fin r → K),
    ∀ t y, alg.beta t (emb (e y)) = μ t * ∑ i, y i * alg.alpha t (eA i 0)

theorem isSymmSq_of_common_kernel (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r)
    (h1 : SN1 alg) (h2 : SN2 alg) (y : Fin (d + 1) → K) (hy : y ≠ 0)
    (hN : ∀ i, Fq alg i y = 0) : IsSymmSq alg

theorem isSymmSq_of_length (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r)
    (h1 : SN1 alg) (h2 : SN2 alg) (hd : 4 ≤ d)
    (hr : r + 3 ≤ (d + 1) * (d + 1) + 3 * (d + 1)) : IsSymmSq alg

-- SquareKern.lean: Satz C core for n = d + 1 (prose §2.2–§2.4), generalisation of satzC_kern
theorem two_mul_card_utIdx (n : ℕ) :
    2 * Fintype.card {ij : Fin n × Fin n // ij.1 ≤ ij.2} = n * (n + 1)

theorem satzC_kern_sq {F : Type u} [Field F] {d r : ℕ}
    (alg : BilinearAlgorithm F (d + 1) 2 (d + 1) r) {D : F → F} (hD : SatzC444.IsDeriv D)
    (hr : 2 * r < (d + 1) * (3 * (d + 1) + 1))
    (hα : ∀ t i j, D (alg.alpha t (unitMatrix i j)) = 0)
    (hβ : ∀ t i j, D (alg.beta t (unitMatrix i j)) = 0)
    (p v : Fin 2 → F) (hpv : p ⬝ᵥ v = 0) (hc : (fun j => D (p j)) ⬝ᵥ v ≠ 0)
    (hb : ∀ t, (∀ z, alg.beta t (outer v z) = 0) →
      ∀ z, alg.beta t (outer (fun j => D (v j)) z) = 0)
    (E : (Fin (d + 1) → F) →ₗ[F] (Fin (d + 1) → F)) (hE : Function.Injective E)
    (μ : Fin r → F)
    (hS : ∀ t x, alg.beta t (outer v (E x)) = μ t * alg.alpha t (outer x p)) : False

-- SquareGeneric.lean: the generic point for Var d (generalisation of SatzC444Generisch)
abbrev GPolySq (K : Type u) [Field K] (d : ℕ) := MvPolynomial (Var d) K
abbrev GFieldSq (K : Type u) [Field K] (d : ℕ) := FractionRing (GPolySq K d)
noncomputable def genAlgSq (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) :
    BilinearAlgorithm (GFieldSq K d) (d + 1) 2 (d + 1) r
theorem genSN1Sq (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r)
    (hα : ∀ t, alg.alpha t ≠ 0) : SN1 (genAlgSq alg)
theorem genSN2Sq (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) : SN2 (genAlgSq alg)
theorem not_isSymmSq_genAlgSq (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r)
    (hr : 2 * r < (d + 1) * (3 * (d + 1) + 1)) : ¬ IsSymmSq (genAlgSq alg)

-- SquareEnd.lean: assembly
theorem square_bound_algorithm (K : Type u) [Field K] (d : ℕ) (hd : 4 ≤ d) {r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) :
    (d + 1) * (d + 1) + 3 * (d + 1) ≤ r + 2
```

**Die Bedingungen an r.**
- `hr` im Gleichheitsschluss heißt r ≤ n² + 3n − 3.
- `hr` in Satz C heißt r < (3n² + n)/2. Das ist die Hopcroft–Kerr-Zahl aus dem Nachtrag, §1.5. Bei dieser Länge ist dim ker W = r − n² kleiner als die Zahl n(n+1)/2 der quadratischen Formen.
- Für r ≤ n² + 3n − 3 und n ≥ 4 folgt die zweite Bedingung aus der ersten, denn 2(n² + 3n − 3) < 3n² + n ist gleichwertig zu (n − 2)(n − 3) > 0.

**Beweisgang von `square_bound_algorithm`.**
1. Angenommen, r + 3 ≤ n² + 3n.
2. Setze `alg' := removeZeroAlpha alg`. Seine Länge r′ ist höchstens r, und kein α ist null.
3. `genAlgSq alg'` erfüllt `SN1` und `SN2`, nach `genSN1Sq` und `genSN2Sq`.
4. `isSymmSq_of_length` liefert `IsSymmSq`.
5. Das widerspricht `not_isSymmSq_genAlgSq`.

`square_rank_ge` folgt daraus mit `le_tensorRank_iff`, genau wie `yang_theorem_two_of_lemma13`.

## 2. Vorhandene Sätze

### 2.1 Unverändert benutzt (alle öffentlich)

| Datei | Namen | Rolle |
|---|---|---|
| `Basic` | `BilinearAlgorithm`, `tensorRank`, `le_tensorRank_iff`, `unitMatrix` | Aussage |
| `YangN3Teil1` | `extendForm`, `extendForm_apply`, `BilinearAlgorithm.baseChange`, `baseChange_alpha_map`, `baseChange_beta_map` | Körpererweiterung zum generischen Punkt |
| `YangN3Teil2` | `outer`, `basisVec`, `changeBasis`, `changeBasis_alpha_apply`, `changeBasis_beta_apply`, `mul_unitMatrix_mul`, `sum_smul_outer`, `outer_basisVec`, `linearForm_eq_zero_of_unitMatrix`, `exists_vecMul_ne_zero`, `removeZeroAlpha`, `removeZeroAlpha_alpha_ne_zero`, `removeZeroAlpha_length_le` | Normalform, Nullterme |
| `YangN3Teil3` | `cancel_left` | Lemma V |
| `YangN4Haupt` | `SN1`, `SN2`, `eA`, `avec`, `bvec`, `fv`, `φ`, `emb`, `emb_injective`, `W`, `J`, `π`, `π_eq_zero_iff`, `Fq`, `Lq`, `Hq`, `Kbar`, `G3`, `finrank_Kbar`, `ineq1` (Gl. (1)), `lemma8'`, `lemma14`, `rkComb`, `exists_isGreatest_rkComb`, `Var`, `matS`, `matT`, `colS`, `rowT`, `lmap`, `lmap_apply`, `lmap_injective`, `fv_apply_apply`, `linearForm_outer_eq_sum'` | Rangbudget, Stern, Normalform |
| `Lemma13Prime` | `lemma13Prime` (mit `e = d − 2`), `sDim`, `exists_common_kernel_of_sDim_eq_zero` | Ungleichung (4) und gemeinsamer Kern (6) |
| `SatzC444Kern` | `IsDeriv` mit `map_zero`, `map_one`, `map_sum`, `map_dotProduct`, `basisVec` und `form_outer`; außerdem `outer_eq_sum`, `form_outer`, `outer_zero_left` | Ableitung |
| `SatzC444Generisch` | `exists_submatrix_det_ne_zero` (schon allgemein in `r` und `n`) | Minorenargument für (N2) |

**Nicht benutzt.**
- `core`, `main_algClosed`, `lemma9`, `lemma15b`: Sie gehören zum Fall n = 4 und brauchen `IsAlgClosed`.
- `lemma6`, `exists_normalized`: An ihre Stelle tritt der generische Punkt.
- `yang_theorem_two`, `Transponiert444` und `SatzA444`/`SatzB444` außer den Vorlagen unten.

**Brücke zwischen zwei Namensräumen.** `lemma13Prime` ist in den Definitionen `skewExt` und `sumMap` aus `YangN4Lemma13` formuliert, `Hq` und `Lq` dagegen in den gleichnamigen aus `YangN4Haupt`. Beide sind Zeichen für Zeichen gleich gebaut. `SatzA444.lean` überbrückt sie schon mit `rfl` (im Beweis von `sDim_table`, Zeilen `hL` und `hH`). Dieses Muster wird übernommen.

### 2.2 Private Sätze

Keine. In `YangN4Haupt`, `YangN4Lemma13`, `Lemma13Prime`, `SatzC444Kern`, `SatzC444Generisch`, `YangN3Teil2`, `YangN3Teil3` und `Basic` gibt es kein `private` und kein `protected`. Alle Dateien stehen in `@[expose] public section`.

### 2.3 Zu kopieren und zu verallgemeinern (fest auf n = 4)

Diese Namen müssen nicht wegen `private` kopiert werden, sondern weil sie auf `Fin 4` oder `Var 3` festgelegt sind:

| Vorlage | Namen | neu in |
|---|---|---|
| `SatzA444` | Muster `sDim_table` und `exists_common_kernel` (d = 3) | `SquareEquality` |
| `SatzB444` | `avecs`, `psi_nonsing`, `IsSymm`, `lemmaV'` | `SquareSymm` |
| `SatzC444Kern` | `identD`, `qf`, `qf_add`, `qf_smul`, `qf_basisVec`, `UTIdx`, `card_UTIdx` (`decide`), `UT`, `UT_apply`, `UT_eq_zero`, `contr_entry`, `satzC_kern` | `SquareKern` |
| `SatzC444Generisch` | `GPoly`, `GField`, `xg`, `evL`, `algebraMap_C`, `evL_xg`, `poly_eq_zero_of_algebraMap`, `algebraMap_ne_zero_of_eval`, `xg_ne_zero`, `polyForm`, `evL_polyForm`, `eval_polyForm`, `Sg`, `Tg`, `det_Sg_ne_zero`, `det_Tg_ne_zero`, `prow`, `vT`, `vT_zero`, `vT_one`, `prow_dot_vT`, `genAlg`, `baseChange_*`, `genAlg_avecs`, `genAlg_beta_emb`, `genSN1`, `genInj`, `genSN2`, `φ0`, `ψ`, `Dg`, `isDeriv_Dg`, `Dg_algebraMap`, `Dg_xg`, `beta_eq_zero_of_vT`, `satzC_generisch` | `SquareGeneric` |

Die Ersetzungen sind fast überall dieselben:
- `Fin 4` → `Fin (d + 1)`, `Var 3` → `Var d`, `(d := 3)` → `(d := d)`;
- `G3 (d := 3) (m := 4)` → `G3 (d := d) (m := d + 1)`;
- `16` → `(d + 1) * (d + 1)`, `card_UTIdx = 10` → `two_mul_card_utIdx`, `r ≤ 25` → `2 * r < (d + 1) * (3 * (d + 1) + 1)`.

Die `fin_cases` und `decide` in `SatzC444Generisch` laufen über `Fin 2`, die Zeilen des inneren Formats, und bleiben unverändert.

## 3. Neue Teile mit grober Größe

### 3.1 Gleichheitsschluss aus `lemma13Prime` und Gl. (1), n ≥ 5 (`SquareEquality.lean`, etwa 100 bis 150 Zeilen)

1. **`arith_square`** ist reine Arithmetik in ℕ. Ihre Annahmen stammen aus:
   - `finrank_Kbar`, `hr`: dim Q ≤ 2d − 1;
   - `ineq1`: d(d+1) + h ≤ l + d·q;
   - `lemma13Prime` mit d = e + 2: dρ + 2s + (d−2)l ≤ 2h;
   - `lemma8'`: l ≥ d;
   - `lemma14`: ρ ≥ d.

   Zusammengesetzt ergibt sich 2s + d(ρ − d) + (d − 4)(l − d) ≤ 0, also s = 0 und ρ = d.

   *Abweichung von der Prosa:* Die Prosa schließt mit l ≥ ρ. Hier steht `lemma8'` (l ≥ d) an dieser Stelle, wie in `arith_ge5`. Das Ergebnis ist dasselbe. Den Beweis führt man mit `Nat.mul_le_mul_left`-Hilfsungleichungen und `nlinarith`, nach dem Muster von `arith_ge5` (etwa 25 Zeilen). Der Fall r < n² + 3n − 3 ist in derselben Rechnung widersprüchlich. Deshalb braucht `hr` keine Gleichheit, und Yangs Satz 2 wird nicht gebraucht.
2. **`exists_common_kernel`.**
   - `exists_isGreatest_rkComb` liefert ρ. Aus `hρ.1` gewinnt man ein maximierendes γ, wie in `SatzA444.exists_common_kernel`.
   - Mit `obtain ⟨e, rfl⟩ : ∃ e, d = e + 2` wird `lemma13Prime (e := e)` anwendbar. Zwischen `skewExt` und `sumMap` der beiden Namensräume vermittelt `rfl`.
   - `arith_square` gibt s = 0 und rk G = ρ = d < d + 1 = dim U.
   - Daraus folgt der Kern mit `exists_common_kernel_of_sDim_eq_zero`.

   Das sind etwa 60 Zeilen.

Das prosaische δ = dim Σ_{j≥2} F_j(N) ist hier `sDim G F`, die Summe über alle i. Für den Schluss genügt, dass `sDim = 0` den Kernvektor liefert. Das leistet der vorhandene Satz.

### 3.2 Konstruktion von E und μ (`SquareSymm.lean`, etwa 80 bis 100 Zeilen)

Das ist eine wörtliche Verallgemeinerung von `SatzB444.lemmaV'`:
- Aus Fq i y_* = 0 folgt φ_i(y_*) ∈ J für jedes i.
- Daraus ergibt sich g(u) = Σ u_j z_j mit a_{t,0}·b_t(g u) = (a_t·u)·b_t(y_*).
- g ist injektiv nach (N2), über `psi_nonsing`.
- Da g ein Endomorphismus von F^{d+1} ist, wird es mit `LinearEquiv.ofInjectiveEndo` zum Isomorphismus. Man setzt μ_t = b_t(y_*)/a_{t,0}.

Genau hier geht n = m ein: g ist nur deshalb ein Endomorphismus. Das entspricht (7) der Prosa.

**Zur Normalform.** Die vorhandene Normalform liegt über dem algebraischen Abschluss: `main_algClosed` und `satzA_exists` gehen über `AlgebraicClosure K` und `exists_normalized`. Für dieses Paket wird sie **nicht** benutzt:
- Satz C differenziert. Auf `AlgebraicClosure K` gibt es keine Ableitung, die die Koeffizienten der ursprünglichen Zerlegung festhält und am inneren Punkt p die Bedingung (Dp)·v ≠ 0 erfüllt, denn p ist dort algebraisch über K.
- Alle Schritte von §3.1 und §3.2 brauchen nur einen Körper mit `SN1` und `SN2`. `IsAlgClosed` brauchen allein `lemma9` und `lemma15b`, also der Fall n = 4.
- Deshalb wendet das Paket §3.1 und §3.2 auf `genAlgSq alg` über `GFieldSq K d` an. Dort ist y_* rational, und E und μ sind es auch. So verlangt es die Prosa in §2.1 („E, y_*, μ sind über F = K(z) definiert“).

*Abweichung von der Prosa:* Die Prosa nimmt K(z) mit einer Variablen und die feste Normalform S = (x_0, …), T = [[1, −z], [0, 1]]. Lean nimmt den Funktionenkörper in den (d+1)² + 4 Einträgen von S und T und die Ableitung ∂/∂T₀₁. Das ist die Form, die für n = 4 in `SatzC444Generisch` schon gebaut ist. Der innere Punkt ist p = (T₀₀, T₀₁) mit v = T⁻¹e₁, also p·v = 0 und (Dp)·v = T₀₀/det T ≠ 0. Das entspricht p = (1, z) und v = (−z, 1)ᵀ der Prosa.

### 3.3 Verallgemeinerung von `satzC_kern` auf n (`SquareKern.lean`, etwa 330 bis 400 Zeilen)

- **Beweis von Satz C.** Der Beweisteil von `satzC_kern` hat rund 220 Zeilen. Dazu kommen `identD`, `qf*`, `UT*` und `contr_entry` mit rund 110 Zeilen. Alles ist bis auf Typen dimensionsfrei. Die Gegenlesung (525, §4 d) beschreibt die Portierung als mechanisch.
- **Einziger echter Neuteil: `two_mul_card_utIdx`.** Für n = 4 genügte `decide`. Allgemein braucht man 2·#{i ≤ j} = n(n+1), etwa 30 bis 60 Zeilen. Zwei Wege bieten sich an:
  - über das Komplement: #{i ≤ j} + #{i > j} = n², und die Spiegelung (i, j) ↦ (j, i) zeigt #{i > j} = #{i ≤ j} − n;
  - über `Finset.card_sym2` beziehungsweise `Sym2`.
- **Abweichungen von der Prosa.** Beide stehen schon so in `SatzC444Kern` und werden übernommen:
  - μ_t = 0 ist erlaubt. Die Voraussetzung `hb` ersetzt den vollen Koordinatenträger von J. Den Nachweis von `hb` am generischen Punkt liefert `beta_eq_zero_of_vT`.
  - Die Quadrik wird im Kern von q ↦ (μ_t q(a_t)) in ker W gesucht, nicht in P. Die Gegenlesung (525, §4 d) bestätigt, dass ker W genügt.

### 3.4 Generischer Punkt für Var d (`SquareGeneric.lean`, etwa 500 bis 600 Zeilen)

Das ist eine Kopie von `SatzC444Generisch` mit den Ersetzungen aus §2.3, ohne `folgerungC1_*` und ohne `exists_submatrix_det_ne_zero`, das importiert wird.
- **Inhaltlich zu prüfen:** `det_Sg_ne_zero` (Auswertung an der Einheitsmatrix `Fin (d+1)`) und `genInj`, wo der Minor eine (d+1)×(d+1)-Matrix wird.
- **Spaltenzahl.** Optional kann man `genAlgSq`, `genSN1Sq` und `genSN2Sq` gleich für allgemeines m formulieren. Das kostet nichts und hilft einer späteren Erkundung des Rechtecks. Nur `IsSymmSq` und Satz C brauchen m = d + 1.

### 3.5 Zusammenbau und Aussagen (`SquareEnd.lean` und `SquareStatements.lean`, zusammen etwa 100 bis 140 Zeilen)

Der Beweisgang steht in §1.2. Dazu kommt die Übersetzung n = d + 1 nach dem Muster von `main_algClosed`. Am Ende jeder Datei steht `#print axioms`.

**Summe:** etwa 1 150 bis 1 400 Zeilen in sechs Dateien.

### 3.6 Ablage und Bau

- **Ordner** `erkundung/n2n/lean/paket-quadrat/` mit den sechs `.lean`-Dateien und je einem Bericht pro Etappe (`bericht-etappe-k.md`), nach dem Muster von `paket-kernsatz/`.
- **Modulliste** `erkundung/n2n/lean/paket-quadrat-module.txt` in Bauordnung: `SquareEquality`, `SquareSymm`, `SquareKern`, `SquareGeneric`, `SquareEnd`, `SquareStatements`. Das Skript `erkundung_pakete.py` nimmt jeden Pfad unter `erkundung/`, kopiert nach `lean/YangBounds/<Name>` und baut `YangBounds.<Name>`. Die Dateinamen mit Vorsilbe `Square` kollidieren mit keiner Datei in `lean/YangBounds/`.
- **Namensraum** `YangBounds.Square`. `SatzC444` und `SatzB444` werden nicht pauschal geöffnet, sondern einzelne Namen qualifiziert. Sonst kollidieren `GField`, `genAlg` und `IsSymm`.
- **Workflow.** Der vorhandene Workflow `erkundung-pakete.yml` löst nur auf Pfade unter `steigung-150-31/` aus und liest eine fest eingestellte Modulliste. Nötig ist eines von beiden:
  - eine Kopie `.github/workflows/erkundung-n2n.yml` mit `MODULE_LIST: erkundung/n2n/lean/paket-quadrat-module.txt` und eigenen `paths` (empfohlen; der alte Workflow bleibt unberührt);
  - oder Zusatzzeilen in `paket-a9-module.txt` samt Erweiterung der `paths`.

  Beides ändert eine Datei außerhalb von `erkundung/` (offene Frage 1).

`lean/` bleibt unverändert. Kopiert wird nur im Runner.

## 4. Etappen (je eine Sitzung)

| Etappe | Inhalt | Dateien | Ergebnis, an dem man den Abschluss erkennt |
|---|---|---|---|
| 1 | Paketgerüst, Modulliste, Workflow (nach Freigabe); Gleichheitsschluss und Lemma V | `SquareEquality`, `SquareSymm` (etwa 250 Zeilen) | `isSymmSq_of_length` baut in Actions ohne `sorry`, Axiome Standard |
| 2 | Satz-C-Kern für n, Zähllemma | `SquareKern` (etwa 380 Zeilen) | `satzC_kern_sq` baut |
| 3 | generischer Punkt für Var d, (N1), (N2), Ableitung, `not_isSymmSq_genAlgSq` | `SquareGeneric` (etwa 550 Zeilen) | `genSN1Sq`, `genSN2Sq`, `not_isSymmSq_genAlgSq` bauen |
| 4 | Zusammenbau, Aussagen-Datei, Abgleich der Aussage mit `yang_theorem_two`, Achsenbericht | `SquareEnd`, `SquareStatements` (etwa 120 Zeilen) | `square_rank_ge` baut, `#print axioms` zeigt nur `propext`, `Classical.choice`, `Quot.sound` |

Etappe 2 und der Teil von Etappe 3 bis `genSN2Sq` hängen nicht voneinander ab und könnten in getrennten Sitzungen gleichzeitig laufen. `not_isSymmSq_genAlgSq` braucht Etappe 2. Wird Etappe 3 zu groß für eine Sitzung, teilt man sie: 3a bis `genSN2Sq`, 3b Ableitung und Satz C am generischen Punkt.

## 5. Risiken

1. **Brücke `skewExt`/`sumMap` zwischen `YangN4Lemma13` und `YangN4Haupt`.** Klein: `rfl` ist in `SatzA444` erprobt. Bei `lemma13Prime` mit `e` statt `1` kann die Unifikation `d = e + 2` ein `subst` oder `Nat.sub_add_cancel` brauchen. Abhilfe: `obtain ⟨e, rfl⟩` am Anfang des Beweises.
2. **Symbolisches `d` statt `Fin 4`.** Mittel: Einige `simp`-Aufrufe in `SatzC444Kern` und `SatzC444Generisch` könnten bei konkretem `4` Zahlen auswerten, die bei `d + 1` stehen bleiben. Betroffen sind vor allem `G3`, `finrank`-Rechnungen und `card_UTIdx`. Die Stellen sind wenige und lokal.
3. **Zähllemma `two_mul_card_utIdx`.** Klein bis mittel: Es ist der einzige Teil ohne Vorlage. Notfalls kann man auf die Gleichheit verzichten und nur die Ungleichung (d+1)(d+2) ≤ 2·card zeigen, zum Beispiel mit einer Injektion aus {(i, j) : i < j} ⊔ Fin n.
4. **Bauzeit.** `SatzC444Kern` importiert `SatzB444Final` und damit die ganze 444-Kette, darunter eine Stelle mit `maxHeartbeats 1600000` in `SatzB444`. Der Bau in Actions wird dadurch länger, aber nicht unsicher. Wird die Zeit knapp, kopiert man `IsDeriv` (etwa 100 Zeilen) und `exists_submatrix_det_ne_zero` (etwa 50 Zeilen) ins Paket. Dann reichen `YangN4Haupt` und `Lemma13Prime` als Importe.
5. **`removeZeroAlpha`** hat eine abhängige Länge (eine `Finset.card`). Klein: Das Muster steht in `exists_normalized` und in `alpha_ne_zero_of_length_25`.
6. **Inhaltliches Risiko.** Die Prosa ist ungeprüft. Die beiden Gegenlesungen fanden keinen Fehler, sind aber selbst ungeprüft und noch nicht auf `main`. Der Bauplan lehnt sich an Lean-Sätze an, die für n = 4 gebaut sind. Neu gegenüber n = 4 ist mathematisch nur der Gleichheitsschluss (§3.1). Dessen Arithmetik habe ich oben von Hand nachgerechnet, aber nicht gebaut.

## 6. Offene Fragen an den Begleitchat

1. **Workflow.** Darf eine Etappe `.github/workflows/erkundung-n2n.yml` neu anlegen? Das wäre eine Kopie von `erkundung-pakete.yml`, nur mit eigener Modulliste und eigenen Pfaden. Die Alternative ist, den bestehenden Workflow zu erweitern.
2. **Ablageort.** Passen `erkundung/n2n/lean/paket-quadrat/` und `erkundung/n2n/lean/paket-quadrat-module.txt`?
3. **Generischer Punkt.** Ist die Abweichung von der Prosa in Ordnung, also (d+1)² + 4 Variablen und ∂/∂T₀₁ statt K(z) und d/dz? Sie spart die Neuentwicklung der Normalform über K(z).
4. **Yangs Satz 2.** Soll `SquareStatements` zusätzlich einen Abgleich mit `yang_theorem_two` enthalten, etwa als Korollar „Yangs Schranke ist für n ≥ 5 und n = m nicht scharf“? Der Beweis braucht ihn nicht.
5. **Spaltenzahl.** Soll der generische Punkt gleich für allgemeines m gebaut werden (§3.4)? Das kostet nichts und würde eine spätere Rechteck-Erkundung vorbereiten. Einen Rechtecksatz behauptet der Plan nicht.
6. **Gegenlesungen.** Die Gegenlesungen aus PR #1116 und #1117 sind noch nicht gemergt. Soll Etappe 1 warten, bis sie auf `main` liegen?
