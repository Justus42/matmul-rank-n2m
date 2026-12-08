Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 20: Zusammenbau der Steigung 63/13 bei 2 ≠ 0 und zwei Umbauten für 2 = 0

**übernommen (Quelle)** — Grundlagen:
- Auftrag: Nachricht von Justus in dieser Sitzung („Lean-Paket 20, Zusammenbau der Steigung 63/13 bei 2 ≠ 0 und zwei Umbauten für 2 = 0“).
- Zweig: `claude/festive-lamport-ncbgjo` von `main` (`3c05a77d2855458d7158ed2848edba41427c8bb5`).
- Gelesen: `CLAUDE.md`, `versuche/README.md` und die Dateiliste von `versuche/` (mit grep nach 63/13, Z63, `triangle_witness` und `good_direction`; einziger Treffer `V-Z2-kappe-zwei-v.md`, das eine andere Zeile behandelt, nämlich eine Kappe für δ_T), `erkundung/char2-allgemein/opus-kette-63-13.md` ganz, `paket-19/bericht-19.md` (Build und Einbindung von `lean/`), die Dateiliste von `paket-18/` und die Kopfsätze und, wo nötig, Beweise der benutzten Sätze unter `lean/YangBounds/` (Dateien unten).
- `chatgpt-diagonalkern-2.md` habe ich nicht geöffnet. Für die Ziele reichte §3.4 der Bestandsaufnahme zusammen mit dem Lean-Code.
- Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`. Mir wurde nichts eingeblendet, was offenzulegen wäre.
- Keine Subagenten, keine Fremdmodelle.
- **Änderung des Auftrags:** Justus hat während der Sitzung angewiesen, den Zusatz zu 2070/427 aus Ziel 2 wegzulassen. Er fehlt in den Dateien und in diesem Bericht.

## Ergebnis

**hergeleitet (Prosa)** — Alle vier Ziele sind in Lean umgesetzt:
- Beide Dateien bauen lokal ohne `sorry`, ohne Fehler und ohne Warnung in den neuen Dateien.
- Alle Sätze der Ziele 1 bis 4 hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.
- Die Instanz des Endsatzes über `ZMod 3` übersetzt.
- Ein Bau in GitHub Actions hat nicht stattgefunden, siehe „Offen“.

## Dateien

**übernommen (Quelle)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-20/`.

| Datei | Modul beim Bau | Zeilen | Inhalt |
|---|---|---|---|
| `SlopeSixtyThree.lean` | `YangBounds.SlopeSixtyThree` | 383 | Ziele 1, 2, 3 |
| `SlopeSixtyThreeCharTwo.lean` | `YangBounds.SlopeSixtyThreeCharTwo` | 270 | Ziel 4, LPQ bei 2 = 0, `weighted_Z63` bei 2 = 0 |
| `bericht-20.md` | — | | dieser Bericht |

Importe:
- `SlopeSixtyThree.lean`: `YangBounds.SlopePairSpace`, `YangBounds.SlopeSixteen`, `YangBounds.SlopeQuadraticBound` (öffentlich), dazu `Mathlib.LinearAlgebra.Charpoly.Basic` (nicht öffentlich, wie in `SlopeQuadratic.lean`).
- `SlopeSixtyThreeCharTwo.lean`: `YangBounds.SlopeSixteenCharTwoClose`, `YangBounds.SlopeSixtyThree`.

Alle importierten Module liegen auf `main` unter `lean/YangBounds/`. Ich musste nichts aus `erkundung/` dazukopieren.

## Sätze mit Datei und Zeile

**übernommen (Quelle)** — Namensraum `YangBounds.Slope.Brent`, wenn nichts anderes steht.

