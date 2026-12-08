# Auftrag S15-R3-B: Stellen der Wegprüfung in `lean/prosa/s15_steigung_weg.md`

Gegenstand: die Wegdatei `lean/prosa/s15_steigung_weg.md` auf `stufe15`, gelesen bei `3b39139`. Verglichen mit dem Lean-Text unter `lean/YangBounds/` und `lean/MatMulRank/` auf demselben Commit. Die sechs Dateien [63], [63-2], [KE], [QK], [QR], [63F] unter `lean/YangBounds/` sind dort byte-gleich mit ihren Quellen unter `erkundung/steigung-150-31/lean/paket-20` bis `paket-24` (mit `cmp` geprüft). Maßgeblich ist Lean. Keine Lean-Datei ist geändert, nichts unter `erkundung/`. Die Wegdatei setzt weiterhin keinen Status.

Eingeblendet war mir das Projektgedächtnis (Index `MEMORY.md`); es enthält nach seinem eigenen Wortlaut nichts über Behauptungen, Beweise oder Status. Für diesen Auftrag habe ich nichts daraus benutzt.

## Ergebnis je Stelle

| Nr. | Stelle | Befund am Lean-Text | Änderung |
|---|---|---|---|
| 1 | 26h, Punkt 1 | Der Verweis „26g.1 für g“ war zirkulär: 26g.1 setzt f ∈ 𝒟₀ voraus. `sharp_mem_D0` benutzt für die Diagonalgleichung von g auf Ω nur `input_of_mem_E0V` mit `hasse_mem_E0V`, also eine Aussage über jedes einzelne g_i = q_z(ξ_i^[1]) ∈ E₀. | berichtigt |
| 2 | 27a | Gleiches Problem bei „26g.1 für die Eingaben ξ_i^[2]“. `D_mul_w_omega` benutzt `input_of_mem_E0V` mit `hasse_mem_E0V` für q_z(ξ_i^[2]) ∈ E₀. | berichtigt |
| 3 | 29a.2 | j ist auf H³ erklärt (`jDiag : (Fin 3 → H M) → …`). In 29a.2 ist x ∈ W, und gezeigt ist nur a₁²x ∈ J (`a_sq_mul_mem_J`), nicht a₁²x ∈ H. Lean benutzt `jRet M x = ![a₁²x, a₁x, 0]` für x ∈ V, nicht `jDiag`; `jRet_mem_J30` verlangt x ∈ V₀. Die Brücke zu j ist `jDiag_retTriple`: aus g = a₁²h folgt `jDiag M (retTriple g h) = jRet M h`. | berichtigt |
| 4 | Abschnitt 1, Zeile p, q_raw, q_z | Falsch für q_z. In Lean haben nur p und q_raw Matrizen mit Einträgen in k (`pMat`, `qMat`, `pLinear_eq_mulVec`, `qRaw_eq_mulVec`); `Q` ist `linearCombination (qCoeff alg) − z • pLinear alg` (`YB/SlopeFrame.lean`), und `Q_apply_raw` gibt q_z = q_raw − z·p an jeder Stelle. Schritt 26b war schon richtig (dort nur p, q_raw, F_Ω). | berichtigt |
| 5 | 33c | Abgleich mit `MR/SolutionBundle6313.lean` (seit PR 735): Der Beweis ist `rw [tensorRank_eq_yangBounds]; exact YangBounds.lower_bound_slope_63_13 K m`, also G18 und 33b, wie die Wegdatei es beschreibt. Die Aussage stimmt im Wortlaut mit `MR/ChallengeBundle6313.lean` und mit Abschnitt 0 überein. `YangBounds.lower_bound_slope_63_13` in [63F] hat dieselbe Gestalt über `YangBounds.tensorRank`. Der Satz `rank_three_two_yang_plus_one` in derselben Datei liegt nicht auf dem Weg. | Vermerk „Abgleich steht aus“ ersetzt durch den Abgleich |

## Änderungen im Wortlaut

### Zu Stelle 1 und 2: Komponentengleichung als Zusatz in 26e

Die Gleichung q_z ξ(t) = −A₀(z)(t)·F_Ω(ξ)(t) für ein einzelnes q_z ξ ∈ E₀ steht jetzt als Zusatz zu 26e, mit Beweis und mit `input_of_mem_E0V` als Lean-Namen. Lean leitet `input_of_mem_E0V` über `mem_E0V_iff` (26e) her; darum steht der Zusatz bei 26e und nicht bei 26d.

