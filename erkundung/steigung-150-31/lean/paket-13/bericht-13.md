Außerhalb der Stufen, ungeprüft, kein Status.

# Paket 13: Steigung 198/41 ohne 2 ≠ 0

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-198-41.md`. Grundlage ist `main` bei `cf749b47849aaabf8be35a78fcd256c8c781448d` (Merge von PR #516). Einzelne Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Prosa-Vorlage: `erkundung/char2-allgemein/chatgpt-omega-defekt.md` §2 und §4 mit der Lesenotiz `pruefung-chatgpt-omega-defekt.md`, dazu `chatgpt-kernungleichung.md` §2.4. Lean-Muster: `paket-12/` und `paket-11/`.

## Ergebnis in Kürze

**hergeleitet (Prosa)** — Alle drei Schritte sind in Lean umgesetzt, ohne `(2 : K) ≠ 0` und ohne `sorry`. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`.

1. `omega_projection_bound`: im skalierten festen Rahmen `dim P(K^Ω) ≤ g + d`. Ohne FE, ohne bewegten Rahmen. Abweichung: Der Satz setzt `[Infinite K]` voraus. Die Fassung `omega_projection_bound_of_dir` mit einer Richtung `λ`, für die `c_λ` auf Ω nirgends verschwindet, gilt über jedem Körper (siehe „Abweichungen“).
2. Im bewegten Rahmen: `p_λ ≤ g + d`, `σ ≤ g + 2d`, `ε + σ ≤ 2g + 4d` für jede Richtung `λ ∈ F²` und `s ≤ 4g + 8d`. Ohne FE.
3. `198 · m ≤ 41 · R_K(⟨3,2,m⟩)` für jeden Körper `K` und jedes `m`.

Kein Prosa-Schritt ist gescheitert. Zwei Befunde stehen unter „Befunde zur Prosa“.

## Neue Dateien

**hergeleitet (Prosa)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-13/`.

| Datei | Modul beim Bau | Inhalt |
| --- | --- | --- |
| `SlopeOmega.lean` | `YangBounds.SlopeOmega` | Schritte 1 bis 3 |
| `ChallengeSlope19841.lean` | `MatMulRank.ChallengeSlope19841` | Hauptsatz, Satzplatz mit `sorry` |
| `SolutionSlope19841.lean` | `MatMulRank.SolutionSlope19841` | Hauptsatz, Beweis |
| `bericht-13.md` | — | dieser Bericht |

## Sätze

**hergeleitet (Prosa)** — Namensraum `YangBounds.Slope.Brent`, wenn nicht anders angegeben. Zeilen beziehen sich auf `SlopeOmega.lean`.

| Lean-Name | Zeile | Kopf (gekürzt) |
| --- | --- | --- |
| `projected_l_dim'` | 62 | `Scaled M → dim P(a_λ K″) ≤ d`, Kopie des privaten `projected_l_dim` |
| `projected_c_mul_ap` | 87 | `P(c_λ · aᵢ · p_k) ∈ P(a_λ K″)` |
| `projected_c_top_bound` | 110 | `dim P(c_λ · V) ≤ g + d`, für jedes `λ ∈ K²` |
| `omega_le_c_image` | 155 | `c_λ ≠ 0` auf Ω ⇒ `P(K^Ω) ≤ P(c_λ · V)` |
| `omega_projection_bound_of_dir` | 169 | `Scaled M`, `c_λ ≠ 0` auf Ω ⇒ `dim P(K^Ω) ≤ g + d` |
| `omega_projection_bound` | 178 | `[Infinite K]`, `Scaled M` ⇒ `(finrank K ((KOn (Om M)).map (P M)) : ℤ) ≤ g M + d M` |
| `projected_error_budget'` | 187 | `E ≤ S`, `P(b₀E) ≤ C` ⇒ `dim E ≤ dim C + d`, Kopie des privaten `projected_error_budget` |
| `b0_image_Usp_le` | 203 | `E ≤ U` ⇒ `P(b₀E) ≤ P(K^Ω)` |
| `finrank_pair_eq'` | 211 | `rk(f, g) = rk f + dim g(ker f)`, Kopie des privaten `finrank_pair_eq` |
| `lVec_mul_mem_f0N` | 243 | `h ∈ V₀` ⇒ `a_λ h ∈ H` |
| `v0ToHLambda`, `v0MulToHLambda` (def) | 254, 258 | `h ↦ h` und `h ↦ a_λ h` von `V₀` nach `H_λ` |
| `c_square_identity` | 263 | Identität (23): `c²h = (c + a b₀) u(h) − b₀ u(ah) + w(ah) − a w(h)` auf `V₀` |
| `v0_four_errors_injective` | 283 | `c_λ ≠ 0` auf Ω, `F_λ(h) = F_λ(ah) = 0` ⇒ `h = 0` (über `c_comb_injective`) |
| `s_le_two_pair_rank` | 312 | `c_λ ≠ 0` auf Ω ⇒ `dim V₀ ≤ 2 · rk F_λ` |
| `directional_second_mem` | 350 | `Moves`, `Scaled` ⇒ `w_λ(ker u_λ) ≤ S ⊓ U`, für jedes `λ ∈ F²` |
| `p_lambda_bound` | 367 | `p_λ = dim P(b₀ W_λ) ≤ g + d` |
| `sigma_bound` | 377 | `σ = dim W_λ ≤ g + 2d` |
| `pair_rank_bound` | 387 | `rk F_λ = ε + σ ≤ 2g + 4d` |
| `s_bound` | 398 | `Moves alg M → Scaled M → s M ≤ 4 * g M + 8 * d M` |
| `slope_198_41_moving` | 407 | `Moves alg M → Scaled M → 198 * (m : ℤ) ≤ 41 * (r : ℤ)` |
| `YangBounds.slope_198_41_algorithm_length` | 426 | jedes Verfahren der Länge `r` für ⟨3,2,m⟩ über `K` erfüllt `198 * m ≤ 41 * r` |
| `YangBounds.lower_bound_slope_198_41` | 441 | `(K) [Field K] (m) : 198 * m ≤ 41 * YangBounds.tensorRank K 3 2 m` |
| `MatMulRank.rank_three_two_slope_198_41` | Challenge:50, Solution:15 | `(K : Type u) [Field K] (m : ℕ) : 198 * m ≤ 41 * tensorRank K 3 2 m` |

