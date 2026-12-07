# Beweisweg zu 402·m ≤ 83·R_K(⟨3,2,m⟩)

Diese Datei enthält den Beweisweg zum Endsatz der Stufe 13 in einem Stück. Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage. Sie setzt keinen Status. Maßgeblich ist der Lean-Text. Wo die Prosa der Quellen von einer Lean-Aussage abweicht, steht das in Abschnitt 5.

Die Lean-Namen beziehen sich auf die Zieldateien unter `lean/` nach der Portierungstabelle in `PROTOKOLL.md`, Abschnitt 3, Stufe 13. Gelesen wurden die Quelldateien unter `erkundung/` auf `main` bei `8c51d69`. Ihre SHA-256-Summen stimmen mit denen bei `42fbe80` überein (Start-Eintrag der Stufe im Logbuch). Die Zuordnung der Schritte zu Deklarationen ist aus dem Lean-Text gelesen und nicht von Lean erzeugt. Die von Lean erzeugte Liste der Abhängigkeiten gehört zum Schlusslauf (`lean/prosa/s13_abhaengigkeiten.md`).

Abkürzungen für Dateien: `YB/` steht für `lean/YangBounds/`, `MR/` für `lean/MatMulRank/`.

---

## 0. Der Endsatz

```lean
theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, Aussage in `MR/ChallengeSlope40283.lean`, Lösung in `MR/SolutionSlope40283.lean`.

**Wortlaut.** Für jeden Körper K und jedes m ∈ ℕ gilt 402·m ≤ 83·R_K(⟨3,2,m⟩). Dabei ist R_K(⟨3,2,m⟩) die kleinste Länge r eines bilinearen Verfahrens für ⟨3,2,m⟩ über K. Die Aussage hat keine Voraussetzung an die Charakteristik.

**Aufbau des Wegs.**

| Schritt | Inhalt | Lean |
|---|---|---|
| 1 | Körperwechsel und bewegter Rahmen | `YB/SlopeFrame.lean`, `YB/SlopeKappa.lean` |
| 2 | Zwei Ableitungen nach dem Parameter | `YB/SlopePolynomial.lean`, `YB/SlopeHasse.lean` |
| 3 | Räume und Abbildungen in einem skalierten Verfahren | `YB/SlopeBrentFixed.lean`, `YB/SlopeQuadratic.lean`, `YB/SlopeRestProfiles.lean`, `YB/SlopeTwentyOne.lean` |
| 4 | Die beiden Brent-Fehler im bewegten Rahmen | `YB/SlopeBrentMoving.lean`, `YB/SlopeHasse.lean`, `YB/SlopeOmega.lean` |
| 5 | Defekte und die beiden Dimensionsidentitäten | `YB/SlopeErrorSpace.lean`, `YB/SlopeDimensions.lean` |
| 6 | Projizierte Bilder und die Schranken ε ≤ g + 2d, ν + σ ≤ g + 2d | `YB/SlopeBrentFixed.lean`, `YB/SlopeBrentMoving.lean`, `YB/SlopeOmega.lean`, `YB/SlopeTwentyOne.lean` |
| 7 | Die gute Richtung | `YB/SlopeQuadratic.lean` |
| 8 | Q19 ohne Halbierung | `YB/SlopeKappa.lean` |
| 9 | C_T und κ | `YB/SlopeRestProfiles.lean`, `YB/SlopeTwentyOne.lean`, `YB/SlopeKappa.lean` |
| 10 | Lemma R43 | `YB/SlopeKappa.lean` |
| 11 | Elimination bis 402·m ≤ 83·r | `YB/SlopeKappa.lean` |
| 12 | Länge jedes Verfahrens und Rangbrücke | `YB/SlopeKappa.lean`, `MR/SolutionSlope40283.lean` |

---

## 1. Bezeichnungen

### 1.1 Verfahren

Ein **Verfahren der Länge r für ⟨3,2,m⟩ über K** (`BilinearAlgorithm K 3 2 m r`) besteht aus Linearformen α_t auf K^{3×2}, Linearformen β_t auf K^{2×m} und Matrizen C_t ∈ K^{3×m} (t = 1, …, r) mit AB = Σ_t α_t(A)·β_t(B)·C_t für alle A, B. Zeilen von A heißen i ∈ {0, 1, 2}, Spalten j ∈ {0, 1}; e_{ij} sind Matrixeinheiten. Der Rang rk α_t ist der Rang der Koeffizientenmatrix (α_t(e_{ij}))_{ij}.

- **(SC)** α_t(e_{00}) = 1 für alle t (`K327.Scaled`, `YB/K327Defs.lean`).

### 1.2 Vektoren und Räume

Vektoren in K^r werden punktweise multipliziert. Für einen Unterraum X ⊆ K^r und x ∈ K^r ist x·X := {x·v : v ∈ X} und x^{-1}X := {v : x·v ∈ X}.

| Zeichen | Bedeutung | Lean |
|---|---|---|
| a_i, b_i | a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}); unter (SC) ist a_0 = 1 | `aVec`, `bVec` (`YB/S4BedingterAusschluss.lean`) |
| p_k, q_k | p_k(t) = β_t(e_{0k}), q_k(t) = β_t(e_{1k}) | `pVec`, `qVec` |
| c_i | b_i − a_i·b_0; unter (SC) ist c_0 = 0 | `cVec` |
| W, K′ | W(v) = Σ_t v(t)·C_t, K′ = ker W | `Wmap`, `Kprime` |
| J | span{q_k} | `Jspace` |
| j_y, π | j_y = Σ y_k q_k, π(j_y) = Σ y_k p_k (π ist auf J wohldefiniert, weil die q_k linear unabhängig sind) | `jv`, `piJ` (`YB/Fam3K3.lean`) |
| K″ | K′ + a_1K′ + a_2K′ | `Kpp` (`YB/K327Defs.lean`) |
| syz, J³₀ | syz(j) = j_0 + a_1j_1 + a_2j_2; J³₀ = {j ∈ J³ : syz(j) = 0} | `syzMap`, `J30` |
| Θ, Z | Θ(j) = b_0j_0 + b_1j_1 + b_2j_2; Z = Θ(J³₀) | `Theta`, `Brent.Z` |
| S | J·P₁ = J + a_1J + a_2J | `subP1 M (Jspace M)` (`YB/FamDefs.lean`) |
| H = D_N | J ∩ a_1^{-1}J ∩ a_2^{-1}J | `S8.f0N` (`YB/S8KppAnwendung.lean`) |
| V₀ | H ∩ a_1^{-1}H ∩ a_2^{-1}H | `V0` (`YB/FamDefs.lean`) |
| Y, Ω | Y = {t : rk α_t = 1}, Ω = {t : rk α_t = 2} | `Yset`, `Om` (`YB/K327Defs.lean`) |
| x\|_X | Einschränkung: gleich x auf X, null außerhalb | `onSet` |
| K^Ω | Vektoren, die außerhalb Ω verschwinden | `KOn (Om M)` |
| U | K′ ∩ K^Ω | `Usp` (`YB/R328Defs.lean`) |
| D, G | G(u, w) = b_0u − w; D = {(u, w) ∈ K′ × K′ : G(u, w)\|_Y = 0} | `Gmap`, `Dsp` |
| P | Projektion K^r → K^r/K″ | `Slope.P` (`YB/SlopeErrorSpace.lean`) |
| P(f·X) | Bild von X unter v ↦ P(f·v) | `Slope.image M f X` |
| L₀ | K′ ∩ b_0^{-1}K″ | `Brent.L0` |
| λ, a_λ, c_λ | λ ∈ K²; a_λ = λ_0a_1 + λ_1a_2, c_λ = λ_0c_1 + λ_1c_2 | `lVec`, `cLam` |
| e_1, e_2 | die Richtungen (1, 0) und (0, 1); a_{e_i} = a_i, c_{e_i} = c_i | `direction 0`, `direction 1`, `lVec_direction`, `cLam_direction` |

Zu einer Richtung λ:

| Zeichen | Bedeutung | Lean |
|---|---|---|
| H_λ | J ∩ a_λ^{-1}J; es gilt H ⊆ H_λ | `HLambda`, `f0N_le_HLambda` |
| u_λ | u_λ(h) = π(a_λh) − a_λπ(h) + c_λh auf H_λ | `directionalU` |
| w_λ | w_λ(h) = b_0π(a_λh) − (a_λb_0 + c_λ)π(h) auf H_λ | `directionalW` |
| F_λ | (u_λ, w_λ) | `directionalF` |
| ε(λ) | rk u_λ auf H_λ | `epsilon` |
| σ(λ) | dim w_λ(ker u_λ) | (im Satz ausgeschrieben) |
| ν(λ) | rk(h ↦ u_λ(h)\|_Y) auf H_λ | `nu` |

Auf H:

| Zeichen | Bedeutung | Lean |
|---|---|---|
| ψ | ψ(h) = (π(h) + b_0h)\|_Ω | `psi` |
| E | ker ψ ⊆ H | `HE` |
| B | dim ψ(H) | `bE` |
| R(λ) | rk(u_λ eingeschränkt auf E) | `rE` |
| EE | u_{e_1}(E) + u_{e_2}(E) | `EE` |
| T, t | T = E ∩ V₀, t = dim T | `Tsp` |
| C_T | c_1T + c_2T | `CT` |
| κ | dim des Bildes von ψ(H) in K^r/C_T | `Brent.kappa` |

Dimensionen (in ℤ):

| Zeichen | Bedeutung | Lean |
|---|---|---|
| k′, ℓ, ρ, n, s | dim K′, dim K″, dim J³₀, dim H, dim V₀ | `«k′»`, `ℓ`, `ρ`, `n`, `s` |
| g | k′ − dim S | `Slope.g` |
| d | ℓ − k′ − ρ | `Slope.d` |
| v | n − s | `Slope.v` |
| e | 3k′ − 3m + n − ℓ | `Slope.e` |
| h* | ρ − 3n + s | `Slope.hStar` |
| x | 5r − 24m | `Slope.x` |

Die Namensräume sind `YangBounds.Slope` (Dateien `SlopePolynomial`, `SlopeFrame`, `SlopeErrorSpace`, `SlopeMovingRelations1`, `SlopeDimensions`) und `YangBounds.Slope.Brent` (übrige Kettendateien). Der Name `Brent.kappa` (diese Datei: κ aus R43) ist verschieden von `K327.kappa` (κ(j_y) = π(j_y) − b_0j_y).

### 1.3 Der bewegte Rahmen

Sei k ein Körper, alg ein Verfahren über k mit (SC), F = k(z) = `RatFunc k` mit z = `RatFunc.X` (`Slope.z`). Mit A_i, B_i ∈ k^r ⊆ F^r als α-Spalten und p, q als β-Koeffizienten von alg sei

- A_i(z) = A_i + z·B_i (`shearedA`),
- Q(H) = qH − z·pH für H ∈ F^m (`Slope.Q`), p(H) = Σ H_k p_k (`pLinear`).

Ein Verfahren M über F **bewegt sich mit alg** (`Moves alg M`, `YB/SlopeFrame.lean`), wenn für alle i, t, k

- A_0(z)(t) ≠ 0,
- a_i^M(t) = A_i(z)(t)/A_0(z)(t), b_i^M(t) = B_i(t)/A_0(z)(t),
- p_k^M = p_k, q_k^M = q_k − z·p_k.

---

## 2. Vorausgesetzte Tatsachen aus dem Hauptbaum

Diese Aussagen liegen auf `main` unter `lean/` und werden von der Kette benutzt. Ihre Beweise stehen in den genannten Lean-Dateien; diese Datei wiederholt sie nicht. Für ein Verfahren M über einem Körper mit (SC):

| Nr. | Aussage | Lean |
|---|---|---|
| G1 | a_0 = 1, also c_0 = 0 | `K327.decomp_aVec_zero` (`YB/K327Decomp.lean`) |
| G2 | k′ + 3m = r (W ist surjektiv) | `K327.decomp_finrank_Kprime` (`YB/K327Decomp.lean`) |
| G3 | dim J = m | `S8.finrank_Jspace` (`YB/S8KppAnwendung.lean`) |
| G4 | K′ ⊆ K″ und a_iK′ ⊆ K″ | `K327.decomp_Kprime_le_Kpp`, `K327.decomp_mul_mem_Kpp` (`YB/K327Decomp.lean`) |
| G5 | Brent-Gruppen: J ⊆ K′; a_iJ ⊆ K′; K′ + span{b_iq_k} = K^r; für y ∈ K^m: π(j_y) − b_0j_y ∈ K′, b_iπ(j_y) ∈ K′, a_iπ(j_y) − b_ij_y ∈ K′, a_ip_k − b_iq_k ∈ K′, b_ip_k ∈ K′ | `Fam.brent_groups_gen` (`YB/FamBrent.lean`); für J ⊆ K′ und a_iJ ⊆ K′ auch `K327.decomp_J_le_Kprime` (`YB/K327Decomp.lean`) und `S8.hyp_map_mul_le_Kprime` (`YB/S8KppAnwendung.lean`) |
| G6 | Für j ∈ J³₀: Θ(j) = c_1j_1 + c_2j_2; Θ ist auf J³₀ injektiv; Z ∩ K′ = 0; für j ∈ J: (a_ib_l − a_lb_i)·j ∈ K″ | `Fam.decomp_gen` (`YB/FamBrent.lean`) |
| G7 | Für j ∈ J³₀: a_lΘ(j) ∈ K″; K′ ∩ Z = 0; k′ + ρ ≤ ℓ | `Fam3.k1` (`YB/Fam3K1.lean`) |
| G8 | ℓ + 3m ≤ 3k′ + n | `S8.kpp_dim_bound_alg` (`YB/S8KppAnwendung.lean`) |
| G9 | Δ(h_0, h_1, h_2) = (a_1h_0 + a_2h_1, −h_0 + a_2h_2, −h_1 − a_1h_2) bildet H³ nach J³₀ ab, und dim ker(Δ auf H³) ≤ s | `Fam.delta_props` (`YB/FamDelta.lean`), `Fam.famV0_finrank_ker_le` (`YB/FamV0.lean`) |
| G10 | rk α_t ∈ {1, 2}; rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0. Also verschwinden c_1, c_2, c_λ außerhalb Ω | `Fam.scaled_basics_gen` (`YB/FamBasics.lean`) |
| G11 | dim X³ = 3·dim X | `Fam3.j30_finrank_cube` (`YB/Fam3J30.lean`) |
| G12 | Koordinaten von J: y ↦ j_y ist injektiv mit Bild J, π(j_y) = Σ y_k p_k | `Fam3.jL_injective`, `Fam3.range_jL`, `Fam3.piJ_eq` (`YB/Fam3K3.lean`) |

Für den Körperwechsel und die Rangbrücke:

| Nr. | Aussage | Lean |
|---|---|---|
| G13 | Ein Verfahren über K gibt ein Verfahren derselben Länge über jeder Erweiterung L | `BilinearAlgorithm.baseChange` (`YB/YangN3Teil1.lean`) |
| G14 | k(z) ist unendlich | `infinite_ratFunc` (`YB/YangN3Teil1.lean`) |
| G15 | Streichen der Summanden mit α_t = 0 gibt ein Verfahren der Länge r′ ≤ r mit lauter α_t ≠ 0 | `YangN3Teil2.removeZeroAlpha`, `removeZeroAlpha_alpha_ne_zero`, `removeZeroAlpha_length_le` (`YB/YangN3Teil2.lean`) |
| G16 | Über einem unendlichen Körper gibt ein Verfahren mit lauter α_t ≠ 0 ein Verfahren derselben Länge mit (SC) | `Fam.frame_gen` (`YB/FamFrame.lean`) |
| G17 | Es gibt ein Verfahren der Länge R_K(⟨n,l,m⟩) | `tensorRank_attained` (`YB/Basic.lean`) |
| G18 | Die Rangdefinition der Aussagen-Datei stimmt mit der des Hauptbaums überein | `MatMulRank.tensorRank_eq_yangBounds` (`MR/Solution.lean`) |
| G19 | Basiswechsel und Skalierung von Verfahren | `YangN3Teil2.changeBasis` (`YB/YangN3Teil2.lean`), `K327.scaleAlg` (`YB/K327Defs.lean`), `K327.scale_props` (`YB/K327Scale.lean`), `K327.apoints_change_unit` (`YB/K327APoints.lean`) |

Rang-Nullität wird in der Form dim X = dim f(X) + dim(X ∩ ker f) benutzt (`YangN3Teil3.finrank_map_add_finrank_inf_ker`, `YB/YangN3Teil3.lean`).

---

## 3. Die Schritte

### Schritt 1: Körperwechsel und bewegter Rahmen

**1a. Wortlaut.** Zu jedem Verfahren alg der Länge r für ⟨3,2,m⟩ über K gibt es einen Körper k := K(w), eine Zahl r′ ≤ r und ein Verfahren der Länge r′ über k mit (SC).

**Beweis.** Nach G13 gibt alg über k = `RatFunc K` ein Verfahren derselben Länge r. Nach G15 streicht man die Summanden mit α_t = 0 und erhält Länge r′ ≤ r mit lauter α_t ≠ 0. Nach G14 ist k unendlich, nach G16 gibt es ein Verfahren der Länge r′ über k mit (SC). □

**Lean.** Im Beweis von `YangBounds.slope_402_83_algorithm_length`, `YB/SlopeKappa.lean`.

**1b. Wortlaut.** Zu jedem Verfahren alg über k mit (SC) gibt es ein Verfahren M über F = k(z) derselben Länge mit (SC) und `Moves alg M`.

**Beweis.** Hebe alg nach F (G13). Wende den Basiswechsel mit S = 1 und T = ((1, z), (0, 1)) an (G19). Die α-Form wirkt auf A·T, die β-Form auf T^{-1}·B mit T^{-1} = ((1, −z), (0, 1)). An den Einheitsmatrizen ergibt das α_t(e_{i0}) = A_i(z)(t), α_t(e_{i1}) = B_i(t), β_t(e_{0k}) = p_k(t), β_t(e_{1k}) = q_k(t) − z·p_k(t). Unter (SC) für alg ist das konstante Glied von A_0(z)(t) gleich 1, also A_0(z)(t) ≠ 0 (`shearedA_zero_ne`, privat). Die Skalierung (G19) teilt die α-Form t durch A_0(z)(t) und multipliziert C_t mit A_0(z)(t). Das Ergebnis hat (SC) und die Einträge aus 1.3. □

**Lean.** `YangBounds.Slope.exists_moving_frame`, `YB/SlopeFrame.lean`.

**1c. Wortlaut (Koordinaten).** Unter `Moves alg M`: Q ist injektiv, Q(F^m) = J(M), π_M(Q(H)) = p(H) für alle H, und A_0(z)²·c_i^M = A_0B_i − A_iB_0.

**Beweis.** Q(H) = Σ H_k(q_k − zp_k) = Σ H_k q_k^M = j_H im Verfahren M. Injektivität, Bild und π folgen aus G12, denn p_k^M = p_k. Die letzte Gleichung ist Ausmultiplizieren von c_i = b_i − a_ib_0 mit den Formeln aus 1.3. □

**Lean.** `YangBounds.Slope.moving_frame_coordinates`, `Moves.Q_mem`, `YB/SlopeFrame.lean`.

### Schritt 2: Zwei Ableitungen nach dem Parameter

**2a. Wortlaut.** Es gibt eine k-Derivation D_1 von k(z) mit D_1(z) = 1.

**Beweis.** Auf Brüchen p/q setzt man D(p/q) = (p′q − pq′)/q² mit der formalen Ableitung. Der Wert hängt nicht vom Vertreter ab, denn bei (ap, aq) skalieren Zähler und Nenner mit a². Additivität und Leibnizregel rechnet man auf Vertretern nach. D(c) = 0 für c ∈ k, D(z) = 1. □

**Lean.** `YangBounds.Slope.exists_parameter_derivation`, `YB/SlopePolynomial.lean`.

**2b. Wortlaut.** Es gibt eine k-Derivation D_1 und eine k-lineare Abbildung D_2 auf k(z) mit D_1(z) = 1, D_2(z) = 0 und D_2(fg) = D_2(f)g + D_1(f)D_1(g) + fD_2(g).

**Beweis.** Die Verschiebung p(z) ↦ p(z + ε) bildet k[z] in die Potenzreihen F[[ε]] ab. Ein Polynom p ≠ 0 geht auf eine Reihe mit konstantem Glied p(z) ≠ 0, also auf eine Einheit. Daher setzt sich die Verschiebung zu einem Ringhomomorphismus auf k(z) fort. D_n(f) sei der n-te Koeffizient. Aus der Multiplikativität folgen die Leibnizregeln erster und zweiter Ordnung. Konstanten aus k gehen auf konstante Reihen. z geht auf z + ε, also D_1(z) = 1 und D_2(z) = 0. Es wird nicht durch 2 geteilt. □

**Lean.** `YangBounds.Slope.Brent.exists_hasse_pair`, `YB/SlopeHasse.lean`.

### Schritt 3: Räume und Abbildungen in einem skalierten Verfahren

In diesem Schritt ist M ein beliebiges Verfahren mit (SC) über einem Körper.

**3a. Brent-Fehler.** Für j ∈ J³₀ sei u_B(j) = Σ_i a_iπ(j_i) − Θ(j) und w_B(j) = Σ_i b_iπ(j_i) (`brentU`, `brentQ`). Wortlaut: (u_B(j), w_B(j)) ∈ D, und G(u_B(j), w_B(j)) = −Σ_i c_i·(π(j_i) + b_0j_i).

**Beweis.** Mit j_i = j_{y_i}: u_B(j) = Σ_i (a_iπ(j_{y_i}) − b_ij_{y_i}) ∈ K′ und w_B(j) ∈ K′ nach G5. Die Formel für G folgt durch Einsetzen von c_i = b_i − a_ib_0 und syz(j) = 0. Auf Y verschwinden c_1, c_2 (G10) und c_0 (G1), also G(…)|_Y = 0. □

**Lean.** `brent_G_formula`, `brent_pair_mem`, `YB/SlopeBrentFixed.lean`.

**3b. Faktorisierung.** Wortlaut: Für h ∈ H_λ ist j(h) = (−a_λh, λ_0h, λ_1h) ∈ J³₀ und F_λ(h) = −(u_B(j(h)), w_B(j(h))). Daraus: F_λ(h) ∈ D und G(F_λ(h)) = c_λ·(π(h) + b_0h).

**Beweis.** syz(j(h)) = −a_λh + λ_0a_1h + λ_1a_2h = 0. Nach G6 ist Θ(j(h)) = c_λh. Einsetzen von π(j(h)_0) = −π(a_λh), π(j(h)_{1,2}) = λ_{0,1}π(h) in die Definitionen gibt die Faktorisierung. Die G-Formel ist Ausrechnen von b_0u_λ − w_λ. □

**Lean.** `directional_factor`, `directional_d2`, `YB/SlopeBrentFixed.lean`. Auf H ist F_λ die bekannte Abbildung F_λ des Hauptbaums (`directionalF_restrict`, Vergleich mit `R328.Fl`).

**3c. Folgerungen auf H.** Wortlaut: u_λ(h) ∈ K′ für h ∈ H; a_ih ∈ J für h ∈ H; für h ∈ V₀ ist a_λh ∈ H.

**Lean.** `uOnH_mem_Kprime` (`YB/SlopeTwentyOne.lean`), `a_mul_H_mem_J` (`YB/SlopeQuadratic.lean`), `lVec_mul_mem_f0N` (`YB/SlopeOmega.lean`). Beweis: erste Komponente von 3b; Definition von H und G1; Definition von V₀.

**3d. Identität (14).** Wortlaut: Für h ∈ V₀ gilt ψ(a_λh) = a_λψ(h) + u_λ(h)|_Ω − c_λh.

**Beweis.** Nach Definition von u_λ ist π(a_λh) = u_λ(h) + a_λπ(h) − c_λh. Also ψ(a_λh) = (u_λ(h) + a_λ(π(h) + b_0h) − c_λh)|_Ω. Einschränkung auf Ω vertauscht mit der Multiplikation mit a_λ, und c_λh verschwindet außerhalb Ω (G10). □

**Lean.** `psi_liftH` (`YB/SlopeRestProfiles.lean`), `psi_liftH_eq` (`YB/SlopeTwentyOne.lean`).

**3e. Folgerung auf T.** Wortlaut: Für h ∈ T und i = 1, 2 gilt c_ih = u_i(h)|_Ω − ψ(a_ih).

**Beweis.** 3d mit ψ(h) = 0. □

**Lean.** `c_mul_T_eq`, `c_succ_mem`, `YB/SlopeRestProfiles.lean`.

**3f. c-Paar.** Wortlaut: Für h_1, h_2 ∈ H gilt c_1h_1 + c_2h_2 ∈ Z. Liegt c_1h_1 + c_2h_2 in K′, so ist h_1 = h_2 = 0. Insbesondere ist (x, y) ↦ c_1x + c_2y auf T × T injektiv und dim C_T = 2t.

**Beweis.** j = (−a_1h_1 − a_2h_2, h_1, h_2) liegt in J³₀ (3c), und Θ(j) = c_1h_1 + c_2h_2 (G6). Liegt das in K′, so ist es null (Z ∩ K′ = 0, G6), und Θ-Injektivität gibt j = 0. □

**Lean.** `c_comb_injective` (`YB/SlopeFiberK52.lean`), `c_comb_mem_Z`, `tPair_injective` (`YB/SlopeRestProfiles.lean`), `c_comb_Kprime`, `finrank_range_tPair` (`YB/SlopeTwentyOne.lean`).

**3g. Zwei Rangaussagen auf H.** Wortlaut: (i) s ≤ t + B. (ii) Verschwindet c_λ nirgends auf Ω, so ist B + R(λ) = rk(F_λ eingeschränkt auf H).

**Beweis.** (i) Rang-Nullität von ψ auf V₀; der Kern ist T. (ii) Für h ∈ H gilt F_λ(h) = 0 genau dann, wenn u_λ(h) = 0 und ψ(h) = 0: Aus F_λ(h) = 0 folgt c_λ(π(h) + b_0h) = 0 nach 3b, und auf Ω ist c_λ ≠ 0. Umgekehrt gibt ψ(h) = 0 mit G10 c_λ(π(h) + b_0h) = 0, und w_λ(h) = b_0u_λ(h) − G = 0. Der Kern von F_λ|_H ist also ker(u_λ|_E). Rang-Nullität für ψ und für u_λ|_E gibt rk F_λ|_H = n − (dim E − R) = B + R. □

**Lean.** `finrank_V0_le_T_add_bE` (`YB/SlopeRestProfiles.lean`), `rank_directional_H_eq` (`YB/SlopeQuadratic.lean`).

### Schritt 4: Die beiden Brent-Fehler im bewegten Rahmen

Ab hier gilt `Moves alg M` und M hat (SC). Für j ∈ J³₀(M) wähle ξ_i ∈ F^m mit Q(ξ_i) = j_i (1c). Setze V(ξ) = Σ_i A_i(z)·Q(ξ_i) und F₁(ξ) = Σ_i (B_i·Q(ξ_i) − A_i(z)·p(ξ_i)).

**4a. Wortlaut (L2).** u_B(J³₀) ⊆ S.

**Beweis.** V(ξ) = A_0(z)·Σ a_ij_i = A_0(z)·syz(j) = 0. Wende D_1 aus 2a koordinatenweise an. D_1 verschwindet auf den Konstanten A_i, B_i, p_k, q_k, und D_1(A_i(z)) = B_i, D_1(Q(H)) = Q(Ḣ) − p(H) mit Ḣ = D_1H koordinatenweise. Also 0 = D_1V(ξ) = F₁(ξ) + V(ξ̇). Mit 1c ist π(j_i) = p(ξ_i), und A_0(z)a_i = A_i(z), A_0(z)b_i = B_i. Daraus F₁(ξ) = A_0(z)·(Θ(j) − Σ a_iπ(j_i)) = −A_0(z)·u_B(j), und V(ξ̇) = A_0(z)·Σ a_iQ(ξ̇_i). Da A_0(z) keine Nullstelle hat, ist u_B(j) = Q(ξ̇_0) + a_1Q(ξ̇_1) + a_2Q(ξ̇_2) ∈ J + a_1J + a_2J = S. □

**Lean.** `moving_brent_range`, `YB/SlopeBrentMoving.lean` (Hilfssätze `differentiated_sum`, `first_normalized`, `total_value`, privat).

**4b. Wortlaut (T-17′).** Ist u_B(j) = 0, so liegt w_B(j) in S ∩ U.

**Beweis.** Nimm D_1, D_2 aus 2b. Aus u_B(j) = 0 folgt F₁(ξ) = 0, also V(ξ′) = D_1V(ξ) = 0 mit ξ′ = D_1ξ. Daher ist j′ := (Q(ξ′_i))_i ∈ J³₀. Die Regeln aus 2b geben D_2(A_i(z)) = 0, D_2(Q(H)) = Q(D_2H) − p(D_1H) und 0 = D_2V(ξ) = V(ξ″) + F₁(ξ′) − Σ_i B_ip(ξ_i) mit ξ″ = D_2ξ. Normiert wie in 4a: Σ_i B_ip(ξ_i) = A_0(z)·w_B(j), F₁(ξ′) = −A_0(z)·u_B(j′). Also w_B(j) = Σ_i a_iQ(ξ″_i) − u_B(j′). Der erste Summand liegt in S, der zweite nach 4a. Zu U: (u_B(j), w_B(j)) ∈ D (3a) mit u_B(j) = 0 gibt w_B(j) ∈ K′ und w_B(j)|_Y = 0. Außerhalb Ω liegt Y (G10), also w_B(j) ∈ K′ ∩ K^Ω = U. Es wird nicht durch 2 geteilt. □

**Lean.** `moving_second_brent_range'`, `second_hasse_relation`, `total_second`, `YB/SlopeHasse.lean`.