| Ziel | Satz | Datei:Zeile |
|---|---|---|
| 1 | `weighted_Z63` | `SlopeSixtyThree.lean:284` |
| 2 | `slope_63_13_moving_ne_two` | `SlopeSixtyThree.lean:324` |
| 2 | `YangBounds.slope_63_13_algorithm_length_ne_two` | `SlopeSixtyThree.lean:353` |
| 2 (Beigabe) | `YangBounds.lower_bound_slope_63_13_ne_two` | `SlopeSixtyThree.lean:369` |
| 3 | `exists_good_direction'` | `SlopeSixtyThree.lean:226` |
| 4 | `DEprime` (Definition von 𝒟′) | `SlopeSixtyThreeCharTwo.lean:55` |
| 4 | `brentU_jDiag_eq_zero` | `SlopeSixtyThreeCharTwo.lean:95` |
| 4 | `triangle_witness'` | `SlopeSixtyThreeCharTwo.lean:136` |
| 1/4 | `quadratic_budget_two` (LPQ bei 2 = 0) | `SlopeSixtyThreeCharTwo.lean:240` |
| 1/4 | `weighted_Z63_two` | `SlopeSixtyThreeCharTwo.lean:252` |

Hilfssätze: `two_ne_zero_ratFunc` (`SlopeSixtyThree.lean:268`), `bE_le_n` (`:273`), `jDiag` (`SlopeSixtyThreeCharTwo.lean:42`), `jDiag_add` (`:45`), `jDiag_smul` (`:49`), `mem_DEprime` (`:86`), `DEprime_le_DE` (`:91`). Die privaten Kopien stehen unter Ziel 3.

**übernommen (Quelle)** — Aussagen (Ausgabe von `#check` in der Probe, gekürzt um die Namensräume):

```
weighted_Z63 : Moves alg M → Scaled M → ∀ (l : Fin 2 → RatFunc k), l 0 = 1 → GoodDirection M l →
  ∀ (δ : ℕ),
    6 * (n M - ↑(bE M)) ≤ ↑(finrank (RatFunc k) ↥(HP2 M)) + ↑(qY M) + 3 * ↑(finrank (RatFunc k) ↥(EE M)) + ↑δ →
    ↑δ ≤ n M - ↑(bE M) + 4 * v M + ↑(qY M) + 4 * ↑(rE M l) - 2 * ↑(finrank (RatFunc k) ↥(EE M)) + 2 * ↑(nu M l) →
    63 * ↑m ≤ 13 * ↑r
slope_63_13_moving_ne_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : k) ≠ 0) : 63 * (m : ℤ) ≤ 13 * (r : ℤ)
slope_63_13_algorithm_length_ne_two (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) {m r : ℕ}
  (alg : BilinearAlgorithm K 3 2 m r) : 63 * m ≤ 13 * r
lower_bound_slope_63_13_ne_two (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
  63 * m ≤ 13 * YangBounds.tensorRank K 3 2 m
exists_good_direction' (M : BilinearAlgorithm K 3 2 m r) [Field k] [Infinite k] [Algebra k K] :
  Scaled M → ∃ t, t ≠ 0 ∧ GoodDirection M ![1, (algebraMap k K) t]
triangle_witness' : Moves alg M → Scaled M → 2 = 0 →
  finrank (RatFunc k) ↥(K2E M) ≤ qY M + 3 * finrank (RatFunc k) ↥(EE M) + finrank (RatFunc k) ↥(DEprime M)
```

## Ziel 1: Form der LPQ-Annahme und die Zeilen

**hergeleitet (Prosa)** — Form der beiden Annahmen, alles in ℤ:
- **LPQ:** `6 * (n M - bE M) ≤ dim HP₂ + qY M + 3 * dim EE + δ`. Das ist `quadratic_dimension_budget` (`SlopeQuadraticBound.lean:20`) mit dem Summanden `δ` rechts. Nach der Bestandsaufnahme §4 (ii) steht hier `3·dim EE` statt `3e_Ω`, und `e_Ω` und die Zeile `eO-EE` fallen weg.
- **RET-v:** `δ ≤ (n M - bE M) + 4 * v M + qY M + 4 * rE M l - 2 * dim EE + 2 * nu M l`. N ist dabei n − B, wie in der LP-Zeile `RET-v` in Anhang A der Bestandsaufnahme (`dT=1, n=-1, B=1, …`). Alle Größen sind nach ℤ gecastet, es gibt keine Subtraktion in ℕ. `n M` und `v M` sind in Lean ohnehin ganze Zahlen (`SlopeDimensions.lean`).

