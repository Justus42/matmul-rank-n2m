Außerhalb der Stufen, ungeprüft, kein Status.

# Bauplan für die Steigung des Tensorrangs von ⟨3, 2, m⟩

Für einen Körper mit `(2 : K) ≠ 0` soll jedes bilineare Verfahren der Länge `r` die Ungleichung `2115 * m ≤ 440 * r` erfüllen. Der bewegte Rahmen liefert die Dimensionsschranke `s ≤ 6ε`. Die zweite Hälfte des Beweises muss im **selben Rahmen** den gemeinsamen Fehlerraum durch `ε ≤ 3(g+d)` beschränken. Erst zusammen geben beide Aussagen die Steigung.

Grundlage ist `main` bei `aca140bed25e90f461fba4f0663cf28dc952aeed`. Die Schrittangaben „Antwort“ beziehen sich auf [Abschnitte 1 und 2](../astra-erweiterung-7/openrouter/antwort.md), die Nummern der Wegprüfung auf [Schritte 1 bis 8](../astra-erweiterung-7/openrouter/wegpruefung-sol.md). Die Dimensionsgleichungen stammen aus [Hebel, Abschnitt (d)](../astra-erweiterung-6/openrouter/hebel-sol.md). Benennung der Hilfssätze und Muster der Aussagen-Datei folgen dem [Bauplan zu ⟨3,2,8⟩](../../lean/prosa/s12_328_bauplan.md).

## 1. Aussagen-Datei im Entwurf

Vorgesehener Modulname ist `MatMulRank.ChallengeSlope`. Die Multiplikationen der Satzaussage liegen in `ℕ`, die Zwei in der Voraussetzung liegt in `K`. Die Quantifizierung schließt `m = 0` ein. Das `sorry` kennzeichnet den Satzplatz der separaten Aussagen-Datei gemäß [Challenge328.lean](../../lean/MatMulRank/Challenge328.lean).

```lean
module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-! # Eine untere Schranke für den Tensorrang von ⟨3, 2, m⟩ -/

-- BEGIN SHARED DEFINITIONS (identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean)

namespace MatMulRank

open scoped BigOperators

universe u

/-- A bilinear algorithm of length `r` for `⟨n, l, m⟩` matrix multiplication over the field `K`:
linear forms `alpha k` on `n × l` matrices, linear forms `beta k` on `l × m` matrices and
fixed `n × m` matrices `coeff k` (for `k : Fin r`) with
`A * B = ∑ k, (alpha k A * beta k B) • coeff k` for all `A`, `B`.
Here `A * B` is the ordinary Mathlib matrix product. In the usual language of algebraic
complexity this is a decomposition of the matrix multiplication tensor `⟨n, l, m⟩` into `r`
tensors of rank one. -/
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

/-- `R_K(⟨n, l, m⟩)`, the tensor rank of `⟨n, l, m⟩` matrix multiplication over the field `K`:
the smallest length `r` of a bilinear algorithm for `⟨n, l, m⟩` over `K`.
It is written as the infimum of a set of natural numbers. The set is never empty (the
schoolbook algorithm has length `n * l * m`), so the infimum is its least element; Mathlib's
convention `sInf ∅ = 0` is never used. -/
noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}

end MatMulRank

-- END SHARED DEFINITIONS

namespace MatMulRank

universe u

theorem rank_three_two_slope_lower_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    2115 * m ≤ 440 * tensorRank K 3 2 m := by
  sorry

end MatMulRank
```

## 2. Voraussetzungen der Bestandssätze

Alle Namen in der Tabelle stehen unter `YangBounds`. Gemeinsamer Kontext ist `{K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)`. (SC) bedeutet `K327.Scaled alg := ∀ t, alg.alpha t (unitMatrix 0 0) = 1`. Die Tabelle nennt die zusätzlichen Binder und den benötigten Teil der Konklusion. Dabei bedeutet D_N genau `S8.f0N alg`, J bedeutet `Jspace alg`. Produkte in Kʳ sind koordinatenweise.