**4c. Wortlaut.** Für jede Richtung λ ∈ F²: u_λ(H_λ) ⊆ S und w_λ(ker u_λ) ⊆ S ∩ U.

**Beweis.** 3b mit 4a und 4b. Für die zweite Aussage ist u_λ(h) = 0 gleichbedeutend mit u_B(j(h)) = 0. □

**Lean.** Erster Teil innerhalb von `moving_direction_bound` (`YB/SlopeBrentMoving.lean`) und `nu_add_sigma_le` (`YB/SlopeTwentyOne.lean`); zweiter Teil `directional_second_mem`, `YB/SlopeOmega.lean`.

### Schritt 5: Defekte und die beiden Dimensionsidentitäten

**5a. Wortlaut (S-07).** S ⊆ K′ und ρ + dim S = 3m.

**Beweis.** J ⊆ K′ und a_iJ ⊆ K′ (G5), also S ⊆ K′. syz bildet J³ auf S ab mit Kern J³₀. Rang-Nullität, G11 und G3 geben ρ + dim S = 3m. □

**Lean.** `YangBounds.Slope.syzygy_dimension`, `YB/SlopeErrorSpace.lean`.

**5b. Wortlaut (DIM1, DIM2).**

  x = v + g + 2d + 2e + h*,
  5s = 3m − 8x + 10g + 15d + 15e + 5h*.