**hergeleitet (Prosa)** — Warum diese Form der LPQ-Annahme:
- **Bei 2 ≠ 0** ist sie mit δ = 0 wörtlich `quadratic_dimension_budget M hs hTwo`. So benutzt sie `slope_63_13_moving_ne_two`.
- **Bei 2 = 0** folgt sie mit δ = dim 𝒟′ als `quadratic_budget_two`. Dafür braucht es `six_E_le` (6·dim E ≤ dim HP₂ + dim K₂(E)), Ziel 4 (dim K₂(E) ≤ q_Y + 3·dim EE + dim 𝒟′) und Rang plus Defekt für ψ auf H, also n = dim E + B. Die Rechnung schließt `omega`.
- Die Form mit `n − bE` statt `dim E` hält den Zusammenbau frei von Rang plus Defekt. Die Gleichung n = dim E + B steht nur im Fall 2 = 0, wo sie gebraucht wird.
- `weighted_Z63_two` setzt beides zusammen. Bei 2 = 0 bleibt nur RET-v mit δ = dim 𝒟′ als Annahme.

**hergeleitet (Prosa)** — Benutzt werden nur die Zeilen der Bestandstabelle. Die drei Zeilen zu ℓ₀ und d_Ω sind ersetzt durch `qY_le_ell` mit `ell_eq`. Die Gewichte stehen im Beweis als `linear_combination` mit gemeinsamem Faktor 160: Lean bestätigt `160·63m ≤ 160·13r`, und `omega` kürzt. Für Gleichungen ist das Vorzeichen das von `linear_combination`, also mit der Seite `links − rechts` der Lean-Fassung.

| Zeile | Lean-Satz (Datei) | Gewicht |
|---|---|---:|
| DIM1 x = v+g+2d+2e+h* | `slope_dimension_identities` (`SlopeDimensions.lean`) | −160 |
| DIM2 5s = 3m−8x+10g+15d+15e+5h* | ebenda | −32 |
| v = n − s | Definition `v` (`SlopeDimensions.lean`) | 120 |
| ℓ = g + d + q − u | `ell_eq` (`SlopeSixteen.lean`) | 60 |
| q_Y ≤ ℓ | `qY_le_ell` (`SlopeSixteen.lean`) | 60 |
| EE ≤ 2R | `rank_EE_le` (`SlopeQuadratic.lean`) | 35 |
| Q19: B + R ≤ 2g + 4d − ν | `bE_add_rE_le_nu` (`SlopeKappa.lean`) | 130 |
| q ≤ g + d | `qOm_le` (`SlopePairSpace.lean`) | 140 |
| u_S + ν ≤ d + q | `uS_add_nu_le` (`SlopePairSpace.lean`) | 20 |
| D_S ≤ u + d + q | `dS_le` (`SlopePairSpace.lean`) | 60 |
| R ≤ a″_S | `rE_le_aS` (`SlopePairSpace.lean`) | 40 |
| N0 | `N0_moving` (`SlopePairSpace.lean`) | 20 |
| Q12: L ≤ n + 5v | `quadratic_target_bound` (`SlopeQuadratic.lean`) | 30 |
| LPQ | Annahme | 30 |
| RET-v | Annahme | 30 |
| dim EE ≥ 0, ν ≥ 0 | Cast aus ℕ | 5, 30 |
| v, g, e, h* ≥ 0 | `koszul_defects_nonneg` (`SlopeDimensions.lean`) | 10, 20, 800, 320 |

Dazu kommen zwei Umbenennungen ohne Gewicht: x = 5r − 24m (Definition `x`, vor der Kombination eingesetzt) sowie `qDim = qOm` und `uDim = uU`. Die beiden letzten gelten per `rfl`, weil `P M = (Kpp M).mkQ` und `Usp = R328.Usp`.

