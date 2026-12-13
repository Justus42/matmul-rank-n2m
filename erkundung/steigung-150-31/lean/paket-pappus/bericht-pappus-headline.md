Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: Schlusssätze des Pappus-Eintrags über eine Rangdefinition

## Gegenstand

Neue Datei `erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean` (Modul `YangBounds.PappusHeadline` im Bau nach `.github/workflows/erkundung-pakete.yml`). Sie fasst die Hauptaussagen in einem Namensraum `MatMulRank.Pappus.Headline` zusammen. Geändert ist sonst nur `erkundung/steigung-150-31/lean/paket-a9-module.txt`: eine neue Zeile am Ende, nach `Slope626.lean`.

## Rangdefinition

Alle Sätze sprechen über `MatMulRank.tensorRank` aus `lean/MatMulRank/Definitions.lean` (`sInf` über die Längen bilinearer Algorithmen). Mit `set_option pp.fullNames true` geprüft, zum Beispiel:

```
MatMulRank.Pappus.Headline.slope_bounds : ∀ (K : Type u_1) [inst : Field K],
  ∃ L,
    Filter.Tendsto (fun m => ↑(MatMulRank.tensorRank K 3 2 m) / ↑m) Filter.atTop (nhds L) ∧ 626 / 129 ≤ L ∧ L ≤ 79 / 16
```

- Die Pappus-Dateien (`PappusRank13`, `PappusRank14`, `PappusParameter`, `PappusBinary16`, `PappusFloor13`, `PappusFloor16`, `PappusLift25`, `PappusAsymptotic`, `PappusAsymptoticUpper`) formulieren ihre Sätze schon über `MatMulRank.tensorRank`. Diese Sätze werden direkt verwendet.
- `YangBounds.lower_bound_slope_626_129_all` (`Slope626.lean`) und `YangBounds.lower_bound_slope_1626_335` (`Slope558.lean`) stehen über `YangBounds.tensorRank`. Sie werden mit `rw [tensorRank_eq_yangBounds]` aus `lean/MatMulRank/Solution.lean` übertragen.
- `rankSlope K` ist die Definition aus `PappusAsymptotic.lean`, der Fekete-Grenzwert von `(tensorRank K 3 2 m : ℝ) / m`. Damit die Aussagen nicht von dieser Definition abhängen, formulieren `slope_bounds` und `slope_bounds_of_third` die Grenzen zusätzlich ohne `rankSlope`: Es gibt ein `L` mit `Tendsto … (𝓝 L)` und den Schranken.

## Satzköpfe (wörtlich)

```lean
theorem ranks_13_to_16 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧
      tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79
```

```lean
theorem rank_16 (K : Type u) [Field K] : tensorRank K 3 2 16 = 79
```

```lean
theorem rank_lt_five_mul (K : Type u) [Field K] (m : ℕ) (hm : 16 ≤ m) :
    tensorRank K 3 2 m < 5 * m
```

```lean
theorem rank_lt_five_mul_of_third (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 13 ≤ m) : tensorRank K 3 2 m < 5 * m
```

```lean
theorem rank_25_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123
```

```lean
theorem tendsto_rankSlope' (K : Type u) [Field K] :
    Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 (rankSlope K))
```

```lean
theorem exists_slope (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L)
```

```lean
theorem rankSlope_ge_626_129 (K : Type u) [Field K] : 626 / 129 ≤ rankSlope K
```

```lean
theorem rankSlope_ge_1626_335 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    1626 / 335 ≤ rankSlope K
```

```lean
theorem rankSlope_le_79_16 (K : Type u) [Field K] : rankSlope K ≤ 79 / 16
```

```lean
theorem rankSlope_le_123_25 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    rankSlope K ≤ 123 / 25
```

```lean
theorem slope_bounds (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      626 / 129 ≤ L ∧ L ≤ 79 / 16
```

```lean
theorem slope_bounds_of_third (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      626 / 129 ≤ L ∧ ((2 : K) ≠ 0 → 1626 / 335 ≤ L) ∧ L ≤ 123 / 25
```

Zu den gewünschten Punkten:

| Wunsch | Satz |
|---|---|
| Ränge 64, 69, 74, 79 für m = 13 bis 16, Körper mit drittem Element | `ranks_13_to_16` |
| Rang 79 für m = 16 über jedem Körper | `rank_16` |
| `< 5m` für jeden Körper und m ≥ 16 | `rank_lt_five_mul` |
| `< 5m` mit drittem Element und m ≥ 13 | `rank_lt_five_mul_of_third` |
| 122 ≤ R(⟨3,2,25⟩) ≤ 123 mit drittem Element | `rank_25_bounds` |
| Untergrenze 626/129, jeder Körper | `rankSlope_ge_626_129` |
| Untergrenze 1626/335 bei `(2 : K) ≠ 0` | `rankSlope_ge_1626_335` |
| Obergrenze 79/16, jeder Körper | `rankSlope_le_79_16` |
| Obergrenze 123/25 mit drittem Element | `rankSlope_le_123_25` |
| Existenz des Grenzwerts | `tendsto_rankSlope'`, `exists_slope` |
| Zusammenfassung ohne `rankSlope` | `slope_bounds`, `slope_bounds_of_third` |