| Hilfssatz | Datei und Deklaration | Genaue Voraussetzungen und Anschluss |
|---|---|---|
| T3 | [S8KppAnwendung.lean](../../lean/YangBounds/S8KppAnwendung.lean), `S8.qVec_linearIndependent`, `S8.finrank_Jspace`. [K327Decomp.lean](../../lean/YangBounds/K327Decomp.lean), `K327.decomp_finrank_Kprime` | Nur `alg`. Ergebnisse sind `LinearIndependent K (qVec alg)`, `finrank K J = m` und die additive Gleichung `finrank K (Kprime alg) + 3 * m = r`. |
| T4 | [FamBrent.lean](../../lean/YangBounds/FamBrent.lean), `Fam.brent_groups_gen`, Teile 1 und 6 | `(hs : Scaled alg)`. Teil 1 sagt für alle `i : Fin 3`, `k : Fin m`, dass `aVec alg i * qVec alg k` in K′ liegt. Fortsetzung auf den Spann liefert aᵢJ ⊆ K′. Dies steht als `S8.hyp_map_mul_le_Kprime alg i` sogar ohne SC in [S8KppAnwendung.lean](../../lean/YangBounds/S8KppAnwendung.lean). Teil 6 gibt J ⊆ K′. |
| T5 | [FamBrent.lean](../../lean/YangBounds/FamBrent.lean), `Fam.brent_groups_gen`, Teile 7, 8, 10 | `hs : Scaled alg`. Für jedes `y : Fin m → K` liegt `kappa alg y` in K′. Für jedes `i : Fin 3` liegt `bVec alg i * piv alg y` in K′. Für `i ≠ 0` liegt `cVec alg i * jv alg y - aVec alg i * kappa alg y` in K′. Den Übergang von y zu h ∈ J liefern `Fam3.range_jL` und `Fam3.piJ_eq`. |
| T7 | [K327Decomp.lean](../../lean/YangBounds/K327Decomp.lean), `K327.decomp_W_Theta_eq_zero` | Ohne SC. Für `{j : Fin 3 → Fin r → K}` sind `∀ i, j i ∈ Jspace alg` und `Wmap alg (∑ i, bVec alg i * j i) = 0` nötig. Ergebnis `j = 0`. Die zweite Hypothese schreibt genau Θ(j) ∈ K′. So folgt die Injektivität auf J³₀, die T8 schon mitliefert. Auch D4 benutzt T7. |
| T8 | [FamBrent.lean](../../lean/YangBounds/FamBrent.lean), `Fam.decomp_gen` | Nur `hs : Scaled alg`. Teil 1 ist `Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤`, Teil 4 ist `Set.InjOn (Theta alg) (J30 alg)`. Teil 6 hätte die zusätzliche Prämisse `Kprime alg = subP1 alg (Jspace alg)`. Für positives g braucht man S-07. |
| K1 | [Fam3K1.lean](../../lean/YangBounds/Fam3K1.lean), `Fam3.k1` | Nur `hs : Scaled alg`. Teil 1 gilt für `j ∈ J30 alg` und jedes `l : Fin 3` und gibt aₗΘ(j) ∈ K″. Teile 2 und 3 liefern Disjunktheit von K′ und dem Θ-Bild sowie dim K′ + dim J³₀ ≤ dim K″. Teil 4 verlangt Gleichheit dieser Dimensionen für seine Modulschlussfolgerung. Für das Fehlerbudget genügen die ersten drei Teile, auch wenn d > 0. |
| (★) | [S8KppAnwendung.lean](../../lean/YangBounds/S8KppAnwendung.lean), `S8.kpp_dim_bound_alg` | Nur `hs : Scaled alg`. Ergebnis `finrank K (Kpp alg) + 3 * m ≤ 3 * finrank K (Kprime alg) + finrank K (f0N alg)`. Die abstrakte Fassung `S8.kpp_dim_bound` in [S8KppDimBound.lean](../../lean/YangBounds/S8KppDimBound.lean) nimmt zwei Vektoren `a₁,a₂ : Fin r → K`, zwei Unterräume `J,Kp` und genau `J ≤ Kp`, `J.map (mulLeft K a₁) ≤ Kp`, `J.map (mulLeft K a₂) ≤ Kp`. |
| T16 | [FamDelta.lean](../../lean/YangBounds/FamDelta.lean), `Fam.delta_props` | Beliebiges `h : Fin 3 → Fin r → K`, ohne SC. Teil 1 ist die Syzygie, Teil 3 charakterisiert `delta alg h = 0` durch `h 0 = a₂ * h 2` und `h 1 = -(a₁ * h 2)`. Teil 4 setzt `h ∈ cube (f0N alg)` für die Zugehörigkeit des Bildes zu `cube J` voraus. |
| D2 | [R328D.lean](../../lean/YangBounds/R328D.lean), `R328.d2` | `(hs : Scaled alg) (l : Fin 2 → K) (h : ↥(f0N alg))`. Ergebnis `Fl alg l h ∈ Dsp alg` und `Gmap alg (Fl alg l h) = cLam alg l * (piN alg h + bVec alg 0 * ↑h)`. Beide Komponenten von Fl liegen damit in K′. Keine Nichtnullbedingung an l. |
| D4 | [R328D.lean](../../lean/YangBounds/R328D.lean), `R328.d4` | `(l : Fin 2 → K) (hl : l ≠ 0) (h : ↥(f0N alg))`, ohne SC. Die beiden Implikationen haben links `cLam alg l * ↑h = 0` bzw. `cLam alg l * cLam alg l * ↑h = 0` und rechts `h = 0`. Für die Kette genügt die erste mit `l = ![1,0]`. |

**Reichweite.** In den benutzten Teilen der neun angefragten Hilfssätze ist keine Verallgemeinerung von Körper, Format oder Normalform nötig. Folgende benachbarte Deklarationen haben stärkere Voraussetzungen:

- **Unendlicher Körper und Nullformen.** `Fam.frame_gen` verlangt `[Infinite K]` und `∀ t, alg.alpha t ≠ 0`. Es liefert ein Verfahren derselben Länge mit `Scaled ∧ SN2 ∧ FiberProp`. Aus diesem Existenzsatz wird nur `Scaled` projiziert. `Fam.no_zero_forms_fam` verlangt zusätzlich `1 ≤ k` und die Familie `(5*k+2,24*k+10)`. Für beliebige Längen gibt es die Streichung in Abschnitt 4. [FamFrame.lean](../../lean/YangBounds/FamFrame.lean)
- **(SN2) und festes Format.** `S8.kpp_finrank_eq_21` nimmt `m = 7, r = 34, Scaled, SN2`. `Fam.V0_fam` nimmt `1 ≤ k, m = 5*k+2, r = 24*k+10, Scaled, SN2`. Sein allgemeiner Hilfssatz `Fam.famV0_subP1_le` liefert schon die für den bewegten Rahmen genügende Inklusion. (T15) beruht auf `YangN3Teil3.lemma_B` mit `SN1, SN2` und einem von ⊥ verschiedenen Unterraum. Eine Übernahme dieser stärkeren Schlüsse würde eigene Verallgemeinerungen erfordern. [S8KppAnwendung.lean](../../lean/YangBounds/S8KppAnwendung.lean) · [FamV0.lean](../../lean/YangBounds/FamV0.lean) · [YangN3Teil3.lean](../../lean/YangBounds/YangN3Teil3.lean)
- **(FE).** `Fam3.k2` braucht neben SC sowohl `FiberProp alg` als auch `IsAModule alg (Kpp alg)`. Die Faserzählung der Wegprüfung, Schritt 15, führt deshalb auf einen anderen Beweiszweig. Das Fehlerbudget in Schritt 7 benutzt eine Quotientenprojektion. [Fam3K2.lean](../../lean/YangBounds/Fam3K2.lean)

## 3. Wahl des bewegten Rahmens

| Koeffizientenmodell | Was sich damit formalisieren lässt | Zusätzliche Arbeit |
|---|---|---|
| Rationale Funktionen F = RatFunc k, Relationspolynome in Polynomial F | Alle Dimensions- und Brent-Sätze gelten direkt über F. Koeffizientendifferentiation nach z ∈ F und formale Ableitung nach der zweiten Variablen X haben verschiedene Typen. | Die k-Derivation mit D z = 1 und die Kettenregel für die konkreten Relationen müssen angeschlossen werden. |
| Matrizen und Tupel über Polynomial k | Die unskalierten Eingaben und Gradschranken sind polynomial. Durch Nennerbeseitigung lassen sich einzelne Identitäten dort prüfen. | 1 + z B₀(t) ist im Allgemeinen keine Einheit des Polynomrings. Die Kerne sind Moduln, die Dimensionsformeln des Repos setzen einen Körper voraus. Für Normierung und sechs Rangkosten braucht man Lokalisierung oder eine gesonderte Modulrangrechnung. |
| Erste Jets über k[w]/(w²) | Ein Lift eines Lösungstupels enthält in seinem linearen Koeffizienten die totalen Ableitungen. Ein linearer Schnitt der Reduktion würde diese Koeffizienten auswählbar machen. | Am festen Ausgangspunkt ist die Reduktion auf W möglicherweise nicht surjektiv. Mit Kokern-Dimension b ergibt Abschnitt 3 der Antwort nur s ≤ b + 6ε. Für die verlangte Steigung wäre eine hinreichend scharfe zusätzliche Kontrolle von b nötig. |