26e, Wortlaut, neu angefügt:

> *Komponentengleichung.* Ist q_z ξ ∈ E₀, so gilt an jeder Stelle t ∈ Ω: q_z ξ(t) = −A₀(z)(t)·F_Ω(ξ)(t). Das ist eine Aussage über ein einzelnes Element von E₀; sie verlangt kein Tripel in 𝒟₀.

26e, Beweis, angefügt vor „□“:

> Komponentengleichung: Nach „⇒“ gibt es η mit η₀ = ξ und LiftSys(η); die Gleichungen für i = 0 auf Ω sind p(ξ)(t) = B₀(t)φ(t) und q_raw(ξ)(t) = −A₀(t)φ(t) mit φ = F_Ω(ξ). Mit q_z = q_raw − z·p (26b) folgt q_z ξ(t) = −(A₀(t) + z·B₀(t))·φ(t) = −A₀(z)(t)·φ(t).

26e, Lean, alt: „`LiftSys`, `mem_E0V_iff`, `liftSys_Q` [KE].“
neu: „`LiftSys`, `mem_E0V_iff`, `liftSys_Q`, Komponentengleichung `input_of_mem_E0V` [KE].“

26g, Beweis von 1, alt: „1: f_i ∈ E₀ und 26d geben f_i = …“
neu: „1: f_i ∈ E₀ und die Komponentengleichung aus 26e geben f_i = …“

26h, Punkt 1, alt:
> … und g_i = −A₀(z)·F_Ω(ξ_i^[1]) (26g.1 für g) folgt Σ a_i²g_i = 0 an jeder Stelle von Ω.

neu:
> … und g_i = −A₀(z)·F_Ω(ξ_i^[1]) (Komponentengleichung aus 26e, angewandt auf jedes einzelne g_i = q_z(ξ_i^[1]) ∈ E₀; g ∈ 𝒟₀ wird dafür nicht gebraucht) folgt Σ a_i²g_i = 0 an jeder Stelle von Ω.

26h, Lean, alt: „`sharp_mem_D0` [KE]; dabei `hasse_one_sq_mul`, `hasse_one_eq`, `hasse_zero_eq`.“
neu: „`sharp_mem_D0` [KE]; dabei `hasse_one_sq_mul`, `hasse_one_eq`, `hasse_zero_eq`, und für Punkt 1 `input_of_mem_E0V` mit `hasse_mem_E0V`.“

27a, Beweis, alt: „Nach 26i und 26g.1 für die Eingaben ξ_i^[2] ist …“
neu: „Nach 26i und der Komponentengleichung aus 26e für die einzelnen Elemente q_z(ξ_i^[2]) ∈ E₀ (26f) ist …“

27a, Lean, alt: „`D_mul_w_omega` [KE]; dabei `hasse_two_sq_mul`, `hasse_one_shear`, `Bcoeff_sq`.“
neu: „`D_mul_w_omega` [KE]; dabei `hasse_two_sq_mul`, `hasse_one_shear`, `Bcoeff_sq`, `input_of_mem_E0V` mit `hasse_mem_E0V`.“

Die Hasse-Ableitung von 26g.1 in 26h und 27a bleibt; dort ist 26g.1 auf f ∈ 𝒟₀ angewandt, und f ∈ 𝒟₀ ist Voraussetzung (in Lean `D0_omega_eq hm hf hξ`).

### Zu Stelle 3: j_ret statt j(τ(x))

Abschnitt 1, Tabelle, alt:
> | τ(f) | das Rückkehrtripel (a₁²f, f, 0) | `retTriple`, `jRet` [QR] |
> | F₁, M₁, M₁⁰ | F₁ = {f ∈ E₀ ∩ W : a₁f ∈ W}; M₁ = {f ∈ F₁ : a₁²f ∈ E₀}; M₁⁰ = {f ∈ M₁ : u_B(j(τ(f)))\|_Y = 0} | `Fret`, `Mret`, `Mret0` [QR] |

