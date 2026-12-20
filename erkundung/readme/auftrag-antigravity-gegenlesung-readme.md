Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung der neuen README

Repo: github.com/Justus42/matmul-rank-n2m. Gegenstand ist Pull Request 1744 (Zweig `claude/cool-lovelace-hihasq`, Auftragsnummer `opus-readme-neu`): `README.md` neu und `ergebnisse/einzelheiten-lean.md` neu. Vergleichsstand ist `main` bei `38f765f`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11). Auftragsnummer `antigravity-gegenlesung-readme`.

## Hintergrund

Die README soll einem Außenstehenden in zwei Minuten zeigen: woran das Projekt arbeitet, was erreicht ist (nur Sätze mit Status geprüft und registrierte Palomar-Einträge), wo es steht, wie man nachprüft und wie gearbeitet wird (KI-Modelle, kein menschlicher Mathematiker). Der Auftrag an Opus steht in `erkundung/readme/auftrag-opus-readme-neu.md`, seine Zuordnung alter Abschnitte steht in der Beschreibung von Pull Request 1744.

## Fragen

**Teil 1, Urteil (zuerst und vollständig).**
1. **Richtigkeit:** Stimmt jede Zahl, jeder Satzname, jede Körperbedingung und jede Palomar-ID in der README und in `ergebnisse/einzelheiten-lean.md` mit ihrer Quelle im Repo überein? Quellen: `lean/MatMulRank/Challenge*.lean`, `pruefvermerke/README.md`, `lean/palomarPappus/`, `lean/palomarPlusOne/` (`OVERVIEW.md`, `formalization.yaml`), `STATUS.md`, `LOG.md`, `PROTOKOLL.md` Abschnitt 3 (Stufe 18). Nenne jede Abweichung mit Zeile.
2. **Keine Überdehnung:** Behauptet der Text irgendwo mehr, als geprüft ist? Statuswörter nach Regel 6; „proved“ oder „solved“ nur bei Status geprüft; keine Zahlen aus der laufenden Erkundung.
3. **Verständlichkeit für Außenstehende:** Kann ein Leser aus der Algebra, der das Repo zum ersten Mal sieht, die fünf Fragen oben beantworten? Wo stolpert er (Begriffe, Notation, Reihenfolge)?
4. **Links:** Existiert jeder relative Pfad auf dem Zweig des Pull Requests?
5. **Nichts verloren:** Steht der Inhalt jedes gestrichenen Abschnitts der alten README (Stand `38f765f`) wirklich dort, wohin die Tabelle in Pull Request 1744 verweist?

Je Punkt: trägt, trägt mit Korrektur (Stelle und Vorschlag), oder Fehler (Stelle). Kennzeichne Aussagen als nachgeprüft (mit Quelle) oder als Einschätzung.

**Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).** Etwa was ein Außenstehender noch vermissen würde.

## Lieferung

Ein Bericht `erkundung/readme/antigravity-gegenlesung-readme.md`. Ändere die README selbst nicht. Schreibe den Bericht selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `antigravity-gegenlesung-readme`.
