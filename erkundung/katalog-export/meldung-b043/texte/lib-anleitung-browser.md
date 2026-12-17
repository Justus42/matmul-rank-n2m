Außerhalb der Stufen, ungeprüft, kein Status.

# Pull Request an Leaps in Bounds, nur im Browser

Für Justus, als Konto `Justus42` bei GitHub angemeldet. Kein git, keine Kommandozeile.
Abgeglichen mit Leaps in Bounds am Stand `8c54c102b7c0d1c073725987d04f6acb4a871903`
(16.12.2026). Erst ausführen, **wenn der Maintainer in der Discussion geantwortet hat**
(`lib-discussion.md`). Nennt er eine andere Obergrenze als 32, gilt Schritt 6a.

Dauer etwa 15 Minuten. Alle Schritte am selben Tag, weil das Datum der Tag der Einreichung ist.

## 1. Die 20 Dateien auf den eigenen Rechner holen

1. Diese Seite öffnen (nach dem Merge dieses Pull Requests auf `main`):
   https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/katalog-export/meldung-b043/leaps-hochladen.zip
2. Rechts oben auf das Download-Symbol („Download raw file“) klicken.
3. Die heruntergeladene Datei `leaps-hochladen.zip` entpacken (Doppelklick; unter Windows:
   Rechtsklick → „Alle extrahieren“).
4. Es entsteht ein Ordner mit genau 20 Dateien, von `matmul-rank-2-3-13-upper-64.yml` bis
   `matmul-rank-2-3-32-upper-158.yml`.

In jeder Datei steht statt des Datums die Zeile `DATUM_EINTRAGEN: JJJJ-MM-TT`. Sie wird in
Schritt 4 ersetzt. Nichts vorher ändern.

## 2. Fork anlegen

1. https://github.com/daniel-munro/leaps-in-bounds öffnen.
2. Oben rechts „Fork“ klicken, dann „Create fork“. Owner: `Justus42`, Name unverändert
   `leaps-in-bounds`, Haken „Copy the main branch only“ gesetzt lassen.
3. Es öffnet sich https://github.com/Justus42/leaps-in-bounds.

Gibt es den Fork schon: dort „Sync fork“ → „Update branch“ klicken, damit er auf dem Stand des
Originals ist.

## 3. Die 20 Dateien hochladen

1. Im Fork diesen Ordner öffnen:
   https://github.com/Justus42/leaps-in-bounds/tree/main/certificates/matmul-rank
   (Er enthält Dateien wie `matmul-rank-2-2-2-upper-7.yml`; am Stand `8c54c10` sind es 59.)
2. Oben rechts „Add file“ → „Upload files“.
3. Die 20 Dateien aus Schritt 1 (nicht den Ordner, nicht die Zip-Datei) in das Feld ziehen.
   Unten müssen 20 Dateinamen stehen.
4. Unter „Commit changes“ als Nachricht eintragen:
   `Add upper bounds for matmul-rank-2-3-m, m = 13 to 32`
5. „Commit directly to the main branch“ gewählt lassen, „Commit changes“ klicken.
6. Kontrolle: Der Pfad oben lautet `leaps-in-bounds / certificates / matmul-rank /`, und die
   neuen Dateien stehen dort (nicht in einem Unterordner).

## 4. Datum eintragen (alle 20 Dateien auf einmal)

Das Datum ist der heutige Tag **in UTC**, Form `JJJJ-MM-TT`. In Deutschland ist das das
heutige Datum, außer zwischen Mitternacht und 1 Uhr (Winterzeit) bzw. 2 Uhr (Sommerzeit):
dann ist es der Vortag. Beispiel unten: `2026-12-20`.

1. Im Fork https://github.com/Justus42/leaps-in-bounds die Taste `.` (Punkt) drücken, oder in
   der Adresszeile `github.com` durch `github.dev` ersetzen. Es öffnet sich ein Editor im
   Browser (github.dev). Falls er nach einer Anmeldung fragt: mit GitHub anmelden.
2. Links in der schmalen Leiste das Lupen-Symbol („Search“) anklicken.
3. In das Suchfeld genau eingeben: `DATUM_EINTRAGEN: JJJJ-MM-TT`
   Darunter muss stehen: **20 results in 20 files**.
4. Links neben dem Suchfeld auf den kleinen Pfeil klicken; es erscheint das Feld „Replace“.
   Dort eingeben: `date: 2026-12-20` (mit dem richtigen Datum, Leerzeichen nach dem
   Doppelpunkt).
5. Rechts neben dem Replace-Feld auf das Symbol „Replace All“ klicken und mit „Replace“
   bestätigen.
6. Links in der Leiste das Symbol „Source Control“ (drei Punkte mit Linien, mit der Zahl 20)
   anklicken. In das Nachrichtenfeld eintragen: `Set submission date`.
   Dann „Commit & Push“ klicken. Fragt der Editor, ob er auch nicht vorgemerkte Änderungen
   übernehmen soll: „Yes“ bzw. „Always“.
7. Kontrolle: die Suche aus 3. noch einmal: **No results found**. Den Tab mit github.dev
   schließen.

