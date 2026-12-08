# Beweisweg zu 63·m ≤ 13·R_K(⟨3,2,m⟩)

Diese Datei setzt `lean/prosa/s14_steigung_weg.md` fort. Sie enthält den Weg von dort bis zum Endsatz der Stufe 15: die gute Richtung mit t ≠ 0, das Zertifikat mit δ als Parameter, den Abschluss bei 2 ≠ 0, den Dreieckszeugen mit Bild in 𝒟′, in Charakteristik 2 das konstante Eingabesystem mit Hasse-Lift, die ∇-Stabilität, den Quotientenschritt KJ, die quadratische Rückkehr RET0, die Zeilen (20) für 𝒟′ und (21), die Rückkehrzeile RET-v, die Zusammenführung beider Fälle und die Rangbrücke. Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage. Sie setzt keinen Status. Maßgeblich ist der Lean-Text. Wo die Prosa der Quellen von einer Lean-Aussage abweicht, steht das in Abschnitt 5.

Die Lean-Namen beziehen sich auf die Zieldateien unter `lean/` nach der Portierungstabelle in `PROTOKOLL.md`, Abschnitt 3, Stufe 15. Die sechs neuen Dateien sind in ihren Quellen unter `erkundung/steigung-150-31/lean/paket-20` bis `paket-24` gelesen, auf `stufe15` bei `eb0b05e`. Ihre SHA-256-Summen stimmen mit denen im Start-Eintrag der Stufe 15 im Logbuch überein (`SlopeSixtyThree.lean` `2b527312…2f1f`, `SlopeSixtyThreeCharTwo.lean` `03bd1ddc…b9e1`, `SlopeConstantInputs.lean` `22f872d2…a4a7`, `SlopeQuotientKappa.lean` `57e5830a…2243`, `SlopeQuadraticReturn.lean` `c975d798…e40e`, `SlopeSixtyThreeFinal.lean` `ef43bdbc…ad7b`). Die Dateien des Hauptbaums sind auf demselben Commit gelesen, außer `MR/SolutionBundle6313.lean` und `MR/ChallengeBundle6313.lean`, die bei `3b39139` gelesen sind (Schritt 33c). Die Zuordnung der Schritte zu Deklarationen ist aus dem Lean-Text gelesen und nicht von Lean erzeugt. Die von Lean erzeugte Liste der Abhängigkeiten gehört zum Schlusslauf (`lean/prosa/s15_abhaengigkeiten.md`).

Abkürzungen für Dateien: `YB/` steht für `lean/YangBounds/`, `MR/` für `lean/MatMulRank/`. Die sechs neuen Dateien heißen hier

| Kürzel | Zieldatei | Quelle unter `erkundung/steigung-150-31/lean/` |
|---|---|---|
| [63] | `YB/SlopeSixtyThree.lean` | `paket-20/SlopeSixtyThree.lean` |
| [63-2] | `YB/SlopeSixtyThreeCharTwo.lean` | `paket-20/SlopeSixtyThreeCharTwo.lean` |
| [KE] | `YB/SlopeConstantInputs.lean` | `paket-21/SlopeConstantInputs.lean` |
| [QK] | `YB/SlopeQuotientKappa.lean` | `paket-22/SlopeQuotientKappa.lean` |
| [QR] | `YB/SlopeQuadraticReturn.lean` | `paket-23/SlopeQuadraticReturn.lean` |
| [63F] | `YB/SlopeSixtyThreeFinal.lean` | `paket-24/SlopeSixtyThreeFinal.lean` |

Alle Deklarationen dieser Dateien liegen im Namensraum `YangBounds.Slope.Brent`, außer den Sätzen über Verfahren und Rang am Ende von [63] und [63F], die im Namensraum `YangBounds` liegen und hier mit vollem Namen stehen.

---

## 0. Der Endsatz