**hergeleitet (Prosa)** — Gegenprobe des Zertifikats:
- Ein LP mit genau diesen Zeilen (SciPy/HiGHS, Python-Skript in der Notiz der Sitzung, nicht im Repo) ergibt x/m = 3/13, also r/m = 63/13.
- Die Gewichte oben sind die Dualwerte dieses Laufs mal 416. Sie stimmen mit dem Dual mit Nenner 416 aus der Bestandsaufnahme, Anhang B, überein, nach den Umformungen (i) und (ii) aus deren §4.
- Ein zweites Skript hat die Kombination exakt mit `fractions` nachgerechnet. Maßgeblich ist aber, dass `linear_combination` in Lean schließt.

## Ziel 2: Endsatz bei 2 ≠ 0

**hergeleitet (Prosa)** — Aufbau von `slope_63_13_moving_ne_two`:
- Die Richtung `l = ![1, t]` kommt aus `exists_good_direction`, wie in `slope_1647_340_moving`.
- LPQ ist `quadratic_dimension_budget`, mit `two_ne_zero_ratFunc` von k nach k(z) übertragen.
- RET-v mit δ = 0 folgt aus B ≤ n (`bE_le_n`, Rang von ψ ≤ dim H), v ≥ 0, q_Y ≥ 0, ν ≥ 0 und EE ≤ 2R (`rank_EE_le`).

**hergeleitet (Prosa)** — `slope_63_13_algorithm_length_ne_two` ist Zeile für Zeile `slope_1647_340_algorithm_length` (`SlopePairSpace.lean:685`). Hinzu kommt die Annahme `(2 : K) ≠ 0`, die auf `RatFunc K` übertragen wird. Der bewegte Rahmen liegt dann über `RatFunc (RatFunc K)`, und der bewegte Satz wird mit Grundkörper `RatFunc K` aufgerufen. `lower_bound_slope_63_13_ne_two` ist eine Beigabe nach dem Muster von `lower_bound_slope_1647_340`, über `tensorRank_attained`.

## Ziel 3: gute Richtung mit t ≠ 0

**hergeleitet (Prosa)** — Der Beweis von `exists_good_direction'` ist der von `exists_good_direction` (`SlopeQuadratic.lean:867`), mit `{0} ∪ ⋃ C_i` statt `⋃ C_i` als endlicher Ausnahmemenge.

**hergeleitet (Prosa)** — Die nötigen Hilfssätze sind in `SlopeQuadratic.lean` `private` und von außen nicht erreichbar. Ich habe sie unter gestrichenem Namen als `private` kopiert:
- `uOnH_pencil'` und `uOnHE_pencil'` (mit `lVec_direction'` und `uOnH_formula'` statt der privaten Fassungen);
- `second_rank_polynomial'`, `finite_bad_second'`, `finite_bad_pencil'`, `pencilRanks'`, `choose_pencils'`, `finite_bad_coset'`.

Die Beweise sind bis auf die Namen unverändert. Die Dateien unter `lean/` bleiben unberührt.

## Ziel 4: `triangle_witness'` mit 𝒟′

**hergeleitet (Prosa)** — Definition. `jDiag f = (f₀, a₁f₁, a₂f₂)`, und

`DEprime M = {f ∈ DE M : u₁(f₁) = 0, u₂(f₂) = 0, ∃ hj : jDiag f ∈ J³₀, brentU ⟨jDiag f, hj⟩ = 0}`

mit `u₁ = uOnH M (direction 0)` und `u₂ = uOnH M (direction 1)`. Das ist 𝒟′ aus §3.4 der Bestandsaufnahme. Die Zugehörigkeit von j(f) zu J³₀ steht als Existenzaussage in der Definition. So braucht der Untermodul weder `Scaled` noch eine gewählte Fortsetzung von `brentU`. Unter `Scaled` gilt j(f) ∈ J³₀ für jedes f ∈ D_H ohnehin.

