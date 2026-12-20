# Einzelheiten zu den Lean-Sätzen und Palomar-Einträgen

Diese Datei nimmt auf, was bis zur Neufassung der README (Auftrag `opus-readme-neu`) nur in `README.md` stand und sonst nirgends im Repo. Sie setzt keinen Status. Maßgeblich für den Status ist `pruefvermerke/README.md`; die Einzelheiten je Satz stehen in den Notizen unter `ergebnisse/`, in `lean/palomarPappus/formalization.yaml` und in `lean/palomarPlusOne/OVERVIEW.md`.

Alle Aussagen benutzen die Definitionen `MatMulRank.BilinearAlgorithm` und `MatMulRank.tensorRank` aus `lean/MatMulRank/Challenge.lean`, die nur Mathlib importiert. Jede Challenge-Datei enthält ihren Satz absichtlich mit `sorry` (das Format des Registers Palomar); der Beweis steht in der zugehörigen Solution-Datei. Lean 4.36.0, Mathlib v4.36.0.

## 1. Dateien je Palomar-Eintrag

| Eintrag | Aussagen-Datei (Zeile) | Lösungsdatei, übertragener Projektsatz | Comparator, Metadaten | eingereicht aus Commit | Notiz |
|---|---|---|---|---|---|
| PALOMAR-2026-11-26-000064 | `lean/MatMulRank/Challenge.lean` (94) | `Solution.lean`; `YangBounds.Gleich444.rank_four_two_four_eq_26` aus `Transponiert444.rank_four_two_four_ge_26` und `Upper4x2x4.rank_four_two_four_le_26` | `lean/comparator.json`, `lean/formalization.yaml` | `53e9608` | [rang-444.md](rang-444.md) |
| PALOMAR-2026-11-29-000120 | `Challenge327.lean` (95) | `Solution327.lean`; `YangBounds.K327.rank_eq_35` aus `K327.lower_bound_35` und `Upper3x2x7.rank_three_two_seven_le_35` | `lean/comparator327.json`, `lean/palomar327/formalization.yaml` | `5880fa6` | [rang-327.md](rang-327.md) |
| PALOMAR-2026-12-03-000032 | `Challenge328.lean` (97) | `Solution328.lean`; `YangBounds.R328.rank_eq_40` aus `R328.lower_bound_328` und `Upper3x2x8.rank_three_two_eight_le_40` | `lean/comparator328.json`, `lean/palomar328/formalization.yaml` | `f67037c` | [rang-328.md](rang-328.md) |
| PALOMAR-2026-11-30-000043 | `ChallengeFamily.lean` (97) | `SolutionFamily.lean`; `YangBounds.Fam.lower_bound_family` | `lean/comparatorFamily.json`, `lean/palomarFamily/formalization.yaml` | `34e45d2` | [schranke-familie.md](schranke-familie.md) |
| PALOMAR-2026-12-03-000060 | `ChallengeFamily3.lean` (99) | `SolutionFamily3.lean`; `YangBounds.Fam3.lower_bound_family3` | `lean/comparatorFamily3.json`, `lean/palomarFamily3/formalization.yaml` | `f67037c` | [schranke-familie-3.md](schranke-familie-3.md) |
| PALOMAR-2026-12-10-000009 | `ChallengeBundle6313.lean` (100 und 107) | `SolutionBundle6313.lean`; `MatMulRank.yang_plus_one_from_twelve` und `YangBounds.lower_bound_slope_63_13` | `lean/comparatorBundle6313.json`, `lean/palomarBundle6313/formalization.yaml` | `4578e6e` | [schranken-32m.md](schranken-32m.md) |
| PALOMAR-2026-12-16-000056 | `ChallengePappus.lean` (111 bis 156, neun Sätze) | `SolutionPappus.lean` | `lean/comparatorPappus.json`, `lean/palomarPappus/formalization.yaml` | `0599b77` | [Eintragstext](../erkundung/stufe16/eintragstext-pappus.md) |
| PALOMAR-2026-12-19-000180 | `ChallengePlusOne.lean` (97 bis 124, fünf Sätze) | `SolutionPlusOne.lean`; entscheidende Lemmata in der Übersicht | `lean/comparatorPlusOne.json`, `lean/palomarPlusOne/formalization.yaml` | `8b2ee02` | [OVERVIEW.md](../lean/palomarPlusOne/OVERVIEW.md) |