```lean
theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, Aussage in `MR/ChallengeBundle6313.lean`, Lösung in `MR/SolutionBundle6313.lean`.

**Wortlaut.** Für jeden Körper K und jedes m ∈ ℕ gilt 63·m ≤ 13·R_K(⟨3,2,m⟩). Die Aussage hat keine Voraussetzung an die Charakteristik. Der Beweis trennt nach 2 ≠ 0 und 2 = 0, aber nur innerhalb des Beweises von `slope_63_13_moving` (Schritt 32). Die Sätze mit einer Annahme an die Charakteristik stehen in Abschnitt 4.3; keiner von ihnen wird als Aussage über jedem Körper geführt.

**Aufbau des Wegs.** Die Schritte 1 bis 12 stehen in `lean/prosa/s13_steigung_weg.md`, die Schritte 13 bis 21 in `lean/prosa/s14_steigung_weg.md`. Diese Datei zählt weiter.

| Schritt | Inhalt | Charakteristik | Lean |
|---|---|---|---|
| 22 | Gute Richtung (1, t) mit t ≠ 0 | jede | [63] |
| 23 | Das Zertifikat Z63 mit δ als Parameter | jede | [63] |
| 24 | Abschluss bei 2 ≠ 0 | 2 ≠ 0 | [63] |
| 25 | Der Dreieckszeuge mit Bild in 𝒟′ und LPQ bei 2 = 0 | 2 = 0 | [63-2] |
| 26 | Konstantes Eingabesystem und Hasse-Lift | gemischt, siehe dort | [KE] |
| 27 | Die ∇-Stabilität | 2 = 0 | [KE] |
| 28 | Der Quotientenschritt KJ und H2 | KJ jede, H2 2 = 0 | [QK] |
| 29 | Quadratische Rückkehr und RET0 | 2 = 0 | [QR] |
| 30 | Die Zeilen (20) für 𝒟′ und (21) | jede | [63F] |
| 31 | Die Rückkehrzeile RET-v | 2 = 0 | [63F] |
| 32 | Zusammenführung beider Fälle | jede | [63F] |
| 33 | Länge jedes Verfahrens und Rangbrücke | jede | [63F], `MR/SolutionBundle6313.lean` |

---

## 1. Bezeichnungen

Es gelten alle Bezeichnungen aus Abschnitt 1 von `lean/prosa/s13_steigung_weg.md` und aus Abschnitt 1 von `lean/prosa/s14_steigung_weg.md`. Insbesondere: H = J ∩ a₁⁻¹J ∩ a₂⁻¹J (`S8.f0N`), W = V₀ = H ∩ a₁⁻¹H ∩ a₂⁻¹H (`V0`), n = dim H, s = dim W, v = n − s (`Slope.n`, `Slope.s`, `Slope.v`, alle in ℤ), ψ, E = ker ψ ⊆ H (`HE`), B = dim ψ(H) (`bE`), u_λ auf H (`uOnH M λ`), R(λ) = rk(u_λ auf E) (`rE M λ`), EE = u_{e₁}(E) + u_{e₂}(E) (`EE`), ν(λ) (`nu M λ`), g, d, e, h*, x = 5r − 24m, u = dim U (`uU`), u_S, D_S, a″_S, q = dim P(K^Ω) (`qOm`). Wie in `lean/prosa/s14_steigung_weg.md` ist e₁ = (1, 0) = `direction 0` und e₂ = (0, 1) = `direction 1`. Hier schreibe ich u₁ := u_{e₁} = `uOnH M (direction 0)` und u₂ := u_{e₂} = `uOnH M (direction 1)`; es ist a_{e₁} = a₁, a_{e₂} = a₂.

Größen aus dem Hauptbaum, die in den Schritten 13 bis 21 nicht vorkamen:

| Zeichen | Bedeutung | Lean |
|---|---|---|
| N | dim E | `finrank F (HE M)` |
| q_Y | Rang von j ↦ u_B(j)\|_Y auf J³₀ | `qY` (`YB/SlopeQuadratic.lean`) |
| HP₂, L | HP₂ = {Σ_b Q_b·x_b : x ∈ H⁶} mit den Gewichten (Q_b) = (1, a₁, a₂, a₁², a₁a₂, a₂²); L = dim HP₂ | `quadWeight`, `quadraticEval`, `HP2` (`YB/SlopeQuadratic.lean`) |
| K₂(E) | {x ∈ E⁶ : Σ_b Q_b·x_b = 0}, als Unterraum von H⁶ | `K2E` (`YB/SlopeSixteen.lean`) |
| T_x, triJ | zu x ∈ H⁶ die obere Dreiecksmatrix mit Zeilen (x₀, x₁, x₂), (0, x₃, x₄), (0, 0, x₅); triJ(x) = T_x·a = (x₀ + a₁x₁ + a₂x₂, a₁x₃ + a₂x₄, a₂x₅) | `triJ`, `triJL` (`YB/SlopeSixteenCharTwoClose.lean`) |
| Zeilenfehler | rowErr(x) = (u₁(x₁) + u₂(x₂), u₁(x₃) + u₂(x₄), u₂(x₅)) | `rowErr`, `rowErrL` (ebenda) |
| diagPart | x ↦ (x₀, x₃, x₅) | `diagPart` (ebenda) |
| D_E | {f ∈ E³ : f₀ + a₁²f₁ + a₂²f₂ = 0}, als Unterraum von H³ | `diagEval`, `DE` (ebenda) |
| ℓ_Y | dim M_Y mit M_Y = {f ∈ K′_Y : b₀f ∈ C_Y} | `MY`, `ell` (`YB/SlopeSixteen.lean`) |
| Hasse-Ableitung | x^[n] für x ∈ k(z): der n-te Koeffizient von x(z + X) als Potenzreihe in X; k-linear; x^[1] ist eine Derivation mit z^[1] = 1 | `hasse k n`, `hasseLinear`, `hasseDerivation` (`YB/SlopeHasse.lean`) |
| ξ^[n] | koordinatenweise Hasse-Ableitung eines Eingabevektors ξ ∈ F^m | `hv n ξ` ([KE]) = `dotL (hasseLinear k n) ξ` |

Neu in dieser Datei. Ab Schritt 25 ist k ein Körper, F = k(z), alg ein Verfahren über k und M ein Verfahren über F mit `Moves alg M` (`lean/prosa/s13_steigung_weg.md`, 1.3); V = F^r.

| Zeichen | Bedeutung | Lean |
|---|---|---|
| δ | eine natürliche Zahl, Parameter des Zertifikats | Argument `δ` von `weighted_Z63` [63] |
| j(f) | (f₀, a₁f₁, a₂f₂) für f ∈ H³ | `jDiag` [63-2] |
| 𝒟′ | {f ∈ D_E : u₁(f₁) = 0, u₂(f₂) = 0, j(f) ∈ J³₀, u_B(j(f)) = 0} | `DEprime` [63-2] |
| A_i, B_i | die konstanten α-Spalten von alg; A_i(z) = A_i + z·B_i; es ist a_i = A_i(z)/A₀(z) und b_i = B_i/A₀(z) | `Acoeff`, `Bcoeff`, `shearedA` (`YB/SlopeFrame.lean`) |
| p, q_raw, q_z | Eingabeabbildungen F^m → V: p(ξ) = Σ ξ_k p_k und q_raw(ξ) = Σ ξ_k q_k haben Matrizen mit Einträgen in k (`pMat`, `qMat`); q_z(ξ) = q_raw(ξ) − z·p(ξ) hat die Matrix mit den Einträgen q_k(t) − z·p_k(t), die nicht in k liegen, und vertauscht daher nicht mit der Hasse-Ableitung; J = q_z(F^m) und π(q_z ξ) = p(ξ) | `pLinear`, `qRaw` [KE], `Q` (`YB/SlopeFrame.lean`) |
| F_Ω, φ | die Abbildung F^m → V mit konstanter Matrix: an der Stelle t ist der Eintrag p_k(t)/B₀(t), wenn B₀(t) ≠ 0, sonst −q_k(t)/A₀(t); φ = F_Ω(ξ) | `phiMat`, `phiOm` [KE] |
| λ_i(t) | die Konstante B_i(t)/B₀(t), wenn B₀(t) ≠ 0, sonst A_i(t)/A₀(t) | `lamY` [KE] |
| LiftSys | Prädikat für η = (η₀, η₁, η₂) ∈ (F^m)³, siehe 26c | `LiftSys` [KE] |
| E₀ | E ∩ ker u₁ ∩ ker u₂ (volle erste Fehler), als Unterraum von H und von V | `E0`, `E0V` [KE] |
| N₀ | dim E₀ | `finrank F (E0V M)` |
| 𝒟₀ | 𝒟′ ∩ E₀³ | `D0` [KE] |
| w(f) | w_B(j(f)) für f mit j(f) ∈ J³₀ | `brentQ M ⟨jDiag M f, _⟩`; auf 𝒟₀ die lineare Abbildung `wD0` [QK] |
| f^♯ | zu f ∈ 𝒟₀ mit Eingaben ξ_i (f_i = q_z ξ_i) das Tripel (q_z ξ_i^[1])_i | Existenzaussage `sharp_mem_D0` [KE] |
| 𝒬₀ | E₀ + a₁²E₀ + a₂²E₀ | `Q0V` [KE] |
| ∇ | ∇x = x^[1] + b₀x, punktweise | nur in `nabla_w` [KE] |
| κ_J | κ_J(j) = π(j) − b₀j auf J | `kappaJ` [QK] |
| ℳ, r_w, r_H | ℳ = w(𝒟₀), r_w = dim ℳ, r_H = dim(ℳ ∩ H) | `Mw` [QK] |
| T_κ | ℳ ∩ H → V/J, h ↦ [κ_J(h)] | `T` [QK] |
| α | N₀ − dim(E₀ ∩ W) | `alphaE` [QK] |
| τ(f) | das Rückkehrtripel (a₁²f, f, 0), ein Element von H³ nur, wenn a₁²f ∈ H; Lean übergibt es als (g, h, 0) mit g, h ∈ H und g = a₁²h | `retTriple` [QR] |
| j_ret(x) | (a₁²x, a₁x, 0) für x ∈ V; ist a₁²x ∈ H und x ∈ H, so ist j_ret(x) = j(τ(x)) | `jRet`, `jDiag_retTriple` [QR] |
| F₁, M₁, M₁⁰ | F₁ = {f ∈ E₀ ∩ W : a₁f ∈ W}; M₁ = {f ∈ F₁ : a₁²f ∈ E₀}; M₁⁰ = {f ∈ M₁ : u_B(j_ret(f))\|_Y = 0}; für f ∈ M₁ ist j_ret(f) = j(τ(f)) | `Fret`, `Mret`, `Mret0` [QR] |
| A₁₂, a_* | A₁₂ = {(u₁f, u₂f) : f ∈ E} ⊆ V × V, a_* = dim A₁₂ | `pairH`, `pairSpace`, `aStar` [63F] |
| r₁, r₂ | r₁ = R(e₁) = dim u₁(E), r₂ = R(e₂) = dim u₂(E) | `rE M (direction 0)`, `rE M (direction 1)` |

Die Quellen schreiben D für A₀(z); diese Datei schreibt A₀(z), weil D in `lean/prosa/s13_steigung_weg.md` der Paarraum ist. Weitere Namensgleichheiten stehen in Abschnitt 5, Punkt 18.

---

## 2. Vorausgesetzte Sätze

### 2.1 Aus den Wegdateien der Stufen 13 und 14

Benutzt werden die Tatsachen G1 bis G19 aus Abschnitt 2 von `lean/prosa/s13_steigung_weg.md`, die Schritte V1 bis V18 aus Abschnitt 2 von `lean/prosa/s14_steigung_weg.md` und folgende Schritte von dort:

| Nr. | Aussage | Schritt | Lean |
|---|---|---|---|
| V19 | D_S ≤ u + d + q | s14, 14c | `dS_le` (`YB/SlopePairSpace.lean`) |
| V20 | R(λ) ≤ a″_S für jede Richtung λ | s14, 15c | `rE_le_aS` (ebenda) |
| V21 | (N0): 2s + B + R(λ) + 2a″_S ≤ 3D_S + u_S + 3ν(λ) für gutes λ mit λ₀ = 1 | s14, 17 | `N0_moving` (ebenda) |
| V22 | u_S + ν(λ) ≤ d + q und q ≤ g + d | s14, 18b | `uS_add_nu_le`, `qOm_le` (ebenda) |
| V23 | Ist u_B(j) = 0 mit Koordinaten ξ_i von j (q_z ξ_i = j_i), so gibt es j′ ∈ J³₀ mit j′_i = q_z(D₁ξ_i) und w_B(j) = Σ a_i·q_z(D₂ξ_i) − u_B(j′), für jedes Paar (D₁, D₂) aus einer Derivation mit D₁z = 1 und einer k-linearen Abbildung mit D₂z = 0 und D₂(fg) = D₂f·g + D₁f·D₁g + f·D₂g | s13, 4b | `second_hasse_relation` (`YB/SlopeHasse.lean`) |
| V24 | Gute Richtung, Definition (i) bis (iii); über einem unendlichen Körper k mit K als k-Algebra gibt es t ∈ k, für das (1, t) gut ist | s13, 7a, 7b | `GoodDirection`, `exists_good_direction` (`YB/SlopeQuadratic.lean`) |
| V25 | Im bewegten Rahmen: q_z ist injektiv, q_z(F^m) = J, π(q_z ξ) = p(ξ), A₀(z)²·c_i = A₀B_i − A_iB₀ | s13, 1c | `moving_frame_coordinates` (`YB/SlopeFrame.lean`) |

Weiter benutzt, wie in den Wegdateien der Stufen 13 und 14: dim X = dim f(X) + dim(X ∩ ker f) (`YangN3Teil3.finrank_map_add_finrank_inf_ker`, `YB/YangN3Teil3.lean`, und die Fassung `finrank_inf_ker_add`, `YB/SlopeSixteen.lean`); die Grassmann-Formel aus Mathlib (`Submodule.finrank_sup_add_finrank_inf_eq`); ein Vektor mit w|_Y = 0 liegt in K^Ω und ist gleich w|_Ω (`onSet_Om_of_Y_zero`, `YB/SlopeTwentyOne.lean`).

### 2.2 Weitere Sätze des Hauptbaums

Die folgenden Sätze liegen seit Stufe 14 unter `lean/`. Ihre Beweise stehen in den genannten Lean-Dateien; diese Datei wiederholt sie nicht. Eine Wegdatei der Stufen 13 oder 14 führt sie nicht als Schritt. Für ein Verfahren M über einem Körper mit (SC):

| Nr. | Aussage | Lean |
|---|---|---|
| W1 | Q12: L ≤ n + 5v | `quadratic_target_bound` (`YB/SlopeQuadratic.lean`) |
| W2 | Bei 2 ≠ 0: 6(n − B) ≤ L + q_Y + 3·dim EE | `quadratic_dimension_budget` (`YB/SlopeQuadraticBound.lean`), Voraussetzung `(hTwo : (2 : K) ≠ 0)` |
| W3 | ℓ_Y = g + d + q − u | `ell_eq` (`YB/SlopeSixteen.lean`), dort mit `qDim` und `uDim`, die per Definition gleich `qOm` und `uU` sind |
| W4 | q_Y ≤ ℓ_Y | `qY_le_ell` (`YB/SlopeSixteen.lean`) |
| W5 | 6·N ≤ L + dim K₂(E) | `six_E_le` (`YB/SlopeSixteenCharTwoClose.lean`) |
| W6 | Dreieckskopplung: Für eine 3×3-Matrix T mit Einträgen in E, j = T·a, j_∇ = (T + Tᵀ)·a und die Zeilenfehler e_i = u₁(T_{i1}) + u₂(T_{i2}) gilt an jeder Stelle t ∈ Ω: Σ a_i e_i = (Σ a_iπ(j_i) − Θ(j)) + Θ(j_∇). Für j ∈ J³₀ ist die Klammer u_B(j). Ohne Annahme an die Charakteristik | `triangle_coupling`, `brentU_eq_ext` (`YB/SlopeSixteen.lean`) |
| W7 | Bei 2 = 0 und `Moves alg M`: Ist x ∈ K₂(E) mit rowErr(x) = 0 und u_B(triJ(x))\|_Y = 0, so ist x₁ = x₂ = x₄ = 0 und diagPart(x) ∈ D_E | `witness_kernel_diag` (`YB/SlopeSixteenCharTwoClose.lean`) |
| W8 | Für x ∈ E⁶ liegen die drei Zeilenfehler in EE; für x ∈ K₂(E) liegt triJ(x) in J³₀ | `rowErr_mem_EE`, `triJ_mem` (ebenda) |
| W9 | u_{(1,t)} = u₁ + t·u₂ auf E | `uOnHE_pencil` (`YB/SlopeSixteenCharTwo.lean`) |
| W10 | c-Paar modulo K′: Für h₁, h₂ ∈ H mit c₁h₁ + c₂h₂ ∈ K′ ist h₁ = h₂ = 0; Multiplikation mit c₁ und mit c₂ ist auf H injektiv | `c_comb_Kprime`, `c_mul_eq_zero` (`YB/SlopeTwentyOne.lean`) |
| W11 | a_i·h ∈ J für h ∈ H | `a_mul_H_mem_J` (`YB/SlopeQuadratic.lean`) |
| W12 | Für j ∈ J: b_i·j − a_i·π(j) ∈ K′; a_i·J ⊆ K′ | `C_mem_Kprime`, `aVec_mul_mem_Kprime` (`YB/S4BedingterAusschluss.lean`), mit G5 |

---

## 3. Die Schritte

### Schritt 22: Gute Richtung mit t ≠ 0

**Wortlaut.** Ist k ein unendlicher Körper, K eine k-Algebra und M ein Verfahren über K mit (SC), so gibt es t ∈ k mit t ≠ 0, für das (1, t) gut ist.

**Beweis.** Wie V24 (`lean/prosa/s13_steigung_weg.md`, 7b), mit der Null in der Ausnahmemenge.
1. *Nichtverschwinden.* Für ω ∈ Ω ist c_{(1,t)}(ω) = c₁(ω) + t·c₂(ω). Ist c₂(ω) = 0, so ist c₁(ω) ≠ 0 (G10), und kein t ist schlecht. Sonst ist nur t = −c₁(ω)/c₂(ω) schlecht. Die Menge C der t mit c_{(1,t)}(ω) = 0 für ein ω ∈ Ω ist endlich.
2. *Bleistift.* u_{(1,t)} = u₁ + t·u₂ auf H und auf E.
3. *Rangpolynom.* Für lineare Abbildungen f, g : A → B, B endlichdimensional, gibt es ein Polynom p ≠ 0 mit rk g ≤ rk(f + t·g) für jedes t mit p(t) ≠ 0. Dazu sei R das Bild von g, j eine Rechtsinverse von g auf R, ι^* eine Linksinverse der Inklusion R → B und c = ι^*∘f∘j. Setze p = charpoly(−c). Dann ist p(t) = det(ι^*∘(f + t·g)∘j). Ist p(t) ≠ 0, so ist (f + t·g)∘j injektiv auf R, also rk(f + t·g) ≥ dim R.
4. *Beide Ränge.* Die t mit rk f > rk(f + t·g) oder rk g > rk(f + t·g) bilden eine endliche Menge: Sie liegt in {0} ∪ {t : t⁻¹ schlecht für (g, f)} ∪ {t : t schlecht für (f, g)}, weil f + t·g = t·(g + t⁻¹·f) für t ≠ 0 dasselbe Bild hat wie g + t⁻¹·f.
5. *Wahl.* Wende 3 und 4 auf (u₁|_E, u₂|_E) und auf (u₁|_Y, u₂|_Y) auf H an. Die Vereinigung von {0}, C und den beiden Ausnahmemengen ist endlich; k ist unendlich. Ein t außerhalb erfüllt t ≠ 0 und (i) bis (iii). □

**Lean.** `exists_good_direction'` [63]; dabei `uOnH_pencil'`, `uOnHE_pencil'`, `second_rank_polynomial'`, `finite_bad_second'`, `finite_bad_pencil'`, `pencilRanks'`, `choose_pencils'`, `finite_bad_coset'` (alle privat, Kopien privater Hilfssätze aus `YB/SlopeQuadratic.lean`, siehe Abschnitt 5, Punkt 14).

### Schritt 23: Das Zertifikat Z63 mit δ als Parameter

**Wortlaut.** Seien `Moves alg M` und (SC) für M, λ ∈ F² gut mit λ₀ = 1, R = R(λ), ν = ν(λ), und δ ∈ ℕ. Gelten (in ℤ)

  (LPQ) 6(n − B) ≤ L + q_Y + 3·dim EE + δ,
  (RET-v) δ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν,

so ist 63·m ≤ 13·r.

**Beweis.** Benutzt werden genau die folgenden Zeilen. Jede steht in der Form „linke Seite ≤ rechte Seite“ oder „linke Seite = rechte Seite“; das Gewicht ist das, mit dem Lean die Zeile in `linear_combination` einsetzt, mit gemeinsamem Faktor 160.

