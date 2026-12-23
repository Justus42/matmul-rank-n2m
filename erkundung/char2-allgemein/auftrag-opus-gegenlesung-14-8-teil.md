Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der drei 14.8-Berichte bis zum Tupel (2,1,1)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

Drei Berichte von Dot unter `erkundung/char2-allgemein/`, mit Prüfern in den Ordnern daneben:
- `chatgpt-14-8-bueschel.md` (D): Rang zwei für alle 16 Hilfstupel, die sechs Tupel mit D = 2, Syzygienpreis j(ℒ) ≤ 0, 1, 3, Reduktion für β ≥ 25;
- `chatgpt-14-8-rest.md` (R): Sechserraum, Normalen- und Brent-Lift (3), (2,1,1) bei 24 Paaren;
- `chatgpt-14-8-bloecke.md` (Bl): (2,1,1) bei 23 und 22 Paaren, gemeinsamer Fano-Label-Lift (9).

Eingänge sind deine Gegenlesungen #1994 (Architektur) und #2010 (14.7). Die Prüfer hat der Begleitchat nachlaufen lassen; die Ausgaben sind gleich. Zu prüfen sind die Herleitungen.

## Prüfpunkte

1. **D §2:** die Spezialfarbe bei d = 2 (dein Teil 2, Punkt 2 aus #2010) und der universelle F₄-Spanntest für Rang zwei.
2. **D §3:** der Multiplikationssatz in §3.2 und die Folgerung c ≥ 5 − j(ℒ) − j(U).
3. **D §4:** die Paarzahlschranke (5) in maximaler Paarbasis.
4. **R §§1–4:** die Normierung des Sechserraums, die Modellerzeugung und der Lift (3) mit zwei Y-Kosets.
5. **Bl §§1–4:** die Blockbilanz (P, C, S), die Dreierformel (1), die Pfadbedingung (5) und die Punktwahl (8).
6. **Bl §§5–7:** der Kandidatenschnitt, die Kernbeschreibung in §6.2 und die Hebung (9). Trägt die Reduktion auf drei Bahnvertreter in §2.1?

Die Prüfer laufen lassen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten. Trägt ein Schritt nicht, benenne die Lücke genau und sage, welche Tupel dann wieder offen sind.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-14-8-teil.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte. Nenne dort, ob der Fano-Label-Lift auf die übrigen neun Tupel übertragbar scheint.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-14-8-teil`.
