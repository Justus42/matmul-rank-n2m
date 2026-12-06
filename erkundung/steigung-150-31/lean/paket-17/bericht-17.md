Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 17: Steigung 402/83 über jedem Körper

**übernommen (Quelle)** — Auftrag `erkundung/steigung-150-31/auftrag-lean-402-83.md`. Zweig `claude/lean-paket17-steigung` von `main` (`0d724cb`). Prosa: `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2.3 (Lemma R43) und `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §1, §4, §5.1, §5.2, §6. Gefolgt wurde dem Bauplan „Minimaler Lean-Weg“ aus §6 der Gegenlesung. Dreieckszeugen und LP kommen nicht vor. Vorlage ist Paket 14 (`SlopeRestProfiles.lean`, `SlopeTwentyOne.lean`). Keine Subagenten, keine Fremdmodelle.

## Ergebnis

**hergeleitet (Prosa)** — Alle sechs Schritte sind in Lean umgesetzt. Der Hauptsatz

```
theorem lower_bound_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * YangBounds.tensorRank K 3 2 m
```

ist ohne `sorry` und ohne Annahme an die Charakteristik übersetzt. Die Axiome sind `[propext, Classical.choice, Quot.sound]`. Dasselbe gilt für den Satz `MatMulRank.rank_three_two_slope_402_83` in `SolutionSlope40283.lean`. Kein Prosaschritt hat sich als falsch erwiesen.

## Sätze

**übernommen (Quelle)** — Alle Sätze stehen in `paket-17/SlopeKappa.lean` (396 Zeilen), Namensraum `YangBounds.Slope.Brent`, die letzten beiden in `YangBounds`.

| Schritt | Name | Zeile | Inhalt |
|---|---|---|---|
| Hilfe | `finrank_le_inf_ker_add` | 32 | Rang-Nullität auf einem Unterraum: dim S ≤ dim(S ∩ ker f) + rk f |
| 1 | `CT` (Definition) | 51 | C_T = Bild des c-Paars `tPair` auf T × T |
| 1 | `finrank_CT` | 54 | dim C_T = 2t (Injektivität des c-Paars) |
| 1 | `kappa` (Definition) | 58 | κ = dim des Bildes von ψ(H) in V/C_T, also dim((ψ(H) + C_T)/C_T) |
| 1 | `kappa_le_bE` | 61 | κ ≤ B |
| 1 | `kappa_add_two_T_le` | 65 | κ + 2t ≤ B + dim EE |
| 2 | `liftW` (Definition) | 90 | h ↦ a_i h als lineare Abbildung V₀ → H |
| 2 | `T_zero_of_lift` | 97 | y ∈ T, a_i y ∈ E, u_i(y)\|_Y = 0 ⇒ y = 0 |
| 2 | `s_le_R43` | 116 | **R43:** dim V₀ ≤ t + 3κ + 4ν für jede gute Richtung, über jedem Körper |
| 3 | `bE_add_rE_le_nu` | 301 | Q19 ohne Halbierung: B + R ≤ 2g + 4d − ν, falls c_λ ≠ 0 auf Ω |
| 4 | `three_s_le` | 316 | (C8): 3s ≤ 8g + 16d − 2ν − R für eine gute Richtung |
| 4 | `weighted_C1` | 328 | (C1): 18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x |
| 4 | `slope_402_83_moving` | 337 | 402m ≤ 83r im bewegten Rahmen |
| 5 | `slope_402_83_algorithm_length` | 357 | 402m ≤ 83r für jedes Verfahren über jedem Körper |
| 5 | `lower_bound_slope_402_83` | 372 | Hauptsatz 402m ≤ 83·R_K(⟨3,2,m⟩) |
| 6 | `MatMulRank.rank_three_two_slope_402_83` | `SolutionSlope40283.lean`:15 | derselbe Satz mit dem Definitionsblock der Challenge |

## Herleitung in Lean