| Zeile | Herkunft | Gewicht |
|---|---|---:|
| DIM1: x = v + g + 2d + 2e + h* | V10 | −160 |
| DIM2: 5s = 3m − 8x + 10g + 15d + 15e + 5h* | V10 | −32 |
| v = n − s | Definition `Slope.v` | 120 |
| ℓ_Y = g + d + q − u | W3 | 60 |
| q_Y ≤ ℓ_Y | W4 | 60 |
| dim EE ≤ 2R | V15 | 35 |
| Q19: B + R ≤ 2g + 4d − ν | V16 (λ gut, also c_λ auf Ω nirgends null) | 130 |
| q ≤ g + d | V22 | 140 |
| u_S + ν ≤ d + q | V22 | 20 |
| D_S ≤ u + d + q | V19 | 60 |
| R ≤ a″_S | V20 | 40 |
| N0: 2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν | V21 | 20 |
| Q12: L ≤ n + 5v | W1 | 30 |
| LPQ | Voraussetzung | 30 |
| RET-v | Voraussetzung | 30 |
| 0 ≤ dim EE, 0 ≤ ν | natürliche Zahlen | 5, 30 |
| 0 ≤ v, 0 ≤ g, 0 ≤ e, 0 ≤ h* | V11 | 10, 20, 800, 320 |

In DIM1 und DIM2 ist x durch 5r − 24m ersetzt. Dann gilt identisch in allen Größen

  160·(13r − 63m) = Σ Gewicht · (rechte Seite − linke Seite),

summiert über alle Zeilen der Tabelle. Bei den vier Gleichungen ist der Summand null, bei jeder Ungleichung ist er ≥ 0, weil das Gewicht positiv ist. Also 160·63m ≤ 160·13r, und Kürzen der ganzzahligen Ungleichung gibt 63m ≤ 13r. Geteilt wird eine ganze Zahl, kein Körperelement. Es wird keine Annahme an die Charakteristik gebraucht. □

Die Identität ist für diese Datei in ganzzahliger Arithmetik nachgerechnet (Programm in Anhang A); sie ist von Hand nachprüfbar.

**Lean.** `weighted_Z63` [63]; dabei `N0_moving`, `rank_EE_le`, `bE_add_rE_le_nu`, `qOm_le`, `uS_add_nu_le`, `dS_le`, `rE_le_aS`, `quadratic_target_bound`, `qY_le_ell`, `ell_eq`, `slope_dimension_identities`, `koszul_defects_nonneg`.

### Schritt 24: Abschluss bei 2 ≠ 0

**24a. Wortlaut.** B ≤ n.

**Beweis.** B ist der Rang von ψ auf H. □

**Lean.** `bE_le_n` [63].

**24b. Wortlaut.** Ist 2 ≠ 0 in k, so ist 2 ≠ 0 in k(z).

**Beweis.** k → k(z) ist injektiv. □

**Lean.** `two_ne_zero_ratFunc` [63].

**24c. Wortlaut.** Unter `Moves alg M` und (SC) für M und mit 2 ≠ 0 in k gilt 63·m ≤ 13·r.

**Beweis.** F = k(z) ist unendlich (G14). V24 mit dem Körper F selbst gibt ein gutes λ = (1, t), t ∈ F (t = 0 ist hier zugelassen). Setze δ = 0. LPQ ist dann W2, denn 2 ≠ 0 in F (24b). RET-v mit δ = 0 lautet 0 ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν; das folgt aus 24a, v ≥ 0 (V11), q_Y ≥ 0, ν ≥ 0 und dim EE ≤ 2R (V15). Schritt 23. □

**Lean.** `slope_63_13_moving_ne_two` [63].

Nicht auf dem Weg, mit Voraussetzung 2 ≠ 0: `YangBounds.slope_63_13_algorithm_length_ne_two` und `YangBounds.lower_bound_slope_63_13_ne_two` [63]. Sie folgen aus 24c wie Schritt 33 aus Schritt 32.

### Schritt 25: Der Dreieckszeuge mit Bild in 𝒟′ und LPQ bei 2 = 0

Ab hier sind M über F = k(z) mit `Moves alg M` und (SC) fest.

**25a. Wortlaut.** j und 𝒟′ sind linear: j(f + g) = j(f) + j(g), j(c·f) = c·j(f), und 𝒟′ ist ein Unterraum von H³ mit 𝒟′ ⊆ D_E.

**Beweis.** j ist komponentenweise linear; u₁, u₂, u_B sind linear, und J³₀ ist ein Unterraum. □

**Lean.** `jDiag`, `jDiag_add`, `jDiag_smul`, `DEprime`, `mem_DEprime`, `DEprime_le_DE` [63-2].

**25b. Wortlaut.** Sei 2 = 0. Ist f ∈ D_E mit u₁(f₁) = 0, u₂(f₂) = 0, j(f) ∈ J³₀ und u_B(j(f))|_Y = 0, so ist u_B(j(f)) = 0, also f ∈ 𝒟′.

**Beweis.** Wegen u_B(j(f))|_Y = 0 liegt u_B(j(f)) in K^Ω (`onSet_Om_of_Y_zero`); außerhalb Ω ist der Wert null. Sei t ∈ Ω. Wende W6 auf die Diagonalmatrix T = diag(f₀, f₁, f₂) an; ihre Einträge liegen in E, weil f ∈ D_E. Die Zeilenfehler sind (u₁(0) + u₂(0), u₁(f₁) + u₂(0), u₁(0) + u₂(f₂)) = 0, also ist die linke Seite null. Es ist T·a = (f₀, a₁f₁, a₂f₂) = j(f) (a₀ = 1, G1) und (T + Tᵀ)·a = 2·j(f), also Θ(j_∇) = 2·Θ(j(f)) = 0 bei 2 = 0. Es bleibt u_B(j(f))(t) = 0. □

**Lean.** `brentU_jDiag_eq_zero` [63-2]; dabei `triangle_coupling`, `brentU_eq_ext`, `onSet_Om_of_Y_zero`.

**25c. Wortlaut (A6 mit Bild in 𝒟′).** Bei 2 = 0 gilt dim K₂(E) ≤ q_Y + 3·dim EE + dim 𝒟′.

**Beweis.** Auf K₂(E) ⊆ H⁶ eine Kette von Rang-Nullitäts-Schritten:
1. P₁ = K₂(E) ∩ ker(x ↦ u_B(triJ(x))|_Y). Das Bild dieser Abbildung liegt im Bild von u_B|_Y auf J³₀ (W8), also dim K₂(E) ≤ q_Y + dim P₁.
2. P₂, P₃, P₄: nacheinander die Kerne des nullten, ersten und zweiten Zeilenfehlers. Jedes Bild liegt in EE (W8), also kostet jeder Schritt höchstens dim EE.
3. Für x ∈ P₄ gibt W7: x₁ = x₂ = x₄ = 0 und diagPart(x) ∈ D_E. Der erste Zeilenfehler ist u₁(x₃) + u₂(x₄) = u₁(x₃) = 0, der zweite u₂(x₅) = 0. Es ist j(diagPart(x)) = (x₀, a₁x₃, a₂x₅) = triJ(x) ∈ J³₀, und u_B davon verschwindet auf Y, weil x ∈ P₁. Nach 25b ist diagPart(x) ∈ 𝒟′.
4. diagPart ist auf P₄ injektiv, denn die übrigen Einträge x₁, x₂, x₄ sind null. Also dim P₄ ≤ dim 𝒟′.

Zusammen dim K₂(E) ≤ q_Y + 3·dim EE + dim 𝒟′. □

**Lean.** `triangle_witness'` [63-2]; dabei `witness_kernel_diag`, `rowErr_mem_EE`, `triJ_mem`, `finrank_inf_ker_add`.

**25d. Wortlaut (LPQ bei 2 = 0).** Bei 2 = 0 gilt 6(n − B) ≤ L + q_Y + 3·dim EE + dim 𝒟′.

**Beweis.** Rang-Nullität für ψ auf H: N + B = n. Mit W5 und 25c: 6(n − B) = 6N ≤ L + dim K₂(E) ≤ L + q_Y + 3·dim EE + dim 𝒟′. □

**Lean.** `quadratic_budget_two` [63-2]; dabei `six_E_le`.

**25e. Wortlaut.** Bei 2 = 0 in F, für gutes λ mit λ₀ = 1: Gilt RET-v mit δ = dim 𝒟′, so ist 63·m ≤ 13·r.

**Beweis.** Schritt 23 mit δ = dim 𝒟′ und LPQ aus 25d. □

**Lean.** `weighted_Z63_two` [63-2]. RET-v bleibt hier Voraussetzung; Schritt 31 liefert sie.

### Schritt 26: Konstantes Eingabesystem und Hasse-Lift

In diesem Schritt ist keine Annahme an die Charakteristik nötig, außer in 26h und 26i.

**26a. Wortlaut (Konstanz).** Ist C eine Matrix mit Einträgen in k, so vertauscht x ↦ C·x mit der koordinatenweisen Hasse-Ableitung jeder Ordnung: (C·x)^[n] = C·(x^[n]).

**Beweis.** x ↦ x^[n] ist k-linear; also ist (Σ_j c_j x_j)^[n] = Σ_j c_j x_j^[n] für c_j ∈ k. □

**Lean.** `hasse_mulVec_const` [KE]; dabei `hasse_algebraMap_mul`, `hasse_add`, `hasse_sum`.

**26b. Wortlaut.** p, q_raw und F_Ω haben Matrizen mit Einträgen in k und vertauschen daher mit ξ ↦ ξ^[n]. Es ist q_z(ξ)(t) = q_raw(ξ)(t) − z·p(ξ)(t).

**Beweis.** Die Einträge sind p_k(t), q_k(t) und p_k(t)/B₀(t) bzw. −q_k(t)/A₀(t), alle aus alg und daher in k. 26a. □

**Lean.** `pMat`, `qMat`, `pLinear_eq_mulVec`, `qRaw_eq_mulVec`, `Q_apply_raw`, `phiMat`, `phiOm`, `phiOm_of_B0_eq_zero`, `phiOm_of_B0_ne_zero`, `hasse_pLinear`, `hasse_qRaw`, `hasse_phiOm` [KE].

**26c. Wortlaut (Stellengleichungen).** Seien K ein Körper, A₀, B₀, z ∈ K mit D := A₀ + zB₀ ≠ 0 und b₀D = B₀; seien P, R ∈ K und φ = P/B₀, wenn B₀ ≠ 0, sonst φ = −R/A₀.
1. P + b₀(R − zP) = 0 genau dann, wenn P = B₀φ und R = −A₀φ.
2. Gilt P = B₀φ und R = −A₀φ, und ist a·D = A_i + zB_i, b_i·D = B_i, so gilt (R_i − zP_i = a(R − zP) und P_i − aP + (b_i − ab₀)(R − zP) = 0) genau dann, wenn P_i = B_iφ und R_i = −A_iφ.
3. (R_i − zP_i = λ(R − zP) und P_i − λP = 0) genau dann, wenn P_i = λP und R_i = λR.

**Beweis.** 1: (P + b₀(R − zP))·D = A₀P + B₀R. Ist B₀ = 0, so ist A₀ ≠ 0, R = −A₀φ gilt nach Wahl von φ, und die Gleichung ist P = 0 = B₀φ. Ist B₀ ≠ 0, so gilt P = B₀φ nach Wahl, und A₀P + B₀R = 0 ist R = −A₀φ. 2: R − zP = −Dφ; damit ist der zweite Ausdruck P_i − aB₀φ − (b_i − ab₀)Dφ = P_i − B_iφ, und a(R − zP) = −(A_i + zB_i)φ; mit P_i = B_iφ wird die erste Gleichung R_i = −A_iφ. 3: direkt. □

**Lean.** `input_point_iff`, `lift_point_omega_iff`, `lift_point_Y_iff` [KE].

**26d. Wortlaut (Werte an einer Stelle).** Unter `Moves alg M`: A₀(z)(t) ≠ 0; a_i(t)·A₀(z)(t) = A_i(z)(t); b_i(t)·A₀(z)(t) = B_i(t); jede Stelle liegt in Ω oder in Y, nicht in beiden; auf Y ist c_i = 0; ist c_i(t) = 0, so ist a_i(t) = λ_i(t) ∈ k. Für h = q_z ξ ∈ H ist ψ(h) = (p(ξ) + b₀·q_z ξ)|_Ω, und mit q_z ξ_i = a_i·q_z ξ ist u_{e_i}(h) = p(ξ_i) − a_i·p(ξ) + c_i·q_z ξ. An einer Stelle t ∈ Ω gilt p(ξ)(t) + b₀(t)·q_z ξ(t) = 0 genau dann, wenn p(ξ)(t) = B₀(t)φ(t) und q_raw(ξ)(t) = −A₀(t)φ(t), mit φ = F_Ω(ξ).