**hergeleitet (Prosa)** — Kernschritt `brentU_jDiag_eq_zero` (bei 2 = 0):
- Voraussetzungen: f ∈ D_E, u₁(f₁) = u₂(f₂) = 0, und der Y-Teil von u_B(j(f)) ist null. Dann ist u_B(j(f)) = 0.
- **Außerhalb von Ω:** Wegen `onSet_Om_of_Y_zero` ist dort jede Stelle eine Y-Stelle. Weil der Y-Teil null ist, ist auch der Wert dort null.
- **Auf Ω:** `triangle_coupling` (`SlopeSixteen.lean:572`) mit der Diagonalmatrix T = diag(f₀, f₁, f₂). Die Zeilenfehler sind (0, u₁(f₁), u₂(f₂)) = 0. Das Gradiententupel ist (T + Tᵀ)a = 2·j(f), und dessen Θ verschwindet wegen 2 = 0. Also verschwindet die Klammer, und das ist u_B(j(f)) (`brentU_eq_ext`).
- Abweichung von der Prosa in §3.4: Ich benutze dafür nicht `theta_grad_ker`. Nach `witness_kernel_diag` ist x schon diagonal, und für Diagonalmatrizen ist j_∇ = 2j direkt null.

**hergeleitet (Prosa)** — `triangle_witness'` ist der Beweis von `triangle_witness` (`SlopeSixteenCharTwoClose.lean:380`) mit gleicher Kette P1 ⊇ … ⊇ P4. Nur der Schritt b5 ist neu. Für x ∈ P4 liefert `witness_kernel_diag` diagPart x ∈ D_E und x₀₁ = x₀₂ = x₁₂ = 0. Daraus folgt:
- Aus dem Zeilenfehler 1 und x₁₂ = 0 folgt u₁(x₁₁) = 0, aus dem Zeilenfehler 2 folgt u₂(x₂₂) = 0.
- jDiag(diagPart x) = triJ x.
- Der Y-Teil von u_B(triJ x) ist null, weil x im Kern von fY liegt.
- Mit `brentU_jDiag_eq_zero` folgt diagPart x ∈ 𝒟′.

Die Injektivität (b6) ist unverändert. Ziel 4 schloss im ersten Block, die Abbruchregel kam nicht zur Anwendung.

## Build

**übernommen (Quelle)** — Umgebung:
- `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Mathlib wie in `lean/lake-manifest.json`. `lakefile.toml`, `lake-manifest.json` und `lean-toolchain` blieben unverändert.
- `elan toolchain install` scheiterte mit 403. Wie in Paket 18 und 19 habe ich `lean-4.36.0-linux.tar.zst` von der GitHub-Release-Seite geladen, mit Python-`zstandard` entpackt und mit `elan toolchain link` eingebunden. `lake exe cache get` lief in 61 s.

**übernommen (Quelle)** — Nur für die Läufe kopierte ich die beiden Lean-Dateien nach `lean/YangBounds/` unter gleichem Namen. Beide Zieldateien gab es vorher nicht. Danach:
- Kopien mit `cmp` gegen die Quellen geprüft (gleich) und gelöscht;
- die erzeugten `.olean`/`.ir`-Dateien zu `SlopeSixtyThree*` unter `lean/.lake/build/` gelöscht;
- `git status --porcelain` zeigte nur `?? erkundung/steigung-150-31/lean/paket-20/`.

**übernommen (Quelle)** — Schlusslauf, nach Löschen der Bauergebnisse der beiden Module:

| Befehl (in `lean/`) | Exitcode | Dauer (real) |
|---|---|---|
| `timeout 1700 lake build YangBounds.SlopeSixtyThree YangBounds.SlopeSixtyThreeCharTwo` | 0 | 8,4 s |
| `lake env lean <Notiz>/Probe20.lean` | 0 | 5,1 s |

Davor lief einmal der volle Bau der Abhängigkeiten, etwa 2,5 min. `<Notiz>` ist der Notizordner der Sitzung außerhalb des Repos. Auszug der Ausgabe des Schlusslaufs:

```
ℹ [5402/5405] Built YangBounds.SlopeSixtyThree (2.9s)
info: YangBounds/SlopeSixtyThree.lean:377:0: 'YangBounds.Slope.Brent.exists_good_direction'' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThree.lean:379:0: 'YangBounds.Slope.Brent.weighted_Z63' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThree.lean:381:0: 'YangBounds.Slope.Brent.slope_63_13_moving_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThree.lean:382:0: 'YangBounds.slope_63_13_algorithm_length_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThree.lean:383:0: 'YangBounds.lower_bound_slope_63_13_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [5404/5405] Built YangBounds.SlopeSixtyThreeCharTwo (3.9s)
info: YangBounds/SlopeSixtyThreeCharTwo.lean:264:0: 'YangBounds.Slope.Brent.brentU_jDiag_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeCharTwo.lean:266:0: 'YangBounds.Slope.Brent.triangle_witness'' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeCharTwo.lean:268:0: 'YangBounds.Slope.Brent.quadratic_budget_two' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeCharTwo.lean:270:0: 'YangBounds.Slope.Brent.weighted_Z63_two' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5405 jobs).
```

**übernommen (Quelle)** — Zu den beiden neuen Dateien gibt die Ausgabe weder `error` noch `warning` aus; beide sind mit `ℹ`, nicht mit `⚠` markiert. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf beide Dateien hat keinen Treffer.

## Probe über `ZMod 3`

**übernommen (Quelle)** — `Probe20.lean` im Notizordner (SHA-256 `3807a75a546650cef4fa4640957d18824fc58c2b388994994413d98ef4d19708`):

```lean
import YangBounds.SlopeSixtyThree
import YangBounds.SlopeSixtyThreeCharTwo
import Mathlib.Algebra.Field.ZMod

