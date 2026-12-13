# Auftrag S16-02 (Stufe 16): zweites Prüfprogramm für die Zertifikate der Pappus-Sätze

Auftraggeber: Begleitchat (Koordination in Stufe 16, Protokoll Abschnitt 4, „Rollen in Stufe 16“). Grundlage ist Protokoll Abschnitt 3, Stufe 16, „Verfahren nach 5.2“. Lean (`decide +kernel` auf dem ausgeschriebenen Verfahren) gilt dort als erstes Prüfprogramm. Du schreibst das zweite.

## Lesen (abschließend)

Du liest nur diese Dateien:

- `CLAUDE.md`;
- von `PROTOKOLL.md` nur Abschnitt 5;
- `verfahren/README.md` (Datenformat und Bedeutung von `u`, `v`, `w`);
- die achtzehn JSON-Dateien aus der Tabelle unten.

Gesperrt sind alles unter `pruefer/`, alle `.py`- und `.lean`-Dateien unter `erkundung/` und alle Berichte zu diesen Verfahren. Gesperrt sind auch `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. Du schreibst ohne Einsicht in vorhandene Prüfer oder Generatoren.

## Aufgabe

Schreibe ein Prüfprogramm in Python 3, nur mit der Standardbibliothek und mit exakter Arithmetik, ohne Gleitkommazahlen. Es prüft jede der achtzehn Dateien unter `erkundung/steigung-fuenf/pappus/`:

1. **SHA-256** der Datei. Sie muss gleich dem Wert in der Tabelle sein (Stand `main` bei `9375494`). Weicht sie ab, wird die Datei nicht geprüft, und du meldest das.
2. **Zahlbereich** aus dem Feld `ring`, so wie dort beschrieben. Vorkommen:
   - ℚ;
   - GF(3);
   - GF(4) mit der Kodierung im Feld `ring`;
   - GF(2);
   - 𝔽₂(t) bzw. 𝔽₂[t, 1/(t(t+1))] mit Ausdrücken als Zeichenketten.

   Für 𝔽₂(t) rechnest du exakt mit Brüchen von Polynomen über GF(2). Dazu gehört eine Liste aller Nenner, die auftreten, zerlegt in irreduzible Faktoren. Diese Liste vergleichst du mit den Feldern `nonzero` bzw. `denominator_factors`, wo sie vorhanden sind.
3. **Brent-Gleichungen** nach `verfahren/README.md` Abschnitt 2, alle (nk)(km)(nm) Gleichungen. Dazu prüfst du, dass `rank` gleich der Zahl der Produkte ist und dass n, k, m zum Dateinamen passen.
4. **Abweichungen vom Format** nach `verfahren/README.md` meldest du als Befund, prüfst die Gleichungen aber trotzdem. Beispiele: zusätzliche Schlüssel oder eine `id`, die vom Dateinamen abweicht.

| Datei | SHA-256 |
|---|---|
| `3x2x13-r64-f2t-g2-readable.json` | `e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e` |
| `3x2x13-r64-q-from3.json` | `e3919a9e7778e2ca87ec2d44c54d1b5c3301a558be723178a4ddf9680d677687` |
| `3x2x14-r69-f2t-m7.json` | `ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2` |
| `3x2x14-r69-q-m7.json` | `e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec` |
| `3x2x15-r74-f2t.json` | `6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15` |
| `3x2x15-r74-gf3.json` | `ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b` |
| `3x2x15-r74-gf4.json` | `bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b` |
| `3x2x15-r74-q.json` | `9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1` |
| `3x2x16-r79-f2t.json` | `830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d` |
| `3x2x16-r79-gf2.json` | `ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef` |
| `3x2x16-r79-gf3.json` | `9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467` |
| `3x2x16-r79-gf4.json` | `bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902` |
| `3x2x16-r79-q.json` | `2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93` |
| `3x2x17-r84-gf2.json` | `88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70` |
| `3x2x18-r89-gf2.json` | `897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c` |
| `3x2x25-r123-f2t-f27.json` | `906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99` |
| `3x2x25-r123-gf3-f27.json` | `fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35` |
| `3x2x25-r123-q-f27.json` | `be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2` |

## Ablage

Zweig aus `main`, Pull Request an `main`, Titel beginnt mit „S16-02“. Abgelegt werden:

- das Programm `pruefer/zweitpruefung-s16/pruefe.py`;
- der Bericht `pruefer/zweitpruefung-s16/bericht.md`.

Der Bericht enthält je Datei:

- SHA-256;
- Zahlbereich;
- Zahl der geprüften Gleichungen;
- Ergebnis;
- bei 𝔽₂(t) die Nennerfaktoren.

Dazu kommen die Laufzeit und der genaue Aufruf, mit dem man den Lauf wiederholen kann. Statuswörter verwendest du nur nach Regel 6, „bewiesen“ oder „gelöst“ gar nicht. Den Status setzt Justus.

## Grenzen

- Nichts außerhalb von `pruefer/zweitpruefung-s16/` ändern.
- Keine Fremdmodell-Anfragen, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Ist eine Datei nach Auslegung des Felds `ring` nicht eindeutig lesbar, legst du deine Auslegung im Bericht offen und prüfst nach ihr. Rückfragen gehen an den Begleitchat, über Justus.