**hergeleitet (Prosa)** — Die drei mit Strich gekennzeichneten Kopien (`projected_l_dim'`, `projected_error_budget'`, `finrank_pair_eq'`) und die privaten Hilfssätze `Z_le_Kpp'` (Zeile 46) und `finrank_Kprime_sup_Z'` (Zeile 50) sind wörtlich aus `paket-1/SlopeBrentFixed.lean` bzw. `paket-2/SlopeBrentMoving.lean` übernommen, weil die Vorlagen dort `private` sind. Nur die Namen tragen einen Strich.

## Aufbau

### Schritt 1: dim P(K^Ω) ≤ g + d

**hergeleitet (Prosa)** — Statt der Dualität über D = K″^⊥ und D_a benutzt der Lean-Beweis die gleichwertige direkte Fassung. Die Rechnung ist dieselbe; Annihilatoren werden nicht gebraucht.

1. Wähle `λ` mit `c_λ(t) ≠ 0` für alle `t ∈ Ω`. Dann ist `K^Ω ⊆ c_λ · V`: Für `v ∈ K^Ω` ist `v = c_λ · (v / c_λ)` (Division koordinatenweise, `x/0 = 0` in Lean). Ist `c_λ(t) = 0`, so liegt `t` nicht in Ω, also `v(t) = 0` (`omega_le_c_image`).
2. `V = K′ + span{bᵢ q_k}` (`brent_groups_gen`), und `bᵢ q_k = aᵢ p_k − (aᵢ p_k − bᵢ q_k)` mit dem zweiten Summanden in `K′`.
3. Für `aᵢ p_k` gilt `c_λ aᵢ p_k = aᵢ (b_λ p_k) − a_λ (aᵢ b₀ p_k)`. Der erste Summand liegt in `aᵢK′ ⊆ K″`, der zweite in `a_λ K″`. Also `P(c_λ aᵢ p_k) ∈ P(a_λ K″)` (`projected_c_mul_ap`). Das ist Gleichung (9) der Prosa in direkter Form.
4. Auf `K′ = S ⊕ G` mit `dim G = g` gilt `P(c_λ S) ⊆ P(a_λ K″)` (`projected_direction_on_S`, Gleichung (4) bzw. (8) der Prosa).
5. Zusammen: `P(c_λ V) ⊆ P(a_λ K″) + P(c_λ G)`, also `dim ≤ d + g` (`projected_c_top_bound`, mit `projected_l_dim'`).