**Entscheidung.** `RatFunc k` für die lineare Algebra, `Polynomial (RatFunc k)` für jede Koordinate von R. So sind Skalare f(z) in den letzten beiden Fehlerabbildungen zugelassen. Am festen Rahmen kann die Dimension des Raums erlaubter Anfangswerte springen. Das Vorzeichenbeispiel der Antwort, Abschnitt 3, erklärt, weshalb eine Auswertung bei Null den generischen Beweis nicht transportiert.

**Anschlüsse in Mathlib.** Gelesener Stand ist [die gepinnte Revision fc4f59e](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib). Die folgenden Namen sind im Quelltext nachgeschlagen, die lokalen Namen S-01 ff. sind Entwürfe. Der Laufumfang steht in Abschnitt 7.

- `RatFunc.algebraMap_injective` bettet **Polynome** in F ein. `RatFunc.C`, `RatFunc.X`, `RatFunc.algebraMap_C` und `RatFunc.algebraMap_X` verbinden skalare und polynomielle Einbettung. Das konstante Glied von A₀ + X B₀ ist unter SC eins. [Basic.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/FieldTheory/RatFunc/Basic.lean) · [AsPolynomial.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/FieldTheory/RatFunc/AsPolynomial.lean)
- `Polynomial.derivative'` bündelt die formale Ableitung auf k[X]. Für F lässt sich die Quotientenregel über `RatFunc.liftOn'` definieren. Für den Lift ist Invarianz unter (p,q) ↦ (ap,aq) bei a,q ≠ 0 zu zeigen. Der Zähler p′q − pq′ und der Nenner q² skalieren beide mit a². `RatFunc.liftOn'_div` und `RatFunc.induction_on` erlauben Rechnen auf Vertretern. Dies ist ein konkreter Bauweg für S-03. Eine bereits fertige Deklaration einer solchen RatFunc-Derivation habe ich nicht identifiziert. [Derivation.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Algebra/Polynomial/Derivation.lean) · [Defs.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/FieldTheory/RatFunc/Defs.lean)
- `Derivation.apply_eval_eq` gibt `D (eval z P) = PolynomialModule.eval z (D.mapCoeffs P) + eval z P.derivative • D z`. Für R und R′ kann man die Formel auch an ihren drei Koeffizienten ausmultiplizieren. Dafür genügen Additivität, Leibnizregel und die Konstanteneigenschaft einer `Derivation k F F`. [MapCoeffs.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/RingTheory/Derivation/MapCoeffs.lean)
- Für die Gradschranke stehen `Polynomial.natDegree_mul_le` und `Polynomial.natDegree_sub_le` bereit. Für die Jets verwendet die beiliegende Probe `Polynomial.taylor_eq_zero`, `taylor_coeff_zero`, `taylor_coeff_one`, `taylor_derivative`, `coeff_derivative`, `natDegree_taylor` und `coeff_eq_zero_of_natDegree_lt` (alle im Namespace `Polynomial`). [Degree/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Algebra/Polynomial/Degree/Defs.lean) · [Taylor.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Algebra/Polynomial/Taylor.lean) · [QuadraticJet.lean](QuadraticJet.lean)

## 4. Zwei Körperwechsel mit verschiedenen Aufgaben

Im Repo transportiert `BilinearAlgorithm.baseChange` für jedes `[Field L] [Algebra K L]` einen Algorithmus von K nach L, bei gleichem n, l, m, r. `baseChange_alpha_map` und `baseChange_beta_map` berechnen seine Werte auf eingebetteten Matrizen. `tensorRank_baseChange_le K L n l m` liefert die Richtung R_L ≤ R_K. `infinite_ratFunc K` liefert einen unendlichen Erweiterungskörper im selben Universum. Der vorhandene Transfer hat folgende Form. [YangN3Teil1.lean](../../lean/YangBounds/YangN3Teil1.lean)

```lean
theorem le_tensorRank_of_infinite {c : ℕ}
    (h : ∀ (L : Type u) [Field L] [Infinite L] (r : ℕ),
      BilinearAlgorithm L n l m r → c ≤ r)
    (K : Type u) [Field K] : c ≤ tensorRank K n l m
```

Die Prämisse quantifiziert auch über unendliche Körper der Charakteristik zwei. Selbst eine Aufrundung von 2115m/440 zu c behebt das nicht. Folgender direkter Anschluss spart eine Verallgemeinerung des Transferlemmas:

1. Starte mit einem Algorithmus über K, setze `k := RatFunc K` und wende `baseChange` an. Die Injektivität von `algebraMap K k` transportiert `2 ≠ 0` mittels Erhaltung der natürlichen Zahl 2. Installiere `infinite_ratFunc K` als lokale Instanz.
2. `YangN3Teil2.removeZeroAlpha`, `removeZeroAlpha_alpha_ne_zero` und `removeZeroAlpha_length_le` geben über k einen Algorithmus der Länge r₀ ≤ r mit lauter nichtverschwindenden α. `Fam.frame_gen` liefert daraus ein skaliertes Verfahren über k derselben Länge r₀. Auch beim Randfall m = 0 wäre die Zielungleichung sofort erfüllt. [YangN3Teil2.lean](../../lean/YangBounds/YangN3Teil2.lean) · [FamFrame.lean](../../lean/YangBounds/FamFrame.lean)
3. Für **dieses** skalierte Verfahren friere alle Einträge über k ein. Setze `F := RatFunc k` mit neuem Parameter `z := RatFunc.X`. Hebe nochmals mit `baseChange` an, transportiere die Zwei wiederum per Injektivität und führe den angegebenen Scherwechsel über F durch. Bei endlichem K darf der erste transzendente Parameter in k vorkommen. Seine Ableitung nach z ist null. Die zweite Erweiterung stellt die von allen Ausgangsdaten unabhängige Variable sicher.
4. Über F genügt die Ungleichung für das eine bewegte Verfahren. Seine Länge ist r₀, daher erhält man die Ungleichung für r. `YangBounds.tensorRank_attained` liefert einen Algorithmus minimaler Länge. Die Brücke `MatMulRank.tensorRank_eq_yangBounds` transportiert den Schluss über die beiden Definitionsblöcke wie in `Solution328`. [Basic.lean](../../lean/YangBounds/Basic.lean) · [Solution.lean](../../lean/MatMulRank/Solution.lean) · [Solution328.lean](../../lean/MatMulRank/Solution328.lean)

