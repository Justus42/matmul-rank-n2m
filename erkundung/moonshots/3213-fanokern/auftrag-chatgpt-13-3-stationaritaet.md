Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Wierengas Stationarität in Charakteristik zwei, am Keilraum von 13.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

**Fremde Quelle.** N. Wierenga, „The exact tensor rank of 4 × 4 matrix multiplication over ℂ is at least 40“, PALOMAR-2026-12-21-000099, Repo github.com/NicholasWierenga/matmul-rank-4x4-lower-40 bei `879ac7e4e413c470c8f92c40a545bbcba642b8a4`, besonders `proof/stability.md` (Kapitel 8). Er verfolgt, wie sich Lösungsräume beim Wechsel des Schnitts bewegen. Bei Ranggleichheit erzwingt er, dass Normalen und Kerne projektiv fest bleiben. Das Argument benutzt zweite Ableitungen und einen Faktor 2. Dein eigener Vorschlag: Ersatz über Hasse-Koeffizienten. Im Koeffizienten von t² bleibt der Mischterm a₁(h)p₁(v) auch über F₂ erhalten.

**Bei uns.** Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Bei π′ = 4, θ = 2 ist der Binärzweig σ = 0 bei max β_c ≤ 8 ausgeschlossen (gegengelesen). Offen ist vor allem der **nichtbinäre Zweig σ ≠ 0**. Dort gibt es nach `chatgpt-13-3-pi-vier-theta-zwei.md` §§5 und 7 höchstens zwei bewegliche H-Generatoren. In den engsten Fällen ist es genau einer, φ₀ + zφ₁ über F = F₂(z). Das ist ein beweglicher Raum im Sinn Wierengas. Fable (`fable-13-3-rest.md`, nicht gegengelesen) ordnet den Rest in 14 Klassen. Register: `fable-13-3-rest/rest-nach-farbquotient.jsonl`, mit Keilmasken (4 und 8 = nichtnulliger Keil).

## Ziel

**Klären, ob ein charakteristikfreier Stationaritätsschluss den Zweig σ ≠ 0 bei π′ = 4 ausschließt.** Zuerst als Satz mit Voraussetzungen, dann angewandt auf das Register: Welche Breitensignaturen verlieren ihre Keilmasken 4 und 8, welche Zeilen fallen ganz? Den Weg wählst du.

Parallel laufen Fables Schritte S0 (Gegenlesung) und S1 (Klassen 1 und 2, endlicher Test). Diese Aufzählung machst du nicht.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Trifft dein Werkzeug auch π′ = 3, sag das in einem Satz. Trägt der Hasse-Ersatz nicht, nenne genau die Stelle, an der der Faktor 2 fehlt. Wierengas Text gibst du nur sinngemäß wieder, mit Fundstelle.

## Lieferung

- Ein Bericht `chatgpt-13-3-stationaritaet.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