Alle Pfade ohne Ordner liegen unter `lean/MatMulRank/`. Die Commits stehen auch in `STATUS.md` und `LOG.md`. Die Einschränkungen an den Körper sind in den Einträgen PALOMAR-2026-12-16-000056 und PALOMAR-2026-12-19-000180 ausdrückliche Hypothesen: `∃ a : K, a ≠ 0 ∧ a ≠ 1` (mindestens drei Elemente) oder `(2 : K) ≠ 0`.

Der erste Eintrag hat zusätzlich `lean/MatMulRank/Definitions.lean` (der Definitionsblock der Challenge zeichengleich, für die Solution), `palomar/ANFORDERUNGEN.md` (Anforderungen von Palomar mit Verweisen auf deren Regeln) und `palomar/BELEGE.md` (je Anforderung ein Beleg mit Befehl und Ausgabe). `palomar/BELEGE.md` hält lokale Läufe eines Agenten außerhalb der Sandbox von Palomar fest: `lake comparator` (Lean-Kern und NanoDa), `con-ron` auf dem Export und die Prüffunktionen von Palomar; dieselben Läufe auf dem registrierten Commit `53e9608` stehen in `palomar/nacharbeit/n-01-laeufe-53e9608.md`. Die Lauf- und Job-Nummern der Maschinenprüfungen zu ⟨4,2,4⟩ und der frühere Stand mit Lean 4.19.0 (Zweig `lean-4.19`) stehen in [rang-444.md](rang-444.md), Abschnitte 2 und folgende.

## 2. Anmerkungen zur Ergebnistabelle der README

- Die oberen Schranken 26, 35 und 40 sind die Werte der Formel ⌈(3pn + max(n,p))/2⌉ von Hopcroft und Kerr (Technischer Bericht 1969, Zeitschrift 1971); hier sind sie Lean-Sätze mit ausdrücklichen Verfahren. Hopcroft und Kerr vermuteten, dass ihre Verfahren für alle Formate p×2 mal 2×n optimal sind. Das ist im Allgemeinen falsch: Kauers und Moosbauer (arXiv:2306.00882) fanden für ⟨2,6,6⟩ ein Verfahren mit 56 Produkten, eins unter dem Wert 57 nach Hopcroft und Kerr; ⟨4,2,5⟩ mit 32 bei 2 ≠ 0 ist ein weiterer Fall. Für p = 3 sind die Sätze des Eintrags PALOMAR-2026-12-16-000056 weitere Fälle: R(⟨3,2,16⟩) = 79 < 80 über jedem Körper, und die Ränge bei den Breiten 13 bis 15 liegen über Körpern mit mindestens drei Elementen unter 5m.
- **Unter 5m.** Für m ≥ 3 multiplizieren Hopcroft und Kerr (1971) eine 3×2- mit einer 2×m-Matrix mit 5m Produkten; die hier festgehaltenen Katalogprüfungen und Suchen fanden kein früheres Verfahren mit weniger Produkten für dieses Format (sie waren nicht erschöpfend). Der Eintrag PALOMAR-2026-12-16-000056 gibt bilineare Verfahren mit weniger als 5m Produkten für jedes m ≥ 16 über jedem Körper und für jedes m ≥ 13 über Körpern mit mindestens drei Elementen. Mit der unteren Schranke 5R ≥ 24m + 7 für m ≥ 12 (B-040) ergeben sie die exakten Ränge bei den Breiten 13 bis 15 über Körpern mit mindestens drei Elementen und bei der Breite 16 über jedem Körper. Die oberen Schranken stützen sich auf Koeffizienten-Zertifikate für die Breiten 13 bis 18 und 25 und auf einen Konstruktionssatz für m = 99, alle in Lean geprüft.
- Die Zeilen für m ≥ 12 und für die Steigung 63/13 verbessern Yangs Schranken: eins über Yangs Schranke ⌈(24m+2)/5⌉ für jedes m ≥ 12, und 63m ≤ 13R für jedes m, also Steigung 63/13 ≈ 4,846 statt 24/5 = 4,8. Die Steigungsschranke ist ein kleiner Schritt, 3/65 über 24/5; sie gilt in jeder Charakteristik und übertrifft als ganzzahlige Schranke die erste zum ersten Mal bei m = 32 und für jedes m ≥ 47. Eine Literaturwache vom 8. Dezember 2026 fand in den erreichbaren Quellen keine frühere Schranke für ⟨3,2,m⟩ mit Steigung über 24/5; sie ist nicht erschöpfend, also ist nicht festgestellt, ob die beiden Schranken neu sind. Für sich allein, mit den damals bekannten oberen Schranken, legten sie keinen neuen Rang fest.
- Die beiden Familienschranken liegen eins über Yangs Schranke ⌈(24m+2)/5⌉; für k = 2 folgt 59 ≤ R(⟨3,2,12⟩) ≤ 60 über jedem Körper. Bei der Breite 13 ist der Rang über Körpern mit mindestens drei Elementen 64, über 𝔽₂ gilt 64 ≤ R(⟨3,2,13⟩) ≤ 65.
- Die Steigungen 402/83 (B-039) und 1647/340 (B-041) sind geprüft, aber bei keinem Register eingereicht; beide sind kleiner als 63/13 und durch B-042 überholt (`pruefvermerke/README.md`).
- Palomar-Einträge sind Registrierungen mit Maschinenprüfungen (Lean-Kern, NanoDa, con-ron) und einem von KI vermittelten Abgleich von Aussage und Behauptung. Palomar sagt selbst, dass das weder ein menschliches Gutachten noch ein Neuheitsnachweis ist, und beschreibt sich als noch in einer Testphase.