**Beweis.** Die ersten drei Gleichungen sind die Felder von `Moves`. Ω und Y: G10. Aus c_i(t) = 0 folgt mit V25 A₀(t)B_i(t) = A_i(t)B₀(t); dann ist (A_i + zB_i)/(A₀ + zB₀) = B_i/B₀, wenn B₀(t) ≠ 0, sonst A_i/A₀. Für ψ und u: π(q_z ξ) = p(ξ) (V25) und π(a_i h) = π(q_z ξ_i) = p(ξ_i). Die letzte Aussage ist 26c.1 mit P = p(ξ)(t), R = q_raw(ξ)(t). □

**Lean.** `scaled_of_moves`, `D_ne_zero`, `a_mul_D`, `b_mul_D`, `not_mem_Y_of_mem_Om`, `mem_Y_of_not_mem_Om`, `c_eq_zero_of_mem_Y`, `aVec_eq_lamY`, `piJ_of_eq_Q`, `psi_eq_of_Q`, `uOnH_eq_of_Q`, `input_cond_iff`, `cond_point_iff` [KE].

**26e. Wortlaut (das konstante Liftsystem).** Für η = (η₀, η₁, η₂) mit φ = F_Ω(η₀) gelte LiftSys(η) genau dann, wenn
- an jeder Stelle t ∈ Ω und für i = 0, 1, 2: p(η_i)(t) = B_i(t)φ(t) und q_raw(η_i)(t) = −A_i(t)φ(t);
- an jeder Stelle t ∈ Y und für i = 0, 1, 2: p(η_i)(t) = λ_i(t)·p(η₀)(t) und q_raw(η_i)(t) = λ_i(t)·q_raw(η₀)(t).

Alle Koeffizienten liegen in k. Dann gilt: q_z ξ ∈ E₀ genau dann, wenn es η mit η₀ = ξ und LiftSys(η) gibt. Aus LiftSys(η) folgt a_i·q_z(η₀) = q_z(η_i) für i = 1, 2.

*Komponentengleichung.* Ist q_z ξ ∈ E₀, so gilt an jeder Stelle t ∈ Ω: q_z ξ(t) = −A₀(z)(t)·F_Ω(ξ)(t). Das ist eine Aussage über ein einzelnes Element von E₀; sie verlangt kein Tripel in 𝒟₀.

**Beweis.** „⇒“: Sei h = q_z ξ ∈ E₀. Da h ∈ H, liegen a_ih in J, also a_ih = q_z ξ_i für Eingaben ξ_i (V25). Setze η = (ξ, ξ₁, ξ₂). ψ(h) = 0 gibt mit 26d an jeder Stelle von Ω die Gleichungen für i = 0. u_{e_i}(h) = 0 und q_z ξ_i = a_i·q_z ξ geben an jeder Stelle: auf Ω mit 26c.2 die Gleichungen für i = 1, 2; auf Y, wo c_i = 0 und a_i = λ_i ist, mit 26c.3. Für i = 0 auf Y ist λ₀ = 1. „⇐“: Aus den Gleichungen folgt an jeder Stelle q_z(η_i) = a_i·q_z(η₀) (auf Ω: q_z(η_i) = −(A_i + zB_i)φ = a_i·(−A₀(z)φ); auf Y: λ_i = a_i). Also a_ih ∈ J für i = 1, 2, h ∈ H, und die Rechnung von „⇒“ rückwärts gibt ψ(h) = 0 und u_{e_i}(h) = 0. Komponentengleichung: Nach „⇒“ gibt es η mit η₀ = ξ und LiftSys(η); die Gleichungen für i = 0 auf Ω sind p(ξ)(t) = B₀(t)φ(t) und q_raw(ξ)(t) = −A₀(t)φ(t) mit φ = F_Ω(ξ). Mit q_z = q_raw − z·p (26b) folgt q_z ξ(t) = −(A₀(t) + z·B₀(t))·φ(t) = −A₀(z)(t)·φ(t). □

**Lean.** `LiftSys`, `mem_E0V_iff`, `liftSys_Q`, Komponentengleichung `input_of_mem_E0V` [KE].

**26f. Wortlaut (Hasse-Stabilität).** Aus LiftSys(η) folgt LiftSys((η_i^[n])_i) für jedes n. Insbesondere: Ist q_z ξ ∈ E₀, so ist q_z(ξ^[n]) ∈ E₀.

**Beweis.** Alle Koeffizienten des Systems liegen in k, und p, q_raw, F_Ω vertauschen mit der Hasse-Ableitung (26b). 26e. □

**Lean.** `liftSys_hasse`, `hasse_mem_E0V` [KE].

**26g. Wortlaut (die Gleichungen von 𝒟₀).** Sei f ∈ 𝒟₀ mit Eingaben ξ_i (f_i = q_z ξ_i), φ_i = F_Ω(ξ_i).
1. An jeder Stelle von Ω: f_i = −A₀(z)φ_i und Σ_i A_i(z)²φ_i = 0 (RET (4)).
2. An jeder Stelle von Y und für jedes n: Σ_i a_i²·p(ξ_i^[n]) = 0 und Σ_i a_i²·q_raw(ξ_i^[n]) = 0 (RET (5)).
3. Auf Y gilt für g mit Komponenten in E₀, Eingaben ζ_i und j(g) ∈ J³₀: u_B(j(g)) = Σ_i a_i²·p(ζ_i).

**Beweis.** 1: f_i ∈ E₀ und die Komponentengleichung aus 26e geben f_i = q_raw ξ_i − z·p ξ_i = −(A₀ + zB₀)φ_i. Einsetzen in die Diagonalgleichung Σ a_i²f_i = 0 und Multiplikation mit A₀(z), mit a_iA₀(z) = A_i(z): Σ A_i(z)²φ_i = 0. 3: Auf Y ist Θ = 0 (c_i = 0 und Θ(j) = c₁j₁ + c₂j₂, G6), und mit den Liftgleichungen auf Y ist π(a_i g_i) = a_i·π(g_i) = a_i·p(ζ_i), also u_B(j(g)) = Σ a_i·π(a_ig_i) = Σ a_i²·p(ζ_i). 2: Für n = 0 ist die erste Gleichung u_B(j(f))|_Y = 0 nach 3, die zweite folgt aus der Diagonalgleichung Σ a_i²·q_z ξ_i = 0 mit q_raw = q_z + z·p. Auf Y ist a_i = λ_i konstant (26d), also bleiben beide Gleichungen unter der Hasse-Ableitung jeder Ordnung erhalten (26b). □

**Lean.** `D0`, `mem_D0`, `mem_E0V_of_mem_E0`, `input_of_mem_E0V`, `D0_omega_eq`, `theta_zero_on_Y`, `brentU_jDiag_Y`, `hasse_const_comb`, `D0_Y_eqs` [KE].

**26h. Wortlaut (der erste Lift, RET (6), (7)).** Sei 2 = 0. Ist f ∈ 𝒟₀ mit Eingaben ξ_i, so gibt es g ∈ 𝒟₀ mit g_i = q_z(ξ_i^[1]) für i = 0, 1, 2. Dieses g heißt f^♯.

**Beweis.** Nach 26f liegt q_z(ξ_i^[1]) in E₀; das sind die g_i. Bedingungen von 𝒟′ für g:
1. *Diagonalgleichung auf Ω.* Hasse-Ableitung erster Ordnung von 26g.1: Bei 2 = 0 ist (x²·y)^[1] = x²·y^[1], also Σ A_i(z)²·φ_i^[1] = 0. Mit φ_i^[1] = F_Ω(ξ_i^[1]) (26b) und g_i = −A₀(z)·F_Ω(ξ_i^[1]) (Komponentengleichung aus 26e, angewandt auf jedes einzelne g_i = q_z(ξ_i^[1]) ∈ E₀; g ∈ 𝒟₀ wird dafür nicht gebraucht) folgt Σ a_i²g_i = 0 an jeder Stelle von Ω.
2. *Diagonalgleichung auf Y.* 26g.2 mit n = 1 und q_z = q_raw − z·p.
3. *j(g) ∈ J³₀.* g₀ ∈ H ⊆ J, a_ig_i ∈ J (W11), und die Syzygie ist die Diagonalgleichung.
4. *Erste Fehler.* u₁(g₁) = 0 und u₂(g₂) = 0, weil g_i ∈ E₀.
5. *u_B(j(g)) = 0.* Auf Y ist u_B(j(g)) = Σ a_i²·p(ξ_i^[1]) = 0 nach 26g.3 und 26g.2. 25b. □

**Lean.** `sharp_mem_D0` [KE]; dabei `hasse_one_sq_mul`, `hasse_one_eq`, `hasse_zero_eq`, und für Punkt 1 `input_of_mem_E0V` mit `hasse_mem_E0V`.

**26i. Wortlaut (der zweite Lift, RET (8)).** Sei 2 = 0 und f ∈ 𝒟₀ mit Eingaben ξ_i. Dann ist w(f) = Σ_i a_i²·q_z(ξ_i^[2]), und w(f) liegt in 𝒬₀ = E₀ + a₁²E₀ + a₂²E₀.

**Beweis.** Nach 26e gibt es zu jedem ξ_i ein Liftsystem η^(i) mit η^(i)₀ = ξ_i. Die Koordinaten von j(f) sind ζ = (ξ₀, η^(1)₁, η^(2)₂), denn q_z(η^(i)_i) = a_i·q_z ξ_i = a_if_i. Nach 26f gilt auch a_i·q_z(ξ_i^[n]) = q_z((η^(i)_i)^[n]) für jedes n. Wende V23 an mit D₁ = erste Hasse-Ableitung und D₂ = zweite Hasse-Ableitung; es gilt z^[1] = 1, z^[2] = 0 und die Leibnizregel zweiter Ordnung. Wegen u_B(j(f)) = 0 ist w(f) = Σ a_i·q_z(ζ_i^[2]) − u_B(j′) mit j′_i = q_z(ζ_i^[1]). Es ist j′ = j(f^♯), also u_B(j′) = 0 nach 26h. Mit a₀ = 1 und a_i·q_z((η^(i)_i)^[2]) = a_i²·q_z(ξ_i^[2]) folgt die Formel. Jedes q_z(ξ_i^[2]) liegt in E₀ (26f). □

**Lean.** `w_formula`, `w_mem_Q0V`, `Q0V` [KE]; dabei `second_hasse_relation`, `hasse_one_z`, `hasse_two_z`, `hasse_two_mul_eq` und die privaten Kopien `shiftRatFunc_algebraMap'`, `shiftRatFunc_z'`, `constantCoeff_shiftRatFunc'`, `hasse_zero'`, `hasse_two_mul'` (Abschnitt 5, Punkt 14).

### Schritt 27: Die ∇-Stabilität

Sei 2 = 0 und f ∈ 𝒟₀ mit Eingaben ξ_i, φ_i = F_Ω(ξ_i).

**27a. Wortlaut (RET vor H1).** An jeder Stelle von Ω gilt A₀(z)·w(f) = Σ_i B_i²·φ_i.

**Beweis.** Zweite Hasse-Ableitung von 26g.1: Bei 2 = 0 ist (x²·y)^[2] = x²·y^[2] + (x^[1])²·y, und A_i(z)^[1] = B_i. Also Σ A_i(z)²·φ_i^[2] + Σ B_i²·φ_i = 0 (RET (6), zweite Gleichung). Nach 26i und der Komponentengleichung aus 26e für die einzelnen Elemente q_z(ξ_i^[2]) ∈ E₀ (26f) ist A₀(z)·w(f) = A₀(z)·Σ a_i²·q_z(ξ_i^[2]) = −Σ A_i(z)²·F_Ω(ξ_i^[2]) = −Σ A_i(z)²·φ_i^[2] = Σ B_i²·φ_i. □

**Lean.** `D_mul_w_omega` [KE]; dabei `hasse_two_sq_mul`, `hasse_one_shear`, `Bcoeff_sq`, `input_of_mem_E0V` mit `hasse_mem_E0V`.