**hergeleitet (Prosa)** — Schritt 1.
- κ wird über die Quotientenprojektion `(CT M).mkQ` definiert. Dabei wird ψ(H) ⊆ C_T nicht verlangt.
- κ + 2t = dim(ψ(H) + C_T), denn der Kern von `mkQ` auf ψ(H) + C_T ist C_T.
- Daraus und aus C_T ⊆ ψ(H) + tErr (`tPair_range_le`, Paket 14) sowie tErr ⊆ EE|_Ω folgt κ + 2t ≤ B + dim EE.

**hergeleitet (Prosa)** — Schritt 2. Auf V₀ (als Unterraum von H, `V0H`) stehen sieben lineare Abbildungen. Ihre Kerne sind C1–C7:
- φ₀, φ₁, φ₂ sind ψ, ψ∘a₁, ψ∘a₂, jeweils gefolgt von der Projektion nach V/C_T. Der Rang ist je ≤ κ, weil das Bild im Bild von ψ(H) liegt.
- φ₃, φ₄ sind h ↦ u_i(h)\|_Y. Der Rang ist je ≤ ν, nach der dritten Klausel von `GoodDirection` und dem größeren Definitionsbereich von `nu`.
- φ₅, φ₆ sind h ↦ u₁(y(h))\|_Y und h ↦ u₂(x(h))\|_Y, mit (x, y) = ρ(ψ(h)). Dabei ist ρ eine lineare Linksinverse des c-Paars. Sie entsteht aus `LinearEquiv.ofInjective` und der Projektion `Submodule.projectionOnto` auf C_T längs eines Komplements. Sie stimmt auf C_T mit der Umkehrung des c-Paars überein. Die Abbildungen faktorisieren über `tErrY`, also ist ihr Rang je ≤ ν (`tErrY_rank_le_nu`).

Siebenmal `finrank_le_inf_ker_add` gibt dim V₀ ≤ dim V₀* + 3κ + 4ν. Auf dem gemeinsamen Kern V₀* läuft die Rechnung aus §1.2 der Gegenlesung:
1. `psi_liftH_eq` mit C4 gibt c₁(x′ − a₁x + h) + c₂(y′ − a₁y) = u₁(h) ∈ K′. Mit `c_comb_Kprime` folgt y′ = a₁y.
2. Daher ψ(a₁y) = 0, und mit C6 folgt y = 0 (`T_zero_of_lift`).
3. Ebenso über a₂ mit C5 und C7: x = 0.
4. Also ψ(h) = 0, und V₀* bettet in T ein.

Keine Division, kein Frobeniusargument, keine Charakteristikannahme.

**hergeleitet (Prosa)** — Schritt 3. B + R = rk(F_λ\|_H) ≤ rk F_λ = ε + σ (`rank_directional_H_eq`, `finrank_pair_eq'`). Mit ε ≤ g + 2d (`moving_direction_bound`) und ν + σ ≤ g + 2d (`nu_add_sigma_le`) folgt B + R ≤ 2g + 4d − ν. `pair_rank_bound` wird nicht gebraucht, weil die Zerlegung ε + σ direkt aus `finrank_pair_eq'` kommt.

**hergeleitet (Prosa)** — Schritt 4. Die Elimination ist reine ganzzahlige Rechnung mit `omega`:
- (C8) aus R43, κ + 2t ≤ B + dim EE, s ≤ t + B (`finrank_V0_le_T_add_bE`), dim EE ≤ 2R (`rank_EE_le`) und Q19;
- (C1) aus (C8) mit DIM1/DIM2 (`slope_dimension_identities`);
- 402m ≤ 83r aus (C1), der Nichtnegativität der Defekte (`koszul_defects_nonneg`) und x = 5r − 24m.

Die gute Richtung kommt aus `exists_good_direction`, wie in Paket 14. Ein Simplex wird nicht benutzt.