Für K(z) fehlen damit vor allem der **explizite** bewegte Algorithmus mit seinen Eintragsformeln, die Derivation und der Vergleich der beiden Arten von Ableitung. Der reine Längentransport ist vorhanden. Es ist an keiner Stelle nötig, die Dimension eines Kerns vor und nach dem Scherwechsel gleichzusetzen.

## 5. Verzeichnis der neuen Aussagen

Die Signaturen ab hier sind verkürzte Lean-Entwürfe. Der jeweilige Abschnitt bindet gemeinsame Parameter. Die Kürzel in den Typen werden durch die unten angegebenen Definitionen expandiert. Die Aufwandsschätzung gilt bei verfügbaren Abhängigkeiten. Klein bedeutet bis etwa einen halben Arbeitstag, mittel etwa ein bis zwei Tage, groß mehrere Tage. Wegen der Typwechsel bei S-03 und S-17 ist die Streuung dort größer.

### Skalare und Polynome

Schreibe `aff a b := Polynomial.C a + Polynomial.C b * Polynomial.X`. Für ein Polynom P und `z : F` seien `jet 0 P = P.eval z`, `jet 1 P = P.derivative.eval z`, `jet 2 P = P.derivative.derivative.eval z`. Bei Vektoren werden diese Operationen auf jede Koordinate angewandt.

1. **S-01 · `eq_zero_of_quadratic_jet`** — `{F : Type*} [Field F] → (2 : F) ≠ 0 → ∀ (P : Polynomial F) (z : F), P.natDegree ≤ 2 → P.eval z = 0 → P.derivative.eval z = 0 → P.derivative.derivative.eval z = 0 → P = 0` (Binder für die Typklasse wie in der Probe). Antwort §2, Taylor-Schritt. Im verschobenen Polynom sind Koeffizient 0 und 1 die ersten beiden Werte. Der doppelte Koeffizient 2 ist der dritte Wert. Höhere Koeffizienten verschwinden wegen der Gradgrenze. Abhängigkeit: Mathlib Taylor. **Klein**, Einzelprobe vorhanden.
2. **S-02 · `linear_form_chain_zero`** — über jedem Körper F, `(a b c d : F) (U V W : Polynomial F) (hU : U.natDegree ≤ 1) (hW : W.natDegree ≤ 1) (hdet : a*d-c*b ≠ 0) : aff a b * V = aff c d * U → aff a b * W = aff c d * V → U = 0`. Antwort §1, lokaler Abbruch. Elimination gibt A²W = B²U. Für b ≠ 0 hat A eine Nullstelle ξ = −a/b und B(ξ) ≠ 0. Aus der ersten Relation folgt U(ξ)=0, aus der zweiten V(ξ)=0. Beide sind durch X−ξ teilbar. Kürzen in der ersten Gleichung und Auswerten bei ξ liefert ein zweites Mal den Faktor X−ξ in U. Für b = 0 sind a und d ungleich null. Bei U ≠ 0 hat B²U Grad ≥ 2 und A²W Grad ≤ 1. Diese Fallunterscheidung ist die affine Fassung des homogenen Arguments einschließlich der Nullstelle im Unendlichen. Abhängigkeit: Polynomdivision, insbesondere `Polynomial.dvd_iff_isRoot` in Mathlib, `Algebra/Polynomial/Div.lean`. **Mittel.**
3. **S-03 · `exists_parameter_derivation`** — `(k : Type u) [Field k] : ∃ D : Derivation k (RatFunc k) (RatFunc k), D RatFunc.X = 1`. Antwort §2, Bedeutung des Punkts. Konstruiere den Lift aus Abschnitt 3, weise Additivität und Leibnizregel auf Brüchen nach, zeige D(C a)=0 und D(z)=1 auf den Vertretern a/1 und X/1. Fixiere anschließend einen Zeugen. Es wird keine Charakteristikannahme gebraucht. Abhängigkeit: RatFunc-Rekursion und polynomielle Ableitung. **Groß.**
4. **S-04 · `differentiate_evaluated_relation`** — sei `F := RatFunc k`, `D : Derivation k F F`, `hz : D z = 1`. Für eine endliche Indexmenge I, eine Familie `M : I → Polynomial k` und `Y : I → F` setze `P Y := ∑ i, (M i).map (algebraMap k F) * Polynomial.C (Y i)`, `dot Y := fun i => D (Y i)`. Signatur `(j : Fin 2) : D (jet j.val (P Y)) = jet (j.val+1) (P Y) + jet j.val (P (dot Y))`. Antwort §2, beide totalen Ableitungen. Für j=1 differenziert die partielle Ableitung nur die festen Polynome M. Mit I als disjunkter Vereinigung zweier Kopien von Fin m erfasst Y das ganze Paar (H,K). Abhängigkeit: Leibnizregel und S-03 als spätere Instanz, oder `Derivation.apply_eval_eq`. **Mittel.**

### Konstruktion des Rahmens

Gemeinsam sei `alg : BilinearAlgorithm k 3 2 m r`, `hs : Scaled alg`. Aᵢ,Bᵢ sind seine α-Spalten. q,p sind die Matrizen der β-Koeffizienten, mit q für Zeile 1 und p für Zeile 0. In Ausdrücken über F werden diese **konstanten** Koeffizienten mit `algebraMap k F` eingebettet. Schreibe Aᵢ(X)=Aᵢ+XBᵢ, Q_X H=qH−XpH und Q = Q_z. Für X-Ausdrücke laufen die Indizes t in Fin r außen: Der Typ eines Relationsvektors ist `Fin r → Polynomial F`.

