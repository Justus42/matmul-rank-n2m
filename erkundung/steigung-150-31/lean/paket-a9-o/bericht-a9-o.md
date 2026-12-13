Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket O: NoCaseA in Charakteristik zwei und R(⟨3,2,9⟩) = 45 über jedem Körper

## Auftrag und Rahmen

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-o.md` (auf `main`).

Gelesen habe ich nur `CLAUDE.md` und die Leseliste:

- aus `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md` die Zeile „Rangschluss (1–31)“ der Abgleichstabelle;
- `erkundung/steigung-150-31/lean/paket-a9-n/bericht-a9-n.md` und die Satzköpfe in `TorusBoundN.lean`;
- die Satzköpfe von `rank_3_2_9_of_noCaseA` und `NoCaseA` (`paket-11/NineShortAnyChar.lean`), `rank_3_2_9` (`paket-7/SmallRanksNine.lean`), `rank_three_two_nine_le_45` (`paket-8/Upper3x2x9.lean`), `rank_three_two_nine_eq_45` (`paket-8/Solution329.lean`) und `tensorRank_eq_yangBounds` (`lean/MatMulRank/Solution.lean`);
- `erkundung/steigung-150-31/lean/paket-a9-module.txt`, `.github/workflows/erkundung-pakete.yml` und dazu `.github/scripts/erkundung_pakete.py`, das der Workflow aufruft.

Was ich über die Leseliste hinaus geöffnet habe, und warum:

- Den Bericht N habe ich ganz gelesen. Er sagt, für `caseA_contradiction` blieben nur die Quantoren und die Instanz zu setzen. `caseA_contradiction` verlangt aber zusätzlich `DiagWitness M f`. Deshalb habe ich in `paket-a9-a/RigidFrameA.lean` die Struktur `CaseA` und `noCaseA_iff` nachgesehen, in `paket-a9-b/RigidWitnessB.lean` die Struktur `DiagWitness` und den Kopf von `diagonal_witness`.
- In `paket-5/SmallRanks.lean` und `paket-7/SmallRanksNine.lean` habe ich nur die Importzeilen gelesen, um die Bauordnung festzulegen.
- In der gepinnten Mathlib habe ich `CharTwo.of_one_ne_zero_of_two_eq_zero` (`Mathlib/Algebra/CharP/Two.lean`) und die Instanz `CharP K⟮X⟯ p` (`Mathlib/FieldTheory/RatFunc/Basic.lean`) nachgesehen.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Ich habe keine Subagenten und keine Fremdmodelle benutzt. Aus dem Projektgedächtnis war nichts eingeblendet.

## Dateien

| Datei | Zeilen | SHA-256 |
|---|---|---|
| `paket-a9-o/RankNineAllO.lean` | 60 | `6623c125b3ee3775ff2a3bb3f3637d194cef187aeb500268c2a1d1472dc60d7e` |

Kopf: `module`, `public import`, `@[expose] public section`, wie bei A bis N. Importe: `MatMulRank.Definitions`, `MatMulRank.Solution`, `YangBounds.NineShortAnyChar`, `YangBounds.SmallRanksNine`, `YangBounds.Upper3x2x9`, `YangBounds.TorusBoundN`.

Modulliste: Ein neuer Block `# Paket O` steht direkt hinter dem Block `# Paket N`. Er hat drei Zeilen:

```
# Paket O
steigung-150-31/lean/paket-5/SmallRanks.lean
steigung-150-31/lean/paket-7/SmallRanksNine.lean
steigung-150-31/lean/paket-a9-o/RankNineAllO.lean
```

`SmallRanksNine` (Paket 7) lag bisher weder unter `lean/YangBounds/` noch in der Modulliste. Dasselbe gilt für seinen Import `SmallRanks` (Paket 5). Beide Dateien sind unverändert und werden nur mitgebaut. Ihre übrigen Importe (`SlopeGrowthTwo`, `SlopeFiberK52`, `SlopeQuadraticBound`, `SlopeGrowth`, `FamFrame`) liegen schon unter `lean/YangBounds/`. `NineShortAnyChar`, `Upper3x2x9` und `TorusBoundN` stehen bereits weiter oben in der Liste. `MatMulRank.Solution` und `MatMulRank.Definitions` gehören zum Hauptbaum `lean/`. Sie werden gelesen und nicht verändert.

Sonst ist nichts geändert: nichts unter `lean/`, keine andere Datei unter `erkundung/` und kein Workflow.

## Die Sätze und ihre Köpfe

```lean
namespace YangBounds

theorem noCaseA_charTwo (k : Type u) [Field k] [CharP k 2] : NoCaseA k

theorem rank_3_2_9_all (K : Type u) [Field K] : 45 ≤ YangBounds.tensorRank K 3 2 9

end YangBounds

namespace MatMulRank

theorem rank_three_two_nine_eq_all (K : Type u) [Field K] : tensorRank K 3 2 9 = 45

end MatMulRank
```

`noCaseA_charTwo` steht im Namensraum `YangBounds`, wie `NoCaseA` und `rank_3_2_9_of_noCaseA`. `rank_3_2_9_all` ist ein Hilfssatz für die Untergrenze aus Ziel 2 und hat einen eigenen Namen. `MatMulRank.rank_three_two_nine_eq_all` steht neben `rank_three_two_nine_eq_45` aus `Solution329.lean`, ohne Namenskonflikt.

### Beweiswege