**hergeleitet (Prosa)** — `omega_projection_bound` erhält die Richtung aus `exists_good_direction` (Paket 3) mit `k = K`. Das verlangt `[Infinite K]`.

### Schritt 2: p_λ, σ und s im bewegten Rahmen

**hergeleitet (Prosa)** — `directional_second_mem`: Nach `directional_factor` ist `F_λ(h) = −(brentU j, brentQ j)` für die Koszul-Syzygie `j` von `h`. Ist `u_λ(h) = 0`, so ist `brentU j = 0`, und `moving_second_brent_range'` (Paket 11) gibt `brentQ j ∈ S ⊓ U`. Also `W_λ ⊆ S ⊓ U`.

**hergeleitet (Prosa)** — `p_lambda_bound`: `b₀ U ⊆ K^Ω` (`b0_image_Usp_le`), also `P(b₀ W_λ) ⊆ P(K^Ω)`, und Schritt 1 über `F = RatFunc k` (unendlich) gibt `p_λ ≤ g + d`. `sigma_bound`: `W_λ ⊆ S`, der Kern von `P ∘ b₀` auf `S` ist `S ⊓ L₀` mit Dimension `d` (`finrank_S_inf_L0`), also `σ ≤ d + p_λ ≤ g + 2d`. `pair_rank_bound`: `rk F_λ = ε + σ` (`finrank_pair_eq'`) und `ε ≤ g + 2d` (`moving_direction_bound`).

**hergeleitet (Prosa)** — `s_bound`: Für `h ∈ V₀` liegen `h` und `a_λ h` in `H ⊆ H_λ`. Mit `u(h) = π(ah) − aπ(h) + ch` und `w(h) = b₀π(ah) − (ab₀ + c)π(h)` (Definitionen `directionalU`, `directionalW`) folgt Identität (23) durch `ring` (`c_square_identity`); der einzige Eingang ist `π`-Gleichheit `piBase(ah) = piAlong(h)`, die definitorisch gilt. Verschwinden alle vier Fehler, so ist `c_λ² h = 0`, also `h = 0` auf Ω, also `c₁ h = 0` überall (auf Y ist `c₁ = 0`), und `c_comb_injective` mit `(h, 0)` gibt `h = 0` (`v0_four_errors_injective`). Die Abbildung `h ↦ (F_λ(h), F_λ(ah))` von `V₀` nach `im F_λ × im F_λ` ist also injektiv, `s ≤ 2 rk F_λ ≤ 4g + 8d` (`s_le_two_pair_rank`). Die Richtung kommt aus `exists_good_direction` über `F`.

### Schritt 3: 198/41

**hergeleitet (Prosa)** — `slope_198_41_moving`: DIM2 `5s = 3m − 8x + 10g + 15d + 15e + 5h*` und DIM1 `x = v + g + 2d + 2e + h*` (`slope_dimension_identities`), Nichtnegativität (`koszul_defects_nonneg`), `s ≤ 4g + 8d` und `x = 5r − 24m`. Daraus `3m ≤ 8x + 10g + 25d ≤ 8x + 12,5x`, also `6m ≤ 41x`, also `198m ≤ 41r`. Lean schließt mit `omega`.

**übernommen (Quelle)** — Die Rangbrücke ist wörtlich die aus `paket-12/YangPlusOneAnyChar.lean` (`yang_plus_one_algorithm_length_any`), ohne Yangs Schranke: Körperwechsel zu `RatFunc K`, `removeZeroAlpha`, `Fam.frame_gen`, `exists_moving_frame`. `FiberProp` wird von `frame_gen` geliefert, aber nicht benutzt. Die Lösung führt mit `tensorRank_eq_yangBounds` (aus `lean/MatMulRank/Solution.lean`) auf `YangBounds.lower_bound_slope_198_41` zurück.

