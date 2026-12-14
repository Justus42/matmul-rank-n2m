Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „quadrat“, Etappe 4: Endschluss, Aussagen-Datei und Lösungsdatei

Gegenstand ist der Bauplan `erkundung/n2n/claude/lean-bauplan.md`, §3.5 und Etappe 4. Er gehört zum Beweisvorschlag `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, im Folgenden „die Prosa“.

**Lesestand.** `main` auf Commit `439b049` (nach dem Merge von #1127). Gelesen habe ich `CLAUDE.md`, die Paketdateien der Etappen 1 bis 3 und unter `lean/` die Dateien `MatMulRank/Definitions.lean`, `MatMulRank/Solution.lean` (die Brücke `tensorRank_eq_yangBounds`), `MatMulRank/YangPlusOneBundle.lean` (als Muster), `YangBounds/Statements.lean` (`yang_theorem_two`), `YangBounds/Basic.lean` (`tensorRank`, `le_tensorRank_iff`) und `YangBounds/YangN3Teil2.lean` (`removeZeroAlpha`). Das Muster `lean/MatMulRank/ChallengePappus.lean` liegt nicht auf `main`. Ich habe es mit `lean/MatMulRank/SolutionPappus.lean` und `lean/comparatorPappus.json` vom Sammelzweig `stufe16` gelesen. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Drei neue Dateien unter `erkundung/n2n/lean/paket-quadrat/`:

| Datei | Zeilen | Inhalt |
|---|---|---|
| `SquareEnd.lean` | 107 | Endschluss über `YangBounds.tensorRank` |
| `SquareStatements.lean` | 117 | Aussagen-Datei, nur Mathlib-Importe, Beweise `sorry` |
| `SquareSolution.lean` | 66 | Lösungsdatei: beweist die Aussagen von `SquareStatements.lean` |

`SquareEnd.lean` und `SquareSolution.lean` enthalten kein `sorry`. Die Modulliste nennt beide. Unter `lean/` und `.github/` ist nichts geändert. Für die Lösungsdatei war unter `lean/` keine Änderung nötig.

## Der Hauptsatz

```lean
theorem YangBounds.Square.square_rank_ge (K : Type u) [Field K] (d : ℕ) (hd : 4 ≤ d) :
    (d + 1) * (d + 1) + 3 * (d + 1) - 2 ≤ tensorRank K (d + 1) 2 (d + 1)
```

Dabei ist `tensorRank` das `YangBounds.tensorRank` aus `lean/YangBounds/Basic.lean`, wie in `yang_theorem_two`.

Der Beweis steht in `SquareEnd.lean`. Gegeben ist eine Zerlegung `alg` von ⟨d+1,2,d+1⟩ über K der Länge r mit r + 3 ≤ (d+1)² + 3(d+1). Daraus folgt ein Widerspruch:

1. `removeZeroAlpha` streicht alle Terme mit α_t = 0. Die Länge wächst dabei nicht (`removeZeroAlpha_length_le`), und kein α_t ist mehr null (`removeZeroAlpha_alpha_ne_zero`).
2. Am generischen Punkt `genAlgSq` gelten (N1) (`genSN1Sq`) und (N2) (`genSN2Sq`), siehe Etappe 3.
3. Nach `isSymmSq_of_length` (Etappe 1) ist `genAlgSq` symmetrisch.
4. Nach `not_isSymmSq_genAlgSq` (Etappe 3, über `satzC_kern_sq` aus Etappe 2) ist `genAlgSq` nicht symmetrisch. Dessen Voraussetzung 2r < n(3n+1) folgt mit `nlinarith` aus r + 3 ≤ n² + 3n.

Die Schritte 2 bis 4 bilden `square_bound_of_alpha_ne_zero`. Mit Schritt 1 entsteht daraus `square_bound_algorithm`, der Satz für einzelne Verfahren:

```lean
theorem YangBounds.Square.square_bound_algorithm {K : Type u} [Field K] {d r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) (hd : 4 ≤ d) :
    (d + 1) * (d + 1) + 3 * (d + 1) - 2 ≤ r
