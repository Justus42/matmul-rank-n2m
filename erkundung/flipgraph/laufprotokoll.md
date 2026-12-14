Außerhalb der Stufen, ungeprüft, kein Status.

# Laufprotokoll der Flip-Graph-Suche

Rechner: Cloud-Container mit 4 Kernen. Rechenblöcke je 30 min, vier Blöcke mit je vier Läufen
(ein Lauf je Kern), dazu kurze Kontrolltests vor Block 1. Alle Zeiten in UTC am 14.12.2026.
Programmstand: `flipgraph.c` dieses Verzeichnisses, `gcc -O3 -march=native`, `-DP=2` bzw.
`-DP=3`. Aufruf je Block: `lauf.sh`. Die Bildschirmausgaben liegen unter `protokolle/`. Die
Tabellen unten erzeugt `auswertung.py` aus diesen Ausgaben.

Verbrauch: keine Subagenten. Für die Literatursuche dienten der Katalog von Sedoglavic, GitHub
(roh) und alphaXiv. Keine Fremdmodell-Anfragen. Rechenzeit: 4 Blöcke × 30 min × 4 Kerne
= 8 Kernstunden, dazu etwa 25 Kernminuten Kontrollen.

## Startpunkte

Erzeugt von `startpunkte.py` mit `baue.assemble` (Rezepte und Ringabbildungen wie in `baue.py`).
Vor dem Schreiben prüft `pruefe.check_json_data` jeden Startpunkt. Alle bestanden.

| m | GF(3): Bausteine, Länge | GF(2): Bausteine, Länge |
|---|---|---|
| 25 | `gf3_25`, 123 | `binaryTerms16+hk3+hk3+hk3`, 124 |
| 26 | `q13+q13`, 128 | `binaryTerms16+hk3+hk3+hk4`, 129 |
| 27 | `q13+q14`, 133 | `binaryTerms16+hk3+hk3+hk5`, 134 |
| 28 | `gf3_25+hk3`, 138 | `binaryTerms16+hk3+hk3+hk3+hk3`, 139 |
| 30 | `gf3_25+hk5`, 148 | `binaryTerms16+hk3+hk3+hk3+hk5`, 149 |

Nicht verwendet, aber von `startpunkte.py` mit erzeugt: GF(3) `q13+q15` (m = 28, 138),
`q15+q15` und `q13+q13+hk4` (m = 30, je 148).

## Blöcke

| Block | Beginn | Ende | Läufe |
|---|---|---|---|
| 1 | 13:27:00 | 13:57:01 | m = 25, 26; je GF(2) und GF(3) |
| 2 | 13:57:18 | 14:27:20 | m = 27, 28; je GF(2) und GF(3) |
| 3 | 14:27:30 | 14:57:32 | m = 30, 25; je GF(2) und GF(3) |
| 4 | 14:57:42 | 15:27:43 | m = 26, 27; je GF(2) und GF(3) |

Einstellungen (`flipgraph.c`, Optionen): L = Flip-Versuche ohne Reduktion bis zum Plus-Zug,
E = Plus-Züge nur unterhalb von bestem Rang + E, R = Versuche ohne neuen Bestwert bis zum
Neustart aus dem Vorrat. Ziel `-T`: einen Summanden unter 5m − ⌊2m/25⌋, für beide Körper gleich
(122, 127, 132, 137, 147). Kein Lauf erreichte es, daher liefen alle volle 1800 s.

## Läufe