**hergeleitet (Prosa)** — Schritt 5. Die Rangbrücke ist wörtlich die aus Paket 14 (`slope_150_31_algorithm_length`, `lower_bound_slope_150_31`). Konstantenwechsel nach `RatFunc K`, Entfernen der Nullsummanden, skalierter und bewegter Rahmen. Die Länge steigt nicht.

**hergeleitet (Prosa)** — Abweichung von der Prosa, nur in der Form: κ ist in §2.3 als dim(ψ(H) + C_T) − 2t definiert, in Lean als Dimension des Bildes in V/C_T. Beides ist gleich, wie unter Schritt 1 gezeigt. Die Prosa nennt die Schranke κ ≤ B + dim EE − 2t; Lean hat die gleichwertige Form ohne Subtraktion.

## Build, Axiome, Probe

**übernommen (Quelle)** — Build wie in Paket 14. Toolchain `lean-4.36.0`, Mathlib wie in `lean/lake-manifest.json`, `lakefile.toml` unverändert. Nur für die Läufe wurden nach `lean/` kopiert:
- die 16 Abhängigkeiten bis Paket 14: `SlopePolynomial`, `SlopeFrame`, `SlopeErrorSpace`, `SlopeMovingRelations1`, `SlopeDimensions` (aus `SlopeDimensionsIntegrated`), `SlopeBrentFixed`, `SlopeBrentMoving`, `SlopeQuadratic`, `SlopeQuadraticBound`, `SlopeGrowth`, `SlopeGrowthTwo`, `SlopeFiberK52`, `SlopeHasse`, `SlopeOmega`, `SlopeRestProfiles`, `SlopeTwentyOne`;
- `SlopeKappa.lean` nach `lean/YangBounds/`;
- `ChallengeSlope40283.lean` und `SolutionSlope40283.lean` nach `lean/MatMulRank/`.

| Befehl (in `lean/`) | Exitcode | Dauer |
|---|---|---|
| `lake build YangBounds.SlopeTwentyOne` (Abhängigkeiten) | 0 | 122 s |
| `timeout 1700 lake build YangBounds.SlopeKappa MatMulRank.SolutionSlope40283` (vorher `.lake/build/{lib/lean,ir}/YangBounds/SlopeKappa.*` gelöscht) | 0 | 86 s, davon `Built YangBounds.SlopeKappa (11s)` |
| `lake env lean MatMulRank/ChallengeSlope40283.lean` | 0 | unter 30 s |
| `lake env lean MatMulRank/SolutionSlope40283.lean` | 0 | unter 30 s |
| `lake env lean <Probe>/Probe40283.lean` | 0 | unter 30 s |

Schluss der Bau-Ausgabe:

```
info: YangBounds/SlopeKappa.lean:380:0: 'YangBounds.Slope.Brent.finrank_CT' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:382:0: 'YangBounds.Slope.Brent.kappa_le_bE' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:384:0: 'YangBounds.Slope.Brent.kappa_add_two_T_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:386:0: 'YangBounds.Slope.Brent.s_le_R43' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:388:0: 'YangBounds.Slope.Brent.bE_add_rE_le_nu' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:390:0: 'YangBounds.Slope.Brent.three_s_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:392:0: 'YangBounds.Slope.Brent.weighted_C1' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:394:0: 'YangBounds.Slope.Brent.slope_402_83_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:395:0: 'YangBounds.slope_402_83_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeKappa.lean:396:0: 'YangBounds.lower_bound_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [5430/5431] Built MatMulRank.SolutionSlope40283 (1.6s)
info: MatMulRank/SolutionSlope40283.lean:22:0: MatMulRank.rank_three_two_slope_402_83.{u} (K : Type u) [Field K] (m : ℕ) : 402 * m ≤ 83 * MatMulRank.tensorRank K 3 2 m
info: MatMulRank/SolutionSlope40283.lean:23:0: 'MatMulRank.rank_three_two_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5431 jobs).
```