```

Mit `le_tensorRank_iff` folgt der Hauptsatz.

Weitere Sätze in `SquareEnd.lean`:
- `square_rank_ge_of_five_le` und `square_bound_algorithm_of_five_le`: dieselben Schranken, formuliert mit n ≥ 5 statt n = d + 1.
- `square_yang_plus_one`: (n + 2) n + (n − 3) + 1 ≤ R_K(⟨n,2,n⟩) für n ≥ 5. Das ist um eins größer als `yang_theorem_two` mit m = n. Der Beweis ist reine Arithmetik: Für n ≥ 5 gilt (n + 2) n + (n − 3) + 1 = n² + 3n − 2.
- `square_rank_five_ge`: 38 ≤ R_K(⟨5,2,5⟩). Yang gibt hier 37.

## Aussagen-Datei `SquareStatements.lean`

Die Datei ist nach dem Muster von `ChallengePappus.lean` aufgebaut:
- Sie importiert nur Mathlib, und zwar genau die vier Importe von `lean/MatMulRank/Definitions.lean`.
- Ihr Block zwischen `-- BEGIN SHARED DEFINITIONS` und `-- END SHARED DEFINITIONS` ist zeichengleich mit dem Block in `Definitions.lean`. Ich habe ihn per Skript herauskopiert, nicht abgetippt.
- Danach folgen vier Sätze im Namensraum `MatMulRank`, jeder mit `sorry`.
- Die Datei hat 117 Zeilen.

| Satz | Aussage |
|---|---|
| `square_rank_ge` | `n * n + 3 * n - 2 ≤ tensorRank K n 2 n` für `5 ≤ n` |
| `square_rank_ge_algorithm` | jedes `alg : BilinearAlgorithm K n 2 n r` mit `5 ≤ n` hat `n * n + 3 * n - 2 ≤ r` |
| `square_yang_plus_one` | `(n + 2) * n + (n - 3) + 1 ≤ tensorRank K n 2 n` für `5 ≤ n` |
| `square_rank_five_ge` | `38 ≤ tensorRank K 5 2 5` |

Keiner der Sätze setzt etwas über den Körper K voraus. Die Aussagen benutzen n = d + 1 ≥ 5 statt d ≥ 4. So lassen sie sich ohne den Umweg über d lesen. Dieselbe Aussage in der Form mit d steht in `SquareEnd.lean` (`square_rank_ge`). Der Kopfkommentar nennt die Grenzen der Aussage: nur Tensorrang, nur m = n, natürliche Subtraktion ohne Abschneiden für n ≥ 5, `sInf` über einer nichtleeren Menge.

## Lösungsdatei `SquareSolution.lean`

Die Datei folgt dem Muster von `SolutionPappus.lean`:
- Sie importiert `MatMulRank.Definitions`, `MatMulRank.Solution` (für die Brücke `tensorRank_eq_yangBounds`) und `YangBounds.SquareEnd`.
- Sie importiert die Aussagen-Datei nicht, denn sie deklariert dieselben Namen.

Die Beweise setzen nur zusammen:
- `square_rank_ge`: `rw [tensorRank_eq_yangBounds]` und dann `square_rank_ge_of_five_le`.
- `square_rank_ge_algorithm`: `square_rank_ge` und `Nat.sInf_le ⟨alg⟩`.
- `square_yang_plus_one`: über die Brücke aus `YangBounds.Square.square_yang_plus_one`.
- `square_rank_five_ge`: `square_rank_ge` mit n = 5.

## Aussagen-Abgleich (lokal)

Comparator ist nicht gelaufen. Lokal habe ich zwei Abgleiche gemacht:

1. **Text** (Python-Skript): Definitionsblock und Importe von `SquareStatements.lean` und `Definitions.lean` sind zeichengleich. Beide Dateien deklarieren dieselben vier Satznamen. Die Kopfzeile jedes Satzes, von `theorem` bis `:=` mit normalisierten Leerzeichen, ist in Aussagen- und Lösungsdatei gleich. Ergebnis: `RESULT OK`.
2. **Ausgearbeitete Typen** (Lean): Zwei getrennte Dateien importieren je `YangBounds.SquareStatements` oder `YangBounds.SquareSolution`. Beide geben mit `pp.all` die Typen der vier Sätze, von `MatMulRank.BilinearAlgorithm` und von `MatMulRank.tensorRank` aus, dazu einen Hash des Werts von `tensorRank`. Die beiden Ausgaben (je 42 Zeilen) sind nach `diff` gleich.

Bei einer späteren Überführung nach `lean/MatMulRank/` wären dazu eine Comparator-Konfiguration nach dem Muster von `comparatorPappus.json` nötig und ein Eintrag im Comparator-Workflow. Beides habe ich nicht angelegt: Es liegt unter `lean/` und `.github/`.

## Workflow und Modulliste

Die Modulliste nennt neu `SquareEnd.lean` und `SquareSolution.lean`. `SquareStatements.lean` steht absichtlich nicht darin, aus zwei Gründen:
- Die Datei enthält `sorry`. Die `sorry`-Prüfung des Workflows würde fehlschlagen.
- Der Axiom-Schritt importiert alle gelisteten Module in eine Datei. Dort kämen `MatMulRank.BilinearAlgorithm` und die vier Satznamen doppelt vor.

Der Workflow baut die Aussagen-Datei deshalb nicht. Lokal baut sie: `lake build YangBounds.SquareStatements` meldet genau die vier erwarteten `sorry`-Warnungen und sonst nichts.

Soll der Workflow die Aussagen-Datei mitbauen und den Block mitprüfen, braucht er einen eigenen Schritt, ähnlich dem Blockvergleich in `lean-project.yml`. Das wäre eine Änderung am Workflow über die Modulliste hinaus, und die habe ich nicht gemacht.

## Lokale Prüfung

Ablauf wie im Workflow, mit `.github/scripts/erkundung_pakete.py` und den sechs Modulen der Liste:
- `stage`: alle Dateien kopiert. `lake build`: Exit 0.
- `sorry-check`: `SORRY-COUNT|0`.
- `axiom-report`: `AXIOM-SUMMARY|theorems=100|nonstandard=0`.
- In den Paketdateien gibt es keine Warnung.

Danach habe ich die Kopien unter `lean/YangBounds/` wieder entfernt, und `git status` zeigt dort nichts.

## Axiombericht für den Hauptsatz

Die Angaben stammen aus den `#print axioms`-Zeilen der Dateien und aus dem Axiom-Schritt des Workflows (lokal):