1. `noCaseA_charTwo`: `Rigid.noCaseA_iff.mpr` (Paket A) macht aus dem Ziel die Aussage, dass `CaseA alg M` zum Widerspruch führt. Zu `hA : CaseA alg M` liefert `Rigid.diagonal_witness hA` (Paket B, mit `[CharP k 2]`) ein `f` mit `DiagWitness M f`. Dann schließt `Rigid.caseA_contradiction hA hf` (Paket N).
   **Abweichung von Bericht N:** Dort heißt es, es blieben „nur die Quantoren und die Charakteristik-Instanz“. Tatsächlich braucht man zusätzlich den Zeugen aus `diagonal_witness`. Das ist ein Aufruf eines vorhandenen Satzes und kein neuer Beweisschritt.
2. `rank_3_2_9_all`: Fallunterscheidung nach `(2 : K) = 0`.
   - Gilt `2 = 0`, so gibt `CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo` die Instanz `CharP K 2`. Die Instanz `CharP (RatFunc K) 2` kommt aus Mathlib (`instance [Field K] [CharP K p] : CharP K⟮X⟯ p`, über `charP_of_injective_algebraMap'`). Im Beweis steht sie ausdrücklich als `have : CharP (RatFunc K) 2 := inferInstance`. Danach schließt `rank_3_2_9_of_noCaseA K (noCaseA_charTwo (RatFunc K))`.
   - Gilt `2 ≠ 0`, schließt `rank_3_2_9 K hTwo`.
3. `rank_three_two_nine_eq_all`: `rw [tensorRank_eq_yangBounds]`, dann `le_antisymm` aus `Upper3x2x9.rank_three_two_nine_le_45 K` und `rank_3_2_9_all K`. Das ist derselbe Weg wie in `Solution329.lean`, nur ohne `hTwo`.

## Bau

### Lokal

Die Toolchain v4.36.0 habe ich von GitHub geladen und mit `elan toolchain link` verknüpft, danach `lake exe cache get` ausgeführt. Die Dateien der Modulliste habe ich mit dem Skript des Workflows (`erkundung_pakete.py stage`) nach `lean/YangBounds/` kopiert. Es gab keinen Konflikt mit vorhandenen Dateien.

- `lake build YangBounds.RankNineAllO`: Exit 0, `Build completed successfully (18507 jobs)`, Wandzeit 398 s.
- Der erste Lauf zeigte in `RankNineAllO` zwei Linter-Hinweise: `haveI` statt `have` für Aussagen. Ich habe beide auf `have` umgestellt.
- Der Lauf danach: Exit 0, ohne Warnung in `RankNineAllO`. Die Warnungen aus älteren Dateien (unbenutzte simp-Argumente, veraltete Namen) habe ich nicht angefasst.

Danach habe ich die Kopien unter `lean/YangBounds/` entfernt und das Override zurückgesetzt. `git diff --exit-code lean/` ist leer.

Suche in `RankNineAllO.lean` nach `sorry`, `admit`, `native_decide`, `axiom` (außer `#print axioms`) und `maxHeartbeats`: kein Treffer.

### Actions

Workflow „Lean build (erkundung packages paket-a9)“ auf Pull Request #1094:

- Lauf 49138172323 (https://github.com/Justus42/matmul-rank-n2m/actions/runs/49138172323) auf dem Zweig-Commit `de0cc5c`; der Runner baute den Merge-Commit `df9103b`.
- Beginn 17:05:20 UTC, Ende 17:36:07 UTC. Ergebnis: **success**. Alle Schritte grün: Kopieren, Bauen, keine `sorry`, `#print axioms`, Axiom-Auswertung.
- Bau: `Build completed successfully (18677 jobs)`. `SmallRanks` (3,5 s), `SmallRanksNine` (6,1 s) und `RankNineAllO` (3,5 s) wurden ohne Warnung gebaut.

Der Workflow „Lean build (own project lean/)“ lief auf demselben Commit ebenfalls mit **success** (Lauf 49138172306).

Der Commit mit diesem Bericht löst den Paket-Workflow erneut aus, weil der Pfad `paket-a9-*/**` betroffen ist. Die Lean-Datei ist dabei unverändert. Ich habe diesen Lauf nicht mehr abgewartet; er steht im Pull Request.

## Axiom-Bericht

Am Dateiende stehen drei Zeilen `#print axioms`. Lokale Ausgabe:

```
'YangBounds.noCaseA_charTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.rank_3_2_9_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_nine_eq_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Auswertung in Actions (Lauf 49138172323) gibt dasselbe:

```
AXIOM-LINE|YangBounds.RankNineAllO|MatMulRank.rank_three_two_nine_eq_all|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.RankNineAllO|YangBounds.noCaseA_charTwo|propext,Classical.choice,Quot.sound
AXIOM-LINE|YangBounds.RankNineAllO|YangBounds.rank_3_2_9_all|propext,Classical.choice,Quot.sound
```

Für die neu gelisteten Module `SmallRanks` und `SmallRanksNine` meldet Actions bei jedem Satz ebenfalls nur `propext, Classical.choice, Quot.sound`. Das gilt auch für `rank_3_2_9`.

## Grenzen

- Alles hier ist ungeprüft und hat keinen Status. Ein grüner Bau sagt nichts darüber, ob `NoCaseA`, `CaseA`, `DiagWitness` und die Sätze der Pakete A bis N, 5, 7, 8 und 11 die Prosa treu wiedergeben. Ich habe sie nicht nachgeprüft.
- `MatMulRank.tensorRank` kommt aus `MatMulRank/Definitions.lean` im Hauptbaum. Die Aussage hängt an dieser Definition und an der Brücke `tensorRank_eq_yangBounds`.
- Der Pull Request geht an `main`. Er wird nach dem Auftrag erst nach der Einreichung von Stufe 16 gemergt (Justus).