## 3. Quellen der Übersicht ⟨3,2,m⟩

Die unteren Schranken bei m = 2 und m = 3 stammen aus einem Literaturbericht vom 5. Dezember 2026 (`erkundung/literatur/`); DOIs und Titel nachgesehen, Beweise hier nicht geprüft:

- V. B. Alekseyev, *On the complexity of some algorithms of matrix multiplication*, J. Algorithms 6 (1985) 71–85, doi:[10.1016/0196-6774(85)90019-7](https://doi.org/10.1016/0196-6774(85)90019-7), für m = 2;
- V. P. Burichenko, *On bilinear complexity of multiplication of a 3×2 matrix by a 2×3 matrix*, Diskretn. Mat. 36(1) (2024) 15–45, doi:[10.4213/dm1804](https://doi.org/10.4213/dm1804), für m = 3.

Bei m = 4 bis 6 und 9 bis 11 ist die untere Schranke die von Yang (bei m = 5 auch Tsyganov u. a.). Die oberen Schranken sind 5m nach Hopcroft und Kerr (11 bei m = 2), unter 5m ab m = 13 oder m = 16 wie oben.

## 4. Arbeitsweise der Erkundung außerhalb der Stufen

Seit dem 1. Dezember 2026 läuft neben den Stufen eine Erkundung außerhalb der Stufen. Die Stufen 16, 17 und 18 laufen ohne Orchestrator, nach den Rollen in Abschnitt 4 von `PROTOKOLL.md`.

- Ein eigener Claude-Chat (der Begleitchat) koordiniert. Er schreibt die Aufträge, liest jedes Ergebnis gegen seine Quellen, rechnet nach, was er von Hand oder mit kleinen Programmen nachrechnen kann, und hält jeden Schritt in `LOG.md` fest.
- Schriftliche Argumente kommen von einem ChatGPT-Chat, von Claude Fable (Anthropic), von der Gemini-App und von Coding-Agenten. Lean-Dateien, Aufzählungsprogramme und Gegenlesungen kommen als Pull Requests von Coding-Agenten: Claude Code (Opus 5.5), Codex (GPT 6.3 Astra und GPT 6.2 Sol, OpenAI) und Antigravity (Gemini 4 Neon und Hydrogen, Google). Jeder Bericht nennt das Modell und die ausgeführten Befehle.
- Modelle lesen gegenseitig ihre Argumente. Eine Kette gilt nur dann als zweimal gelesen, wenn ein zweites Modell oder der Begleitchat sie Schritt für Schritt durchgegangen ist.
- Die Ergebnisse der Erkundung haben keinen Status. Ihre Übersicht steht in `erkundung/LANDKARTE.md` und `erkundung/stand.yml`.
