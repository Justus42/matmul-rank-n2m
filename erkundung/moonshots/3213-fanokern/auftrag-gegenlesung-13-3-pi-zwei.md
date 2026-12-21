Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung des Zweigs π′ = 2 von 13.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `gegenlesung-13-3-pi-zwei`.

## Gegenstand

Der Ausschluss von π′ = 2 im Zweig g = 0, θ ≥ 1 des Profils 13.3 bei Länge 64 über F₂, verteilt auf drei Berichte von ChatGPT unter `erkundung/moonshots/3213-fanokern/`:

1. `chatgpt-13-3-pi-zwei.md` (Elferzeilen, saturierte Schnitte, 123 Zeilen);
2. `chatgpt-13-3-pi-zwei-rest.md` (gemeinsame Kapazität, κ₀ ≥ 8, 41 Zeilen);
3. `chatgpt-13-3-pi-zwei-schluss.md` (die 41 Zeilen; darin neu der reine Kernausschnitt §3).

Dazu §6 von `chatgpt-13-3-kappa-zehn.md` (die vier Zwölferzeilen). Programme jeweils im gleichnamigen Ordner mit `run.sh`. Eingänge, die die Berichte als übernommen kennzeichnen (Fables Architektur, Opus' Gegenlesungen, Lemma S, Lemma D, die Rahmenidentitäten, der gegengelesene Zweig π′ = 1), prüfst du nicht nach, nur ob sie richtig angeschlossen sind. Deine Gegenlesung von π′ = 1 (`gegenlesung-13-3-pi-eins.md`) ist Vorbild; ihr Teil 2 nannte den Auswertungsfilter bei u = 2 als Engpass, prüfe diesen Punkt besonders.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden tragenden Schritt: trägt, trägt mit Präzisierung, Lücke (genau benannt) oder falsch (mit Gegenbeispiel). Besonders: Vollständigkeit der Fallunterscheidungen, Masken und Normalformen; ob ein Programm nur notwendige Bedingungen prüft, wo der Text einen Ausschluss zieht; der reine Kernausschnitt (Schluss von n̄ ≥ 4 auf k̄_H = 3n̄). Lass alle `run.sh` laufen (Python-Nachbarimporte brauchen `PYTHONPATH=.`). Stichproben mit eigenem Code sind erwünscht. Danach ein Gesamturteil: Fällt π′ = 2?

## Teil 2: Was sich ergibt (höchstens drei Punkte, vermutet)

Besonders für π′ = 3, 4, 5. Keine ausgeführten Beweise.

**Abbruchregel:** höchstens acht Rechenblöcke. Bleibt etwas offen, benenne es und liefere das Urteil für den Rest.

## Lieferung

`erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-zwei.md`, eigene Programme unter `erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-zwei/`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