**Beweis.** Einsetzen der Definitionen mit k′ = r − 3m (G2) und dim S = 3m − ρ (5a). Für DIM1: v + g + 2d + 2e + h* = 5k′ − 9m = 5r − 24m. DIM2 entsteht ebenso durch lineares Rechnen. □

**Lean.** `YangBounds.Slope.slope_dimension_identities`, `YB/SlopeDimensions.lean`.

**5c. Wortlaut (S-08).** v ≥ 0, g ≥ 0, d ≥ 0, e ≥ 0, h* ≥ 0.

**Beweis.** v: V₀ ⊆ H. g: S ⊆ K′ (5a). d: k′ + ρ ≤ ℓ (G7). e: G8. h*: Δ bildet H³ nach J³₀ ab (G9); Rang-Nullität mit dim H³ = 3n (G11) und dim ker ≤ s (G9) gibt 3n ≤ ρ + s. □

**Lean.** `YangBounds.Slope.koszul_defects_nonneg`, `YB/SlopeDimensions.lean`.

### Schritt 6: Projizierte Bilder und zwei Rangschranken

In 6a bis 6e ist M ein beliebiges Verfahren mit (SC).

**6a. Wortlaut.** dim(S ∩ L₀) = d.

**Beweis.** Sei Ξ(w) = syz(Koordinaten von W(w)), also Ξ(w) = j_0 + a_1j_1 + a_2j_2 für die Zeilen-Vektoren j_i ∈ J von W(w). Es gilt Ξ(K^r) = S und ker Ξ = K′ ⊕ Z. Für jedes w gilt w − Θ(j) ∈ K′ und Θ(j) − b_0Ξ(w) = Σ c_ij_i ∈ K″ (G6), also b_0Ξ(w) ∈ K″ genau dann, wenn w ∈ K″. Daraus Ξ(K″) = S ∩ L₀. Rang-Nullität auf K″ mit K′ ⊕ Z ⊆ K″ und dim(K′ ⊕ Z) = k′ + ρ gibt dim(S ∩ L₀) = ℓ − k′ − ρ = d. □