| Satz | Axiome |
|---|---|
| `YangBounds.Square.square_rank_ge` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.Square.square_bound_algorithm` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.Square.square_yang_plus_one` | `propext`, `Classical.choice`, `Quot.sound` |
| `MatMulRank.square_rank_ge` (Lösungsdatei) | `propext`, `Classical.choice`, `Quot.sound` |
| `MatMulRank.square_rank_ge_algorithm` | `propext`, `Classical.choice`, `Quot.sound` |
| `MatMulRank.square_yang_plus_one` | `propext`, `Classical.choice`, `Quot.sound` |
| `MatMulRank.square_rank_five_ge` | `propext`, `Classical.choice`, `Quot.sound` |

Das Paket benutzt weder `sorryAx` noch eigene Axiome oder `native_decide`.

## Offene Punkte

- Comparator ist nicht gelaufen, es gibt nur den lokalen Abgleich oben.
- Der Workflow baut die Aussagen-Datei nicht (siehe oben).
- Der Kopfkommentar der Aussagen-Datei verweist auf `SquareSolution.lean` und auf den Zweig `stufe16`. Bei einer Überführung nach `lean/MatMulRank/` müssten diese Verweise und die Dateinamen angepasst werden. Dann ist der Abgleich mit `Definitions.lean` zu wiederholen.
- Nicht verwendet: Fremdmodelle und eigene Subagenten. Der längste Rechenblock war der lokale Gesamtbau, er lag unter 30 Minuten.
