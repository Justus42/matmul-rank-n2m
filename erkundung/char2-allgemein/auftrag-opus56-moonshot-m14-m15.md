Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot an Claude Code (Opus 5.5, Effort medium): die Restprofile bei ⟨3,2,14⟩ und ⟨3,2,15⟩ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus56-moonshot-m14-m15`.

## Lage

Bei Länge 5m − 1 sind über F₂ offen: bei m = 14 die Profile 14.3, 14.7, 14.8, bei m = 15 der Einrelationenrest von 15.1 sowie 15.3, 15.9, 15.10 (Typen (4,0,1,0), (5,0,1,1), (5,0,2,0); Übersicht in `erkundung/char2-allgemein/begleitchat-lesenotiz-m17.md`, Einträge zu `chatgpt-typ-3000.md`, `chatgpt-typ-4001.md` und `opus-gegenlesung-frobenius-koszul.md`). Für m = 13 gibt es eine Beweisarchitektur (Fable, `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`) und Werkzeuge von ChatGPT für den Zweig θ ≥ 1 (Berichte `chatgpt-13-3-*.md` im selben Ordner, π′ = 1 gegengelesen).

## Ziel (Moonshot)

**So viele dieser Profile wie möglich ausschließen**, am liebsten mit einem Argument, das mehrere zugleich trifft (etwa alle Profile mit v = 5 oder alle mit d ≥ 1). Der Weg ist frei: Übertrag der Architektur von m = 13, die Schranke 2g ≤ d + e, Schnittstabilität und S1 aus `chatgpt-typ-3000.md`, neue Invarianten, Rechnung. Wo ein Rest bleibt, nenne ihn genau.

**Abbruchregel:** höchstens zehn Rechenblöcke. Ergänze `versuche/`.

## Lieferung

`erkundung/char2-allgemein/opus56-moonshot-m14-m15.md`, Programme und Ausgaben unter `erkundung/char2-allgemein/opus56-moonshot-m14-m15/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