example : (2 : ZMod 3) ≠ 0 := by decide

example {m r : ℕ} (alg : YangBounds.BilinearAlgorithm (ZMod 3) 3 2 m r) : 63 * m ≤ 13 * r :=
  YangBounds.slope_63_13_algorithm_length_ne_two (ZMod 3) (by decide) alg

example (m : ℕ) : 63 * m ≤ 13 * YangBounds.tensorRank (ZMod 3) 3 2 m :=
  YangBounds.lower_bound_slope_63_13_ne_two (ZMod 3) (by decide) m
```

Danach folgen `#check` der Sätze (Ausgabe oben unter „Sätze“) und `#print axioms` für die acht Sätze der Ziele 1 bis 4. Exitcode 0, ohne `error`, `warning` und `sorry`.

## Axiome

**übernommen (Quelle)** — Ausgabe der Probe:

```
'YangBounds.Slope.Brent.weighted_Z63' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_63_13_moving_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.slope_63_13_algorithm_length_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_63_13_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.exists_good_direction'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.triangle_witness'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quadratic_budget_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.weighted_Z63_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThree.lean
03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThreeCharTwo.lean
```

## Offen

**offen** — Diese Punkte bleiben:
- **Build in Actions:** Der Workflow `lean-project.yml` startet zwar bei Änderungen unter `erkundung/steigung-150-31/lean/**`, baut aber nur die Bibliotheken unter `lean/`. Die Dateien aus `paket-20/` kommen darin nicht vor. Einen eigenen Workflow habe ich nicht angelegt, weil der Auftrag nur Dateien in `paket-20/` vorsieht. Gebaut ist nur lokal in dieser Sitzung. Für einen Lauf in Actions müssten die Dateien nach `lean/YangBounds/` kommen oder ein Workflow sie dorthin kopieren. Das entscheidet Justus.
- **RET-v bei 2 = 0** ist nicht formalisiert; es gehört nicht zum Auftrag. `weighted_Z63_two` nimmt sie mit δ = dim 𝒟′ als Annahme. Ob die Prosa aus RET für 𝒟′ statt 𝒟 trägt, habe ich nicht geprüft. Die Bestandsaufnahme §3.4 sagt, dass 𝒟′ ⊂ 𝒟 gilt und RET-v sich für 𝒟′ sogar ohne 2ν ergäbe.
- Die neuen Sätze sind ungeprüft. Kein Prüfer nach Abschnitt 5 des Protokolls hat sie nachvollzogen.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block nach der Uhr des Containers, etwa 06:36 bis 07:05 UTC. Kein einzelner Lean-Lauf dauerte länger als 3 Minuten.
