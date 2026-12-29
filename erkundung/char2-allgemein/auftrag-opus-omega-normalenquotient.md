Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Normalenquotient für Ω-Referenzen, vorgeführt an (1, 1, 1) bei m = 14

Auftragsnummer: `opus-omega-normalenquotient`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

Deine Landkarte `erkundung/char2-allgemein/opus-werkzeug-transfer.md` (§1 (c), §4.1, Rang 2) nennt eine gemeinsame Lücke. Die Normalenquotienten (Sätze N, C, C0, N6, NL, N0 in `chatgpt-f2-normalen-relationspreis.md`, gegengelesen) gelten nur für **Y-Referenzen**. In den übrigen θ ≥ 2-Tupeln bei m = 14 sind die Referenzen ganz oder teilweise Ω-Referenzen. Das betrifft (1, 1, 0), (1, 1, 1) und (2, 1, 1). Dasselbe gilt für das Randprofil B_k der Steigungsfamilie m = 9k + 2 (§2.1). Ein Satz N/C für Ω-Referenzen hätte also doppelten Nutzen: für den Wert 70 und für m = 20 und folgende.

## Ziel

Ein Ziel: **Formuliere und beweise ein Gegenstück zu Satz N und zum Relationsabschluss C für Ω-Referenzen und wende es auf das Tupel (1, 1, 1) bei m = 14 an.**

- Prüfe zuerst, welche Schritte aus §§1–2 des Normalen-Berichts für eine Ω-Referenz unverändert tragen. Benenne, wo die Y-Eigenschaft wirklich benutzt wird (etwa reine Pfade, Nullfarbe, sichtbare Rechte).
- Leite die neue lokale Schranke (Gegenstück zu d_n ≤ i_n) und den Abschluss her. Kennzeichne, was neu ist.
- Rechne an (1, 1, 1), m = 14 einen vollständigen kleinen endlichen Test wie N6 und sage, was fällt und was bleibt.
- Nur wenn das steht: Benenne kurz, was sich auf (2, 1, 1), (1, 1, 0) und B_k überträgt. Keine weiteren Rechnungen dazu.

Eingänge: der Normalen-Bericht und deine Gegenlesung dazu, die Teile I bis VII mit ihren Gegenlesungen und die Theta-Karte. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen (Teil VIII, Inzidenzbericht).

**Abbruchregel:** Gibt es nach drei Ansätzen keine tragfähige Formulierung, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf. Rechenblöcke höchstens 30 Minuten.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-omega-normalenquotient.md` mit Ergebnistafel am Anfang.
- Programme und Referenzen in `erkundung/char2-allgemein/opus-omega-normalenquotient/`:
  - POSIX-`run.sh`, Rückgabecode 0;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V].
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