**27b. Wortlaut (∇w(f) = w(f^♯)).** Ist g = f^♯ wie in 26h, so gilt an jeder Stelle t

  w(f)^[1](t) + b₀(t)·w(f)(t) = w(g)(t).

**Beweis.** Auf Ω: Hasse-Ableitung erster Ordnung von 27a. B_i ist konstant und φ_i^[1] = F_Ω(ξ_i^[1]), also (A₀(z)·w(f))^[1] = Σ B_i²·F_Ω(ξ_i^[1]) = A₀(z)·w(g) nach 27a für g. Links ist (A₀(z)·w(f))^[1] = B₀·w(f) + A₀(z)·w(f)^[1]. Teilen durch A₀(z) ≠ 0 mit b₀ = B₀/A₀(z). Auf Y sind beide Seiten null: w(f)|_Y = Σ a_i²·q_z(ξ_i^[2])|_Y = 0 nach 26i und 26g.2 mit n = 2, ebenso für g. □

Das ist die Stabilität H1 punktweise: ∇ bildet w(f) auf w(f^♯) ∈ ℳ ab. Eine Aussage über Unterräume steht in Lean nicht; gebraucht wird nur diese punktweise Fassung (Schritt 28d).

**Lean.** `nabla_w` [KE].

### Schritt 28: Der Quotientenschritt KJ und H2

**28a. Wortlaut (Br).** Für j ∈ J und i = 0, 1, 2 gilt b_i·j − a_i·π(j) ∈ K′ und c_i·j − a_i·κ_J(j) = b_i·j − a_i·π(j).

**Beweis.** W12 für die erste Aussage. Die Gleichung: c_ij − a_iκ_J(j) = (b_i − a_ib₀)j − a_iπ(j) + a_ib₀j. □

**Lean.** `kappaJ`, `kappaJ_apply`, `b_mul_sub_a_mul_piJ_mem_Kprime`, `c_mul_sub_a_mul_kappa_mem_Kprime` [QK].

**28b. Wortlaut (KJ, RET §2.2).** Für ein Verfahren M mit (SC) über einem beliebigen Körper: Ist h ∈ J mit h ∈ H und κ_J(h) ∈ J, so ist h = 0.

**Beweis.** a₁κ_J(h) ∈ K′, weil κ_J(h) ∈ J (W12). Mit 28a ist c₁h = (c₁h − a₁κ_J(h)) + a₁κ_J(h) ∈ K′. W10 mit (h₁, h₂) = (h, 0) gibt h = 0. Es wird keine Annahme an die Charakteristik gebraucht. □

**Lean.** `kj`, `KJ`, `kj_holds` [QK]; dabei `c_comb_Kprime`.

**28c. Wortlaut (RET (9)).** Unter `Moves alg M`: Für x = q_z η ∈ J gilt an jeder Stelle x^[1] + b₀x = q_z(η^[1]) − κ_J(x); bei 2 = 0 also x^[1] + b₀x = q_z(η^[1]) + κ_J(x).

**Beweis.** x = q_raw η − z·p(η) (26b), also x^[1] = q_raw(η^[1]) − z·p(η^[1]) − p(η) = q_z(η^[1]) − π(x) (Leibnizregel für z·p(η), z^[1] = 1, V25). Dann x^[1] + b₀x = q_z(η^[1]) − (π(x) − b₀x). Bei 2 = 0 ist −κ_J(x) = κ_J(x). □

**Lean.** `hasse_one_z_mul`, `hasse_one_add_b0_eq`, `hasse_one_add_b0_eq_char2`, `exists_Q_eq`, `exists_inputs` [QK].

**28d. Wortlaut ((B4)).** Sei 2 = 0, f ∈ 𝒟₀ mit Eingaben ξ_i, g = f^♯ und w(f) ∈ J. Dann liegt κ_J(w(f)) − w(g) in J.

**Beweis.** Schreibe w(f) = q_z η. An jeder Stelle ist nach 28c w(f)^[1] + b₀w(f) = q_z(η^[1]) + κ_J(w(f)), nach 27b gleich w(g). Also κ_J(w(f)) − w(g) = −q_z(η^[1]), und das liegt in J (V25). □

**Lean.** `kappa_w_sub_w_sharp_mem_J` [QK].

**28e. Wortlaut.** Sei 2 = 0. w ist auf 𝒟₀ linear; ℳ = w(𝒟₀) liegt in 𝒬₀. Die Abbildung T_κ : ℳ ∩ H → V/J, h ↦ [κ_J(h)], ist linear und injektiv, und ihr Bild liegt im Bild von ℳ in V/J. Daher ist r_H ≤ dim((ℳ + J)/J).

**Beweis.** w = w_B ∘ j ist linear. ℳ ⊆ 𝒬₀ nach 26i. T_κ ist linear als Zusammensetzung von κ_J und der Quotientenabbildung (ℳ ∩ H ⊆ H ⊆ J). Injektiv: [κ_J(h)] = 0 heißt κ_J(h) ∈ J, also h = 0 nach 28b. Bild: Zu h ∈ ℳ ∩ H wähle f ∈ 𝒟₀ mit w(f) = h, Eingaben ξ_i (V25) und g = f^♯ (26h). Nach 28d ist [κ_J(h)] = [w(g)], und w(g) ∈ ℳ. □

**Lean.** `jDiag_mem_J30_of_mem_D0`, `jDiagD0`, `wD0`, `wD0_apply`, `Mw`, `Mw_le_Q0V`, `Mw_inf_H_le_J`, `T`, `T_apply`, `T_injective`, `range_T_le`, `rH_le_map_mkQ` [QK].

**28f. Wortlaut (RET (12)).** Unter `Moves alg M`: Das Bild von 𝒬₀ in V/J hat Dimension ≤ 2α.

**Beweis.** E₀ ⊆ H ⊆ J fällt im Quotienten weg. Für i = 1, 2 hat die Abbildung E₀ → V/J, f ↦ [a_i²f], den Unterraum E₀ ∩ W im Kern: Für f ∈ W ist a_if ∈ H, also a_i²f ∈ J (W11). Ihr Bild hat daher Dimension ≤ N₀ − dim(E₀ ∩ W) = α. Das Bild von 𝒬₀ ist die Summe der drei Bilder. Keine Annahme an die Charakteristik. □

**Lean.** `alphaE`, `E0V_le_J`, `a_sq_mul_mem_J`, `finrank_map_a_sq_le`, `ret12` [QK].

**28g. Wortlaut (H2).** Bei 2 = 0: r_H ≤ 2α.

**Beweis.** 28e mit KJ aus 28b: r_H ≤ dim((ℳ + J)/J). Wegen ℳ ⊆ 𝒬₀ ist das ≤ dim((𝒬₀ + J)/J) ≤ 2α nach 28f. □

**Lean.** `H2`, `H2_of_moves` [QK].

### Schritt 29: Quadratische Rückkehr und RET0

Sei 2 = 0. Es wird nur der Index i = 1 benutzt.

**29a. Wortlaut (Kosten v und q_Y).** Für jeden Unterraum P ⊆ W:
1. dim P ≤ dim{x ∈ P : a₁x ∈ W} + v.
2. Für x ∈ W liegt j_ret(x) = (a₁²x, a₁x, 0) in J³₀, und x ↦ u_B(j_ret(x))|_Y ist linear auf W. Es gilt dim P ≤ dim{x ∈ P : u_B(j_ret(x))|_Y = 0} + q_Y.

Hier steht j_ret und nicht j(τ(x)): j ist nur auf H³ erklärt, und für x ∈ W ist a₁²x ∈ J gezeigt, nicht a₁²x ∈ H. Gleich j(τ(x)) ist j_ret(x) erst, wenn a₁²x ∈ H (29f, dort a₁²x ∈ E₀).

**Beweis.** 1: x ↦ [a₁x] ∈ H/W ist auf P definiert (a₁x ∈ H für x ∈ W) und hat den Kern {x ∈ P : a₁x ∈ W}; dim(H/W) = n − s = v. 2: a₁²x ∈ J (wie in 28f), a₁x ∈ J (W11), 0 ∈ J, und die Syzygie ist a₁²x + a₁·a₁x = 2a₁²x = 0. Die Abbildung faktorisiert über W → J³₀ und u_B|_Y; ihr Bild hat Dimension ≤ q_Y. Rang-Nullität. □

**Lean.** `retW`, `cost_v_nat`, `cost_v`, `jRet`, `jRet_mem_J30`, `retJ`, `retY`, `retKer`, `mem_retKer`, `cost_qY` [QR].

**29b. Wortlaut (RET (15)).** dim 𝒬₀ + dim 𝒟₀ ≤ 3N₀.

**Beweis.** Die Diagonalauswertung E₀³ → V, (f_i) ↦ Σ a_i²f_i, hat 𝒬₀ in ihrem Bild, und 𝒟₀ bettet über die Komponenten injektiv in ihren Kern ein. Rang-Nullität auf E₀³ mit dim E₀³ = 3N₀. □

**Lean.** `diagEvalE0`, `diagEvalE0_apply`, `Q0V_le_range_diagEvalE0`, `D0toE0`, `ret15` [QR].

**29c. Wortlaut (RET (16)).** dim(𝒬₀ ∩ H) + r_w ≤ dim 𝒬₀ + r_H, und E₀ ⊆ 𝒬₀ ∩ H.

**Beweis.** Grassmann für 𝒬₀ ∩ H und ℳ; beide liegen in 𝒬₀ (26i), und ihr Schnitt ist ℳ ∩ H. E₀ ⊆ 𝒬₀ nach Definition und E₀ ⊆ H. □

**Lean.** `E0V_le_H`, `V0_le_H`, `E0V_le_Q0V`, `ret16`, `E0V_le_Q0V_inf_H` [QR].

**29d. Wortlaut (RET (17)).** In ℤ: dim 𝒟₀ − N₀ − α − v + r_w − r_H ≤ dim M₁.

**Beweis.** Die Abbildung F₁ → (𝒬₀ ∩ H)/E₀, f ↦ [a₁²f], ist definiert: a₁f ∈ W gibt a₁²f ∈ H, und a₁²f ∈ a₁²E₀ ⊆ 𝒬₀. Ihr Kern ist M₁. Also dim F₁ + N₀ ≤ dim M₁ + dim(𝒬₀ ∩ H). Nach 29a.1 mit P = E₀ ∩ W ist dim(E₀ ∩ W) ≤ dim F₁ + v, und dim(E₀ ∩ W) = N₀ − α. Mit 29b und 29c: dim M₁ ≥ dim F₁ + N₀ − dim(𝒬₀ ∩ H) ≥ (N₀ − α − v) + N₀ − (3N₀ − dim 𝒟₀ + r_H − r_w). □

**Lean.** `a_mul_mem_H_of_mem_V0`, `alphaE_add`, `Fret`, `Mret`, `Fret_le_V0`, `Mret_le_V0`, `ret17_rank`, `Fret_cost`, `ret17` [QR].

**29e. Wortlaut (RET (3) für 𝒟₀).** Für f ∈ 𝒟₀ gilt w(f) = Σ_i b_i²f_i auf Ω und w(f) = 0 auf Y.

**Beweis.** Auf Ω: 27a, f_i = −A₀(z)φ_i (26g.1) und b_iA₀(z) = B_i geben Σ b_i²f_i = −Σ B_i²φ_i/A₀(z) = −w(f) = w(f) bei 2 = 0. Auf Y: wie in 27b. □

**Lean.** `w_omega`, `w_Y` [QR].

**29f. Wortlaut (Rückkehr, RET (18)).** Seien g, h ∈ E₀ mit g = a₁²h, h ∈ W und u_B(j_ret(h))|_Y = 0. Dann liegt τ(h) = (g, h, 0) in 𝒟₀, und w(τ(h)) = c₁²h. Für h ∈ H folgt aus c₁²h = 0, dass h = 0. Daher dim M₁⁰ ≤ r_w, und dim M₁ ≤ dim M₁⁰ + q_Y.