neu:
> | τ(f) | das Rückkehrtripel (a₁²f, f, 0), ein Element von H³ nur, wenn a₁²f ∈ H; Lean übergibt es als (g, h, 0) mit g, h ∈ H und g = a₁²h | `retTriple` [QR] |
> | j_ret(x) | (a₁²x, a₁x, 0) für x ∈ V; ist a₁²x ∈ H und x ∈ H, so ist j_ret(x) = j(τ(x)) | `jRet`, `jDiag_retTriple` [QR] |
> | F₁, M₁, M₁⁰ | F₁ = {f ∈ E₀ ∩ W : a₁f ∈ W}; M₁ = {f ∈ F₁ : a₁²f ∈ E₀}; M₁⁰ = {f ∈ M₁ : u_B(j_ret(f))\|_Y = 0}; für f ∈ M₁ ist j_ret(f) = j(τ(f)) | `Fret`, `Mret`, `Mret0` [QR] |

29a.2, Wortlaut, alt:
> 2. Für x ∈ W liegt j(τ(x)) = (a₁²x, a₁x, 0) in J³₀, und x ↦ u_B(j(τ(x)))|_Y ist linear auf W. Es gilt dim P ≤ dim{x ∈ P : u_B(j(τ(x)))|_Y = 0} + q_Y.

neu:
> 2. Für x ∈ W liegt j_ret(x) = (a₁²x, a₁x, 0) in J³₀, und x ↦ u_B(j_ret(x))|_Y ist linear auf W. Es gilt dim P ≤ dim{x ∈ P : u_B(j_ret(x))|_Y = 0} + q_Y.
>
> Hier steht j_ret und nicht j(τ(x)): j ist nur auf H³ erklärt, und für x ∈ W ist a₁²x ∈ J gezeigt, nicht a₁²x ∈ H. Gleich j(τ(x)) ist j_ret(x) erst, wenn a₁²x ∈ H (29f, dort a₁²x ∈ E₀).

29a, Beweis von 2, alt: „2: a₁²x ∈ J (wie in 28f), a₁x ∈ J (W11), und die Syzygie …“
neu: „2: a₁²x ∈ J (wie in 28f), a₁x ∈ J (W11), 0 ∈ J, und die Syzygie …“ (entspricht den drei Fällen von `jRet_mem_J30`)

29f, Wortlaut, alt: „Seien g, h ∈ E₀ mit g = a₁²h, h ∈ W und u_B(j(τ(h)))|_Y = 0.“
neu: „Seien g, h ∈ E₀ mit g = a₁²h, h ∈ W und u_B(j_ret(h))|_Y = 0.“ (in Lean `hY : retY M _ hTwo ⟨h, hW⟩ = 0` in `ret_mem_D0`)

29f, Beweis, alt:
> Die Komponenten liegen in E₀. Die Diagonalgleichung ist g + a₁²h = 2a₁²h = 0. u₁(h) = 0, u₂(0) = 0. j(τ(h)) = (a₁²h, a₁h, 0) ∈ J³₀ (29a.2), sein u_B verschwindet …

neu:
> Die Komponenten liegen in E₀ ⊆ H, also τ(h) = (g, h, 0) ∈ H³. Die Diagonalgleichung ist g + a₁²h = 2a₁²h = 0. u₁(h) = 0, u₂(0) = 0. Wegen g = a₁²h ist j(τ(h)) = (g, a₁h, 0) = j_ret(h) (`jDiag_retTriple`), und j_ret(h) ∈ J³₀ nach 29a.2, da h ∈ W; sein u_B verschwindet …

29f, Beweis, alt: „Für f ∈ M₁⁰ ist g = a₁²f ∈ E₀, also c₁²f = w(τ(f)) ∈ ℳ;“
neu: „Für f ∈ M₁⁰ ist g = a₁²f ∈ E₀ und u_B(j_ret(f))|_Y = 0, also c₁²f = w(τ(f)) ∈ ℳ;“

### Zu Stelle 4: Abschnitt 1, Zeile p, q_raw, q_z

alt:
> | p, q_raw, q_z | Eingabeabbildungen F^m → V mit konstanten Matrizen: p(ξ) = Σ ξ_k p_k, q_raw(ξ) = Σ ξ_k q_k, q_z(ξ) = q_raw(ξ) − z·p(ξ); J = q_z(F^m) und π(q_z ξ) = p(ξ) | `pLinear`, `qRaw` [KE], `Q` (`YB/SlopeFrame.lean`) |

