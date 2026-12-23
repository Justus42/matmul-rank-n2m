Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.8, die letzten Tupel (2,2,1) und (2,2,2)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Bei 14.8 sind 14 der 16 Hilfstupel ausgeschlossen. Zuletzt fiel (2,2,3), Bericht `erkundung/char2-allgemein/chatgpt-14-8-d-vier-rest.md`; dein Prüfer lief beim Begleitchat gleich. Offen sind nur noch (2,2,1) und (2,2,2). Deine Werkzeuge stehen in `chatgpt-14-8-d-vier.md` und `chatgpt-14-8-d-vier-rest.md`:
- Sättigungssatz;
- Nullfarbensatz;
- Y-Fehlerbild nach Rang;
- das Büschel aus linearer und quadratischer Zeile;
- gemeinsamer Ausgabelift.

Die Berichte zu D = 4 sind nicht gegengelesen.

## Ziel

Ein Ziel: **(2,2,1) und (2,2,2) ausschließen.** Damit fiele 14.8 ganz.
- Für jedes Tupel ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle.
- Fang mit dem Tupel an, bei dem deine Werkzeuge am direktesten greifen. Sag, warum.

**Abbruchregel:** Gibt es bei einem Tupel nach drei Ansätzen keinen Fortschritt, brich dort ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-schluss.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`. Es endet auch mit gesetztem PYTHONSAFEPATH mit Rückgabecode 0 und vergleicht gegen Referenzdateien.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
