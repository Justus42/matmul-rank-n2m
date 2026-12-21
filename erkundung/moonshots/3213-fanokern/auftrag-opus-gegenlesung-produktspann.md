Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung von Satz I, Hüllensatz und Kerntermen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-gegenlesung-produktspann`.

## Gegenstand

`erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, genau die Pakete P1 und P2 aus §8:

- §3: Satz I (g, n, s, h*, v und d + e hängen nur vom Produktspann ab, d nicht);
- §4: (H1)–(H5) mit dem Hüllensatz und der Paarbasis;
- §6.1: (K1)–(K4), (K6)–(K8) und die Brücke von Dots Paarzahl zu β, also π′ ≤ 3 (Quelle `chatgpt-3213-ausnahmegerade-hankel.md` §1).

Die Prüfstellen 1 bis 3 und 6 in §12 des Berichts sind der Kern. Programme liegen unter `fable-beweisarchitektur-m13/` (`run.sh`, Standardbibliothek). Eingänge, die der Bericht als übernommen kennzeichnet (Rahmenbrücke, DIM-Identitäten, Lemma S, Lemma H), prüfst du nicht nach, nur ob sie richtig angeschlossen sind. Nicht Gegenstand: (K5), §5 und §6.2 bis §9.

## Teil 1: Urteil (zuerst und vollständig)

Für jede der genannten Aussagen: trägt, trägt mit Präzisierung, Lücke (genau benannt) oder falsch (mit Gegenbeispiel). Eigene Nachrechnungen als Programm mit `run.sh`. Danach ein Gesamturteil zu P1 und P2.

## Teil 2: Was sich ergibt (höchstens drei Punkte, vermutet)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen, besonders zu P5 (ρ_x = 0). Keine ausgeführten Beweise.

**Abbruchregel:** höchstens sechs Rechenblöcke. Bleibt etwas offen, benenne es und liefere das Urteil für den Rest.

## Lieferung

`erkundung/moonshots/3213-fanokern/opus-gegenlesung-produktspann.md`, Programme unter `erkundung/moonshots/3213-fanokern/opus-gegenlesung-produktspann/`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