| Block | m | Körper | Startpunkt | Seed | Einstellungen | Start | beste | Flips | Plus | Neustarts | Zeit (s) | Flips/s | max. violated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| block1 | 25 | GF(2) | `m25-gf2-b16+hk3x3` | 102 | L=2e5 E=3 R=2e7 | 124 | 124 | 2.514.760.509 | 7265 | 402 | 1800 | 1.397.003 | 0 |
| block1 | 25 | GF(3) | `m25-gf3-gf3_25` | 101 | L=2e5 E=3 R=2e7 | 123 | 123 | 2.304.273.226 | 6418 | 388 | 1800 | 1.280.067 | 0 |
| block1 | 26 | GF(2) | `m26-gf2-b16+hk3+hk3+hk4` | 104 | L=2e5 E=3 R=2e7 | 129 | 129 | 2.349.940.927 | 6632 | 376 | 1800 | 1.305.444 | 0 |
| block1 | 26 | GF(3) | `m26-gf3-q13+q13` | 103 | L=2e5 E=3 R=2e7 | 128 | 128 | 2.498.760.433 | 6030 | 379 | 1800 | 1.388.185 | 0 |
| block2 | 27 | GF(2) | `m27-gf2-b16+hk3+hk3+hk5` | 202 | L=2e5 E=3 R=2e8 | 134 | 134 | 2.442.989.544 | 715 | 38 | 1800 | 1.357.188 | 0 |
| block2 | 27 | GF(3) | `m27-gf3-q13+q14` | 201 | L=2e5 E=3 R=2e8 | 133 | 133 | 2.448.038.784 | 736 | 40 | 1800 | 1.359.917 | 0 |
| block2 | 28 | GF(2) | `m28-gf2-b16+hk3x4` | 204 | L=2e5 E=3 R=2e8 | 139 | 139 | 2.350.678.266 | 493 | 37 | 1800 | 1.305.708 | 0 |
| block2 | 28 | GF(3) | `m28-gf3-gf3_25+hk3` | 203 | L=2e5 E=3 R=2e8 | 138 | 138 | 2.162.797.046 | 591 | 37 | 1800 | 1.201.385 | 0 |
| block3 | 25 | GF(2) | `m25-gf2-b16+hk3x3` | 304 | L=2e5 E=3 R=2e8 | 124 | 124 | 2.559.724.728 | 779 | 41 | 1800 | 1.421.998 | 0 |
| block3 | 25 | GF(3) | `m25-gf3-gf3_25` | 303 | L=2e5 E=3 R=2e8 | 123 | 123 | 2.307.240.443 | 698 | 38 | 1800 | 1.281.784 | 0 |
| block3 | 30 | GF(2) | `m30-gf2-b16+hk3x3+hk5` | 302 | L=2e5 E=3 R=2e8 | 149 | 149 | 2.299.653.023 | 522 | 36 | 1800 | 1.277.514 | 0 |
| block3 | 30 | GF(3) | `m30-gf3-gf3_25+hk5` | 301 | L=2e5 E=3 R=2e8 | 148 | 148 | 2.168.619.803 | 627 | 38 | 1800 | 1.204.776 | 0 |
| block4 | 26 | GF(2) | `m26-gf2-b16+hk3+hk3+hk4` | 402 | L=2e5 E=6 R=2e8 | 129 | 129 | 2.205.911.346 | 1260 | 35 | 1800 | 1.225.471 | 0 |
| block4 | 26 | GF(3) | `m26-gf3-q13+q13` | 401 | L=2e5 E=6 R=2e8 | 128 | 128 | 2.267.643.691 | 1220 | 34 | 1800 | 1.259.592 | 0 |
| block4 | 27 | GF(2) | `m27-gf2-b16+hk3+hk3+hk5` | 404 | L=2e5 E=6 R=2e8 | 134 | 134 | 2.374.641.214 | 1156 | 37 | 1800 | 1.319.208 | 0 |
| block4 | 27 | GF(3) | `m27-gf3-q13+q14` | 403 | L=2e5 E=6 R=2e8 | 133 | 133 | 2.317.481.853 | 1170 | 38 | 1800 | 1.287.446 | 0 |

„max. violated“ ist der größte Wert der Brent-Prüfung, die das Programm jede Minute am laufenden
Schema ausführt. Bei 0 waren alle durchlaufenen Schemata gültig.

## Beste Länge je m und Körper

| m | beste Länge GF(3) | beste Länge GF(2) | Flips GF(3) | Flips GF(2) | 54/11 unterboten ab |
|---|---|---|---|---|---|
| 25 | 123 | 124 | 4.611.513.669 | 5.074.485.237 | 122 |
| 26 | 128 | 129 | 4.766.404.124 | 4.555.852.273 | 127 |
| 27 | 133 | 134 | 4.765.520.637 | 4.817.630.758 | 132 |
| 28 | 138 | 139 | 2.162.797.046 | 2.350.678.266 | 137 |
| 30 | 148 | 149 | 2.168.619.803 | 2.299.653.023 | 147 |

