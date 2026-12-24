Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Sechzehner-Satz, die vier straffen Profile mit Defekt und b ≥ 2 bei m = 15

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Die Frage lautet: Erzwingt über F₂ eine Ersparnis k = 1 die Breite m ≥ 16? Stand, alles nicht gegengelesen, alle Berichte unter `erkundung/moonshots/claude/`:
- `fable-sechzehner-satz.md` und `opus-sechzehner-keimpaare.md`: Kein straffes **punktdirektes** binäres Verfahren der Länge 5m − 1 für m ≤ 15.
- `opus-sechzehner-schlupf.md`:
  - S4: Bei k = 1 und m ≤ 15 hat ein Verfahren entweder eine straffe Basis, oder es liegt in der Klasse θ ≥ 1. Die Klasse θ ≥ 1 bearbeitet ein anderer Auftrag.
  - P2: Straffe Verfahren haben unter (IH_m) höchstens einen Defekt.
  - P3: Es bleiben sieben Profile. Die drei mit genau einer Relation (b = 1) bearbeitet Opus parallel (`auftrag-opus-sechzehner-defekt.md`).
- Dein Flaggenpilot `erkundung/char2-allgemein/chatgpt-sechzehner-flaggenpilot.md` mit dem Dreipunktpreis P3 je Flagge, der ohne Punktdirektheit gilt.

## Ziel

Ein Ziel: **die vier übrigen Profile bei m = 15 ausschließen.** Das sind die drei mit b ∈ {1, 2} und das eine mit b = 2 aus der Tafel in `opus-sechzehner-schlupf.md` §6. Die Programme in `opus-sechzehner-schlupf/` (`tafel.py`) erzeugen sie.
- Für jedes Profil ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle.
- Bei b = 2 tragen Fables Paarrechnung und die Typenliste aus `opus-sechzehner-keimpaare/` vermutlich weiter. Prüfe, wie der eine Defekt die Bilanz aus Fables §4 verschiebt.
- Eingänge wie in den genannten Berichten, (IH_15) als Induktionsvoraussetzung. Die Werte R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter sind **keine** Eingänge.

**Abbruchregel:** Gibt es bei einem Profil nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-sechzehner-defekt-m15.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`. Es endet auch mit gesetztem PYTHONSAFEPATH mit Rückgabecode 0 und vergleicht gegen Referenzdateien. Es enthält **Gegenproben**: Mindestens zwei Filterstufen laufen absichtlich verfälscht, und der Vergleich erkennt das.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