**Beweis.** Die Komponenten liegen in E₀ ⊆ H, also τ(h) = (g, h, 0) ∈ H³. Die Diagonalgleichung ist g + a₁²h = 2a₁²h = 0. u₁(h) = 0, u₂(0) = 0. Wegen g = a₁²h ist j(τ(h)) = (g, a₁h, 0) = j_ret(h) (`jDiag_retTriple`), und j_ret(h) ∈ J³₀ nach 29a.2, da h ∈ W; sein u_B verschwindet auf Y nach Voraussetzung, also überall nach 25b; τ(h) ∈ 𝒟′ ∩ E₀³ = 𝒟₀. Nach 29e ist auf Ω w(τ(h)) = b₀²a₁²h + b₁²h = (b₁ − a₁b₀)²h = c₁²h, denn das gemischte Glied 2a₁b₀b₁h ist null; auf Y sind beide Seiten null (c₁ = 0 dort). Injektivität: an jeder Stelle gibt c₁(t)²h(t) = 0 auch c₁(t)h(t) = 0; dann W10. Für f ∈ M₁⁰ ist g = a₁²f ∈ E₀ und u_B(j_ret(f))|_Y = 0, also c₁²f = w(τ(f)) ∈ ℳ; f ↦ c₁²f ist injektiv auf M₁⁰. Die zweite Ungleichung ist 29a.2 mit P = M₁. □

**Lean.** `retTriple`, `jDiag_retTriple`, `ret_mem_D0`, `w_ret`, `c_sq_mul_eq_zero`, `Mret0`, `Mret0_cost`, `ret18` [QR]; dabei `c_mul_eq_zero`.

**29g. Wortlaut (RET (19), RET0).** In ℤ:

  dim 𝒟₀ ≤ N₀ + α + v + q_Y + r_H,
  dim 𝒟₀ ≤ N₀ + 3α + v + q_Y,
  α ≤ v,
  dim 𝒟₀ ≤ N₀ + 4v + q_Y.

**Beweis.** 29d, 29f: dim 𝒟₀ − N₀ − α − v + r_w − r_H ≤ dim M₁ ≤ dim M₁⁰ + q_Y ≤ r_w + q_Y; r_w hebt sich weg. Mit H2 (28g) folgt die zweite Zeile. α ≤ v: Grassmann gibt N₀ + s = dim(E₀ + W) + dim(E₀ ∩ W) ≤ n + dim(E₀ ∩ W), also α = N₀ − dim(E₀ ∩ W) ≤ n − s. Die letzte Zeile folgt. □

**Lean.** `ret19`, `ret0`, `alphaE_le_v`, `ret0_v` [QR].

### Schritt 30: Die Zeilen (20) für 𝒟′ und (21)

Ohne Annahme an die Charakteristik.

**30a. Wortlaut (Zählungen).** N₀ + a_* = N, N + B = n, dim(A₁₂ ∩ (0 × V)) + r₁ = a_* und dim(A₁₂ ∩ (V × 0)) + r₂ = a_*.

**Beweis.** Rang-Nullität für f ↦ (u₁f, u₂f) auf E; ihr Kern ist E₀, ihr Bild A₁₂. Rang-Nullität für ψ auf H. Rang-Nullität für die erste und die zweite Projektion auf A₁₂; ihre Bilder sind u₁(E) und u₂(E). □

**Lean.** `pairH`, `pairSpace`, `aStar`, `HE_inf_ker_pairH`, `rE_eq_finrank_map`, `finrank_E0V_add_aStar`, `finrank_HE_add_bE_n`, `finrank_pairSpace_fst`, `finrank_pairSpace_snd` [63F].

**30b. Wortlaut ((20) für 𝒟′).** dim 𝒟′ + r₁ + r₂ ≤ dim 𝒟₀ + 3a_*.

**Beweis.** Drei Rang-Nullitäts-Schritte auf 𝒟′ ⊆ H³ mit den Abbildungen f ↦ (u₁f_i, u₂f_i) für i = 0, 1, 2:
1. Komponente 0: Das Bild liegt in A₁₂, weil f₀ ∈ E. Kosten ≤ a_*.
2. Komponente 1: 𝒟′ verlangt u₁(f₁) = 0. Das Bild liegt in A₁₂ ∩ (0 × V). Kosten ≤ a_* − r₁ (30a).
3. Komponente 2: entsprechend mit u₂(f₂) = 0, Kosten ≤ a_* − r₂.
4. Im verbleibenden Kern liegt jede Komponente in E und im Kern von (u₁, u₂), also in E₀; der Kern liegt in 𝒟₀.

Also dim 𝒟′ ≤ dim 𝒟₀ + 3a_* − r₁ − r₂. □

**Lean.** `pairComp`, `comp_mem_HE`, `ret20` [63F].

**30c. Wortlaut ((21)).** Für t ∈ F mit t ≠ 0 und R = R((1, t)) gilt a_* + dim EE ≤ R + r₁ + r₂.

**Beweis.** Sei L_t(x, y) = x + t·y auf A₁₂. Das Bild liegt in u_{(1,t)}(E) (W9), hat also Dimension ≤ R. Auf dem Kern von L_t ist (x, y) ↦ y injektiv: y = 0 gibt x = −t·y = 0. Sein Bild liegt in u₁(E) ∩ u₂(E): y = u₂f ∈ u₂(E), und y = −t⁻¹·x mit x = u₁f ∈ u₁(E). Grassmann: dim(u₁(E) ∩ u₂(E)) = r₁ + r₂ − dim EE, denn EE = u₁(E) + u₂(E). Rang-Nullität für L_t: a_* ≤ R + r₁ + r₂ − dim EE. □

**Lean.** `ret21` [63F]; dabei `uOnHE_pencil`.

### Schritt 31: Die Rückkehrzeile RET-v

**Wortlaut.** Sei 2 = 0 in F, t ∈ F mit t ≠ 0 und (1, t) gut, R = R((1, t)), ν = ν((1, t)). Dann gilt in ℤ

  dim 𝒟′ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν.

**Beweis.** Mit N = n − B und N₀ = N − a_* (30a):

  dim 𝒟′ ≤ dim 𝒟₀ + 3a_* − r₁ − r₂            (30b)
       ≤ N₀ + 4v + q_Y + 3a_* − r₁ − r₂      (29g)
       = N + 4v + q_Y + 2a_* − r₁ − r₂
       ≤ N + 4v + q_Y + 2R + r₁ + r₂ − 2·dim EE   (30c, zweimal)
       ≤ N + 4v + q_Y + 4R − 2·dim EE        (r₁, r₂ ≤ R nach (ii) der guten Richtung)
       ≤ N + 4v + q_Y + 4R − 2·dim EE + 2ν   (ν ≥ 0). □

Die Kette ist für diese Datei in ganzzahliger Arithmetik nachgerechnet (Anhang A). Der Summand 2ν wird nicht gebraucht; er steht in der Aussage, damit sie die Voraussetzung von 25e ist.

**Lean.** `ret_v` [63F].

### Schritt 32: Zusammenführung beider Fälle

**32a. Wortlaut.** Unter `Moves alg M` und (SC) für M und mit 2 = 0 in k gilt 63·m ≤ 13·r.

**Beweis.** 2 = 0 gilt auch in F. F ist unendlich (G14). Schritt 22 mit dem Körper F selbst gibt t ∈ F, t ≠ 0, mit (1, t) gut. 25e mit RET-v aus Schritt 31. □

**Lean.** `slope_63_13_moving_two` [63F].

**32b. Wortlaut.** Unter `Moves alg M` und (SC) für M gilt 63·m ≤ 13·r, ohne Annahme an die Charakteristik.

**Beweis.** Ist 2 = 0 in k: 32a. Sonst: 24c. □

**Lean.** `slope_63_13_moving` [63F].

### Schritt 33: Länge jedes Verfahrens und Rangbrücke

**33a. Wortlaut.** Jedes Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K erfüllt 63·m ≤ 13·r.

**Beweis.** Wie Schritt 12a der Kette aus Stufe 13 und Schritt 21a in `lean/prosa/s14_steigung_weg.md`: Hebe alg nach K(w) (G13), streiche die Summanden mit α_t = 0 (G15) und erhalte Länge r′ ≤ r, wende G16 an (K(w) ist unendlich, G14) und erhalte ein Verfahren der Länge r′ mit (SC). V1 gibt M über K(w)(z) mit (SC) und `Moves`. 32b mit k = K(w) gibt 63m ≤ 13r′ ≤ 13r. □

**Lean.** `YangBounds.slope_63_13_algorithm_length` [63F].

**33b. Wortlaut.** 63·m ≤ 13·R_K(⟨3,2,m⟩) mit dem Rangbegriff des Hauptbaums.

**Beweis.** G17 gibt ein Verfahren der Länge R_K(⟨3,2,m⟩); 33a. □

**Lean.** `YangBounds.lower_bound_slope_63_13` [63F].

**33c. Endsatz.** Nach G18 stimmen die Rangbegriffe der Aussagen-Datei und des Hauptbaums überein; 33b. □

**Lean.** `MatMulRank.rank_three_two_slope_63_13` in `MR/SolutionBundle6313.lean`; Aussage in `MR/ChallengeBundle6313.lean`. Beide Dateien sind auf `stufe15` bei `3b39139` (nach dem Merge von PR 735) gelesen. Der Beweis in der Lösungsdatei ist
```lean
theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_63_13 K m
```
also genau der Schritt „G18, dann 33b“: `MatMulRank.tensorRank_eq_yangBounds` (`MR/Solution.lean`, G18) ersetzt den Rang der Aussagen-Datei durch `YangBounds.tensorRank`, und `YangBounds.lower_bound_slope_63_13` ([63F], 33b) schließt. Die Aussage in der Lösungsdatei hat denselben Wortlaut wie in `MR/ChallengeBundle6313.lean` und wie in Abschnitt 0. Die Lösungsdatei importiert `MatMulRank.Definitions`, `MatMulRank.Solution`, `MatMulRank.YangPlusOneBundle` und `YangBounds.SlopeSixtyThreeFinal`. Der zweite Satz der Datei, `MatMulRank.rank_three_two_yang_plus_one` (über `MatMulRank.yang_plus_one_from_twelve`, `MR/YangPlusOneBundle.lean`), liegt nicht auf diesem Weg. Ob die Aussage und die Definitionen, auf denen sie steht, mit `MR/ChallengeBundle6313.lean` übereinstimmen, prüft der Comparator (`lean/comparatorBundle6313.json`), nicht diese Datei.

Die beiden `example` am Ende von [63F] wenden `lower_bound_slope_63_13` auf `ZMod 2` und `ZMod 3` an. Sie liegen nicht auf dem Weg.

---

## 4. Deklarationen der sechs Dateien und ihr Anteil am Weg

### 4.1 Benutzt und nicht benutzt

Aus dem Lean-Text mit einer Textsuche über die Namen gelesen, ausgehend von `YangBounds.lower_bound_slope_63_13`; nicht von Lean erzeugt. Maßgeblich ist die Abhängigkeitsliste des Schlusslaufs.

| Datei | Auf dem Weg benutzt | Nicht auf dem Weg |
|---|---|---|
| [63] | `uOnH_pencil'`, `uOnHE_pencil'`, `second_rank_polynomial'`, `finite_bad_second'`, `finite_bad_pencil'`, `pencilRanks'`, `choose_pencils'`, `finite_bad_coset'`, `exists_good_direction'`, `two_ne_zero_ratFunc`, `bE_le_n`, `weighted_Z63`, `slope_63_13_moving_ne_two` | `YangBounds.slope_63_13_algorithm_length_ne_two`, `YangBounds.lower_bound_slope_63_13_ne_two` |
| [63-2] | `jDiag`, `jDiag_add`, `jDiag_smul`, `DEprime`, `mem_DEprime`, `DEprime_le_DE`, `brentU_jDiag_eq_zero`, `triangle_witness'`, `quadratic_budget_two`, `weighted_Z63_two` | – |
| [KE] | alle übrigen 73 Deklarationen der Datei, darunter die in Schritt 26 und 27 genannten | `hasse_comm_of_toMatrix'` |
| [QK] | `kappaJ`, `kappaJ_apply`, `b_mul_sub_a_mul_piJ_mem_Kprime`, `c_mul_sub_a_mul_kappa_mem_Kprime`, `kj`, `KJ`, `kj_holds`, `hasse_one_z_mul`, `hasse_one_add_b0_eq`, `hasse_one_add_b0_eq_char2`, `exists_Q_eq`, `exists_inputs`, `kappa_w_sub_w_sharp_mem_J`, `jDiag_mem_J30_of_mem_D0`, `jDiagD0`, `wD0`, `Mw`, `wD0_apply`, `Mw_le_Q0V`, `Mw_inf_H_le_J`, `T`, `T_apply`, `T_injective`, `range_T_le`, `rH_le_map_mkQ`, `alphaE`, `E0V_le_J`, `a_sq_mul_mem_J`, `finrank_map_a_sq_le`, `ret12`, `H2`, `H2_of_moves` | `finrank_map_mkQ_add`, `ret11`, `ret11_of_moves` |
| [QR] | alle übrigen 43 Deklarationen, darunter die in Schritt 29 genannten | `retY_apply`, `retKer_le` |
| [63F] | alle 18 Deklarationen | – |