GF(2) und GF(3) bekamen je m dieselbe Zahl von Läufen und dieselbe Laufzeit (m = 25, 26, 27: je
2 × 30 min, m = 28, 30: je 1 × 30 min). Die Flip-Zahlen der beiden Körper
liegen je m höchstens etwa 10 % auseinander.

## Kontrolltests

Protokolle unter `protokolle/kontrolle/`. Die Läufe ohne Datei stehen hier mit ihrer
Bildschirmausgabe.

1. **Standardalgorithmus ⟨3,2,3⟩ (18 Summanden) → 15** (Hopcroft–Kerr): über GF(3) in 0,2 s
   (380 072 Flips, `erste-kontrollen.txt`). Über GF(2) in 0,0 s (7 881 Flips, Ausgabe
   `end: start=18 best=15 flips=7881 plus=0 reductions=3`).
2. **Aufgespaltener Summand** (`--split 1 --scramble N`): `hk3` (N = 2 000) und `gf3_25`
   (N = 20 000, `split25.txt`) kehren schon bei der ersten Klassenprüfung auf 15 bzw. 123 zurück.
   Das prüft die Reduktion, nicht die Wanderung.
3. **Überflüssiger Summand über einen Plus-Zug** (`--addplus 1 --scramble N`, danach normale
   Suche mit Ziel = Ausgangslänge). Der Plus-Zug erzeugt drei Summanden statt zwei, ohne
   offensichtliche lineare Abhängigkeit. Die anschließenden N Flips ohne Reduktion verwischen ihn.
   - GF(3), `hk3`, N = 1 000: 16 → 15 nach 0,5 s (`plus-m3-gf3-hk3.txt`).
   - GF(3), `gf3_25`, N = 100 000: 124 → 123 nach 0,1 s (`plus-m25-gf3-gf3_25.txt`).
   - GF(3), `q13+q13`, N = 100 000: schon die erste Klassenprüfung entfernt ihn
     (`plus-m26-gf3-q13+q13.txt`).
   - GF(2), `binaryTerms16+hk3+hk3+hk3`, N = 100 000:
     - Seed 13: **nicht entfernt**, weder in 240 s mit den Standardeinstellungen
       (`plus-m25-gf2-b16+hk3x3.txt`) noch mit vier anderen Einstellungen je 90 s
       (`g2v1` bis `g2v4`: L/E/R = 10⁶/1/2·10⁸, 5·10⁶/2/2·10⁸, ohne Plus, 3·10⁵/1/5·10⁷).
     - Seeds 21, 23 und 24: entfernt nach 14,6 s, 16,4 s und 0,0 s.
     - Seed 22: schon bei der ersten Klassenprüfung entfernt (`sd21` bis `sd24`).
   - GF(2), N = 300 (Seed 3): 125 → 124 sofort. Ausgabe:
     `end: start=124 best=124 flips=4271 plus=1 reductions=1`.
   - GF(2), `binaryTerms16` allein (m = 16), N = 100 000, Seed 4: 80 → 79 sofort. Ausgabe:
     `end: start=79 best=79 flips=45892 plus=1 reductions=1`.
   - GF(2), `hk3`, N = 1 000, Seed 2: entfernt schon bei der ersten Klassenprüfung.

Die Suche entfernt den überflüssigen Summanden über GF(3) zuverlässig. Über GF(2) gelingt das in
den meisten Fällen. Seed 13 bei m = 25 ist ein Fall, den sie in vertretbarer Zeit nicht löst.
Dass die GF(2)-Teile richtig rechnen, zeigen Kontrolle 1 und die erfolgreichen Seeds.

Zu den Programmständen: Die ersten Kontrollen (`erste-kontrollen.txt`, Punkte 1 und 2) liefen mit
einem Stand, der Plus-Züge nur nach erfolgreichen Flips auslöste. Ein Schema ganz ohne Flip-Paare
blieb dort stecken (Lauf `hk3` mit „rate=2/s“). Danach zählen alle Versuche. Alle weiteren
Kontrollen und alle Blöcke liefen mit dem korrigierten Stand. Seit dem Plus-Kontrolltest kam nur
noch zeilenweise gepufferte Ausgabe hinzu.