**Lean.** `xi_range_ker`, `xi_map_Kpp`, `finrank_S_inf_L0`, `YB/SlopeBrentFixed.lean`.

**6b. Wortlaut (Budget).** Ist X ⊆ S und P(b_0X) ⊆ C, so ist dim X ≤ dim C + d.

**Beweis.** Der Kern von v ↦ P(b_0v) auf X liegt in S ∩ L₀ (S ⊆ K′ nach 5a). Rang-Nullität und 6a. □

**Lean.** `projected_error_budget'` (`YB/SlopeOmega.lean`); gleichlautend privat `projected_error_budget` (`YB/SlopeBrentMoving.lean`).

**6c. Wortlaut.** dim P(a_λK″) ≤ d; P(c_λS) ⊆ P(a_λK″); dim P(c_λK′) ≤ g + d; dim P(c_λK^r) ≤ g + d.

**Beweis.** a_λ bildet K′ und Z nach K″ ab (G4, G7), also liegt K′ ⊕ Z im Kern von v ↦ P(a_λv) auf K″; daraus die erste Schranke. Für j ∈ J ist a_λc_ij − c_λa_ij eine Kombination der Minoren aus G6, liegt also in K″, und c_ij ∈ K″. Daher P(c_λS) ⊆ P(a_λK″). Wähle in K′ ein Komplement G von S, dim G = g. Dann P(c_λK′) ⊆ P(a_λK″) + P(c_λG), Dimension ≤ d + g. Für K^r = K′ + span{b_iq_k} (G5) schreibt man b_iq_k = a_ip_k − (a_ip_k − b_iq_k) mit dem zweiten Term in K′, und P(c_λa_ip_k) liegt in P(a_λK″), weil b_ip_k ∈ K′ (G5). □

