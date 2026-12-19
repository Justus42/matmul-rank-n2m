Außerhalb der Stufen, ungeprüft, kein Status.

# Flip-Graph-Suche über GF(2) bei ⟨3,2,13⟩, ⟨3,2,14⟩, ⟨3,2,15⟩

Auftrag: `auftrag-sonnet-flipgraph-f2-m13-15.md`. Lesestand: Kopf von `main` beim Start, Commit `132ce02`.
Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/flipgraph/` (Programm, Skripte, früherer Bericht),
`erkundung/katalog-export/baue.py` und die Bausteine `hk3`, `hk4`, `hk5`. Nicht gelesen: `STATUS.md`, `LOG.md`,
`versuche/`. Keine Subagenten, keine Fremdmodell-Anfragen.

## Ergebnis

**Negativ.** Bei keinem m ist ein Verfahren unter der Startlänge gefunden worden. Es gibt keine Treffer-JSON.

| m | Startlänge | Ziel | beste Länge | Flips (vollständige Blöcke) | Flips (abgebrochene Läufe, bis zum Abbruch) | Seeds | Startpunkte |
|---|---|---|---|---|---|---|---|
| 13 | 65 | 64 | 65 | 13,2 Mrd. | 2,9 Mrd. | 101, 104, 201, 401 (+301) | hk3+hk3+hk3+hk4, hk5+hk5+hk3, hk4+hk4+hk5 (+hk3+hk5+hk5) |
| 14 | 70 | 69 | 70 | 10,2 Mrd. | 5,4 Mrd. | 102, 202, 402 (+302, 304) | hk3+hk3+hk3+hk5, hk5+hk5+hk4 (+hk4+hk3+hk3+hk4) |
| 15 | 75 | 74 | 75 | 17,5 Mrd. | 2,7 Mrd. | 103, 203, 204, 403, 404 (+303) | hk5+hk5+hk5, hk3×5, hk4+hk4+hk4+hk3 |

Klammern: Seeds und Startpunkte der abgebrochenen Läufe (siehe unten). Die Zahlen in der Flip-Spalte sind die
Endstände der Zeile „end:“ bzw. der letzten Zeile des Protokolls, ohne die ersten, nach wenigen Minuten
abgebrochenen Versuche von Block 2 (nicht mitgezählt).

Zur Einordnung: Eine Zerlegung mit 64, 69 bzw. 74 Termen über GF(2) gälte über jedem Körper der
Charakteristik 2. Die Suche ist eine Stichprobe von rund 16 bis 20 Mrd. Flips je m, sie beweist nichts
in die eine oder andere Richtung.

## Startpunkte (Aufgabe 1)

`startpunkte_f2.py` baut aus den Hopcroft–Kerr-Bausteinen `hk3` (15), `hk4` (20), `hk5` (25) aus
`erkundung/katalog-export/bausteine/` (Koeffizienten aus ℤ nach GF(2) abgebildet) zehn Startpunkte im Textformat
von `flipgraph.c`: m = 13 (vier Zerlegungen), m = 14 (drei), m = 15 (drei), Längen 65, 70, 75. Alle liegen
unter `startpunkte-f2/`. Die Datei `.json` der Bausteine `3x2x13-r64-f2t-…` ist kein GF(2)-Verfahren (Ring
F2(t) mit t ∉ {0,1}) und wurde nicht verwendet.

Eigener Brent-Prüfer: `brent_check` in `startpunkte_f2.py` (eigener Code, teilt nichts mit `pruefe.py`,
`pruefe2.py` oder `flipgraph.c`). Er summiert u[i][j]·v[j'][l]·w[i'][l'] über alle Summanden mod 2 und
vergleicht mit dem Tensor. Ergebnis: alle zehn Startpunkte bestehen (`startpunkte-f2/pruefung.txt`). Negativtest:
Streichen eines Summanden von hk5+hk5+hk5 meldet 48 falsche Einträge.

## Kontrollen (Aufgabe 2, `protokolle/kontrolle*.txt`)

- Aus dem Standardverfahren für ⟨3,2,3⟩ (18 Summanden) findet die Suche über GF(2) die 15 (7881 Flips, 0,0 s).
- Ein eingefügter überflüssiger Summand (ein Plus-Zug, danach 10⁵ Flips ohne Reduktion): Je Startpunkt drei
  Seeds mit Ziel 65, 70, 75. In sechs von neun Fällen verschwindet der Summand schon bei der ersten Klassenprüfung.
  Mit der Suche selbst kommt die Länge zurück bei m = 13 (Seed 1, 4,2 s) und m = 14 (Seed 1, 18,4 s).
  **Fehlgeschlagen** ist m = 15, Seed 1 (60 s Grenze, bester Stand 76 statt 75). Das ist nicht aufgeklärt;
  es passt zu den langen Rückwegen bei größerem m im früheren Bericht, bleibt aber offen.

## Rechenaufwand (Aufgabe 3)

`lauf_f2.sh`, `treiber.sh`, `treiber2.sh`: vier Läufe je Block parallel auf vier Kernen, je 1740 s,
Einstellungen von `flipgraph.c` wie im früheren Bericht (Standardwerte, Ziel Startlänge − 1).
Vollständig gelaufen sind drei Blöcke (b1, b2, b4, je vier Läufe). Dazu kamen vier abgebrochene Versuche:

- b2, erster Versuch: nach etwa 4 Minuten beendet (Hintergrundprozesse endeten mit meiner Antwort).
- b2, zweiter Versuch: nach etwa 7 Minuten beendet, gleiche Ursache. Beide Protokolle: `protokolle/abgebrochen/`.
- b3, erster Versuch: sofort beendet (30-Minuten-Grenze des Hintergrundauftrags traf den Treiber).
- b3, zweiter Versuch: nach 1200 s vom Neustart des Containers beendet; Protokoll bis dahin
  unter `protokolle/abgebrochen/`. Sein Stand ist in der Tabelle als abgebrochener Lauf geführt.

Gezählt sind alle sieben Versuche als Rechenblöcke (Grenze: acht). Das Protokoll von b2 (vollständig)
liegt unter `protokolle/`. Rechenzeit insgesamt etwa 9 Kernstunden.

## Treffer (Aufgabe 4)

Entfällt: kein Treffer. `treffer-roh/` ist leer, `export.py` und `pruefe2.py` aus `erkundung/flipgraph/` waren nicht nötig.

## Offene Punkte

1. Die Stichprobe ist klein gegen die Literatur (Perminov rechnet Tage bis Wochen auf anderen Formaten).
2. Alle Läufe verwenden dieselben Suchparameter (Standard). Plateaulänge L, Überschuss E und Neustartlänge R
   sind nicht variiert worden.
3. Die Kontrolle m = 15, Seed 1 ist nicht erfolgreich gewesen; die Aussagekraft der Läufe bei m = 15
   ist damit etwas schwächer belegt als bei m = 13 und 14.