5. **S-05 · `exists_moving_frame`** — `(alg) (hs) : ∃ M : BilinearAlgorithm (RatFunc k) 3 2 m r, Scaled M ∧ Moves alg M`. Der neue Datensatz `Moves` enthält für alle i,t,k′ die Nichtnullheit von A₀(z)(t), die beiden α-Einträge aᵢ=Aᵢ(z)/A₀(z), bᵢ=Bᵢ/A₀(z) sowie die β-Einträge p′ₖ′=pₖ′, q′ₖ′=qₖ′−zpₖ′. Antwort §1, Schritt 1. Auf `alg.baseChange F` benutze `YangN3Teil2.changeBasis` mit S=1, T mit Zeilen (1,z),(0,1). T⁻¹ hat oben rechts −z. Die α-Form wirkt auf A T, die β-Form auf T⁻¹ B. An Einheitsmatrizen folgen genau die vier Formeln. Das konstante Glied sichert SN1. `K327.scaleAlg` dividiert α durch A₀(z)(t), lässt β stehen und multipliziert die Ausgabematrix t mit A₀(z)(t). `K327.scale_props` liefert SC. Abhängigkeiten: vorhandener Basiswechsel, `K327.apoints_change_unit`, RatFunc-Einbettung. **Mittel bis groß.** [K327APoints.lean](../../lean/YangBounds/K327APoints.lean) · [K327Defs.lean](../../lean/YangBounds/K327Defs.lean) · [K327Scale.lean](../../lean/YangBounds/K327Scale.lean)
6. **S-06 · `moving_frame_coordinates`** — `(hm : Moves alg M) : Q = Fam3.jL M ∧ Function.Injective Q ∧ LinearMap.range Q = Jspace M ∧ (∀ H, π(Q H) = p H) ∧ (∀ i, A₀(z)^2 * cᵢ = A₀*Bᵢ − Aᵢ*B₀)`. In π(Q H) den J-Subtyp mit dem Bildzeugnis bilden. Die letzte Gleichung gilt koordinatenweise. Antwort §1, Schritte 1–3. Im Repo gibt es `Fam3.jL_apply`, `jL_injective`, `range_jL` und `piJ_eq` für jedes Verfahren, mit T3 als Grundlage. Sobald M konstruiert ist, ersetzen sie den in der Prosa gewählten Minor, auch für m=0. Der letzte Term folgt durch Ausmultiplizieren von cᵢ=bᵢ−aᵢb₀. Abhängigkeit: S-05 (Daten), T3. **Klein bis mittel.** [Fam3K3.lean](../../lean/YangBounds/Fam3K3.lean)

### Dimensionsrechnung allein aus SC

Für diesen und den nächsten Abschnitt sei M ein **beliebiges** skaliertes Verfahren über einem Körper F. `S := subP1 M (Jspace M)`, `D_N := f0N M`, `V₀ := V0 M`. In Dimensionssignaturen bedeutet `dim` zunächst `Module.finrank F`. Für Differenzen und alle mit x formulierten Gleichungen werden die Dimensionen, m und r **vor** der Subtraktion nach ℤ gecastet. K′, K″, J³₀ sind `Kprime M, Kpp M, J30 M`.

| Zeichen | Definition in ℤ |
|---|---|
| k′, ℓ, ρ | dim K′, dim K″, dim J³₀ |
| n, s, v | dim D_N, dim V₀, n−s |
| g, d | k′−dim S, ℓ−k′−ρ |
| e, hStar | 3k′−3m+n−ℓ, ρ−3n+s |
| δ, x | ℓ−3m, 5r−24m |

7. **S-07 · `syzygy_dimension`** — `(M) (hs : Scaled M) : S ≤ Kprime M ∧ dim (J30 M) + dim S = 3*m`. Hebel (d), erste Gleichung. Die Summenabbildung `(syzMap M).domRestrict (cube J)` hat Bild S (jedes der drei Bilder einzeln einsetzen) und Kern linear äquivalent zu J³₀ nach Definition. Rang-Nullität, `Fam3.j30_finrank_cube` und T3 geben die Summe. T4 gibt die Inklusion. Daraus folgen g ≥ 0, ρ = 3m−k′+g und δ = g+d. Auch die optionale Schreibweise `g = dim(K′/J) − rk L` folgt, da J ⊆ S und die Projektion von S Bild von L ist (`Fam3.j30_range_L` unter SC). **Mittel.** [Fam3J30.lean](../../lean/YangBounds/Fam3J30.lean)
8. **S-08 · `koszul_defects_nonneg`** — `(M) (hs) : 0 ≤ v ∧ 0 ≤ g ∧ 0 ≤ d ∧ 0 ≤ e ∧ 0 ≤ hStar`. Hebel (d), beide Koszul-Rechnungen. V₀ ⊆ D_N ist definitorisch, K1 gibt d ≥ 0. Für e ≥ 0 direkt (★). Dessen Kernrechnung auf J³ hat die freie dritte Komponente h ∈ D_N im Tripel (a₂h,−a₁h,h). Auf D_N³ liegt das Bild in J³₀ (T16) und dieselbe dritte Komponente liegt jetzt in V₀. Umgekehrt erzeugt jedes h ∈ V₀ das angegebene Kerntripel. Schon die vorhandene Injektion `Fam.famV0_finrank_ker_le` genügt für 3n ≤ ρ+s. Abhängigkeiten: S-07, (★), K1, T16, `Fam3.j30_finrank_cube`. **Klein bis mittel.** [FamV0.lean](../../lean/YangBounds/FamV0.lean)
9. **S-09 · `slope_dimension_identities`** — `(M) (hs) : x = v+g+2*d+2*e+hStar ∧ 5*s = 3*m-8*x+10*g+15*d+15*e+5*hStar` über ℤ. Hebel (d), Einsetzen. Mit k′+3m=r und ρ=6m−r+g erhält man ℓ=3m+δ und n=15m−3r+δ+e. Setze dies in hStar=ρ−3n+s und v=n−s ein. Insbesondere g+2d ≤ x. Abhängigkeiten: Definitionen, T3, S-07, für die Folgerung S-08. **Klein.**

### Gemeinsamer Fehlerraum

Für i=1,2 bezeichne `uᵢ : D_N →ₗ[F] (Fin r → F)` die erste Komponente von `R328.Fl M eᵢ`, mit e₁ = ![1,0] und e₂ = ![0,1]. Setze `E := LinearMap.range u₁ ⊔ LinearMap.range u₂`, ε = dim E. Das ist der kleinste gemeinsame Zielraum beider Fehler. P ist die Quotientenprojektion `(Kpp M).mkQ`, und `B : K′ →ₗ[F] ((Fin r → F) ⧸ K″)` ist die Einschränkung von x ↦ P(b₀x).