**Lean.** `projected_l_dim` (privat), `projected_direction_on_S`, `projected_direction_bound` (`YB/SlopeBrentFixed.lean`); `projected_l_dim'`, `projected_c_mul_ap`, `projected_c_top_bound` (`YB/SlopeOmega.lean`).

**6d. Wortlaut.** Für h ∈ H_λ ist π(h) − b_0h ∈ K′ und P(b_0u_λ(h)) = −P(c_λ(π(h) − b_0h)).

**Beweis.** Die Zugehörigkeit zu K′ ist G5. Aus 3b: b_0u_λ(h) − w_λ(h) = c_λ(π(h) + b_0h), w_λ(h) ∈ K′ ⊆ K″, und c_λπ(h) ∈ K″ (c_iπ(h) = b_iπ(h) − a_i(b_0π(h)) mit G4, G5). Also P(b_0u_λ(h)) = P(c_λb_0h) = −P(c_λ(π(h) − b_0h)) + P(c_λπ(h)) mit letztem Term null. □

**Lean.** `directional_projected`, `YB/SlopeBrentFixed.lean`.

**6e. Wortlaut.** Verschwindet c_λ nirgends auf Ω, so ist P(K^Ω) ⊆ P(c_λK^r). Für X ⊆ U ist P(b_0X) ⊆ P(K^Ω).