## Befunde zur Prosa

**hergeleitet (Prosa)** — Die Prosa-Kette (4)–(12), (14), (23)–(27) trägt in Lean ohne Lücke. Insbesondere die in der Lesenotiz offene Inklusion `P(cS) ⊆ P(aC)` aus (4) ist in Lean schon vorhanden (`projected_direction_on_S`, Paket 1), und der Rangübergang über jedem Körper geht ohne Änderung.

**hergeleitet (Prosa)** — Befund 1: Die Prosa verlangt in §4.1 eine konstante Richtung `λ`, „damit die bewegten Argumente anwendbar sind“. In Lean ist das nicht nötig. `moving_second_brent_range'` gilt auf ganz `ker brentU`, und `moving_direction_bound` gilt für jedes `l : Fin 2 → RatFunc k`. Damit gelten `p_λ ≤ g + d` und `σ ≤ g + 2d` für jede Richtung über `F`, nicht nur für konstante.

**hergeleitet (Prosa)** — Befund 2: Weder FE noch eine Erweiterung des Konstantenkörpers wird für Schritt 2 und 3 gebraucht. Die gute Richtung wird über `F = RatFunc k` selbst gewählt, das immer unendlich ist.

## Abweichungen

**hergeleitet (Prosa)** — `omega_projection_bound` trägt `[Infinite K]`. Über einem endlichen Körper gibt es nicht immer eine Richtung mit `c_λ ≠ 0` auf ganz Ω (Beispiel: über GF(2) mit den drei Paaren `(c₁, c₂) = (1,0), (0,1), (1,1)` auf Ω). Die Prosa löst das durch Tensorieren mit einer unendlichen Erweiterung. Dieser Basiswechsel (Invarianz von `g`, `d` und `dim P(K^Ω)`) ist nicht in Lean gebaut. Für Schritt 2 und 3 ist das ohne Belang, weil dort über `RatFunc k` gearbeitet wird. Über jedem Körper gilt die Fassung `omega_projection_bound_of_dir` mit gegebener Richtung.

**offen** — Eine Fassung von `omega_projection_bound` über endlichen Körpern ohne Richtungsvoraussetzung.

## Build

**übernommen (Quelle)** — Umgebung:

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`git -C .lake/packages/mathlib rev-parse HEAD`), wie in `lean/lake-manifest.json`
- `lean/lakefile.toml` und `lean/lake-manifest.json` unverändert

**übernommen (Quelle)** — `elan` kam über `elan-init.sh` aus dem GitHub-Repo `leanprover/elan`, die Toolchain als `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4`, entpackt mit dem Python-Paket `zstandard` und eingebunden mit `elan toolchain link leanprover/lean4:v4.36.0`. `lake exe cache get` holte 9117 Dateien in 1 min 6 s.

**übernommen (Quelle)** — Wie in den Berichten 10 bis 12 wurden die Abhängigkeiten und die neuen Dateien nur für die Läufe nach `lean/` kopiert, danach mit `cmp` als bytegleich geprüft (alle Exitcode 0) und entfernt. Danach gab `git status --porcelain` nur `erkundung/steigung-150-31/lean/paket-13/` aus, und `git diff --exit-code HEAD` endete mit Exitcode 0. Kopien (Quelle → Ziel unter `lean/`):

```text
erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean            YangBounds/SlopePolynomial.lean
erkundung/steigung-bauplan/paket-b/SlopeFrame.lean                 YangBounds/SlopeFrame.lean
erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean            YangBounds/SlopeErrorSpace.lean
erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean      YangBounds/SlopeMovingRelations1.lean
erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean  YangBounds/SlopeDimensions.lean
erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean        YangBounds/SlopeBrentFixed.lean
erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean       YangBounds/SlopeBrentMoving.lean
erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean         YangBounds/SlopeQuadratic.lean
erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean    YangBounds/SlopeQuadraticBound.lean
erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean            YangBounds/SlopeGrowth.lean
erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean         YangBounds/SlopeGrowthTwo.lean
erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean          YangBounds/SlopeFiberK52.lean
erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean            YangBounds/SlopeHasse.lean
paket-13/SlopeOmega.lean                                           YangBounds/SlopeOmega.lean
paket-13/ChallengeSlope19841.lean                                  MatMulRank/ChallengeSlope19841.lean
paket-13/SolutionSlope19841.lean                                   MatMulRank/SolutionSlope19841.lean
```