Keine gewünschte Aussage ist weggelassen worden.

## Hilfssätze

Zwei private Hilfssätze in der neuen Datei, `slope_ge` und `slope_le`. Sie wiederholen das Argument von `le_rankSlope` und `ratios_bddBelow` aus `PappusAsymptotic.lean`. Die Originale sind dort `private` und deshalb von außen nicht aufrufbar; `PappusAsymptotic.lean` wird nicht geändert. `rankSlope_le_79_16` folgt aus `Subadditive.lim_le_div` bei n = 16 und `rank16`.

## Ohne sorry, ohne native_decide

Die neue Datei enthält kein `sorry` und kein `native_decide`. `decide` kommt nur für Zahlvergleiche wie `0 < 16` vor. Jeder öffentliche Satz hat ein `#print axioms`.

## Axiomausgabe

Lokaler Bau (Lean 4.36.0, Mathlib aus `lean/lake-manifest.json`, Kopie nach Art des Workflows), `lake build YangBounds.PappusHeadline`:

```
YangBounds/PappusHeadline.lean:132:0: 'MatMulRank.Pappus.Headline.ranks_13_to_16' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:133:0: 'MatMulRank.Pappus.Headline.rank_16' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:134:0: 'MatMulRank.Pappus.Headline.rank_lt_five_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:135:0: 'MatMulRank.Pappus.Headline.rank_lt_five_mul_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:136:0: 'MatMulRank.Pappus.Headline.rank_25_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:137:0: 'MatMulRank.Pappus.Headline.tendsto_rankSlope'' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:138:0: 'MatMulRank.Pappus.Headline.exists_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:139:0: 'MatMulRank.Pappus.Headline.rankSlope_ge_626_129' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:140:0: 'MatMulRank.Pappus.Headline.rankSlope_ge_1626_335' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:141:0: 'MatMulRank.Pappus.Headline.rankSlope_le_79_16' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:142:0: 'MatMulRank.Pappus.Headline.rankSlope_le_123_25' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:143:0: 'MatMulRank.Pappus.Headline.slope_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/PappusHeadline.lean:144:0: 'MatMulRank.Pappus.Headline.slope_bounds_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Actions

Lauf: https://github.com/Justus42/matmul-rank-n2m/actions/runs/49078210321 (workflow `erkundung-pakete.yml`, ausgelöst von Hand auf dem Zweig `claude/vigilant-lamport-0qap7h`). Ergebnis: success. Alle Schritte sind grün: Bau, sorry-Prüfung, `#print axioms`, Axiombericht.

Der Lauf baut den Commit `77b84db9479417537d420448f5331d6d723b4efe`. Mit diesem Commit ist `PappusHeadline.lean` zuletzt geändert worden. Spätere Commits ändern nur diesen Bericht. Der Lauf baut also den Endstand der Lean-Datei und der Modulliste.

Axiomzeilen des Laufs für das Modul `YangBounds.PappusHeadline`:

```
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.exists_slope|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rankSlope_ge_1626_335|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rankSlope_ge_626_129|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rankSlope_le_123_25|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rankSlope_le_79_16|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rank_16|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rank_25_bounds|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rank_lt_five_mul|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.rank_lt_five_mul_of_third|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.ranks_13_to_16|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.slope_bounds|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.slope_bounds_of_third|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|MatMulRank.Pappus.Headline.tendsto_rankSlope'|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|_private.YangBounds.PappusHeadline.0.MatMulRank.Pappus.Headline.slope_ge|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|_private.YangBounds.PappusHeadline.0.MatMulRank.Pappus.Headline.slope_le|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|_private.YangBounds.PappusHeadline.0.MatMulRank.Pappus.Headline.rank_lt_five_mul._proof_1_1|propext,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|_private.YangBounds.PappusHeadline.0.MatMulRank.Pappus.Headline.rank_lt_five_mul._proof_1_2|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|_private.YangBounds.PappusHeadline.0.MatMulRank.Pappus.Headline.rank_lt_five_mul_of_third._proof_1_1|propext,Quot.sound
AXIOM-LINE|YangBounds.PappusHeadline|_private.YangBounds.PappusHeadline.0.MatMulRank.Pappus.Headline.rank_lt_five_mul_of_third._proof_1_2|propext,Classical.choice,Quot.sound
AXIOM-SUMMARY|theorems=1574|nonstandard=0
```