**Beweis.** v ∈ K^Ω ist c_λ·(v/c_λ) mit punktweiser Division auf Ω. U-Vektoren und ihre b_0-Vielfachen verschwinden außerhalb Ω. □

**Lean.** `omega_le_c_image`, `b0_image_Usp_le`, `YB/SlopeOmega.lean`.

**6f. Wortlaut (L3b).** Im bewegten Rahmen gilt für jede Richtung λ ∈ F²: ε(λ) ≤ g + 2d.

**Beweis.** X = u_λ(H_λ) liegt in S (4c), und P(b_0X) ⊆ P(c_λK′) (6d). 6b und 6c geben ε ≤ (g + d) + d. □

**Lean.** `moving_direction_bound`, `YB/SlopeBrentMoving.lean`.

**6g. Wortlaut (12).** Im bewegten Rahmen gilt für jede Richtung λ ∈ F², bei der c_λ nirgends auf Ω verschwindet: ν(λ) + σ(λ) ≤ g + 2d.

**Beweis.** Sei X_λ = {u ∈ S : P(b_0u) ∈ P(c_λK^r)}. Nach 6b und 6c ist dim X_λ ≤ g + 2d. u_λ(H_λ) ⊆ X_λ nach 4c und 6d. Für W_λ := w_λ(ker u_λ) gilt W_λ ⊆ S ∩ U (4c), also P(b_0W_λ) ⊆ P(K^Ω) ⊆ P(c_λK^r) (6e), und W_λ ⊆ X_λ. Vektoren aus U verschwinden auf Y. Rang-Nullität der Einschränkung auf Y auf X_λ: dim X_λ ≥ dim(X_λ|_Y) + dim(X_λ ∩ ker(·|_Y)) ≥ ν + σ. □

**Lean.** `Xsp`, `nu_add_sigma_le`, `YB/SlopeTwentyOne.lean`.

**6h. Wortlaut.** rk F_λ = ε(λ) + σ(λ) auf H_λ.

**Beweis.** Rang-Nullität der ersten Projektion auf dem Bild von (u_λ, w_λ). □

**Lean.** `finrank_pair_eq'`, `YB/SlopeOmega.lean`.

### Schritt 7: Die gute Richtung

**7a. Definition.** λ heißt gut (`GoodDirection`), wenn (i) c_λ nirgends auf Ω verschwindet, (ii) R(e_i) ≤ R(λ) für i = 1, 2, (iii) rk(h ↦ u_{e_i}(h)|_Y auf H) ≤ rk(h ↦ u_λ(h)|_Y auf H) für i = 1, 2.

**7b. Wortlaut.** Ist k ein unendlicher Körper und K eine k-Algebra, so gibt es t ∈ k, für das λ = (1, t) gut ist.

**Beweis.** Für ω ∈ Ω ist c_1(ω) + t·c_2(ω) für höchstens einen Wert t null, weil c_1(ω), c_2(ω) nicht beide null sind (G10). u_{(1,t)} = u_{e_1} + t·u_{e_2} auf H. Für zwei lineare Abbildungen f, g ist rk(f + tg) ≥ rk f und ≥ rk g für alle t außer endlich vielen (Minorenargument). Es bleiben endlich viele schlechte t; k ist unendlich. □

**Lean.** `GoodDirection`, `exists_good_direction`, `YB/SlopeQuadratic.lean` (Hilfssätze `finite_bad_coset`, `finite_bad_pencil`, `choose_pencils`, privat).

**7c. Wortlaut.** Für gutes λ: dim EE ≤ 2R(λ); rk(u_{e_i}|_Y auf T) ≤ ν(λ) für i = 1, 2; rk(u_{e_i}|_Y auf V₀) ≤ ν(λ).

**Beweis.** dim EE ≤ R(e_1) + R(e_2) ≤ 2R(λ) nach (ii). Die Y-Ränge auf T und V₀ sind höchstens die auf H, nach (iii) höchstens der von u_λ|_Y auf H, und H ⊆ H_λ. □

**Lean.** `rank_EE_le` (`YB/SlopeQuadratic.lean`); `tErrY_rank_le_nu` (`YB/SlopeRestProfiles.lean`); der dritte Teil steht im Beweis von `s_le_R43` (`YB/SlopeKappa.lean`).

### Schritt 8: Q19 ohne Halbierung

**Wortlaut.** Im bewegten Rahmen gilt für jede Richtung λ ∈ F², bei der c_λ nirgends auf Ω verschwindet:

  B + R(λ) ≤ 2g + 4d − ν(λ).

**Beweis.** B + R = rk F_λ|_H (3g) ≤ rk F_λ = ε + σ (6h) ≤ (g + 2d) + (g + 2d − ν) nach 6f und 6g. □

**Lean.** `bE_add_rE_le_nu`, `YB/SlopeKappa.lean`.

### Schritt 9: C_T und κ

**Wortlaut.** κ ≤ B und κ + 2t ≤ B + dim EE.

**Beweis.** κ ist die Dimension eines Bildes von ψ(H), also ≤ B. Nach 3e liegt C_T in ψ(H) + (u_{e_1}(T) + u_{e_2}(T))|_Ω, und die zweite Summe hat Dimension ≤ dim EE (T ⊆ E). κ = dim(ψ(H) + C_T) − dim C_T, dim C_T = 2t (3f). Also κ + 2t ≤ B + dim EE. □

**Lean.** `CT`, `finrank_CT`, `kappa`, `kappa_le_bE`, `kappa_add_two_T_le` (`YB/SlopeKappa.lean`); `tPair`, `tErr`, `tPair_range_le`, `T_map_le_range` (`YB/SlopeRestProfiles.lean`).

### Schritt 10: Lemma R43

**Wortlaut.** Für ein Verfahren mit (SC) und eine gute Richtung λ gilt s ≤ t + 3κ + 4ν(λ).

**Beweis.** Wähle eine lineare Abbildung ρ : K^r → T × T mit ρ(c_1x + c_2y) = (x, y) (3f, Komplement zu C_T). Auf V₀ betrachte die sieben linearen Abbildungen

| | Abbildung | Rang |
|---|---|---|
| C1 | h ↦ [ψ(h)] ∈ K^r/C_T | ≤ κ |
| C2 | h ↦ [ψ(a_1h)] | ≤ κ |
| C3 | h ↦ [ψ(a_2h)] | ≤ κ |
| C4 | h ↦ u_1(h)\|_Y | ≤ ν (7c) |
| C5 | h ↦ u_2(h)\|_Y | ≤ ν (7c) |
| C6 | h ↦ u_1(y(h))\|_Y mit (x(h), y(h)) = ρ(ψ(h)) | ≤ ν (7c) |
| C7 | h ↦ u_2(x(h))\|_Y | ≤ ν (7c) |

