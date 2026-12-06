# Bericht S13-R1-A: Portierung der Kette 402/83 nach `lean/`

Auftrag S13-R1-A, Stufe 13, Runde 1 (Tor-Punkte 1 und 2 ohne Aussagen-Abgleich). Grundlage: `PROTOKOLL.md` Version 0.15, Abschnitt 3, Stufe 13, und `CLAUDE.md`, beide auf `origin/main` gelesen. Dieser Bericht setzt keinen Status. Keine Fremdmodell-Anfragen, keine eigenen Subagenten, kein Gedächtniseintrag. Eingeblendet war das Projektgedächtnis (Index und drei Einzeleinträge zum Lean-Bau und zu Git-Regeln); daraus wurde nichts als gegeben übernommen.

## 1. Ausgangsstand der Quellen

Die 19 Quelldateien auf `stufe13` (Stand `63fc0bd`) sind bytegleich mit `main` bei `42fbe80` (`git show 42fbe80:<pfad> | sha256sum` gegen die Datei, alle 19 gleich). SHA-256 je Datei:

| Quelle unter `erkundung/` | Ziel unter `lean/` | SHA-256 |
|---|---|---|
| `steigung-bauplan/paket-a/SlopePolynomial.lean` | `YangBounds/SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `steigung-bauplan/paket-b/SlopeFrame.lean` | `YangBounds/SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `steigung-bauplan/paket-d/SlopeErrorSpace.lean` | `YangBounds/SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `steigung-bauplan/paket-e/SlopeMovingRelations1.lean` | `YangBounds/SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |
| `steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` | `YangBounds/SlopeDimensions.lean` | `8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8` |
| `steigung-150-31/lean/paket-1/SlopeBrentFixed.lean` | `YangBounds/SlopeBrentFixed.lean` | `d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b` |
| `steigung-150-31/lean/paket-2/SlopeBrentMoving.lean` | `YangBounds/SlopeBrentMoving.lean` | `a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66` |
| `steigung-150-31/lean/paket-3/SlopeQuadratic.lean` | `YangBounds/SlopeQuadratic.lean` | `018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001` |
| `steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean` | `YangBounds/SlopeQuadraticBound.lean` | `58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a` |
| `steigung-150-31/lean/paket-5/SlopeGrowth.lean` | `YangBounds/SlopeGrowth.lean` | `879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe` |
| `steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean` | `YangBounds/SlopeGrowthTwo.lean` | `67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042` |
| `steigung-150-31/lean/paket-6/SlopeFiberK52.lean` | `YangBounds/SlopeFiberK52.lean` | `9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c` |
| `steigung-150-31/lean/paket-11/SlopeHasse.lean` | `YangBounds/SlopeHasse.lean` | `70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f` |
| `steigung-150-31/lean/paket-13/SlopeOmega.lean` | `YangBounds/SlopeOmega.lean` | `a99df51d1cb15d8514f294f3433046e2062ff2a68843aedfc3c3201e35b65137` |
| `steigung-150-31/lean/paket-14/SlopeRestProfiles.lean` | `YangBounds/SlopeRestProfiles.lean` | `e473a55dfe98876df401e442fac30067ffe99a14e203f731f6589d3b5123c7f5` |
| `steigung-150-31/lean/paket-14/SlopeTwentyOne.lean` | `YangBounds/SlopeTwentyOne.lean` | `d148b252cb29e399145639c19c4cd0d42b3b2c1749f90a2ac7bad24e87d164a8` |
| `steigung-150-31/lean/paket-17/SlopeKappa.lean` | `YangBounds/SlopeKappa.lean` | `271e43771eef44f810489b137d19cd4703b7518cbab56eb93d2e1d7af5d546ec` |
| `steigung-150-31/lean/paket-17/ChallengeSlope40283.lean` | `MatMulRank/ChallengeSlope40283.lean` | `ed0adda2f33dad8216f2ed6f236bb2674fe2e24c53cd4494846ccd1021237d9f` |
| `steigung-150-31/lean/paket-17/SolutionSlope40283.lean` | `MatMulRank/SolutionSlope40283.lean` | `9c01c160a762dc48faa650368f3bc334fb274721b670c62bb7e05ead7fc3f98f` |

## 2. Was geändert wurde

Pull Request 574 an `stufe13`, Commit `8ce6c87`, Merge `0cbfe3b6fc0435313e1ca53644398e90f062789d`.