10. **S-10 · `projected_b_surjective`** — `(M) (hs) : Function.Surjective B ∧ (dim (LinearMap.ker B) : ℤ) = ℓ-3*m`. Wegprüfung 7. T8 zerlegt jeden Vertreter als y+b₀x mit y ∈ K″ und x ∈ K′. Rang-Nullität gibt k′−(r−ℓ) = ℓ−3m mit T3. Für S-13 ist dies nach S-07 gleich g+d. **Klein bis mittel.**
11. **S-11 · `projected_c_span_bound`** — schreibe `image P f U` für das Bild von U unter x ↦ P(fx). Signatur `(M) (hs) : (dim (image P c₁ K′ ⊔ image P c₂ K′) : ℤ) ≤ 2*d + 2*g`. Wegprüfung 7. Wähle **in K′** ein Komplement G von S, dim G=g. T5 liefert cᵢJ ⊆ K″ aus cᵢh−aᵢκ(h) ∈ K′ und κ(h) ∈ K′. Setze T = K′ + Θ(J³₀). Aus K1 und T7/T8 folgen T ⊆ K″ und dim T=k′+ρ. Für j=1,2 verschwindet x ↦ P(aⱼx) auf T, auf K′ nach Definition von K″, auf dem Θ-Bild nach K1. Daher hat diese Abbildung auf K″ Rang ≤ d. Zerlege x ∈ K′ in einen Anteil aus G und einen aus J+a₁J+a₂J. Für den zweiten Anteil kommutieren die Multiplikatoren, etwa P(cᵢaⱼh)=P(aⱼ(cᵢh)). **Beide** c-Bilder liegen damit in derselben Summe aus den zwei a-Bildern von K″ und den zwei c-Bildern von G. Deren Dimension ist höchstens 2d+2g. Abhängigkeiten: T4, T5, T7, T8, K1. **Mittel bis groß.**
12. **S-12 · `error_projection_identity`** — `(M) (hs) (i ∈ {1,2}) (h : D_N) : uᵢ h ∈ K′ ∧ P (b₀ * uᵢ h) = -P (cᵢ * κ(h))`. Hier ist κ(h)=π(h)−b₀h, in Repo-Koordinaten `kappa M y` für h=jv M y. Wegprüfung 7. D2 gibt (uᵢh,w) ∈ K′ × K′ und b₀uᵢh−w=cᵢ(π(h)+b₀h). K′ ⊆ K″ tötet w. T5 gibt bᵢπ(h), b₀π(h) ∈ K′ und damit cᵢπ(h)=bᵢπ(h)−aᵢ(b₀π(h)) ∈ K″. Nach b₀h=π(h)−κ(h) fallen beide Kopien von P(cᵢπ(h)) weg. Die Formel mit Minuszeichen gilt in jeder Charakteristik. Abhängigkeiten: D2, T5, Definition von K″. **Mittel.**
13. **S-13 · `error_space_dimension`** — `(M) (hs) : (dim E : ℤ) ≤ 3*(g+d)`. Wegprüfung 7. Nach S-12 liegt E in K′. Dort liegt B(E) im Raum aus S-11, weil κ(h) ∈ K′. Für B auf E ist die Kerndimension höchstens dim ker B. Damit ε ≤ (2d+2g)+(g+d). Abhängigkeiten: S-07, S-10 bis S-12. **Klein.**

### Die sechs Rangkosten über F

Verwende jetzt S-05 und S-06. Schreibe `R i H K := A₀(X) Q_X K − Aᵢ(X) Q_X H` und `R[j] i H K` für den koordinatenweisen j-ten Jet bei z. Die Buchstaben H,K,L in diesen Paaren haben Typ `Fin m → F`. `dot` wirkt nur auf deren Einträge. `D_N`, V₀, E, ε und alle Dimensionsdaten gehören zu M über F. Im Folgenden läuft ein Richtungsindex über genau zwei Werte (`Fin 2` für eᵢ, `Fin.succ` für die Zeilen 1,2).