Die Textsuche zählt einen Namen als benutzt, wenn er im Text einer erreichten Deklaration vorkommt. Kurze Namen wie `T`, `KJ` oder `hv` können dabei auch über Kommentare oder Teilwörter erfasst sein; die Liste kann deshalb zu viele Deklarationen als benutzt führen, nicht zu wenige.

### 4.2 Was sonst in den Dateien steht

Jede der sechs Dateien endet mit Zeilen `#print axioms`. [63F] enthält zwei `example` über `ZMod 2` und `ZMod 3`. Die Dateien enthalten kein `sorry`, kein `axiom` und kein `native_decide`; das ist hier nur aus dem Text gelesen, maßgeblich ist der Axiom-Bericht des Baus.

### 4.3 Sätze mit Annahme an die Charakteristik

Aus dem Lean-Text gelesen. Diese Sätze gelten nur unter ihrer Voraussetzung. Auf dem Weg werden sie nur im jeweiligen Zweig des Beweises von `slope_63_13_moving` benutzt.

| Voraussetzung | Sätze |
|---|---|
| `(2 : k) ≠ 0` bzw. `(2 : K) ≠ 0` | `two_ne_zero_ratFunc`, `slope_63_13_moving_ne_two`, `YangBounds.slope_63_13_algorithm_length_ne_two`, `YangBounds.lower_bound_slope_63_13_ne_two` [63]; aus dem Hauptbaum `quadratic_dimension_budget` |
| `(2 : F) = 0` bzw. `(2 : k) = 0` | `brentU_jDiag_eq_zero`, `triangle_witness'`, `quadratic_budget_two`, `weighted_Z63_two` [63-2]; `hasse_one_sq_mul`, `sharp_mem_D0`, `hasse_two_sq_mul`, `w_formula`, `w_mem_Q0V`, `D_mul_w_omega`, `nabla_w` [KE]; `hasse_one_add_b0_eq_char2`, `kappa_w_sub_w_sharp_mem_J`, `Mw_le_Q0V`, `range_T_le`, `rH_le_map_mkQ`, `ret11`, `H2`, `ret11_of_moves`, `H2_of_moves` [QK]; `jRet_mem_J30`, `retJ`, `retY`, `retKer` und die Sätze darüber, `cost_qY`, `ret16`, `ret17`, `w_omega`, `w_Y`, `ret_mem_D0`, `w_ret`, `Mret0`, `Mret0_cost`, `ret18`, `ret19`, `ret0`, `ret0_v` [QR]; `ret_v`, `slope_63_13_moving_two` [63F]; aus dem Hauptbaum `witness_kernel_diag`, `triangle_witness` |

Die Sätze `slope_63_13_moving`, `YangBounds.slope_63_13_algorithm_length` und `YangBounds.lower_bound_slope_63_13` haben keine solche Voraussetzung.

### 4.4 Aus dem Hauptbaum hinzu

Zu den in `lean/prosa/s13_steigung_weg.md`, Abschnitt 4, und `lean/prosa/s14_steigung_weg.md`, Abschnitt 4, genannten Deklarationen kommen auf diesem Weg die aus W1 bis W12 und V23 bis V25 hinzu, darunter `quadratic_target_bound`, `HP2`, `qY` (`YB/SlopeQuadratic.lean`), `quadratic_dimension_budget` (`YB/SlopeQuadraticBound.lean`), `ell`, `ell_eq`, `qY_le_ell`, `K2E`, `triangle_coupling`, `brentU_eq_ext`, `finrank_inf_ker_add` (`YB/SlopeSixteen.lean`), `six_E_le`, `DE`, `diagEval`, `witness_kernel_diag`, `rowErr`, `rowErrL`, `triJ`, `triJL`, `triJ_mem`, `diagPart`, `rowErr_mem_EE` (`YB/SlopeSixteenCharTwoClose.lean`), `uOnHE_pencil` (`YB/SlopeSixteenCharTwo.lean`), `hasse`, `hasseLinear`, `hasseDerivation`, `dotL` (`YB/SlopeHasse.lean`). Welche weiteren Deklarationen diese mitbringen, zeigt nur die Abhängigkeitsliste des Schlusslaufs.

---

## 5. Abweichungen zwischen Prosa und Lean

Maßgeblich ist Lean. Die Abweichungen ändern die Lean-Aussagen nicht. Die Punkte stehen sinngemäß in den Abschnitten „Wo die Lean-Fassung von der Prosa abweicht“ von `bericht-21.md` bis `bericht-24.md` und in `bericht-20.md`, Ziele 1 bis 4; einige sind für diese Datei aus dem Vergleich von Quelle und Lean-Text gelesen. RET steht für `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md`, OK für `erkundung/char2-allgemein/opus-kette-63-13.md`, BP für `erkundung/char2-allgemein/bauplan-rueckkehrkette.md`.

1. **R ist kein Maximum.** RET §1.1 nennt R den maximalen Richtungsrang auf E und wählt in (21) „nichtnullige Koeffizienten λ₁, λ₂ einer Richtung, deren Rang auf E höchstens R ist“. In Lean ist R = R(λ) für die eine gute Richtung λ = (1, t) des Beweises; die gute Richtung dominiert nur die beiden Koordinatenrichtungen ((ii) von V24). (21) ist nur für λ = (1, t) mit t ≠ 0 formuliert (`ret21`), mit Gleichheit rk(u_λ|_E) = R. Darum verlangt der Zweig 2 = 0 eine gute Richtung mit t ≠ 0 (Schritt 22, OK §1). Im Zweig 2 ≠ 0 ist t = 0 zugelassen.
2. **𝒟′ statt 𝒟.** RET (2) definiert 𝒟 mit u₁(f₁)|_Ω = u₂(f₂)|_Ω = 0. Lean definiert 𝒟 nicht. Es benutzt 𝒟′ mit den vollen ersten Fehlern u₁(f₁) = u₂(f₂) = 0 (OK §3.4, BP §3). Dadurch ist δ in LPQ und RET-v die Dimension von 𝒟′, nicht von 𝒟, und in (20) kosten die Komponenten 1 und 2 je a_* − r_i statt a_* − r_i^Ω. Die Größe r_i^Ω und die Zeile r_i − r_i^Ω ≤ ν kommen in Lean nicht vor. RET-v folgt ohne den Summanden 2ν; er steht nur in der Aussage, damit sie zur Voraussetzung von `weighted_Z63_two` passt. Die Aussage RET-v selbst steht in Lean wie in RET §0, mit N = n − B.
3. **𝒟₀.** RET §2.1 setzt 𝒟₀ = 𝒟 ∩ E₀³, Lean 𝒟₀ = 𝒟′ ∩ E₀³ (`D0`). Für Tripel mit Komponenten in E₀ verschwinden die vollen ersten Fehler ohnehin; beide Schnitte haben dieselben Elemente. Das steht nur in Prosa, weil 𝒟 in Lean nicht definiert ist.
4. **LPQ.** Die Quelle (OK, Bestandstabelle) schreibt 6(n − B) ≤ L + q_Y + 3e_Ω + δ_T. Lean hat 3·dim EE statt 3e_Ω; e_Ω und die Zeile e_Ω ≤ EE fallen weg (OK §4 (ii)). Bei 2 ≠ 0 ist δ = 0 (W2), bei 2 = 0 ist δ = dim 𝒟′ (25d).
5. **Zertifikat.** RET §4 gibt das Zertifikat 78x ≥ 18m + 5v + 150e + 60h* + 5a″_S + 5ℓ mit den Zeilen ℓ₀, q_Y ≤ ℓ₀ und d_Ω ≤ d. Lean definiert weder ℓ₀ noch d_Ω. Die drei Zeilen sind durch `qY_le_ell` mit `ell_eq` ersetzt (OK §4 (i)). Die Gewichte in Schritt 23 sind die aus `weighted_Z63`, mit gemeinsamem Faktor 160; sie entsprechen dem Dual mit Nenner 416 in OK, Anhang B, nach den Umformungen (i) und (ii) aus OK §4, nicht dem Dual mit Nenner 78 aus RET. Q19 ist eine Zeile (`bE_add_rE_le_nu`), nicht die drei Zeilen B + R ≤ ε + σ, ε ≤ g + 2d, ν + σ ≤ g + 2d. Lean gibt das Ergebnis 63m ≤ 13r, keine Aussage über ein lineares Programm oder einen Optimalwert.
6. **Ω-Teil von u_B.** RET §1.3 und §3.2 begründen u_B(j(f)) = 0 auf Ω mit π(f₀) = b₀f₀ und π(a_if_i) = b_if_i; OK §3.4 mit der Dreieckskopplung und j_∇ = 0 (`theta_grad_ker`). Lean benutzt in `brentU_jDiag_eq_zero` die Dreieckskopplung mit der Diagonalmatrix, für die j_∇ = 2·j(f) direkt null ist, und `theta_grad_ker` nicht. Dasselbe gilt in `sharp_mem_D0` und `ret_mem_D0`: Lean zeigt nur den Y-Teil und schließt mit 25b.
7. **Kein Raum G₀.** RET §2.1 beschreibt die fehlerfreien Eingaben als G₀ ⊗ F mit einem Raum G₀ über k. Lean bildet weder G₀ noch ein Tensorprodukt. An die Stelle tritt das Prädikat LiftSys mit Koeffizienten in k, und „alle Hasse-Ableitungen bleiben in G₀ ⊗ F“ ist `liftSys_hasse` und `hasse_mem_E0V` (BP §1). Eine Dimension über k kommt nicht vor.
8. **Vorzeichen und Charakteristik in 26.** RET schreibt bei 2 = 0 q_raw ξ = A₀F_Ω(ξ) und q_z ξ = D·F_Ω(ξ). Lean behält die Vorzeichen: q_raw ξ = −A₀φ, q_z ξ = −A₀(z)φ, q_raw ξ_i = −A_iφ. Bei 2 = 0 stimmt das mit der Prosa überein; `mem_E0V_iff` gilt über jedem Körper. F_Ω ist an jeder Stelle definiert, benutzt wird es nur auf Ω. Die Konstanz von a_i auf Y nimmt RET aus FE; Lean leitet sie aus c_i = 0 und A₀(z) ≠ 0 her (`aVec_eq_lamY`). Die Eindeutigkeit der Lifts wird nicht gebraucht; die Äquivalenz ist mit „es gibt Lifts“ formuliert.
9. **f^♯ und (8).** f^♯ ist eine Existenzaussage (`sharp_mem_D0`). Der Beweis zeigt die Bedingungen von 𝒟′ einzeln, nicht über die vollständige Beschreibung von 𝒟₀ durch (4) und (5) als Äquivalenz, wie RET §2.1 sie angibt. (8) folgt in Lean aus V23 (`second_hasse_relation`), nicht aus der zweiten Gleichung von (6) und aus (5). Die Annahme 2 = 0 geht in (8) nur über 26h ein. Die zweite Gleichung von (6) steht in 27a.
10. **∇ punktweise.** RET führt ∇h = D⁻¹(Dh)′ als additive Abbildung mit Leibnizregel und die Stabilität H1 als Aussage über Unterräume. Lean hat nur die punktweise Gleichung w(f)^[1] + b₀w(f) = w(f^♯) (`nabla_w`), mit der ersten Hasse-Ableitung als Ableitung. H1 als Aussage über Unterräume und die Linearität von ∇ auf einem Quotienten werden nicht gebraucht.
11. **KJ ohne ∇.** RET (10) benutzt ∇ als Abbildung ℳ ∩ H → ℳ/(ℳ ∩ J). Lean benutzt T_κ : h ↦ [κ_J(h)] nach V/J (BP §2); ∇ geht nur über 28d in die Bildinklusion ein. Das Urbild f zu h wird gewählt; eine lineare Abhängigkeit von h wird nicht gebraucht. ℳ ist das Bild der linearen Abbildung w auf 𝒟₀, nicht ein Spann. dim(ℳ/(ℳ ∩ J)) steht als Dimension des Bildes von ℳ in V/J. Der Schritt q_z(η^[1]) ∈ J, den BP §2 als offen führt, ist in 28d über V25 belegt. KJ gilt für jedes Verfahren mit (SC) über jedem Körper, ohne bewegten Rahmen. Lean benutzt nur i = 1 und c₁h + c₂·0 ∈ K′; die Prosa sagt c_ih ∈ K′ ∩ Z.
12. **(11) nicht auf dem Weg.** RET (11), r_H ≤ r_w − r_H, steht in Lean als `ret11` und `ret11_of_moves`, wird aber nicht benutzt. H2 folgt in Lean aus r_H ≤ dim((ℳ + J)/J), ℳ ⊆ 𝒬₀ und (12). (12) braucht weder 2 = 0 noch KJ.
13. **RET0.** Nur der Index i = 1 ist ausgeführt; RET §3.1 sagt selbst, ein Index genüge. (15) bis (17) stehen in additiver Form, (17) in ℤ; von (15) ist nur 𝒬₀ ⊆ Bild gezeigt. E₀³ ist als Tripel von Elementen von E₀ ⊆ V formuliert. Die Kosten v und q_Y gelten für jeden Unterraum P ⊆ W (`cost_v`, `cost_qY`). Das Rückkehrtripel wird als (g, h, 0) mit der Gleichung g = a₁²h übergeben. (3) steht nur für 𝒟₀ (`w_omega`, `w_Y`) und ist über die Eingaben hergeleitet; T-17′ wird dafür nicht benutzt. w(τ(f)) wird direkt als c₁²f gerechnet, nicht als (b₀²a₁² + b₁²)f. (18) läuft über das Bild von M₁⁰ unter f ↦ c₁²f, nicht über eine lineare Abbildung f ↦ τ(f). α ≤ v ist direkt aus Grassmann gezeigt, nicht über α ≤ N − t ≤ v. RET-v benutzt `ret0_v`, nicht `ret0`.
14. **Kopien privater Hilfssätze.** [63] kopiert acht private Hilfssätze aus `YB/SlopeQuadratic.lean` unter gestrichenem Namen als `private` (Schritt 22), [KE] fünf private Hilfssätze aus `YB/SlopeHasse.lean` (Schritt 26i). Die Beweise sind laut `bericht-20.md` und `bericht-21.md` bis auf die Namen unverändert; das ist hier nicht nachverglichen. Die Dateien des Hauptbaums bleiben unverändert.
15. **Zählungen.** (20) ist dim 𝒟′ + r₁ + r₂ ≤ dim 𝒟₀ + 3a_*, (21) ist a_* + dim EE ≤ R + r₁ + r₂, dazu N₀ + a_* = N und N + B = n. Keine Subtraktion in ℕ. a_* ist als dim A₁₂ definiert; RET definiert a_* = N − dim E₀ und A₁₂ ebenso wie Lean, die Gleichheit ist `finrank_E0V_add_aStar`. Von (22) braucht Lean nur die dritte Kappe, und die nur in der Fassung mit r_i statt r_i^Ω; die Kappe a_* ≤ r₁ + r₂ und die ersten beiden Alternativen kommen nicht vor.
16. **Gute Richtung über F.** Die gute Richtung kommt in beiden Zweigen aus dem Körper F = k(z) selbst, nicht aus einem Konstantenkörper (wie in `lean/prosa/s14_steigung_weg.md`, Abschnitt 5, Punkt 9).
17. **Was nicht auf dem Weg liegt.** Aus RET: §1.2 (K35a; nach OK §2 steckt `degree_one_independent` im Beweis von W7, und die Fassung über Erweiterungen kommt in Lean nicht vor), §1.3 außer der Definition von 𝒟, die Rangdrei-Aussage für ker w, §2.3 nach H2 (r_w ≤ 4α + 2v, die DK4- und DK5-Zeilen, H3), §2.4, die Kappe SQ, §4 außer den benutzten Zeilen, §5, §6. Aus OK: das lineare Programm, die Weglassprobe, DK3. Aus BP: der Zuschnitt der Pakete und die Rechnung in §5. Aus Lean: die Sätze in Abschnitt 4.1, rechte Spalte, und die beiden `example`.
18. **Namensgleichheiten.**
    - δ: hier der Parameter des Zertifikats; in `lean/prosa/s14_steigung_weg.md` die Abbildung G(u, w) = b₀u − w (`Gmap`). Die Quellen schreiben δ_T.
    - D: in den Quellen A₀(z); in `lean/prosa/s13_steigung_weg.md` der Paarraum; 𝒟, 𝒟′, 𝒟₀, D_E, D_S sind Unterräume.
    - ℓ: in `lean/prosa/s13_steigung_weg.md` dim K″ (`ℓ`); hier ℓ_Y = dim M_Y (`ell`); in OK und RET ℓ = dim M_Y und ℓ₀ eine andere Größe.
    - k: der Grundkörper des bewegten Rahmens; RET schreibt k = dim 𝒟₀, diese Datei schreibt dim 𝒟₀ aus.
    - n: die Zahl dim H; RET schreibt **n** für den Normalenvektor a × b, der hier nicht vorkommt.
    - N: dim E; in Lean steht dafür `finrank F (HE M)` oder `n M - bE M`.
    - T: in `lean/prosa/s13_steigung_weg.md` der Raum E ∩ V₀; hier T_x die Dreiecksmatrix und T_κ (`T`) die Abbildung nach V/J; Tᵀ die transponierte Matrix.
    - F: der Körper k(z); F_Ω die Eingabeabbildung; F₁ der Raum `Fret`; RET schreibt F(f) für das Rückkehrtripel, hier τ(f).
    - M: das Verfahren; ℳ der Raum w(𝒟₀); M₁, M₁⁰ Unterräume von W; M_Y der Raum aus W3.
    - q: dim P(K^Ω) (`qOm`); q_Y, q_raw, q_z sind andere Größen; 𝒬₀ ein Raum.
    - L: dim HP₂; L_t in 30c eine Abbildung.
    - R, r: R = R((1, t)) eine Zahl, r die Länge des Verfahrens, r₁, r₂, r_w, r_H Dimensionen.
    - H: der Raum `S8.f0N`; in den Lean-Dateien ist `H` lokal eine Abkürzung dafür.
    - a: a_i die α-Vektoren, a_* eine Zahl, a″_S eine Zahl.
    - Die Lean-Namen `ret11`, `ret12`, …, `ret21` zählen nach den Gleichungsnummern von RET, nicht nach den Schritten dieser Datei.

