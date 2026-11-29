# Status

Zuletzt geändert: 29.11.2026, Stufe 8 Runde 7 (Schreibhand). Gestrafft am selben Tag im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der vollständige Stand bis dahin steht unverändert in `archiv/STATUS-bis-stufe-6.md`.

Diese Datei soll kurz bleiben: Stand, offene Punkte, Verweise. Einzelheiten der Runden gehören ins Logbuch.

## Stand

- **Stufe 8 läuft** (Protokoll 0.10, Abschnitt 3: untere Schranke für ⟨3,2,5k+2⟩ in Lean, Tor nach Runde 2), gestartet von Justus am 29.11.2026 um 14:58 UTC. Sammelzweig `stufe8` (angelegt bei `678d592`, Kopf jetzt `fb1bd71`). Runde 1 und 2 abgeschlossen: auf `stufe8` liegen die Aussagen-Datei `lean/MatMulRank/ChallengeFamily.lean`, der Bauplan `lean/prosa/s8_familie_bauplan.md`, `kpp_dim_bound` (Pull Request 230, von Justus gemergt) und `lean/YangBounds/S8KppAnwendung.lean` mit `kpp_dim_bound_alg` und `kpp_finrank_eq_21` (Pull Request 234); Bau 46281236084 grün, SORRY 0, alle drei S8-Sätze nur Standard-Axiome. Wegprüfung (GPT 6.2 Astra) ohne gemeldete Lücke; Aussagen-Abgleich durch Prüfer S8-06 und GPT 6.2 Sol, beide übereinstimmend. Laut Feststellung des Orchestrators (16:04 UTC) ist das Tor nach Runde 2 erreicht. Runde 3 abgeschlossen: Gerüst F-01 bis F-25 auf `stufe8` (S8-07, Pull Request 235), Bau 46283342126 grün, 17 Aussagen mit `sorry`, im Axiom-Bericht 22 von 25 mit `sorryAx`, 3 ohne (F-01, F-02, F-08). Runde 4 abgeschlossen: F-13 bis F-19 ohne eigenes `sorry` auf `stufe8` (S8-08 bis S8-12), Bau 46285854653 grün, 10 Erklärungen mit `sorry`, im Axiom-Bericht weiter 22 von 25 mit `sorryAx`. Laut Feststellung des Orchestrators (strenge Lesart) Runde ohne Fortschritt, Zähler 1 von 3. Runde 5 abgeschlossen: F-03 bis F-07 und F-09 bis F-12 ohne eigenes `sorry` eingereicht (S8-13 bis S8-17), Bau 46288437236 grün, noch 1 Erklärung mit `sorry` (`FamFrame.lean`, F-21), im Axiom-Bericht 20 von 25 ohne `sorryAx` (F-01 bis F-20), 5 mit (F-21 bis F-25). Laut Orchestrator Fortschritt nach der Regel der Stufe, Zähler wieder 0. Runde 6 abgeschlossen: F-21 ohne `sorry` (S8-18, Pull Request 246), Bau 46289236251 auf `fb1bd71` grün, „SORRY: 0“, im Axiom-Bericht 25 von 25 ohne `sorryAx`, darunter `MatMulRank.lower_bound_family` (nur Standard-Axiome). Einen Status für den Endsatz setzt der Orchestrator laut eigener Angabe erst nach dem Schlusslauf. Runde 7 läuft seit etwa 17:30 UTC (S8-19: Schlusslauf nach 5.1 auf `stufe8`). Kein Merge nach `main` ohne Freigabe von Justus.
- Stufe 7 ist beendet (Fertig-Kriterium erfüllt: Einschätzung `erkundung/s7-einschaetzung.md` liegt vor, PR 226; zugleich Budget von drei Runden verbraucht). Der Orchestrator hält an. Gestartet von Justus am 29.11.2026 um 13:58 UTC. Verbrauch: 11 Subagenten (Literaturwache 1, Runden 4, 4 und 1, Prüfer S7-P1 außerhalb der Runden), keine Fremdmodell-Anfrage aus dem Projekt, etwa 41 Minuten. Die Einschätzung empfiehlt „Angriff lohnt“, beschränkt auf m ≡ 2 mod 5, Zielaussage 24k + 11 ≤ R_K(⟨3,2,5k+2⟩); nichts davon hat einen Status, alles ist ungeprüft
- Stufe 6 ist beendet (nach Runde 7, Fertig-Kriterium erfüllt)
- Protokoll: Version 0.10
- Für einen zweiten Eintrag bei Palomar vorgesehen: Commit 5880fa6fa84c4462b3fe8c2f993aaf220c37ff89 (Merge von Pull Request 227), Comparator-Pfad `lean/comparator327.json`, Metadaten `lean/palomar327/formalization.yaml`. Es reicht nur Justus ein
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

8. (Laut Eintrag von Justus zu Protokoll 0.10 kamen die Änderungen und beide Merges von ihm und dem Chat außerhalb des Projekts; Pull Request 227 hält in der yaml fest, dass N-08 die Fassung 866ea29 gelesen hat.) Pull Request 215 am 29.11.2026 um 14:39 UTC gemergt (`dcde45b`, Kopf `c703418`); die gemergte Fassung der yaml hat im Projekt niemand gelesen; ob die Korrekturen aus n-08 drin sind und ob noch ein Prüfer liest, entscheidet Justus. Der Orchestrator hat keinen Auftrag vergeben, PR 215 zu ändern oder zu mergen; die Commits 25ec6fc und c703418, die genannte Lesung durch Gemini und der Merge stammen nicht aus dem Projekt (vermutlich aus dem Chat außerhalb des Projekts, in dem der Entwurf entstand). Der Bericht n-08 bezieht sich auf 866ea29 und deckt die gemergte Fassung nicht. Mit dem Merge liegen auch `README.md` und `ergebnisse/rang-327.md` auf `main`.
9. Freigabeliste: `mathnet.ru`, `www.mathnet.ru` und `geodesic.mathdoc.fr` weist der Proxy mit 403 ab (S7-05). Nicht gelesen wurden deshalb Burichenko 2024 (Diskretn. Mat., dm1804), Alekseev 2015 (cheb433), Alekseev–Smirnov 2013 (spm47) und uzku1262. Die Freigabeliste ändert nur Justus.
10. (Erledigt mit Protokoll 0.10: Pfad berichtigt.) `PROTOKOLL.md` Abschnitt 3, Stufe 7, Frage 3 nennt „ein Prüfprogramm aus `verfahren/`“; die Prüfprogramme liegen unter `pruefer/` (Hinweis aus S7-07). Benutzt wurden die beiden unter `pruefer/`.
11. (Entschieden: Stufe 8 nach Protokoll 0.10.) Entscheidung über einen Angriff nach der Einschätzung `erkundung/s7-einschaetzung.md` (Empfehlung „Angriff lohnt“, beschränkt auf m ≡ 2 mod 5; ungeprüft).

Aus Stufe 8:

12. (Erledigt: Justus hat Pull Request 230 am 29.11.2026 gemergt, Merge `3b3a472`, 15:52:59 UTC.) Merge von Pull Request 230 (S8-01, `kpp_dim_bound`, an `stufe8`): Das Berechtigungssystem der Umgebung des Threads hat den Merge abgelehnt; der Orchestrator hat Justus am 29.11.2026 um 15:28 UTC im Projektchat darum gebeten.
13. Freigabeliste: `releases.lean-lang.org` und `lakecache.blob.core.windows.net` (403, S8-01), Abruf von elan über `github.com/leanprover/elan/releases/latest` (403, S8-04). Die Freigabeliste ändert nur Justus.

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
