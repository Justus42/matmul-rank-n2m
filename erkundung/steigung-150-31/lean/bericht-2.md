Außerhalb der Stufen, ungeprüft, kein Status.

# Brent-Fehler im bewegten Rahmen

Grundlage des Laufs war `main` bei `e909d904eb06a974a151e3079bb80471f681256f` mit Paket 1 aus PR 386. Die beiden Definitionen `epsilon` und `liftDirection` sowie die fünf Satzköpfe T-14 bis T-18 stimmen wörtlich mit Paket 2 des Bauplans überein. [Bauplan](bauplan.md) · [Paket 1](paket-1/SlopeBrentFixed.lean) · [Übergabe, §§5.1–5.5](../uebergabe-chatgpt.md#51-rahmen-und-notation) · [Gegenlesen](../gegenlesen-astra.md)

## Aussagen und Axiome

`A` steht für die vom Dateilauf ausgegebene Liste `[propext, Classical.choice, Quot.sound]`.

| Aussage | Name in `YangBounds.Slope.Brent` | Stand | `#print axioms` |
| --- | --- | --- | --- |
| T-14 · L2 | `moving_brent_range` | Bildinklusion in den Summenraum `S` geladen | A |
| T-15 · L3a | `moving_brent_bound` | Schranken für das volle erste Fehlerbild und seine Restriktion auf Ω geladen | A |
| T-16 · L3b | `moving_direction_bound` | Gerichtete Schranke auf ganz `HLambda` geladen | A |
| T-17 · L4 | `moving_second_brent_range` | Bild des zweiten Brent-Fehlers auf dem ersten Kern in `E_all ∩ U` geladen | A |
| T-18 · L4 | `moving_second_direction_range` | Gerichtete Bildinklusion in `E_λ ∩ U` für konstante Richtung geladen | A |
| Blockformel auf Z | `brent_block_on_Z_formula` | Explizite Ω-Blockformel aus §2.1 auf Z geladen | A |
| Rangtransport | `brent_block_on_Z_range` | Gleichheit des Blockbilds mit dem Bild des Ω-Fehlerpaares geladen | A |
| Paarbudget aus §5.5 | `moving_brent_pair_bound` | Budget für beide Brent-Fehler vor Restriktion geladen | A |
| RANK | `moving_rank_bounds` | Drei Rangschranken für den Block auf Z, den G-Fehler und den ersten Fehler auf Ω geladen | A |
| PAIR | `moving_direction_pair_bound` | Beide Ungleichungen für das gerichtete Fehlerpaar geladen | A |

Die beiden Kettenregeln differenzieren die unskalierte Summe und ihren ersten partiellen Jet mit `Derivation.leibniz`. T-14 verwendet nur die erste Kettenregel und die Nichtnullheit von `A₀(z)`. T-15 und T-16 verwenden den projizierten ersten Fehler und den Kern mit Dimension `d` aus Paket 1. Für T-17 und T-18 wird das punktierte Tripel aus der ersten Ableitung konstruiert. Die zweite Ableitung liefert die Gleichung mit dem Faktor zwei. Erst bei der Folgerung auf die Bildinklusion wird durch zwei dividiert. Im gerichteten Fall gehen das Tripel `directionSyzygy` und die Konstanz der eingebetteten Richtungskoeffizienten in die Konstruktion ein. [Lean-Datei](paket-2/SlopeBrentMoving.lean)

Für RANK wird `r_{0,Z}` durch den eingebetteten Block `brentBlockOnZ` dargestellt. Auf `Z` ist der T7-Koeffizient das Urbild unter `thetaToZ`. Die geladene Blockformel lautet `(v − σ_π(j), −Q(j))` jeweils auf Ω. Der anschließende Rangtransport verwendet die Surjektivität des Rücktransports und das Vorzeichen aus GEM-2. Der globale Abflachungsprojektor aus §2.1 wurde für diesen Lauf nicht als Lean-Objekt konstruiert. PAIR verwendet Rang-Nullität für die erste Projektion des Paarbildes. [Übergabe, §§2.1–2.3 und 5.5](../uebergabe-chatgpt.md#21-kanonische-einbettung-und-exakte-teilränge)

## Dateilauf und Kopien

Lean war `4.36.0` für `x86_64-unknown-linux-gnu`, Release, Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib war auf Tag `v4.36.0`, Commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

| Befehl aus `lean/` der separaten Projektkopie | Exitcode |
| --- | --- |
| `lake env lean --version` | 0 |
| `git -C .lake/packages/mathlib rev-parse HEAD` | 0 |
| `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` | 0 |
| `lake env lean YangBounds/SlopeBrentMoving.lean` | 0 |
| `lake build +YangBounds.SlopeBrentMoving` | 0 |
| `sha256sum YangBounds/Slope{Polynomial,Frame,ErrorSpace,MovingRelations1,BrentFixed,BrentMoving}.lean` | 0 |
| `git diff --exit-code HEAD -- lakefile.toml lake-manifest.json` | 0 |

Jeder Kopierbefehl endete mit Exitcode 0. Der Bytevergleich aller sechs Kopien mit den Vorlagen und der wörtliche Vergleich der Satzköpfe endeten ebenfalls mit Exitcode 0.

```sh
cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/
cp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/
cp ../erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean YangBounds/
```

| Temporäre Datei in `lean/YangBounds/` | SHA-256 der Kopie und der Vorlage |
| --- | --- |
| `SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |
| `SlopeBrentFixed.lean` | `d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b` |
| `SlopeBrentMoving.lean` | `a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66` |

## Wörtliche Ausgabe von `#print axioms`

```text
'YangBounds.Slope.Brent.moving_brent_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_brent_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_direction_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_second_brent_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_second_direction_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brent_block_on_Z_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brent_block_on_Z_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_brent_pair_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_rank_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_direction_pair_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Laufgrenzen

In der Lieferdatei gibt es keine `sorry`-Stellen, keine neu deklarierten Axiome und kein `native_decide`. Der Dateilauf und der gezielte Modulbau decken Paket 2 ab. Ein vollständiger Projektbau aller Ziele, Paket 3 und Paket 4, ein separater `leanchecker`-Lauf, der Palomar-Comparator, GitHub Actions und eine Wiederholung der numerischen Gegenprobe wurden nicht ausgeführt.
