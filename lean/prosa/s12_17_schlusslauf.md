# S12-17: Schlusslauf für ⟨3,2,8⟩ auf `stufe12`

Auftrag S12-17 (Stufe 12, Runde 5) des Orchestrators nach Protokoll 0.14. Dieser Bericht hält fest, was geändert wurde, und die Belege nach Abschnitt 5.1 (Bau, Axiom-Bericht, Zweitlauf, Comparator) auf einem Commit von `stufe12`, auf dem der Endsatz `MatMulRank.rank_three_two_eight_eq_40` liegt. Er setzt keinen Status.

## 1. Ausgangslage

- Kopf von `stufe12` beim Beginn (18:23 UTC): `c18e4b78ab0960f47d73746bc8b19c5cf21b0adb` (Merge von Pull Request 339).
- Der Bau-Workflow (`lean-project.yml` mit `.github/scripts/lean_report.py`) nennt den Endsatz, L-01 bis L-36 und den Abgleich der gemeinsamen Definitionen für `Challenge328.lean` bereits seit S12-04, S12-05 bis S12-07 und S12-10. Dort war nichts zu ändern.
- Es fehlten: das Paar 328 in der Comparator-Schleife und der Endsatz im Zweitlauf (Axiom-Abschnitt und `leanchecker --fresh`).

## 2. Änderungen (nur Workflows)

Nach dem Muster von S11-14 (Pull Request 308):

- `.github/workflows/comparator.yml`: Paar `328:comparator328.json` in der Schleife, `lean/comparator328.json` in den Pfaden des Auslösers `pull_request`, in `sha256sum` und `cat` sowie im Kopfkommentar. Gleiche Schritte und dieselbe Gegenprobe ohne `Classical.choice` wie bei den anderen Paaren.
- `.github/workflows/zweitlauf.yml`: neue Liste `THEOREMS_328` (`MatMulRank.rank_three_two_eight_eq_40`, `YangBounds.R328.rank_eq_40`, `YangBounds.R328.lower_bound_328`, `YangBounds.Upper3x2x8.rank_three_two_eight_le_40`) im Abschnitt `#print axioms`, dazu die Importe `YangBounds.Upper3x2x8`, `YangBounds.R328Endsatz`, `MatMulRank.Solution328`; neuer Schritt `leanchecker --fresh` auf `MatMulRank.Solution328`.

Keine Datei unter `lean/` außer diesem Bericht geändert: keine Beweise, Aussagen, Definitionen, keine Comparator-Konfiguration.

## 3. Prüfungen durch Ablesen (auf `c18e4b7`)

- `git diff origin/main origin/stufe12` an `README.md`, `ergebnisse/`, `lean/MatMulRank/Challenge.lean`, `Challenge327.lean`, `ChallengeFamily.lean`, `ChallengeFamily3.lean`: leer.
- Dateien zu B-037 (`lean/YangBounds/Fam3*.lean`, `ChallengeFamily3.lean`, `SolutionFamily3.lean`, `Family3Check.lean`, `comparatorFamily3.json`) zwischen `main` und `stufe12`: leer.
- Definitionsblock (`-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`) in `Challenge328.lean`: zeichengleich zu `Definitions.lean` und zu den vier anderen Aussagen-Dateien (33 Zeilen, sha256 des Blocks `9adb1396…ec8a`).
- `Challenge328.lean` ist gegenüber `ffc8f75` (Stand des Aussagen-Abgleichs) unverändert (`git diff` leer), sha256 der Datei `70ca3978…b784`.
- `R328Zusatz.lean`: das Wort `sorry` steht nur im Kommentar (Zeile 13). Der Beleg ohne `sorryAx` folgt aus dem Axiom-Bericht (L-35) in Abschnitt 4.

## 4. Läufe

Werden nach dem Merge ergänzt.