**übernommen (Quelle)** — Warnungen und Axiome:
- Die Bau-Ausgabe enthält keine Warnung zu `SlopeKappa.lean` oder `SolutionSlope40283.lean`.
- `SlopeKappa.lean` hat 10 Zeilen mit `depends on axioms`, alle mit genau `[propext, Classical.choice, Quot.sound]`.
- `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf `SlopeKappa.lean` und `SolutionSlope40283.lean`: Exitcode 1, keine Treffer.
- Die Challenge enthält wie vorgesehen genau ein `sorry` (Zeile 52). Ihre Axiomzeile ist `[propext, sorryAx, Classical.choice, Quot.sound]`.

## Aussagen-Abgleich

**übernommen (Quelle)**:
- Aus den getrennten Läufen von Challenge und Solution wurde die `#check`-Ausgabe herausgeschnitten, ohne Dateipräfix und ohne Axiomzeile. `cmp` endete mit Exitcode 0. Gemeinsame Ausgabe:

```
MatMulRank.rank_three_two_slope_402_83.{u} (K : Type u) [Field K] (m : ℕ) : 402 * m ≤ 83 * MatMulRank.tensorRank K 3 2 m
```

- Der Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` (33 Zeilen) in `ChallengeSlope40283.lean` ist bytegleich mit `lean/MatMulRank/Challenge.lean`, `lean/MatMulRank/Definitions.lean` und `paket-14/ChallengeSlope15031.lean` (`cmp`, je Exitcode 0). SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`, wie in Bericht 14.

## Probe über ZMod 2 und ZMod 3

**übernommen (Quelle)** — Die Probedatei lag außerhalb des Repos (Notizordner der Sitzung) und wurde mit `lake env lean` aus `lean/` übersetzt. Inhalt:
- `import MatMulRank.SolutionSlope40283`, `import Mathlib.Algebra.Field.ZMod`;
- `example`: `MatMulRank.rank_three_two_slope_402_83` für `ZMod 2` und für `ZMod 3`;
- `example : (2 : ZMod 2) = 0 := rfl`;
- `example`: `YangBounds.lower_bound_slope_402_83 (ZMod 2) m`;
- `#check` für `s_le_R43` und `weighted_C1`, jeweils mit `ZMod 2` und `ZMod 3`.

Exitcode 0, 44 Ausgabezeilen ohne `error`, `warning` und `sorry`. SHA-256 der Probe: `7d1cfade5b83c1154c728e7ad53c4aac7b0605082b2e32d57bb4fd1d5265b07d`.

## Prüfsummen (SHA-256)

```
271e43771eef44f810489b137d19cd4703b7518cbab56eb93d2e1d7af5d546ec  erkundung/steigung-150-31/lean/paket-17/SlopeKappa.lean
ed0adda2f33dad8216f2ed6f236bb2674fe2e24c53cd4494846ccd1021237d9f  erkundung/steigung-150-31/lean/paket-17/ChallengeSlope40283.lean
9c01c160a762dc48faa650368f3bc334fb274721b670c62bb7e05ead7fc3f98f  erkundung/steigung-150-31/lean/paket-17/SolutionSlope40283.lean
```

## Aufräumen

**übernommen (Quelle)** — Die 19 Kopien unter `lean/` wurden mit `cmp` gegen ihre Quellen geprüft (alle gleich) und gelöscht. `git status` zeigt unter `lean/` keine Änderung.

## Regelabweichung

**offen** — Die Betreffe der beiden ersten Commits lauten „Paket siebzehn: Raum C_T und Quotientendimension kappa“ und „Paket siebzehn: Lemma R43“. Sie enthalten ein Zahlwort und im zweiten Fall Ziffern. Das verletzt die Regel für Commit-Betreffe. Ohne Force-Push lässt sich das nicht mehr ändern. Alle späteren Betreffe sind ohne Ziffern und Zahlwörter.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block ab 15:22 UTC, Abschluss vor 15:45 UTC. Kein Lean-Lauf dauerte länger als 30 Minuten.