14. **S-14 · `relation_jets`** — `(hm : Moves alg M) (i) (H K : Fin m → F) : (∀ t, (R i H K t).natDegree ≤ 2) ∧ (R[0] i H K = 0 ↔ Q K = aᵢ * Q H) ∧ (∀ hD : Q H ∈ D_N, R[0] i H K = 0 → R[1] i H K = -A₀(z) * uᵢ ⟨Q H,hD⟩)`. Antwort §1, partielle Ableitung. Die vier Terme sind B₀ Q K − A₀(z)pK − Bᵢ Q H + Aᵢ(z)pH. Setze QK=aᵢQH, π(QK)=pK und cᵢ=bᵢ−aᵢb₀ ein. Die Gradgrenze kommt aus zwei Produkten affiner Polynome. Abhängigkeiten: S-05, S-06, Definition von Fl. **Mittel.**
15. **S-15 · `identical_chain_zero`** — `(hm) (H K L) (hh : Q H ∈ D_N) : R 1 H K = 0 → R 1 K L = 0 → H = 0` (R ohne Jet bedeutet Polynomidentität). Antwort §1, Abbruch. Für jeden Index t mit c₁(t) ≠ 0 ist die Determinante A₀B₁−A₁B₀ nach S-06 ungleich null. In S-02 verwende U=Q_X H(t), V=Q_X K(t), W=Q_X L(t). Es folgt U=0. Bei den übrigen t ist c₁(t)=0, insgesamt also c₁ * QH = 0. D4 auf dem Subtyp D_N, dann Injektivität von Q. Abhängigkeiten: S-02, S-06, D4. **Klein bis mittel.**
16. **S-16 · `first_error_kernel`** — setze `V := V₀.comap Q`. Auf V seien Kⱼ,Lⱼ die **linearen** Abbildungen mit Q Kⱼ = aⱼ QH und Q Lⱼ = aⱼ a₁ QH. Definiere W als Kern der linearen Abbildung V → E⁴ mit Komponenten uⱼ(QH), uⱼ(a₁ QH). Signatur `(hm) : dim V = s ∧ s ≤ dim W + 4*ε ∧ ∀ H : W, ∀ j, ZeroFirstJets j H (Kⱼ H) ∧ ZeroFirstJets j (K₁ H) (Lⱼ H)`, wobei `ZeroFirstJets i U V := R[0] i U V = 0 ∧ R[1] i U V = 0`. Antwort §2, erste vier Kosten. Über Q ≃ J (S-06) zieht man V₀ auf V zurück und erhält Kⱼ,Lⱼ durch die inverse Koordinatenabbildung. Aus h ∈ V₀ folgt h,a₁h ∈ D_N. Deshalb liegen aⱼh und aⱼa₁h in J. Bei W als Unterraum des Subtyps V sind die Projektionen auf die Koeffiziententupel jeweils explizit mitzuführen. Rang-Nullität gegen das Produkt von vier Kopien von E, dann S-14. Abhängigkeiten: S-06, S-14, Definition von V₀. **Mittel.**
17. **S-17 · `dotted_relations`** — `(D) (hz : D z = 1) (H : W) : (∀ j, Q (dot (Kⱼ H)) = aⱼ * Q (dot H) ∧ Q (dot (Lⱼ H)) = aⱼ * Q (dot (K₁ H))) ∧ Q (dot H) ∈ D_N ∧ Q (dot (K₁ H)) ∈ D_N`. Antwort §2, erste totale Ableitung. Schreibe jede Koordinate von R als P Y aus S-04 mit festen Koeffizientenpolynomen über k, gegeben durch die zwei Produkte der unskalierten A- und q-Spalten. S-04 mit Jetordnung 0 auf die Identität R[0]=0 anwenden. S-16 tötet R[1], also gilt R[0] auf dem punktierten Paar. S-14 übersetzt das in die angezeigten Gleichungen. Die beiden punktierten Anfangsbilder liegen schon als Q-Bilder in J. Erst die Relationen in **beiden** Richtungen geben ihre beiden weiteren J-Zugehörigkeiten. Abhängigkeiten: S-04, S-14, S-16. **Mittel bis groß.**
18. **S-18 · `dotted_error_maps`** — `(D) (hz) : ∃ f g : W →ₗ[F] E, ∀ H : W, ↑(f H) = u₁(Q (dot H)) ∧ ↑(g H) = u₁(Q (dot (K₁ H)))`, Subtypzeugnisse aus S-17. Antwort §2, letzte zwei Kosten. Additivität folgt komponentenweise. Bei Skalarmultiplikation mit λ entsteht neben λ-mal dem Wert der Zusatzterm D(λ)·u₁(QH), bzw. D(λ)·u₁(Q(K₁ H)). Beide sind auf W null, der zweite wegen Q(K₁ H)=a₁QH. Die Bilder liegen per Definition in E. Folglich sind **die zusammengesetzten Fehlerabbildungen** F-linear. Abhängigkeiten: S-16, S-17, Leibnizregel und Linearität von K₁. **Mittel.**
19. **S-19 · `second_error_kernel_bot`** — für die Abbildungen aus S-18 und `(hTwo : (2 : F) ≠ 0)` lautet die Signatur `LinearMap.ker (f.prod g) = ⊥`. Antwort §2, zweite totale Ableitung. Für H im Kern differenziere R[1]=0 für (H,K₁H) und (K₁H,L₁H). S-04 mit Jetordnung 1 ergibt jeweils R[2] plus R[1] auf dem punktierten Paar. Das punktierte Paar erfüllt die Relation aus S-17. S-14 und die jeweilige Kernbedingung töten diesen R[1]-Term. S-01 gibt mit den zwei ersten Jets aus S-16 **beide** Polynomidentitäten, koordinatenweise. S-15 liefert H=0. Abhängigkeiten: S-01, S-04, S-14 bis S-18. **Mittel.**
20. **S-20 · `moving_frame_dimension_bound`** — `(hm : Moves alg M) (hsM : Scaled M) (hTwo : (2 : F) ≠ 0) : dim (V0 M) ≤ 6 * dim E`. Antwort §2, Abschluss über F. S-19 gibt dim W ≤ dim(E × E)=2ε. Mit S-16 folgt s ≤ 6ε. Hierzu den Zeugen von S-03 einsetzen. Abhängigkeiten: S-03, S-16, S-18, S-19. **Klein.**

### Länge und Rang

21. **S-21 · `length_of_dimension_bounds`** — für die ganzzahligen Daten aus S-08/S-09: `(hv : 0 ≤ v) (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hx : x = 5*r-24*m) (hid₁ hid₂ : ‹jeweilige Gleichung aus S-09›) (hε : ε ≤ 3*(g+d)) (hs : s ≤ 6*ε) : 2115*m ≤ 440*r`. Dabei sind hid₁ und hid₂ getrennte Hypothesen mit ihrem jeweiligen Typ. Antwort §2, Konstanten. Aus 5s ≤ 90(g+d) folgt 3m ≤ 8x+80g+75d−15e−5hStar. Wegen g+2d ≤ x ist die rechte Seite höchstens 88x. Einsetzen ergibt 3m ≤ 440r−2112m. Kein Dividieren in ℕ. Abhängigkeiten: rein lineare Arithmetik, für die Anwendung S-08, S-09, S-13, S-20. **Klein.**
22. **S-22 · `scaled_length_bound`** — `(alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hTwo : (2 : k) ≠ 0) : 2115*m ≤ 440*r` über ℕ. Erzeuge M mit S-05, transportiere die Zwei, wende S-21 mit den über F berechneten Dimensionen an, caste das Ergebnis zurück. Abhängigkeiten: S-05, S-08, S-09, S-13, S-20, S-21. **Klein.**
23. **S-23 · `algorithm_length_bound`** — `(K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) : 2115*m ≤ 440*r`. Antwort §2, Reduktion aus Abschnitt 4, Schritte 1 und 2. Nach S-22 für r₀ genügt Monotonie von `440 * ·`. Abhängigkeiten: Basiswechsel, Nullformenstreichung, `Fam.frame_gen`, S-22. **Klein bis mittel.**
24. **S-24 · `YangBounds.Slope.rank_lower_bound`** — `(K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) : 2115*m ≤ 440*tensorRank K 3 2 m`. Antwort §2, Rangschluss. Setze in S-23 den mit `tensorRank_attained` gewählten Algorithmus ein. **Klein.**
25. **S-25 · `MatMulRank.rank_three_two_slope_lower_bound`** — Wortlaut in Abschnitt 1. Künftige Lösungsseite nach `Solution328` mit `rw [MatMulRank.tensorRank_eq_yangBounds]` und S-24. Der Lösungsmodul importiert die gemeinsamen Definitionen und die Brücke. Aussagen- und Lösungsmodul deklarieren denselben Satz in getrennten Importbäumen. Abhängigkeit: S-24. **Klein.**

## 6. Arbeitspakete und Abbruchpunkt

