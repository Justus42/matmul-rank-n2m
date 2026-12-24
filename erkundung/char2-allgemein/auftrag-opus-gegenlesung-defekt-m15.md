Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots vier Defektprofilen bei m = 15

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md` mit Ordner `chatgpt-sechzehner-defekt-m15/` (Dot, nicht gegengelesen). Der Bericht schließt die vier straffen Profile mit einem Defekt und b ∈ {1, 2} bzw. b = 2 bei m = 15 aus. Sie stammen aus der Tafel in `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` §6. Eingänge sind dort genannt.

## Teil 1: Urteil, zuerst und vollständig

Für die vier Profile A bis D und die Hilfsaussagen ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (wo genau). Prüfe vor allem:
- §2.1: die lokale Reparatur der Punktdirektheit;
- §3.2: die relative Kapazität (2) mit der Richtung der Abschätzung;
- §5: die Vollständigkeit der Hebung;
- §6.2: den Rangtest (3) als notwendige Bedingung;
- dass nirgends R₂(m) = 5m für m ≥ 10 benutzt wird.

Lass `run.sh` laufen und baue mindestens eine eigene Gegenprobe.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte. Keine ausgeführten Beweise.

## Lieferung

Genau eine Datei `erkundung/char2-allgemein/opus-gegenlesung-defekt-m15.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Bei eigenen Rechnungen dazu ein gleichnamiger Ordner mit POSIX-`run.sh`. Eigener Zweig von `main`, Pull Request an `main`, Titel beginnt mit `opus-gegenlesung-defekt-m15`, ohne Ziffern, Zahlwörter oder Urteile. Keine Fremdmodelle.
