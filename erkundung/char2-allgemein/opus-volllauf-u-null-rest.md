Außerhalb der Stufen, ungeprüft, kein Status.

# Volllauf `FULL=1` für `opus-14-3-h6-u-null-rest`

Auftragsnummer: `opus-volllauf-u-null-rest` (Auftrag: `auftrag-opus-volllauf-u-null-rest.md`).
Gegenstand: der Brent-Test (Stufe E, `brent1`, Produktionsmodus) auf allen 61 914 Modellzeilen von
`erkundung/char2-allgemein/opus-14-3-h6-u-null-rest/`. Bisher lag nur die Stichprobe
(Laufnummer ≡ 0 mod 100) vor. Keine Gegenlesung des Texts.

Kennzeichnung: **[N]** nachgerechnet (mit Programm, in dieser Sitzung), **[Ü]** übernommen (mit Quelle).

## 1. Umgebung und Vorgehen

- Stand: `main` bei `3478d298585b53f9388b9715a6c1394cf87db686`. Die Programme unter `src/` sind unverändert.
  SHA-256 von `src/brent1.cpp`: `82e6176eb3bc86c5a0809841fbd4ff16d7c5b8d911a50ae8f2e4fb4017bd960c`.
- Maschine: 4 Kerne (Intel Xeon @ 2,10 GHz), 15 GiB RAM, g++ 13.3.0, Python 3.13.18.
- **Block 0 (Grundlauf) [N]:** `sh run.sh` ohne `FULL`. Rückgabecode 0, 670 s Wandzeit. Alle Prüfzeilen sind `OK`:
  Stufe A (Zählungen, Träger m = 9…12), Stufe B/C (Zählungen, SHA-256 der Modellliste),
  Budgetzeilen u = 0, z-Vortest Python, Stichprobe (`e1.sample.summary.txt` byte-gleich zu `ref/`,
  jede Instanz ausgeschlossen), z-Vortest C++ = Python (2016 von 3969), Python-Referenz = C++ (231
  Platzierungsinstanzen) sowie die Gegenproben (a)–(d). Der Grundlauf erzeugt `build/models1.txt`,
  die Eingabe des Volllaufs.
- **Volllauf:** Der `FULL=1`-Zweig von `run.sh` hätte den Grundlauf wiederholt und als ein Stück
  deutlich über 30 Minuten gedauert. Er fährt außerdem nur zwei Aufträge zugleich. Die Teile liefen
  deshalb mit einem eigenen Treiber, in sechs Blöcken unter 30 Minuten (je Block `timeout 1800`) und
  mit vier Aufträgen zugleich. Jeder Teil ist genau der Aufruf aus `run.sh`:
  `build/brent1 build/models1.txt 5 0 1 -3 LO LO+1000`, Ausgabe nach `build/e1.LO.txt`.
  Die Zusammenfassung ist dieselbe wie in `run.sh`:
  `python3 -I -B src/summary1.py build/e1.[0-9]*.txt > build/e1.summary.txt`, danach `cmp` gegen
  `ref/e1.summary.txt`. Die Zusammenfassung hängt nicht von der Aufteilung ab, denn sie sortiert die
  Zeilen (README des Ordners).
- **Fundzeilen** sind hier Ausgabezeilen, die nicht acht Felder haben, oder Überlebende der
  in-Projektion mit mindestens einem `F` (nicht ausgeschlossene Platzierung) im Platzierungswort.
  Das entspricht den Fällen, die `summary1.py` als „bad“ zählt.

## 2. Tafel [N]

| Block | Teile (Nr., Teil k = Zeilen 1000k…1000k+999) | Rückgabecode | Wandzeit | Ausgabezeilen | Fundzeilen |
|---|---|---|---|---|---|
| B00 | Grundlauf `sh run.sh` | 0 | 670 s | — | — |
| B01 | 8 (0–7) | 0 (alle) | 774 s (Teile 339–391 s) | 1 512 000 | 0 |
| B02 | 12 (8–19) | 0 (alle) | 1142 s (Teile 292–406 s) | 2 268 000 | 0 |
| B03 | 12 (20–31) | 0 (alle) | 1147 s (Teile 339–426 s) | 2 268 000 | 0 |
| B04 | 12 (32–43) | 0 (alle) | 1080 s (Teile 307–391 s) | 2 268 000 | 0 |
| B05 | 12 (44–55) | 0 (alle) | 1127 s (Teile 328–431 s) | 2 268 000 | 0 |
| B06 | 6 (56–61) | 0 (alle) | 815 s (Teile 349–446 s) | 1 117 746 | 0 |
| Summe | 62 | 0 | 6085 s (B01–B06) | 11 701 746 | 0 |