**übernommen (Quelle)** — Befehle aus `lean/`, mit Exitcode und Laufzeit (real):

| Befehl | Exitcode | Laufzeit |
| --- | --- | --- |
| `lake exe cache get` | 0 | 1 min 6 s |
| `timeout 1800 lake build YangBounds.SlopeHasse YangBounds.SlopeGrowthTwo YangBounds.SlopeFiberK52 YangBounds.YangN3 MatMulRank.Solution` | 0 | 1 min 58 s |
| `timeout 1800s lake build YangBounds.SlopeOmega MatMulRank.SolutionSlope19841` | 0 | 7,5 s |
| `timeout 1800s lake env lean YangBounds/SlopeOmega.lean` | 0 | 4,8 s |
| `timeout 1800s lake env lean MatMulRank/ChallengeSlope19841.lean` | 0 | 1,8 s |
| `timeout 1800s lake env lean MatMulRank/SolutionSlope19841.lean` | 0 | 3,3 s |
| `timeout 1800s lake env lean <scratch>/Char2Check.lean` | 0 | 4,5 s |

**übernommen (Quelle)** — Zwischenläufe von `lake env lean YangBounds/SlopeOmega.lean`, in Reihenfolge: 1 (Namenskonflikt `Jspace` zwischen `Slope.Jspace` und `S4BedingterAusschluss.Jspace`, ein `change` mit lokaler Abkürzung, ein falscher `▸`), 1 (`omega` sah eine lokale Abkürzung als eigenes Atom; falsches Argument `M` bei `finrank_pair_eq'`), 0.

Der Build-Befehl für das Paket ist also, nach dem Kopieren:

```text
cd lean
lake exe cache get
lake build YangBounds.SlopeOmega MatMulRank.SolutionSlope19841
```

**übernommen (Quelle)** — Die Bau-Ausgabe enthält für die neuen Module keine Warnung; die Warnungen im Log stammen aus vorhandenen Dateien (`Basic`, `YangN3Teil2`, `YangN3Teil3`, `S4BedingterAusschluss`, `K327Spaces`, `K327Brent`, `K327Decomp` und andere). Die Challenge meldet die vorgesehene Warnung `declaration uses 'sorry'` in Zeile 50. Durchsuchung von `SlopeOmega.lean` und `SolutionSlope19841.lean` nach `sorry`, `admit`, `native_decide`, `opaque`, `axiom`: keine Treffer außer `#print axioms`.

### Probe über ZMod 2

**übernommen (Quelle)** — `Char2Check.lean` lag nur im Scratch-Verzeichnis. Inhalt: Importe `MatMulRank.SolutionSlope19841`, `YangBounds.SlopeOmega`, `Mathlib.Algebra.Field.ZMod`; Instanz `Fact (Nat.Prime 2)`; drei `example`: der Hauptsatz für `ZMod 2` und allgemeines `m`, derselbe für `m = 20`, und `s_bound` für einen bewegten Rahmen über `RatFunc (ZMod 2)`; dazu `#check` der Köpfe. Exitcode 0. Ausgabe (gekürzt auf die Köpfe ohne Annahme an `2`):

```text
@YangBounds.Slope.Brent.omega_projection_bound : ∀ {K : Type u_1} [inst : Field K] {m r : ℕ}
  (M : YangBounds.BilinearAlgorithm K 3 2 m r) [Infinite K],
  YangBounds.K327.Scaled M →
    ↑(Module.finrank K ↥(Submodule.map (YangBounds.Slope.P M) (YangBounds.K327.KOn (YangBounds.K327.Om M)))) ≤
      YangBounds.Slope.g M + YangBounds.Slope.d M
@YangBounds.Slope.Brent.s_bound : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ}
  {alg : YangBounds.BilinearAlgorithm k 3 2 m r} {M : YangBounds.BilinearAlgorithm (RatFunc k) 3 2 m r},
  YangBounds.Slope.Moves alg M →
    YangBounds.K327.Scaled M → YangBounds.Slope.s M ≤ 4 * YangBounds.Slope.g M + 8 * YangBounds.Slope.d M
@YangBounds.Slope.Brent.slope_198_41_moving : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ}
  {alg : YangBounds.BilinearAlgorithm k 3 2 m r} {M : YangBounds.BilinearAlgorithm (RatFunc k) 3 2 m r},
  YangBounds.Slope.Moves alg M → YangBounds.K327.Scaled M → 198 * ↑m ≤ 41 * ↑r
YangBounds.lower_bound_slope_198_41 : ∀ (K : Type u_1) [inst : Field K] (m : ℕ),
  198 * m ≤ 41 * YangBounds.tensorRank K 3 2 m
```

