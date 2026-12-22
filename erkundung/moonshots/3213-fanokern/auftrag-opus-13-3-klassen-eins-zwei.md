Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 13.3, π′ = 4, Fables Klassen 1 und 2 leeren (Schritt S1)

**Auftragsnummer:** `opus-13-3-klassen-eins-zwei`. **An:** Claude Code, Opus 5.5, Effort medium. **Ziel:** `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Fable (`fable-13-3-rest.md`, nicht gegengelesen; die Gegenlesung läuft parallel) ordnet den Rest von π′ = 4 neu.
- Klassenraum, starre Farben und die Farbquotienten-Ungleichung (Satz U) gelten bei jedem κ₀.
- Damit fallen 164 Breitensignaturen. Bis auf die Farbreihenfolge bleiben 14 Klassen (β, w), Tabelle in §5.2. Register: `fable-13-3-rest/rest-nach-farbquotient.jsonl`.
- Eine Klasse zu leeren wirkt in allen Zeilen zugleich.

Fables Schritt S1 (§7): **Klassen 1 und 2, β = (5, 5, 11) mit w = 10 bzw. 11.** Beide Fünferfarben sind starr (§3, (R1) bis (R4)). Jedes Basis-Ω ist ein Paar aus einem Hüllenvektor der einen Fünferfarbe und einem der anderen, je sieben. Jeder Hüllenvektor hat Grad mindestens zwei auf zwei Geraden, Summe 16. Aktiv sind nur Ω an den Paketpunkten. Fable schlägt vor: aufzählen, dann Rangtest gegen die Elferfarbe. Zusätzlich gilt dort κ₀ ≥ 4 − 2M (§5.1).

## Ziel

**Klassen 1 und 2 als leer nachweisen**, in jeder Zeile und jeder Farbreihenfolge. Den Weg wählst du; Fables Vorschlag ist ein Ausgangspunkt. Lass das Programm den Rest ausrechnen.

**Abbruchregel:** höchstens acht Rechenblöcke. Nicht an anderen Klassen, nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Gelingt es nicht ganz, nenne die überlebenden Konfigurationen genau. Findest du eine Konfiguration, die alle Tests besteht, liefere sie vollständig; sie könnte zu einem 64er führen.

## Lieferung

- `opus-13-3-klassen-eins-zwei.md` und Programme unter `opus-13-3-klassen-eins-zwei/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“.
- Gescheiterte Ansätze nach `versuche/`.
- Jeder Rechenblock dauert höchstens 30 Minuten.
- Eigener Zweig, Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter. Am Ende: Verbrauch (Agenten, Dauer, keine Fremdmodell-Anfragen).

**Nachtrag (22.12.2026, 12:00):** Fables Sätze sind gegengelesen (`gegenlesung-fable-13-3-rest.md`, trägt, Präzisierungen P1 bis P5). Opus' Teil 2, V2 (vermutet) gibt dir einen Vorfilter aus Satz U. Sei d = dim(Ŵ₀ ∩ Ŵ₁) für die beiden Fünferfarben und k = dim(D₂ ∩ A ⊗ Ŵ₁). Dann gilt **d + k ≤ 2** und d ≥ 1, ebenso mit vertauschten Fünferfarben. Die beiden Hüllen schneiden sich also in Dimension 1 oder 2. Prüfe den Filter, bevor du ihn benutzt.