(C2, C3 sind definiert, weil a_ih ∈ H für h ∈ V₀.) Der gemeinsame Kern V₀* hat nach siebenmaliger Rang-Nullität Dimension ≥ s − 3κ − 4ν. Sei h ∈ V₀*. Nach C1 bis C3 ist ψ(h) = c_1x + c_2y, ψ(a_1h) = c_1x′ + c_2y′, ψ(a_2h) = c_1x″ + c_2y″ mit x, y, x′, y′, x″, y″ ∈ T, und (x, y) = ρ(ψ(h)).

1. 3d für λ = e_1 und C4: u_1(h)|_Y = 0, also u_1(h)|_Ω = u_1(h) ∈ K′. Einsetzen gibt c_1(x′ − a_1x + h) + c_2(y′ − a_1y) = u_1(h) ∈ K′. Beide Klammern liegen in H (T ⊆ V₀). Nach 3f ist y′ = a_1y.
2. y′ ∈ T ⊆ E, also ψ(a_1y) = 0. Nach 3e ist c_1y = u_1(y)|_Ω, und nach C6 ist u_1(y)|_Y = 0, also c_1y = u_1(y) ∈ K′. Nach 3f ist y = 0.
3. Ebenso mit λ = e_2, C5 und C7: c_1(x″ − a_2x) + c_2(y″ − a_2y + h) ∈ K′, also x″ = a_2x, ψ(a_2x) = 0, c_2x = u_2(x) ∈ K′ und x = 0.
4. Damit ψ(h) = 0, also h ∈ E ∩ V₀ = T. V₀* bettet sich in T ein: s − 3κ − 4ν ≤ t. □

Es wird nicht durch 2 geteilt.

**Lean.** `s_le_R43` mit `liftW`, `T_zero_of_lift`, `finrank_le_inf_ker_add`, `YB/SlopeKappa.lean`.

### Schritt 11: Elimination bis 402·m ≤ 83·r

Im bewegten Rahmen sei λ gut.

**11a. Wortlaut (C8).** 3s ≤ 8g + 16d − 2ν − R.

**Beweis.** R43 und κ ≤ B + dim EE − 2t (Schritt 9) geben s ≤ 3B + 3·dim EE − 5t + 4ν. Mit t ≥ s − B (3g) folgt 6s ≤ 8B + 3·dim EE + 4ν. Mit dim EE ≤ 2R (7c) und B ≤ 2g + 4d − ν − R (Schritt 8): 6s ≤ 8(2g + 4d − ν − R) + 6R + 4ν = 16g + 32d − 4ν − 2R. □

**Lean.** `three_s_le`, `YB/SlopeKappa.lean`.

**11b. Wortlaut (C1).** 18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x.

**Beweis.** DIM2 mal 3: 15s = 9m − 24x + 30g + 45d + 45e + 15h*. C8 mal 5: 15s ≤ 40g + 80d − 10ν − 5R. Also 9m ≤ 24x + 10g + 35d − 45e − 15h* − 10ν − 5R. Verdoppeln und 2d = x − v − g − 2e − h* (DIM1) einsetzen. □

**Lean.** `weighted_C1`, `YB/SlopeKappa.lean`.

**11c. Wortlaut.** Unter `Moves alg M` und (SC) für M gilt 402·m ≤ 83·r (in ℤ).

**Beweis.** F = k(z) ist unendlich (G14). Nach 7b mit dem Körper F selbst gibt es ein gutes λ = (1, t), t ∈ F. Nach 11b und 5c ist 18m ≤ 83x = 83(5r − 24m), also 2010m ≤ 415r und 402m ≤ 83r. □

**Lean.** `slope_402_83_moving`, `YB/SlopeKappa.lean`.

### Schritt 12: Länge jedes Verfahrens und Rangbrücke

**12a. Wortlaut.** Jedes Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K erfüllt 402·m ≤ 83·r.

**Beweis.** 1a gibt ein Verfahren der Länge r′ ≤ r mit (SC) über k = K(w). 1b gibt dazu M über k(z) mit (SC) und `Moves`. 11c gibt 402m ≤ 83r′ ≤ 83r. □

**Lean.** `YangBounds.slope_402_83_algorithm_length`, `YB/SlopeKappa.lean`.

**12b. Wortlaut.** 402·m ≤ 83·R_K(⟨3,2,m⟩) mit dem Rangbegriff des Hauptbaums.

**Beweis.** G17 gibt ein Verfahren der Länge R_K(⟨3,2,m⟩); 12a. □

**Lean.** `YangBounds.lower_bound_slope_402_83`, `YB/SlopeKappa.lean`.

**12c. Endsatz.** Nach G18 stimmen die Rangbegriffe überein; 12b. □

**Lean.** `MatMulRank.rank_three_two_slope_402_83`, `MR/SolutionSlope40283.lean`; Aussage in `MR/ChallengeSlope40283.lean`.

---

## 4. Kettendateien und ihr Anteil am Weg

Aus dem Lean-Text gelesen, nicht von Lean erzeugt.

| Datei | Auf dem Weg benutzt | Nur importiert oder nicht auf dem Weg |
|---|---|---|
| `YB/SlopePolynomial.lean` | `exists_parameter_derivation` | `eq_zero_of_quadratic_jet`, `linear_form_chain_zero`, `differentiate_evaluated_relation` |
| `YB/SlopeFrame.lean` | `z`, `shearedA`, `Q`, `pLinear`, `Moves`, `moving_frame_coordinates`, `exists_moving_frame` | – |
| `YB/SlopeErrorSpace.lean` | `direction`, `P`, `projectedMul`, `image`, `g`, `d`, `syzygy_dimension` | `E`, `B`, `projected_b_surjective`, `error_projection_identity`, `projected_c_span_bound`, `error_space_dimension` |
| `YB/SlopeMovingRelations1.lean` | `dot` | die Jet-Aussagen `relation_jets`, `identical_chain_zero`, `first_error_kernel`, `dotted_relations` |
| `YB/SlopeDimensions.lean` | `s`, `v`, `e`, `hStar`, `x`, `slope_dimension_identities`, `koszul_defects_nonneg` | `g_add_two_d_le_x` |
| `YB/SlopeBrentFixed.lean` | Schritte 3a, 3b, 6a, 6c, 6d | – |
| `YB/SlopeBrentMoving.lean` | `epsilon`, `moving_brent_range`, `moving_direction_bound` | übrige Sätze, darunter die mit `hTwo` |
| `YB/SlopeQuadratic.lean` | `psi`, `HE`, `bE`, `uOnH`, `uOnHE`, `rE`, `EE`, `nu`, `a_mul_H_mem_J`, `rank_directional_H_eq`, `GoodDirection`, `rank_EE_le`, `exists_good_direction` | übrige Sätze, darunter der quadratische Zeuge und die Sätze mit `hTwo` |
| `YB/SlopeQuadraticBound.lean` | keine | ganze Datei |
| `YB/SlopeGrowth.lean` | keine | ganze Datei |
| `YB/SlopeGrowthTwo.lean` | keine | ganze Datei |
| `YB/SlopeFiberK52.lean` | `c_comb_injective` | übrige Datei |
| `YB/SlopeHasse.lean` | `exists_hasse_pair`, `second_hasse_relation`, `moving_second_brent_range'` | Sätze zu d = 0 |
| `YB/SlopeOmega.lean` | Schritte 6b, 6c, 6e, 6h, 4c, `lVec_mul_mem_f0N` | Sätze zu 198/41 |
| `YB/SlopeRestProfiles.lean` | `V0H`, `Tsp`, `liftH`, `psi_liftH`, `c_mul_T_eq`, `tPair`, `tErr`, `tErrY` und die Sätze aus 3e, 3f, 3g, 7c, 9 | Sätze zu 150/31 und m ≥ 17 |
| `YB/SlopeTwentyOne.lean` | `lVec_direction`, `cLam_direction`, `psi_liftH_eq`, `uOnH_mem_Kprime`, `onSet_Om_of_Y_zero`, `c_comb_Kprime`, `finrank_range_tPair`, `Xsp`, `nu_add_sigma_le` | Sätze zu m = 21 und m ≥ 17 |
| `YB/SlopeKappa.lean` | ganze Datei | – |

