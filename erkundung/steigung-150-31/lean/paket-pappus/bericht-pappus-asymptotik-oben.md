Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus: obere Schranke der Asymptotik ohne Bedingung an zwei

Ausgangsstand ist `main` bei `da598b0`. Neue Datei ist
`erkundung/steigung-150-31/lean/paket-pappus/PappusAsymptoticUpper.lean`
im Namensraum `MatMulRank.Pappus`. Sie importiert `YangBounds.PappusAsymptotic`.
Die Modulliste `paket-a9-module.txt` führt sie hinter `PappusAsymptotic.lean`.

## Inhalt

`rankSlope_upper` übernimmt den zweiten Teil von `rankSlope_bounds` ohne die
Annahme `(2 : K) ≠ 0`. Der Beweis benutzt diese Annahme dort ohnehin nicht. Er
schätzt `rankSlope K` mit `Subadditive.lim_le_div` bei Breite 25 durch
`tensorRank K 3 2 25 / 25` ab und setzt dann `rank25_upper_of_third` ein.

`ratios_bddBelow` ist in `PappusAsymptotic.lean` als `private` erklärt und
außerhalb des Moduls nicht sichtbar. Die neue Datei beweist es darum als
`ratios_bddBelow'` noch einmal, ebenfalls `private`, mit demselben Beweis.

`rankSlope_bounds_all` setzt `rankSlope_lower` und `rankSlope_upper` zusammen.

## Satzköpfe

```lean
namespace MatMulRank.Pappus

theorem rankSlope_upper (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    rankSlope K ≤ 123 / 25

theorem rankSlope_bounds_all (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    558 / 115 ≤ rankSlope K ∧ rankSlope K ≤ 123 / 25
```

## Axiomausgabe

`#print axioms` in der Datei, aus dem Build-Log des Actions-Laufs:

```
info: YangBounds/PappusAsymptoticUpper.lean:33:0: 'MatMulRank.Pappus.rankSlope_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/PappusAsymptoticUpper.lean:34:0: 'MatMulRank.Pappus.rankSlope_bounds_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Axiomscan des Workflows für das Modul:

```
AXIOM-MODULE|YangBounds.PappusAsymptoticUpper|3
AXIOM-LINE|YangBounds.PappusAsymptoticUpper|MatMulRank.Pappus.rankSlope_bounds_all|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusAsymptoticUpper|MatMulRank.Pappus.rankSlope_upper|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.PappusAsymptoticUpper|_private.YangBounds.PappusAsymptoticUpper.0.MatMulRank.Pappus.ratios_bddBelow'|propext,Classical.choice,Quot.sound
```

Gesamtausgabe des Laufs: `SORRY-COUNT|0`, `AXIOM-SUMMARY|theorems=1526|nonstandard=0`.
Die Datei enthält weder `sorry` noch `native_decide`.

## Actions

Workflow „Lean build (erkundung packages paket-a9)“ auf Commit
`300a1d8`, Ergebnis success:
https://github.com/Justus42/matmul-rank-n2m/actions/runs/49075259818