---

## 6. Quellen

- `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md`, §2 und §3; dazu §0 und §1.1 für Bezeichnungen und die Aussage RET-v, und §1.3 für die Definition (2) von 𝒟
- `erkundung/char2-allgemein/opus-kette-63-13.md`
- `erkundung/char2-allgemein/bauplan-rueckkehrkette.md`
- `erkundung/steigung-150-31/lean/paket-20/bericht-20.md`, Ziele 1 bis 4
- die Abschnitte „Wo die Lean-Fassung von der Prosa abweicht“ in `erkundung/steigung-150-31/lean/paket-21/bericht-21.md`, `paket-22/bericht-22.md`, `paket-23/bericht-23.md` und `paket-24/bericht-24.md`
- die sechs Lean-Dateien unter `erkundung/steigung-150-31/lean/paket-20` bis `paket-24` (Ziele unter `lean/YangBounds/` laut Kopf dieser Datei)
- `lean/prosa/s13_steigung_weg.md` und `lean/prosa/s14_steigung_weg.md` als Grundlage, und die dort und in Abschnitt 2.2 genannten Dateien des Hauptbaums, aus denen hier Namen und Wortlaut von Lean-Aussagen gelesen sind
- für Schritt 33c `lean/MatMulRank/SolutionBundle6313.lean` und `lean/MatMulRank/ChallengeBundle6313.lean` auf `stufe15` bei `3b39139`

Die Modulkommentare in [KE] und [QK] nennen weitere Prosa (`chatgpt-diagonalkern.md`, `chatgpt-gegenlesung-bauplan.md`). Sie gehören nicht zu den Quellen dieser Datei und sind nicht gelesen. Die Quellen unter `erkundung/` gelten in Stufe 15 nicht als gegeben.

---

## Anhang A. Nachrechnung der beiden linearen Identitäten

Das Programm prüft in ganzzahliger Arithmetik, dass die gewichtete Summe der Zeilen aus Schritt 23 gleich 160·(13r − 63m) ist und dass die Kette aus Schritt 31 mit den Gewichten 1, 2, 1, 1, 1, 1, 1, 2 (für 30b, 30c, 29g, N₀ + a_* = N, N + B = n, r₁ ≤ R, r₂ ≤ R, ν ≥ 0) genau RET-v ergibt. Aufruf mit `python3 -I`, ohne fremde Pakete; beide Reste sind leer. Das Programm liegt nicht im Repo; es ist hier vollständig wiedergegeben.

```python
from collections import defaultdict

def lin(*terms):
    out = defaultdict(int)
    for c, t in terms:
        if isinstance(t, str):
            out[t] += c
        else:
            for k, v in t.items():
                out[k] += c * v
    return out

def add(a, b, c=1):
    out = defaultdict(int, a)
    for k, v in b.items():
        out[k] += c * v
    return out

def rest(goal, rows):
    res = goal
    for c, lhs, rhs in rows:
        res = add(res, add(rhs, lhs, -1), -c)
    return {k: v for k, v in res.items() if v}

Z = lin()
x = lin((5, 'r'), (-24, 'm'))
Z63 = [
    (-160, x, lin((1, 'v'), (1, 'g'), (2, 'd'), (2, 'e'), (1, 'h'))),
    (-32, lin((5, 's')), lin((3, 'm'), (-8, x), (10, 'g'), (15, 'd'), (15, 'e'), (5, 'h'))),
    (120, lin((1, 'v')), lin((1, 'n'), (-1, 's'))),
    (60, lin((1, 'ell')), lin((1, 'g'), (1, 'd'), (1, 'q'), (-1, 'u'))),
    (60, lin((1, 'qY')), lin((1, 'ell'))),
    (35, lin((1, 'EE')), lin((2, 'R'))),
    (130, lin((1, 'B'), (1, 'R')), lin((2, 'g'), (4, 'd'), (-1, 'nu'))),
    (140, lin((1, 'q')), lin((1, 'g'), (1, 'd'))),
    (20, lin((1, 'uS'), (1, 'nu')), lin((1, 'd'), (1, 'q'))),
    (60, lin((1, 'dS')), lin((1, 'u'), (1, 'd'), (1, 'q'))),
    (40, lin((1, 'R')), lin((1, 'aS'))),
    (20, lin((2, 's'), (1, 'B'), (1, 'R'), (2, 'aS')), lin((3, 'dS'), (1, 'uS'), (3, 'nu'))),
    (30, lin((1, 'L')), lin((1, 'n'), (5, 'v'))),
    (30, lin((6, 'n'), (-6, 'B')), lin((1, 'L'), (1, 'qY'), (3, 'EE'), (1, 'delta'))),
    (30, lin((1, 'delta')),
     lin((1, 'n'), (-1, 'B'), (4, 'v'), (1, 'qY'), (4, 'R'), (-2, 'EE'), (2, 'nu'))),
    (5, Z, lin((1, 'EE'))), (20, Z, lin((1, 'g'))), (30, Z, lin((1, 'nu'))),
    (10, Z, lin((1, 'v'))), (800, Z, lin((1, 'e'))), (320, Z, lin((1, 'h'))),
]
print('Z63 rest:', rest(lin((160 * 13, 'r'), (-160 * 63, 'm')), Z63))

RETV = [
    (1, lin((1, 'Dp'), (1, 'r1'), (1, 'r2')), lin((1, 'k0'), (3, 'a'))),   # 30b
    (2, lin((1, 'a'), (1, 'EE')), lin((1, 'R'), (1, 'r1'), (1, 'r2'))),    # 30c
    (1, lin((1, 'k0')), lin((1, 'N0'), (4, 'v'), (1, 'qY'))),              # 29g
    (1, lin((1, 'N0'), (1, 'a')), lin((1, 'N'))),                          # 30a
    (1, lin((1, 'N'), (1, 'B')), lin((1, 'n'))),                           # 30a
    (1, lin((1, 'r1')), lin((1, 'R'))), (1, lin((1, 'r2')), lin((1, 'R'))),
    (2, Z, lin((1, 'nu'))),
]
goal = add(lin((1, 'n'), (-1, 'B'), (4, 'v'), (1, 'qY'), (4, 'R'), (-2, 'EE'), (2, 'nu')),
           lin((1, 'Dp')), -1)
print('RET-v rest:', rest(goal, RETV))
```

Ausgabe:

```text
Z63 rest: {}
RET-v rest: {}
```