---

## 5. Abweichungen zwischen Prosa und Lean

Maßgeblich ist Lean. Die Abweichungen ändern die Lean-Aussagen nicht.

1. **Ziel des Bauplans.** `erkundung/steigung-bauplan/bauplan.md` §1, §4 und §5 zielen auf `2115 * m ≤ 440 * tensorRank K 3 2 m` mit Voraussetzung `(2 : K) ≠ 0`. Der Endsatz hat 402/83 und keine Voraussetzung an die Charakteristik. Der Transport von 2 ≠ 0 in §4, Schritte 1 und 3, kommt in Lean nicht vor.
2. **Weg des Bauplans.** Auf dem Weg liegen aus dem Bauplan nur §3 (Wahl von `RatFunc`), §4 (Körperwechsel), S-03, S-05, S-06 und S-07 bis S-09. Die Fehlerraum-Aussagen S-10 bis S-13, die Jet-Aussagen S-14 bis S-20 (s ≤ 6ε) und S-21 bis S-25 sind nicht auf dem Weg. Die zugehörigen Deklarationen stehen in Abschnitt 4 in der rechten Spalte, soweit sie in den Kettendateien liegen.
3. **Zweite Ableitung.** Für w_B(ker u_B) ⊆ S ∩ U (Schritt 4b) benutzt Lean die zweite Hasse-Ableitung (`exists_hasse_pair`), nicht zweimal die Derivation D. Die genannten Quellen enthalten diesen Schritt nicht als Beweis; `chatgpt-gegenlesung-r43.md` §0 nennt nur den Eingang „u_B … im bewegten Rahmen sogar in S“. Die Prosa in 4a und 4b ist aus dem Lean-Text geschrieben.
4. **Beweise von ε ≤ g + 2d und ν + σ ≤ g + 2d.** `claudecode-606-char2.md` §2.1 und `chatgpt-gegenlesung-r43.md` §5.1 nennen die Sätze nur mit Namen. Die Prosa in 6a bis 6g ist aus dem Lean-Text geschrieben.
5. **Paarschranke.** `claudecode-606-char2.md` §2.1 und die Tabelle in `chatgpt-gegenlesung-r43.md` §5.1 schreiben rk F_λ|_H ≤ ε + σ dem Satz `pair_rank_bound` zu. In Lean sagt `pair_rank_bound` rk F_λ ≤ 2g + 4d. Der Weg benutzt stattdessen `finrank_pair_eq'` (rk F_λ = ε + σ) und die Einschränkung von H_λ auf H (Schritt 8).
6. **κ.** `claudecode-606-char2.md` §2.3 definiert κ := dim(ψ(H) + C_T) − 2t. Lean definiert κ als Dimension des Bildes von ψ(H) in K^r/C_T (`Brent.kappa`), wie `chatgpt-gegenlesung-r43.md` §1.1. Lean enthält nur die beiden benutzten Schranken, keine Aussage über die Gleichheit mit der ersten Fassung.
7. **C_T.** Die Prosa schreibt C_T ⊆ ψ(H) + EE|_Ω. Lean zeigt C_T ⊆ ψ(H) + (u_{e_1}(T) + u_{e_2}(T))|_Ω und schätzt die Dimension der zweiten Summe durch dim EE ab.
8. **Gute Richtung.** `chatgpt-gegenlesung-r43.md` §5.1 begründet den Rang ≤ ν in C4, C5 mit einer Eigenschaft der guten Richtung. In Lean ist diese Eigenschaft Teil der Definition `GoodDirection` (Bedingung (iii)); `exists_good_direction` liefert sie. Die Richtung ist λ = (1, t) mit t aus dem Körper F = k(z) selbst, nicht eine Konstante aus k. Die Schritte 4 und 6 gelten in Lean für jede Richtung λ ∈ F².
9. **R43, Schritt 1.** `chatgpt-gegenlesung-r43.md` §1.2 folgert aus der Paar-Injektivität x′ − a_1x + h = 0 und y′ = a_1y. Lean benutzt nur y′ = a_1y (und in Richtung 2 nur x″ = a_2x).
10. **Reihenfolge im Körperwechsel.** `chatgpt-gegenlesung-r43.md` §5.2 nennt „nach Entfernen von Nullsummanden Körperwechsel“. Lean hebt zuerst nach K(w) und streicht dann die Summanden mit α_t = 0 (Schritt 1a). Der bewegte Rahmen liegt über K(w)(z).
11. **DIM2.** Die genannten Abschnitte von `chatgpt-gegenlesung-r43.md` schreiben DIM2 nicht aus, sondern DIM3: 5n = 3m − 3x + 5g + 5d + 5e. Lean benutzt DIM2 in der Form von Schritt 5b. Mit n = s + v und DIM1 sind beide Formen gleichwertig.
12. **Namensgleichheiten.** Gleiche Zeichen bezeichnen in den Quellen Verschiedenes:
    - E: im Bauplan §5 und in `Slope.E` (`YB/SlopeErrorSpace.lean`) ist E = im u_1 + im u_2; in `claudecode-606-char2.md`, `chatgpt-gegenlesung-r43.md` und in dieser Datei ist E = ker ψ (`HE`).
    - ε: im Bauplan §5 ist ε = dim E (Fehlerraum); in dieser Datei ist ε = rk u_λ auf H_λ (`epsilon`).
    - W: im Bauplan S-16 ein Kern; in `chatgpt-gegenlesung-r43.md` §0 ist W = V₀.
    - B: im Bauplan §5 und in `Slope.B` die projizierte b_0-Abbildung; in dieser Datei B = dim ψ(H) (`bE`).
    - κ: `K327.kappa` und `Slope.errorKappa` sind π(j) − b_0j; `Brent.kappa` ist κ aus R43.
    - g: `Slope.g` ist der Defekt; `YangN3Teil3.g` ist eine lineare Abbildung.

---

## 6. Quellen

- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2.3 (Lemma R43)
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §1, §5, §6
- `erkundung/steigung-bauplan/bauplan.md` §3 bis §7
- die 17 Kettendateien und die Aussagen- und Lösungsdatei nach der Tabelle in `PROTOKOLL.md`, Abschnitt 3, Stufe 13, und die in Abschnitt 2 genannten Dateien des Hauptbaums

Die Quellen unter `erkundung/` gelten in Stufe 13 nicht als gegeben.