## Aussagen-Abgleich

**übernommen (Quelle)** — Wie in Bericht 12: Ein Python-Skript übernahm aus den getrennten Läufen von Challenge und Solution die `#check`-Zeile samt eingerückten Fortsetzungszeilen. `cmp` ergab Exitcode 0. Der Block von `-- BEGIN SHARED DEFINITIONS` bis einschließlich `-- END SHARED DEFINITIONS` (ohne abschließenden Zeilenumbruch) stimmt in `ChallengeSlope19841.lean` und in `lean/MatMulRank/Definitions.lean` mit `lean/MatMulRank/Challenge.lean` überein (`cmp`, je Exitcode 0). Wegen dieser Abgrenzung ist die Prüfsumme des Blocks eine andere als in Bericht 12. Gemeinsame `#check`-Ausgabe:

```text
MatMulRank.rank_three_two_slope_198_41.{u} (K : Type u) [Field K] (m : ℕ) : 198 * m ≤ 41 * MatMulRank.tensorRank K 3 2 m
```

```text
7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de  block-original.txt
d18544b60229f0768ea395694949853c5d417bf003bde3a6889d5e27eaae7e43  check-ChallengeSlope19841.txt
```

## Axiome

**übernommen (Quelle)** — Ausgabe von `lake env lean YangBounds/SlopeOmega.lean`:

```text
'YangBounds.Slope.Brent.projected_l_dim'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.projected_c_mul_ap' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.projected_c_top_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.omega_le_c_image' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.omega_projection_bound_of_dir' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.omega_projection_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.projected_error_budget'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.b0_image_Usp_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_pair_eq'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c_square_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.v0_four_errors_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.s_le_two_pair_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.directional_second_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.p_lambda_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.sigma_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.pair_rank_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.s_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_198_41_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.slope_198_41_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_198_41' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Solution und Challenge:

```text
'MatMulRank.rank_three_two_slope_198_41' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_slope_198_41' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

**übernommen (Quelle)** — Neue Dateien und die wichtigsten Vorlagen. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
f479bf953322e3cb5dd102435d9ef5b026637972647eaa8232996aef638bd046  erkundung/steigung-150-31/lean/paket-13/ChallengeSlope19841.lean
a99df51d1cb15d8514f294f3433046e2062ff2a68843aedfc3c3201e35b65137  erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean
1949b68e48df92054257d7d122067794a2df1288d409d8a4c12188286db9bc16  erkundung/steigung-150-31/lean/paket-13/SolutionSlope19841.lean
70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f  erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b  erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean
a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66  erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean
018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001  erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean
8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8  erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
```

**übernommen (Quelle)** — Die Prüfsummen der Vorlagen stimmen mit den Berichten 11 und 12 überein.

## Verbrauch

**übernommen (Quelle)** — Ein Rechenblock, unter 30 Minuten (Einrichtung, Abhängigkeitsbau und drei Läufe der neuen Datei). Keine Subagenten, keine Fremdmodell-Anfragen.

## Was offen bleibt

**offen** — Eine Prüfung nach Abschnitt 5 des Protokolls steht aus. Diese Datei setzt keinen Status. Offen sind außerdem die Fassung von Schritt 1 über endlichen Körpern ohne Richtungsvoraussetzung (siehe „Abweichungen“), die stärkere Kernungleichung 5s ≤ 12g + 24d + h* + 3, ⟨3,2,20⟩ und die Steigung 606/125. Das Gegenbeispiel aus §3 der Prosa ist nicht berührt.