- Die 19 Dateien mit `cp` kopiert, danach `cmp` gegen die Quelle ohne Abweichung. Keine der 19 Dateien wurde geändert. Ein Grep fand in den 19 Dateien kein `native_decide` und keine `axiom`-Deklaration; das einzige `sorry` ist der Satzplatz in `ChallengeSlope40283.lean`.
- `lean/lakefile.toml`, `lean/YangBounds.lean` und alle Import-Listen unverändert. Die Globs `YangBounds.+` und `MatMulRank.+` erfassen die neuen Module, die Importe in den Dateien nennen schon die Zielnamen (etwa `YangBounds.SlopeDimensions`).
- Neu: `lean/comparatorSlope40283.json` nach dem Muster von `comparator328.json`: `challenge_module` `MatMulRank.ChallengeSlope40283`, `solution_module` `MatMulRank.SolutionSlope40283`, `theorem_names` `["MatMulRank.rank_three_two_slope_402_83"]`, `permitted_axioms` `["propext", "Quot.sound", "Classical.choice"]`.
- `.github/workflows/comparator.yml`: Paar `slope:comparatorSlope40283.json` in der Schleife, mit Lauf A, Lauf B, con-ron und der Gegenprobe ohne `Classical.choice`; die Datei in den Pfaden des Auslösers, in `sha256sum` und `cat`.
- `.github/workflows/lean-project.yml`: neuer Schritt „The 19 files of stage 13 are identical to their sources under erkundung/“. Er vergleicht jede Datei mit `cmp`, gibt je Paar eine Zeile `PORT-COMPARE|<ziel>|<quelle>|<sha256>|IDENTICAL` oder `DIFFERS` mit `diff` aus, zählt die Paare (genau 19 verlangt) und schlägt bei jeder Abweichung fehl. Der Schritt der gemeinsamen Definitionen prüft jetzt auch `MatMulRank/ChallengeSlope40283.lean` (Block und Kopf gegen `MatMulRank/Definitions.lean`). Die Pfade `erkundung/steigung-bauplan/**` und `erkundung/steigung-150-31/lean/**` lösen den Bau zusätzlich aus, damit eine Änderung einer Quelle den Vergleich anstößt.
- `.github/scripts/lean_report.py`: Diese Datei nennt der Auftrag nicht ausdrücklich. Geändert, damit Axiom- und `sorry`-Bericht die neuen Dateien richtig führen: `MatMulRank/ChallengeSlope40283.lean` in `CHALLENGE_FILES` (Satzplatz wie bei den fünf anderen Aussagen-Dateien), `MatMulRank.SolutionSlope40283` in `SOLUTION_MODULES`, vier Zeilen im Axiom-Bericht: `YangBounds.lower_bound_slope_402_83`, `MatMulRank.rank_three_two_slope_402_83` und die beiden mitportierten Zwischenaussagen `YangBounds.lower_bound_slope_150_31` und `YangBounds.lower_bound_yang_plus_one_seventeen_all` (ohne eigenen Status).

Nichts geändert auf `main`, unter `erkundung/`, an `PROTOKOLL.md`, `CLAUDE.md`, README oder `ergebnisse/`.

## 3. Läufe

Auf dem Pull Request (Kopf `8ce6c87`): Lean build Lauf 47689474220, Job 146208406753, grün; Comparator Lauf 47689474226, Job 146208406452, grün.

Auf `stufe13` nach dem Merge, Commit `0cbfe3b6fc0435313e1ca53644398e90f062789d`:

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build (own project lean/) | 47692024772 | 146216454314 | grün, 19:32 bis 19:36 UTC |
| Comparator (Challenge vs Solution) | 47692024763 | 146216633473 | grün, 19:32 bis 19:57 UTC |

Aus dem Log von Job 146216454314:

- Vergleich: 19 Zeilen `PORT-COMPARE|…|IDENTICAL`, „compared 19 files“, keine Zeile `DIFFERS`. Die SHA-256 im Log sind die aus Abschnitt 1.
- Gemeinsame Definitionen: „shared definitions and imports identical in all six statement files“, darunter `MatMulRank/ChallengeSlope40283.lean` (33 Blockzeilen).
- Bau: alle 17 Kettenmodule `YangBounds.Slope*` und `MatMulRank.SolutionSlope40283` gebaut, `lake build` grün.
- `sorry`: „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“; die sechs Satzplätze der Aussagen-Dateien sind gesondert ausgewiesen.
- Axiome (`commit: 0cbfe3b…`):
  - `AXIOM-RESULT|YangBounds.lower_bound_slope_402_83|propext, Classical.choice, Quot.sound`
  - `AXIOM-RESULT|MatMulRank.rank_three_two_slope_402_83|propext, Classical.choice, Quot.sound`
  - `AXIOM-RESULT|YangBounds.lower_bound_slope_150_31|propext, Classical.choice, Quot.sound`
  - `AXIOM-RESULT|YangBounds.lower_bound_yang_plus_one_seventeen_all|propext, Classical.choice, Quot.sound`

Aus dem Log von Job 146216633473 (`CHECKED COMMIT: 0cbfe3b…`), Paar `slope`: Lauf A exit 0, Lauf B exit 0, con-ron exit 0, Gegenprobe ohne `Classical.choice` exit 1 (erwartet ungleich 0), `COMPARATOR-SUMMARY|slope|MatMulRank.ChallengeSlope40283|MatMulRank.SolutionSlope40283|OK`. Die fünf älteren Paare blieben OK.

## 4. Abweichungen

Keine. Keine der 19 Dateien musste für den Bau geändert werden, der Bau zeigt kein `sorry` außerhalb der Satzplätze, keine eigenen Axiome und für den Endsatz nur Standard-Axiome.

## 5. Offen, nicht Teil dieses Auftrags

- Der Zweitlauf (`zweitlauf.yml`, Lauf 47692024803 auf `0cbfe3b`) lief beim Schreiben noch. Er kennt die neuen Sätze noch nicht: `MatMulRank.SolutionSlope40283` und `YangBounds.lower_bound_slope_402_83` stehen weder in seiner Satzliste noch im `leanchecker --fresh`-Schritt. Das gehört zum Schlusslauf.
- Aussagen-Abgleich, Wegprüfung, Abhängigkeitsliste und Literaturwache gehören zu anderen Aufträgen.

## 6. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfragen. Dauer nach den Git-Zeitstempeln.
