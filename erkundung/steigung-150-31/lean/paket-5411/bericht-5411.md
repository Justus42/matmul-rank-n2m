Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zum Lean-Paket 54/11 mit Endlichkeitskorrektur

Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-5411.md`. Gelesen wurden nur `CLAUDE.md`, die Leseliste des Auftrags und die Importe, soweit für die Namen nötig (`PappusHopcroftKerr.lean` für `rank_add_columns`, `MatMulRank/Definitions.lean` und `MatMulRank/Solution.lean`, um zu sehen, dass beide Pakete dasselbe `MatMulRank.tensorRank` benutzen). Keine Fremdmodelle, keine Subagenten.

## Dateien

- `erkundung/steigung-150-31/lean/paket-5411/Upper5411.lean` (53 Zeilen, `module`-Kopf, kein `sorry`, kein `native_decide`)
- eigener Block am Ende von `erkundung/steigung-150-31/lean/paket-a9-module.txt`:

      # Paket 54/11: Steigung des Pappus-Netzes mit Endlichkeitskorrektur
      steigung-150-31/lean/paket-5411/Upper5411.lean

Importe: `YangBounds.KernsatzEnd` und `YangBounds.PappusAsymptotic`.

## Satzköpfe

```lean
namespace MatMulRank.Pappus5411

theorem upper_54_11 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ) (hm : 3 ≤ m) :
    11 * tensorRank K 3 2 m ≤ 54 * m + 21

theorem upper_54_11_ceil {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ)
    (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ (54 * m + 10) / 11 + 1
```

`tensorRank` ist `MatMulRank.tensorRank` aus `MatMulRank/Definitions.lean`.

## Beweisgang in Lean

Starke Induktion über `m`:

- `m ≥ 102`: `rank_add_columns K 99 (m - 99)`, `tensorRank_3_2_99_le` (≤ 486) und die Induktionsannahme für `m - 99 ≥ 3`; wegen `11 · 486 = 54 · 99` schließt `omega`.
- `m = 99`: direkt aus `tensorRank_3_2_99_le`, da `11 · 486 = 5346 ≤ 54 · 99 + 21`.
- sonst `3 ≤ m ≤ 101`, `m ≠ 99`: `upper_bound_floor25` gibt `R(m) ≤ 5m − ⌊2m/25⌋`; es bleibt `m ≤ 21 + 11·⌊2m/25⌋`. `omega` allein findet das nicht, daher Fallunterscheidung nach `⌊2m/25⌋ ∈ {0, …, 8}`, jeder Fall mit `omega`.

Die Restmenge entspricht der Beweisskizze im Auftrag (Rest 1 oder 2 wird zu 100 oder 101). Auf der Restmenge ist `s − 11·⌊2s/25⌋` höchstens 21, erreicht bei s = 87 und s = 98 (mit einem Skript nachgezählt; in Lean trägt die Fallunterscheidung).

`upper_54_11_ceil` folgt mit `omega`, da `(54m + 10)/11 + 1 = (54m + 21)/11`.

Vorab wurde der arithmetische Teil mit einer abstrakten Rangfunktion lokal mit Lean 4.36.0 ohne Mathlib geprüft (ohne Ablage im Repo).

## Lauf in Actions

- Paketlauf: Workflow „Lean build (erkundung packages paket-a9)“, Lauf 49117738702, https://github.com/Justus42/matmul-rank-n2m/actions/runs/49117738702
- Commit `b71d65527e86e53acf9f9bb7ca5adf35b8aedbaa`, Ereignis `pull_request`, Beginn 2026-12-13T13:50:54Z, Ende 14:27:12Z, Ergebnis `success`.
- Alle Schritte grün: Bau der gelisteten Module (`Built YangBounds.Upper5411 (2.9s)`), „No sorry in the listed modules“, `#print axioms` und Axiom-Bericht.
- Der Lauf „Lean build (own project lean/)“ (49117738699) auf demselben Commit: `success`.

## Axiom-Bericht

Aus dem Log des Paketlaufs:

```
info: YangBounds/Upper5411.lean:52:0: 'MatMulRank.Pappus5411.upper_54_11' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/Upper5411.lean:53:0: 'MatMulRank.Pappus5411.upper_54_11_ceil' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-LINE|YangBounds.Upper5411|MatMulRank.Pappus5411.upper_54_11|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.Upper5411|MatMulRank.Pappus5411.upper_54_11_ceil|propext,Classical.choice,Quot.sound
AXIOM-SUMMARY|theorems=2921|nonstandard=0
```

Das Modul `YangBounds.Upper5411` hat 19 Zeilen im Scan (die beiden Sätze und 17 automatisch erzeugte private Hilfsbeweise); alle hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.