Wandzeit je Teil in Sekunden (Teil:Sekunden):
0:339 1:346 2:391 3:370 4:375 5:365 6:346 7:382 8:372 9:385 10:360 11:333 12:323 13:315 14:292
15:351 16:365 17:368 18:350 19:406 20:339 21:355 22:342 23:405 24:358 25:355 26:366 27:345 28:384
29:374 30:426 31:388 32:369 33:350 34:337 35:379 36:352 37:327 38:307 39:338 40:307 41:307 42:391
43:362 44:351 45:328 46:342 47:361 48:343 49:340 50:384 51:378 52:431 53:355 54:391 55:377 56:404
57:349 58:369 59:437 60:413 61:446.

Rechenzeit der Teile: 22 496 Kernsekunden (≈ 6,2 Kernstunden). Der längste Teil (61) brauchte 446 s,
also jeder Teil unter zehn Minuten. 61 Teile haben je 189 000 Zeilen (1000 Modelle × 189 Instanzen).
Teil 61 hat 172 746 Zeilen (Modelle 61 000–61 913). Jede Fehlerausgabe `build/e1.LO.err` enthält nur
die beiden Diagnosezeilen `zpre cases 3969 survive 2016` und `keys … distinctU … pruned …`.
Keine Fehlermeldung, kein Abbruch.

## 3. Abgleich mit `ref/e1.summary.txt` [N]

- `cmp build/e1.summary.txt ref/e1.summary.txt`: **byte-gleich**. SHA-256 beider Dateien:
  `c7e31a899cfad6441127e36bd77c62f119ef345e0d2b89c08af8037dfa69358c`. Das ist auch der Wert im
  README des Ordners **[Ü]**.
- Summen: `models 61914 instances 11701746 placement-instances 245736666`. Über m = 9…12 summiert:
  `in_excl` 7 595 343, `in_sup` 3 535 596, `in_survive` 570 807. Zusammen 11 701 746 = Zahl der
  Instanzen. Bei den Überlebenden `placement_x` 6 091 232 und `placement_z` 5 895 715, Summe
  11 986 947 = 21 × 570 807. Es gibt also kein `F` und keine andere Kennung.
- Zahl der ausgeschlossenen Fälle: alle 11 701 746 Instanzen (245 736 666 Platzierungsinstanzen).
  Verdikt `every instance excluded: yes`, 0 fehlerhafte Zeilen. Das ist gleich der Referenz.
- SHA-256 der sortierten Zeilen: `c1947d32b9b56827e32c334893275204bebbaf261df8044699bc7951cf4df004`,
  gleich der Referenz.
- SHA-256 der Modellliste `build/models1.txt` (61 914 Zeilen):
  `c75c58a1ef1f2817334c170a488ae64ee9d3468473e9beb4537edac3d56cafb0`, gleich `ref/models1.sha256`.
- Zusatz: Die 117 180 Zeilen der Stichprobe (`build/e1s.txt` aus dem Grundlauf) stehen alle
  wörtlich unter den Zeilen des Volllaufs.

## 4. Abweichungen, Nachrechnungen

Kein Teil brach ab, und kein Wert weicht ab. Deshalb wurde kein Teil nachgerechnet.

Einzige Verfahrensabweichung: Die Teile liefen nicht über den `FULL=1`-Zweig von `run.sh`, sondern
mit dem in §1 beschriebenen Treiber, wegen der Blockgrenze von 30 Minuten und um vier Kerne zu
nutzen. Der `brent1`-Aufruf je Teil, die Teilgrenzen und der Zusammenfassungsschritt sind dieselben
wie in `run.sh`.

## 5. Verbrauch

Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Wandzeit der Rechnung: Grundlauf 670 s
und Volllauf 6085 s, zusammen etwa 1 h 53 min.
