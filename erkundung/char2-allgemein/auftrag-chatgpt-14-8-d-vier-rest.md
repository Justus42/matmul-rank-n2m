Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.8, Tupel (2,2,3)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

- Dein Bericht `erkundung/char2-allgemein/chatgpt-14-8-d-vier.md` schließt (2,2,4) aus. Er bringt den Sättigungssatz h ≤ 8 und den Nullfarbensatz. Er ist nicht gegengelesen.
- Die Berichte zu D = 3 hat Opus gegengelesen: trägt (#2016, #2023).
- Offen sind (2,2,1), (2,2,2), (2,2,3). Bei (2,2,3) ist die 8er-Sättigung schon ausgeschaltet. Es bleiben der lineare Sechserraum mit einem nichtreinen Zusatzblock und 1456 Masken mit dim V_sat = 7.
- Dein Vorschlag aus §8.3: beim Siebenerraum der 144 Masken mit zwei Rang-eins-Richtungen beginnen und den rohen Y-Fehler des Zusatzblocks zuerst an den beiden kleinsten rechten Schnitträumen messen. Für den Sechserraum nennst du den Single-/Dreier-Lift aus `chatgpt-14-8-u-zwei.md` §4 mit Rang 19 und 23 reinen Richtungen.

## Ziel

Ein Ziel: (2,2,3) ausschließen, Sechserraum und Siebenerraum.
- Für jeden Zweig: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle.
- Nimm (2,2,1) und (2,2,2) nicht auf.

**Abbruchregel:** Wenn nach drei Ansätzen kein Zweig fällt, brich ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-d-vier-rest.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
