Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 4, Fables Klassen 1 und 2 leeren (Schritt S1)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Fable (`fable-13-3-rest.md`, nicht gegengelesen; die Gegenlesung läuft parallel) ordnet den Rest von π′ = 4 neu.
- Klassenraum, starre Farben und die Farbquotienten-Ungleichung (Satz U) gelten bei jedem κ₀.
- Damit fallen 164 Breitensignaturen. Bis auf die Farbreihenfolge bleiben 14 Klassen (β, w), Tabelle in §5.2. Register: `fable-13-3-rest/rest-nach-farbquotient.jsonl`.
- Eine Klasse zu leeren wirkt in allen Zeilen zugleich.

Fables Schritt S1 (§7): **Klassen 1 und 2, β = (5, 5, 11) mit w = 10 bzw. 11.** Beide Fünferfarben sind starr (§3, (R1) bis (R4)). Jedes Basis-Ω ist ein Paar aus einem Hüllenvektor der einen Fünferfarbe und einem der anderen, je sieben. Jeder Hüllenvektor hat Grad mindestens zwei auf zwei Geraden, Summe 16. Aktiv sind nur Ω an den Paketpunkten. Fable schlägt vor: aufzählen, dann Rangtest gegen die Elferfarbe. Zusätzlich gilt dort κ₀ ≥ 4 − 2M (§5.1).

## Ziel

**Klassen 1 und 2 als leer nachweisen**, in jeder Zeile und jeder Farbreihenfolge. Den Weg wählst du; Fables Vorschlag ist ein Ausgangspunkt. Lass das Programm den Rest ausrechnen.

**Abbruchregel:** höchstens drei Stunden. Nicht an anderen Klassen, nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Gelingt es nicht ganz, nenne die überlebenden Konfigurationen genau. Findest du eine Konfiguration, die alle Tests besteht, liefere sie vollständig; sie könnte zu einem 64er führen.

## Lieferung

- Ein Bericht `chatgpt-13-3-klassen-eins-zwei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.

**Nachtrag (22.12.2026, 11:30):** Dieser Auftrag ging nicht hinaus. S1 ist an Claude Code umgewidmet (`auftrag-opus-13-3-klassen-eins-zwei.md`). Dot übernimmt die Stationarität (`auftrag-chatgpt-13-3-stationaritaet.md`).
