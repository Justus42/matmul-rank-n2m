Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gegenlesung des Zweigs π′ = 1 von 13.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `gegenlesung-13-3-pi-eins`.

## Gegenstand

Der Ausschluss des Falls π′ = 1 im Zweig g = 0, θ ≥ 1 des Profils 13.3 bei Länge 64 über F₂, verteilt auf vier Berichte von ChatGPT unter `erkundung/moonshots/3213-fanokern/`:

1. `chatgpt-straffe-kette-13-3.md` Teil 2 (§§2.1–2.5): Paarzahl β ≥ 20, κ₀ ≤ 11;
2. `chatgpt-13-3-pi-eins.md`: θ = 2 und κ₀ ≤ 8 fallen, Querkanal, Punktlemma, Geradenquotient;
3. `chatgpt-13-3-pi-eins-rest.md`: κ₀ = 11 und κ₀ = 9 fallen;
4. `chatgpt-13-3-kappa-zehn.md` §§1–5: die zwei Zeilen bei κ₀ = 10.

Die Programme liegen jeweils im gleichnamigen Ordner mit `run.sh`. Eingänge, die die Berichte als übernommen kennzeichnen (Fables Architektur, Opus' Gegenlesung dazu, die straffe Kette, Lemma S, Lemma H), prüfst du nicht nach, nur ob sie richtig angeschlossen sind. §6 von Bericht 4 (π′ = 2) ist nicht Gegenstand.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden tragenden Schritt: trägt, trägt mit Präzisierung, Lücke (genau benannt) oder falsch (mit Gegenbeispiel). Besonders: Vollständigkeit jeder Fallunterscheidung und jeder Aufzählung (Normierungen, Eichfilter, Bahnvertreter), und ob ein Programm nur notwendige Bedingungen prüft, wo der Text einen Ausschluss daraus zieht. Stichproben der Programme mit eigenem Code sind erwünscht. Den vollen Lauf von `chatgpt-13-3-kappa-zehn/run.sh` hat der Begleitchat nur für die Bahnen 22 und 53 bis 55 wiederholt; führe ihn ganz aus, in Rechenblöcken von höchstens 30 Minuten über `FIRST` und `LAST` (der volle Lauf dauert mehrere Stunden). Danach ein Gesamturteil: Fällt π′ = 1?

## Teil 2: Was sich ergibt (höchstens drei Punkte, vermutet)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen, besonders für π′ = 2, 3. Keine ausgeführten Beweise.

**Abbruchregel:** höchstens acht Rechenblöcke. Bleibt etwas offen, benenne es und liefere das Urteil für den Rest.

## Lieferung

`erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-eins.md`, eigene Programme unter `erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-eins/`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