Ersatzweg ohne github.dev: jede der 20 Dateien im Fork öffnen, rechts oben das Stift-Symbol
(„Edit this file“), die Zeile `DATUM_EINTRAGEN: JJJJ-MM-TT` durch `date: 2026-12-20`
ersetzen, „Commit changes…“ → „Commit changes“.

Vergessenes Ersetzen fällt auf: Ohne Zeile `date` weist Leaps die Datei ab
(„missing fields ['date']“), sowohl der Prüfer als auch die CI.

## 5. (Kontrolle) Eine Datei ansehen

https://github.com/Justus42/leaps-in-bounds/blob/main/certificates/matmul-rank/matmul-rank-2-3-13-upper-64.yml
öffnen. Unter den Zahlenzeilen steht:

```
submitted_by: Justus42
date: 2026-12-20
notes: >-
```

## 6. Die Familie in `constants/families.yml` erweitern

1. Im Fork öffnen:
   https://github.com/Justus42/leaps-in-bounds/edit/main/constants/families.yml
   (oder die Datei öffnen und rechts oben auf das Stift-Symbol klicken).
2. Im Editor `Strg+F` (Mac: `Cmd+F`) drücken und suchen: `[2, 3, [3, 6]]`
   Es gibt **genau einen** Treffer, im Abschnitt `matmul-rank:`, am Stand `8c54c10` in
   Zeile 494.
3. In diesem Treffer nur die `6` durch `32` ersetzen, sonst nichts.

Die ganze Zeile **vorher** (eine Zeile, zwei Leerzeichen am Anfang):

```
  parameter_values: [[2, 2, [2, 6]], [2, 3, [3, 6]], [2, 4, [4, 6]], [2, 5, [5, 6]], [2, 6, [6, 6]], [3, 3, [3, 6]], [3, 4, [4, 6]], [3, 5, [5, 6]], [3, 6, [6, 6]], [4, 4, [4, 6]], [4, 5, [5, 6]], [4, 6, [6, 6]], [5, 5, [5, 6]], [5, 6, [6, 6]], [6, 6, [6, 6]]]
```

**nachher**:

```
  parameter_values: [[2, 2, [2, 6]], [2, 3, [3, 32]], [2, 4, [4, 6]], [2, 5, [5, 6]], [2, 6, [6, 6]], [3, 3, [3, 6]], [3, 4, [4, 6]], [3, 5, [5, 6]], [3, 6, [6, 6]], [4, 4, [4, 6]], [4, 5, [5, 6]], [4, 6, [6, 6]], [5, 5, [5, 6]], [5, 6, [6, 6]], [6, 6, [6, 6]]]
```

4. Oben rechts „Commit changes…“, Nachricht:
   `Extend matmul-rank 2x3 row to p <= 32`, „Commit directly to the main branch“,
   „Commit changes“.

Weicht die Zeile im Fork von „vorher“ ab (der Maintainer hat inzwischen etwas geändert), nicht
raten: nur `[2, 3, [3, 6]]` durch `[2, 3, [3, 32]]` ersetzen, wenn es genau einmal vorkommt,
sonst nachfragen.

### 6a. Wenn der Maintainer eine kleinere Obergrenze will

Statt `32` die genannte Zahl P eintragen, und die Dateien mit m > P wieder löschen: Datei im
Fork öffnen → rechts oben „…“ → „Delete file“ → „Commit changes“. Der Text des Pull Requests
(`leaps-pull-request.md`) nennt 13 bis 32; im Titel und im ersten Absatz dann P statt 32
schreiben.

### 6b. Wenn der Maintainer auch die Anzeige geändert haben will

Dann nennt er die Zeile `display_columns:` (im Abschnitt `matmul-rank:`, am Stand `8c54c10` Zeile 488:
`  display_columns: [2, 3, 4, 5, 6]`). Nur nach seiner Vorgabe ändern.

## 7. Pull Request öffnen

1. https://github.com/Justus42/leaps-in-bounds öffnen. Oben steht „This branch is 3 commits
   ahead of daniel-munro/leaps-in-bounds:main“ (Upload, Datum, Familie).
2. „Contribute“ → „Open pull request“.
3. Kontrolle der Kopfzeile: base repository `daniel-munro/leaps-in-bounds`, base `main` ←
   head repository `Justus42/leaps-in-bounds`, compare `main`. Unter „Files changed“ stehen
   21 Dateien: 20 neue unter `certificates/matmul-rank/` und `constants/families.yml` mit
   einer geänderten Zeile.
4. Titel: die Zeile nach `Title:` aus
   `erkundung/katalog-export/meldung-b043/texte/leaps-pull-request.md`.
5. Text: alles unterhalb der Linie `---` aus derselben Datei. Als ersten Satz davor einfügen:
   `Follows up on the discussion <Link zur Discussion>.`
6. Haken „Allow edits by maintainers“ gesetzt lassen. „Create pull request“ klicken.

## 8. Danach

- Für einen Erstbeitrag startet die CI von Leaps erst, wenn ein Maintainer den Lauf freigibt.
  Danach kommentiert sie jede neue Datei als „new bound“ (erwartet: 20-mal, „none recorded
  before“) und bleibt rot mit „awaiting verification“, bis der Maintainer die Zertifikate
  selbst prüft. Das ist der normale Ablauf.
- Nichts nachschieben, außer der Maintainer bittet darum. Rückfragen zum Inhalt an den
  Begleitchat.
