# Status

Zuletzt geändert: 29.11.2026, Start von Stufe 7 (Schreibhand). Gestrafft am selben Tag im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der vollständige Stand bis dahin steht unverändert in `archiv/STATUS-bis-stufe-6.md`.

Diese Datei soll kurz bleiben: Stand, offene Punkte, Verweise. Einzelheiten der Runden gehören ins Logbuch.

## Stand

- **Stufe 7 läuft** (Protokoll 0.9, Abschnitt 3: Erkundung, 3 Runden), gestartet von Justus am 29.11.2026 um 13:58 UTC. Literaturwache S7-LW geliefert (PR 216, `lit/WACHE.md`). Runde 1 abgeschlossen (S7-01 bis S7-04, Berichte unter `erkundung/`). Runde 2 abgeschlossen (S7-05 bis S7-08). Runde 3, die letzte des Budgets, läuft seit etwa 14:31 UTC: S7-09 schreibt die Einschätzung `erkundung/s7-einschaetzung.md`. Prüfer außerhalb der Runden zu Pull Request 215 geliefert (S7-P1, `palomar/nacharbeit/n-08-bericht.md`)
- Stufe 6 ist beendet (nach Runde 7, Fertig-Kriterium erfüllt)
- Protokoll: Version 0.9
- Lean-Stand auf `main`: Merge von `stufe6` bei 2b72fe7 (Bau, Zweitlauf und Comparator dort gelaufen, siehe `palomar/BELEGE-327.md`)

## Hauptergebnisse

Kopie aus `pruefvermerke/README.md`, Stand 29.11.2026. Maßgeblich für den Status ist die Übersicht dort.

| Nr. | Inhalt | Status | Stand |
|---|---|---|---|
| B-034 | R(⟨4,2,4⟩) = 26 über jedem Körper, Lean `Gleich444.rank_four_two_four_eq_26` | geprüft | bei Palomar registriert als `MatMulRank.rank_four_two_four_eq_26` (PALOMAR-2026-11-26-000064, Commit 53e9608398bbeaaa7b9306d5b732f23ff6997171) |
| B-035 | R(⟨3,2,7⟩) = 35 über jedem Körper, Lean `MatMulRank.rank_three_two_seven_eq_35` (`main`, 2b72fe7) | geprüft | nicht registriert. Freigabe zur öffentlichen Nennung erteilt von Justus am 29.11.2026, „analog zum ersten Palomar-Eintrag“; README und `ergebnisse/` folgen mit Pull Request 215 |
| B-033 | Kette zu R(⟨3,2,7⟩) ≥ 35 in Prosa, Glieder K-1 bis K-41 | behauptet | Kettendatei nicht berichtigt; der Lean-Beweis zu B-035 geht den kurzen Weg nach `lean/prosa/s6_327_bauplan.md` |

Kein Mensch vom Fach hat einen der Beweise gelesen.

## Offene Punkte für Justus

Aus dem Abschluss von Stufe 6, im Wortlaut:

1. (Entschieden am 29.11.2026: Freigabe erteilt, siehe Logbuch.) Freigabe, ob und wie das Ergebnis öffentlich genannt wird. README und `ergebnisse/` sind unverändert; die Tabelle in PROTOKOLL.md Abschnitt 2 nennt für 3×2×7 weiter 34/35 und kann nur von ihm geändert werden.
2. Zweiter Eintrag bei Palomar und `formalization.yaml` (enthält nichts zu 3×2×7).
3. Lesart zum gewollten `sorry` der Aussagen-Datei `Challenge327.lean` auf `main` (weniger strenge Lesart des Orchestrators, Vergabe Runde 7).
4. Zeitangabe des Eintrags zu 4×2×4: Register 2026-11-26T23:15:51Z gegen 23:18:25 UTC im Repo (S6-LW-N).
5. Vier veraltete Einzeleinträge im Projektgedächtnis (Durchsicht vor S6-05).
6. Hinweis von Sol zum Kommentar „r tensors of rank one“ im Block der gemeinsamen Definitionen (zeichengleich, nicht geändert).
7. Der Zweig `stufe6` steht noch; ob er gelöscht wird.

Aus Stufe 7:

8. Pull Request 215 (`lean/palomar327/formalization.yaml`): Der Prüfer S7-P1 empfiehlt sechs Korrekturen am Wortlaut, mit englischen Vorschlägen in `palomar/nacharbeit/n-08-bericht.md` Abschnitt 5 (R11, R2, P15, R7, Q4, R8). Literatur, Neuheit, Modellnamen und Angaben aus dem Logbuch hat er nicht nachgesehen. Die yaml und der Pull Request sind unverändert; über Korrekturen und Merge entscheidet Justus.
9. Freigabeliste: `mathnet.ru`, `www.mathnet.ru` und `geodesic.mathdoc.fr` weist der Proxy mit 403 ab (S7-05). Nicht gelesen wurden deshalb Burichenko 2024 (Diskretn. Mat., dm1804), Alekseev 2015 (cheb433), Alekseev–Smirnov 2013 (spm47) und uzku1262. Die Freigabeliste ändert nur Justus.
10. `PROTOKOLL.md` Abschnitt 3, Stufe 7, Frage 3 nennt „ein Prüfprogramm aus `verfahren/`“; die Prüfprogramme liegen unter `pruefer/` (Hinweis aus S7-07). Benutzt wurden die beiden unter `pruefer/`.

## Offene Kleinigkeiten

Übernommen aus dem alten Stand, nicht neu nachgesehen:

- `ergebnisse/rang-444.md` Zeile 28 nennt als Lean-Quellstand noch `c3c3884` (laut Bericht A7-T)
- `lean/README.md` Zeilen 26 und 132 veraltet (laut Berichten S4-26 und A7-T)
- Label „(R-C1)“ in `.github/scripts/lean_report.py`, erscheint im Actions-Log (Rest aus PR #80)
- Veraltete Kommentare „open“ in `lean/YangBounds/Statements.lean` und `lean/YangBounds/Upper3x2x6.lean` (Nebenbefund S1-18)
- `lean/Axioms.lean` importiert das Wurzelmodul und lässt sich mit `lake env lean` nicht direkt ausführen
- Formatnachtrag zu den Rückgabewerten in `verfahren/README.md` und beiden Prüfprogrammen (Wortlaut im Archiv, Abschnitt „Offene Kleinigkeiten“)

## Sperren

- Spur B ist aufgegeben (Entscheidung von Justus, 25.11.2026). Keine allgemeine SAT- oder Flip-Graph-Suche mehr. Ein 25er-Verfahren darf nur ein Auftrag der Spur A aus den Restfällen bauen (Abschnitt 3)
- Fremdmodelle vorerst nur bei kritischen Punkten (Entscheidung von Justus, 25.11.2026): Aussagen-Abgleiche nach 5.1 Punkt 3 und Befunde, die eine Abbruchregel berühren. Dafür GPT 6.2 Sol mit hoher Denkstufe als Batch über die Bridge. Das Gegenlesen von Prosa vor einer Formalisierung entfällt vorerst
- Keine Arbeit an Stufe 3 ohne Budget von Justus
- Fremder Code nur nach der Lizenzregel (Protokoll Abschnitt 11.3)

## Hinweis

Erledigt heißt: Datei geliefert und auf `main`. Ein Merge ändert keinen Status. Den Status ändert nur die Prüfung nach Abschnitt 5.

## Wo was steht

- Status und Vermerke aller Behauptungen: `pruefvermerke/README.md` und `pruefvermerke/B-xxx.md`
- Behauptungen: `behauptungen/`
- Gescheiterte Ansätze: `versuche/`
- Belege für Palomar: `palomar/BELEGE.md` (4×2×4), `palomar/BELEGE-327.md` (3×2×7)
- Bauplan und Gerüst zu 3×2×7: `lean/prosa/s6_327_bauplan.md`, `lean/prosa/s6_04_geruest.md`
- Stufen 0 bis 6 im Einzelnen (Aufträge, Runden, Abschlüsse der Stufen 4, 5 und 6): `archiv/STATUS-bis-stufe-6.md` und `archiv/LOG-bis-stufe-6.md`

Verweise in älteren Dateien auf Abschnitte von `STATUS.md` oder Zeilen von `LOG.md` meinen die beiden Archivdateien.
