# Logbuch

Nur anhängen, nie umschreiben. Ein Eintrag pro Runde.

Aufbau eines Eintrags: Datum, Rundennummer, Aufträge, gelieferte Dateien, neuer Status je Behauptung, Entscheidung für die nächste Runde.

Die Einträge bis einschließlich Stufe 6 (25.11. bis 29.11.2026) stehen unverändert in `archiv/LOG-bis-stufe-6.md`. Verweise in älteren Dateien auf Zeilen von `LOG.md` meinen diese Archivdatei.

---

## 29.11.2026 · Regeländerung durch Justus: Status und Logbuch gestrafft, CLAUDE.md Regel 1 und 8

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Zustimmung vom 29.11.2026, 14:33 MEZ. Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Anlass:** Jede Sitzung außer den Prüfern liest nach `CLAUDE.md` Regel 1 zuerst Protokoll, Status und Logbuch. `STATUS.md` hatte 605 Zeilen (112254 Zeichen), `LOG.md` 3748 Zeilen (430669 Zeichen). Der größte Teil betraf abgeschlossene Stufen. Stufe 6 ist beendet, der Orchestrator hält an.

**Geändert:**

- `STATUS.md` als Ganzes verschoben nach `archiv/STATUS-bis-stufe-6.md`, Inhalt unverändert (sha256 vorher 86881aac10247322b6c8b35353135ee3dabb630561624a9d3f0d92d8bb13d4a7)
- `LOG.md` als Ganzes verschoben nach `archiv/LOG-bis-stufe-6.md`, Inhalt unverändert (sha256 vorher cfe5ea8488387ad2fc64b7fe456e1a1d8d9a46c8c3c54f53c1828c3355b7960f). Zeilenverweise bleiben in der Archivdatei gültig
- Neue `STATUS.md`: Stand, Hauptergebnisse (Kopie aus `pruefvermerke/README.md`), offene Punkte für Justus im Wortlaut des Abschlusses von Stufe 6, offene Kleinigkeiten, Sperren, Verweise
- Neue `LOG.md`: Kopf, Verweis auf das Archiv, dieser Eintrag
- `CLAUDE.md` Regel 1: Die Archivdateien liest eine Sitzung nur, wenn ihr Auftrag es verlangt oder sie etwas aus der Vorgeschichte braucht
- `CLAUDE.md` Regel 8: Nach dem Ende einer Stufe dürfen Status und Logbuch auf Anweisung von Justus unverändert nach `archiv/` verschoben werden. Archivdateien werden nicht mehr geändert

**Nicht geändert:** `PROTOKOLL.md` (Abschnitt 8 nennt das Logbuch weiter „nur anhängen, nie umschreiben“; das gilt für die neue Datei, und die Archivdatei bleibt, wie sie ist). Status aller Behauptungen. `pruefvermerke/`, `behauptungen/`, README, `ergebnisse/`, alle Lean-Dateien und Workflows. Für Prüfer und unabhängige Sucher bleiben `STATUS.md`, `LOG.md` und `archiv/` gesperrt.

**Nachgesehen vom Chat außerhalb des Projekts** (kein Prüfurteil, ändert keinen Status): Auf 2b72fe7 enden vier Läufe in Actions mit success: `lean-project.yml` 46264702341, Zweitlauf 46264702335, Zweitlauf B-016 46264702358, Comparator 46264702337. Im Log des Comparators steht „COMPARATOR-SUMMARY|327|MatMulRank.Challenge327|MatMulRank.Solution327|OK“, davor „nanoda kernel accepts the solution“ und „Lean default kernel accepts the solution“. Die Gegenprobe ohne `Classical.choice` endet wie erwartet mit Fehler.