neu:
> | p, q_raw, q_z | Eingabeabbildungen F^m → V: p(ξ) = Σ ξ_k p_k und q_raw(ξ) = Σ ξ_k q_k haben Matrizen mit Einträgen in k (`pMat`, `qMat`); q_z(ξ) = q_raw(ξ) − z·p(ξ) hat die Matrix mit den Einträgen q_k(t) − z·p_k(t), die nicht in k liegen, und vertauscht daher nicht mit der Hasse-Ableitung; J = q_z(F^m) und π(q_z ξ) = p(ξ) | `pLinear`, `qRaw` [KE], `Q` (`YB/SlopeFrame.lean`) |

Dass q_z nicht mit der Hasse-Ableitung vertauscht, zeigt 28c: (q_z η)^[1] = q_z(η^[1]) − p(η). Die Einträge q_k(t) − z·p_k(t) liegen nicht in k, sobald p_k(t) ≠ 0.

### Zu Stelle 5: Schritt 33c

33c, Lean, alt:
> `MatMulRank.rank_three_two_slope_63_13`, `MR/SolutionBundle6313.lean` (über `MatMulRank.tensorRank_eq_yangBounds`, `MR/Solution.lean`); Aussage in `MR/ChallengeBundle6313.lean`. Diese beiden Dateien lagen beim Schreiben dieser Wegdatei auf `stufe15` noch nicht vor. Name, Aussage und Beweisgang sind hier aus `PROTOKOLL.md`, Abschnitt 3, Stufe 15 („Ziel“ und „Neue Dateien“) übernommen, nicht aus dem Lean-Text. Der Abgleich mit dem Lean-Text steht aus.

neu:
> `MatMulRank.rank_three_two_slope_63_13` in `MR/SolutionBundle6313.lean`; Aussage in `MR/ChallengeBundle6313.lean`. Beide Dateien sind auf `stufe15` bei `3b39139` (nach dem Merge von PR 735) gelesen. Der Beweis in der Lösungsdatei ist
> ```lean
> theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
>     63 * m ≤ 13 * tensorRank K 3 2 m := by
>   rw [tensorRank_eq_yangBounds]
>   exact YangBounds.lower_bound_slope_63_13 K m
> ```
> also genau der Schritt „G18, dann 33b“: `MatMulRank.tensorRank_eq_yangBounds` (`MR/Solution.lean`, G18) ersetzt den Rang der Aussagen-Datei durch `YangBounds.tensorRank`, und `YangBounds.lower_bound_slope_63_13` ([63F], 33b) schließt. Die Aussage in der Lösungsdatei hat denselben Wortlaut wie in `MR/ChallengeBundle6313.lean` und wie in Abschnitt 0. Die Lösungsdatei importiert `MatMulRank.Definitions`, `MatMulRank.Solution`, `MatMulRank.YangPlusOneBundle` und `YangBounds.SlopeSixtyThreeFinal`. Der zweite Satz der Datei, `MatMulRank.rank_three_two_yang_plus_one` (über `MatMulRank.yang_plus_one_from_twelve`, `MR/YangPlusOneBundle.lean`), liegt nicht auf diesem Weg. Ob die Aussage und die Definitionen, auf denen sie steht, mit `MR/ChallengeBundle6313.lean` übereinstimmen, prüft der Comparator (`lean/comparatorBundle6313.json`), nicht diese Datei.

Kopf der Wegdatei, alt: „Die Dateien des Hauptbaums sind auf demselben Commit gelesen.“
neu: „Die Dateien des Hauptbaums sind auf demselben Commit gelesen, außer `MR/SolutionBundle6313.lean` und `MR/ChallengeBundle6313.lean`, die bei `3b39139` gelesen sind (Schritt 33c).“

Abschnitt 6, Quellen, alt: „für Schritt 33c `PROTOKOLL.md`, Abschnitt 3, Stufe 15“
neu: „für Schritt 33c `lean/MatMulRank/SolutionBundle6313.lean` und `lean/MatMulRank/ChallengeBundle6313.lean` auf `stufe15` bei `3b39139`“

## Nicht geändert

- 26g.1 selbst: für f ∈ 𝒟₀ ist es richtig (`D0_omega_eq`). Die Stellen 29e und 27b, die 26g.1 auf f bzw. auf g = f^♯ ∈ 𝒟₀ anwenden, bleiben, weil dort die Zugehörigkeit zu 𝒟₀ schon gezeigt ist (26h).
- 26b: nannte schon nur p, q_raw und F_Ω als konstant.
- Lean-Dateien, `erkundung/`, `main`.