Die Dateinamen sind Vorschläge für spätere Aufträge. Jedes Paket besitzt eigene Dateien. An Paketgrenzen stehen die Signaturen aus Abschnitt 5 als Verträge. Damit kann man die Beweise unabhängig bearbeiten: Ein späterer Verbraucher bindet die benötigte Aussage im ersten Durchlauf als explizite Hypothese. Bei der Integration wird sie mit dem früheren Satz belegt. Ein fertiger Beweis darf keine solche Hypothese als zusätzliches Axiom übernehmen.

| Paket | Künftige Datei unter `lean/YangBounds/` | Lieferumfang und Beginn |
|---|---|---|
| A · Skalare | `SlopePolynomial.lean` | S-01 bis S-04. Nur Mathlib. S-01 aus der lokalen Probe übernehmen. S-02 und die Quotientenregel sind unabhängig voneinander. |
| B · Rahmen | `SlopeFrame.lean` | S-05, S-06. Nur Bestand und RatFunc. Baut den Scherwechsel auf dem tatsächlichen `BilinearAlgorithm`. |
| C · Dimensionen | `SlopeDimensions.lean` | S-07 bis S-09. Nur Bestand. Alle Aussagen für einen beliebigen skalierten Algorithmus. |
| D · Fehlerraum | `SlopeErrorSpace.lean` | S-10 bis S-13. Nur Bestand für die Abbildungen. S-13 kann beim getrennten Bau die numerische Identität ℓ−3m=g+d als Argument nehmen. C liefert sie bei der Integration. |
| E · Bewegte Relationen | `SlopeMovingRelations.lean` | S-14 bis S-20. Verwendet die Schnittstellen von A und B sowie uᵢ und E aus D. Der Beweis von s ≤ 6ε benötigt das Zahlenbudget aus S-13 noch nicht. |
| F · Zusammensetzung | `SlopeBound.lean` | S-21 bis S-24. S-21 separat als Ganzzahlsatz bearbeiten. S-25 ist der einzeilige öffentliche Anschluss dieses Pakets in einem späteren `MatMulRank/SolutionSlope.lean`, dessen Gegenstück im Bauplan unter 1 steht. |

**Reihenfolge.** Zuerst A bis D parallel. Dann E mit den festgelegten Typen aus A, B und D. Zuletzt F mit C bis E und dem vorhandenen Rangtransfer. Für die vollständige Zusammensetzung bestehen also echte Importabhängigkeiten.

**Zwischenziel zum Abbrechen.** Vor dem Ausbau von F müssen für den **konstruierten** Rahmen (i) S-17 und S-18 für skalare Multiplikation mit beliebigem f ∈ F, (ii) der Nullkern S-19 und (iii) das gemeinsame Budget S-13 aus SC vorliegen. Scheitert z. B. die Zugehörigkeit von Q(dot K₁) zu D_N oder braucht S-11 Modulstabilität von ganz K″, die betreffende fehlerhafte Implikation am Typ oder mit einem Gegenbeispiel festhalten und den Rangschluss zurückstellen. Der Taylor-Test allein erreicht dieses Zwischenziel nicht.

## 7. Dünne Stellen, Laufumfang und Einordnung

- **Bezugsrahmen.** In der Prosa steht die Kontraktionsgleichung für die Scherung. Lean benötigt auch die β-Zeilen, die umgekehrte Skalierung jeder Ausgabematrix und die Identifikation von π mit der Inversen auf dem Bild von Q. S-05/S-06 fixieren diese Daten. Der Wechsel erhält die Länge des mitgeführten Verfahrens. Die Größen s, ε und die Defekte werden sämtlich am bewegten Verfahren berechnet.
- **Abbruch an einer Stelle.** Bei konstantem A₀(X) ist die affine Teilbarkeit durch A₀² allein inhaltsleer. S-02 behandelt b=0 durch die Gradgrenze an W. Die Determinante darf nur an Koordinaten mit c₁(t) ≠ 0 gekürzt werden. Das globale Verschwinden folgt anschließend aus D4.
- **Fehlerbudget.** Hebel (d) setzt das Budget voraus. Die Rechnung der Wegprüfung, Schritt 7, braucht die Inklusionen cᵢπ(h) ∈ K″ und aⱼΘ(J³₀) ⊆ K″ sowie **denselben** Raum der Dimension ≤ 2d+2g für beide c-Bilder. Eine separate Schätzung je Richtung mit anschließender Addition gäbe eine schlechtere Konstante. S-10 bis S-13 machen daraus eigene Beweisziele.
- **Ableitungen.** Bei ∂/∂X bleiben auch rationale H,K fest. Bei D nach z werden H,K mitdifferenziert. Der Übergang R[1]=0 ⇒ R[2]=0 benutzt zusätzlich R[1] auf dem punktierten Paar und die beiden letzten Kernbedingungen. Es ist keine Stabilität von W unter D vorausgesetzt. Den Bruchlift, die Kettenregel auf diesen Tupeln, die sechs Rangkosten und das Fehlerbudget habe ich nicht in Lean ausgeführt.
- **Tatsächlich ausgeführt.** Lean 4.36.0 (Commit `611c117b`), Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Im separaten Checkout dieser Mathlib-Revision lief `lake env lean <Pfad>/erkundung/steigung-bauplan/QuadraticJet.lean` mit Exitcode 0 ohne Meldung. Die Datei enthält S-01 mit beliebigem Körper, beliebigem Auswertungspunkt und der expliziten Annahme `(2 : K) ≠ 0`. Der vollständige Lean-Block aus Abschnitt 1 lief über `lake env lean --stdin` mit Exitcode 0 und der erwarteten Warnung zum Satzplatz `sorry`. Bytevergleich des Blocks einschließlich beider Markierungszeilen (ohne Zeilenende nach der zweiten) mit allen fünf `Challenge*.lean` und `Definitions.lean` ergab dieselbe SHA-256-Summe `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`.
- **Grenze der Prüfung.** Die Hilfssätze wurden anhand der Deklarationen und der einschlägigen Beweisschritte im gepinnten Repo-Stand zugeordnet. Die Entwurfssignaturen S-02 bis S-25 haben keinen gemeinsamen Lean-Build durchlaufen. Es gab keinen vollständigen Projektbau, unabhängigen Aussagen-Abgleich oder Zweitlauf für die Steigung. Die formalen Prüfschritte für einen späteren Status stehen in [PROTOKOLL.md, Abschnitt 5](../../PROTOKOLL.md#5-prüfpflicht).
