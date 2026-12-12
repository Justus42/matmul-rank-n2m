Außerhalb der Stufen, ungeprüft, kein Status.

# G2-klein: 64 Produkte bei m=13 über GF(7), GF(11), GF(13)

**Gerechnet, 12.12.2026.** Alle drei geraden Zielparameter erreicht, über jedem der drei angefragten Primkörper. Die größeren Kerne wurden zusätzlich mit zusammenhängendem Spaltenmatroid der Gewichtsmatrix gefunden. Keine exakte Rangbestimmung, keine Lean-Formalisation, keine Repo-Änderung.

## 1. Lesestand

`Justus42/matmul-rank-n2m`, main @ [`9f3a78a2943546132e1ef31bb6e9ba5adfd325de`](https://github.com/Justus42/matmul-rank-n2m/commit/9f3a78a2943546132e1ef31bb6e9ba5adfd325de).

Gelesen unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-pappus-g2.md`, `claude/fable-dichte.md` (§1 Satz 7, Bilanz, H), ergänzend `chatgpt-pappus-g2-koerper.md`, `claude/fable-pappus-mechanismus.md` (§§1–2), `chatgpt-pappus-m7.md` (Blockkonstruktion, Ergänzung, JSON-Format). Die Originaldatei mutate.py war an den getesteten Repo-Pfaden nicht verfügbar; deshalb wurde die in G2 beschriebene Mutationsroutine unabhängig nachimplementiert, nicht unverändert ausgeführt.

## 2. Ergebnis

Jede Zeile gilt separat über GF(7), GF(11) und GF(13). Alle zwölf hier genannten Kern- und Tensorzertifikate wurden unabhängig nachgerechnet.

| Ziel | e | ell | m | D | Dtilde | etilde | x | sigma | Produkte | Produkte/m |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 2 | 14 | 13 | 17 | 34 | 6 | 0 | 0 | 64 | 4.923076923 |
| b | 4 | 28 | 26 | 34 | 68 | 12 | 0 | 0 | 128 | 4.923076923 |
| c | 6 | 43 | 40 | 52 | 104 | 18 | 0 | 0 | 197 | 4.925 |
| c, kleiner | 6 | 42 | 39 | 51 | 102 | 18 | 0 | 0 | 192 | 4.923076923 |

Die beste neue obere Steigung ist 64/13; Verbesserung gegenüber 133/27: 133/27 − 64/13 = 1/351. Die Zertifikate übertragen sich auf jede Körpererweiterung der betreffenden Primkörper. Keine Aussage über die anderen Charakteristiken.

Parameterkorrektur: Bei x=sigma=0 folgt D=ell+3e/2, m=ell−e/2. Für e=2 muss ell=14 gelten, wenn m=13 gewünscht ist; ell=15 ergibt m=14. Bei e=3 ist sigma wegen der Parität ungerade und der exakte Zielwert 0 unmöglich. Die nächstliegende nichtnegative Wahl sigma=1 wurde trotzdem gemessen.

## 3. Suche und Abstand

Erster Lauf `search_initial.py`: L9-Geometrien mit sämtlichen zulässigen Parameterpaaren als Auswahlpopulation, zufällig wiederholte oder ausgelassene Zellen, Mutation disjunkter Termpaare durch neuen Schnittpunkt in einer Farbe. Gleichheit der Gewichtsspalten pro neuem Paar, lokale Hyperflächen/Schnitte für die vorgegebenen Rangbudgets. Zweiter Lauf `search.py`: zusätzlich Vereinigung aller Terme, die an einem lokalen Rang-eins-Punkt eine Gewichtslinie teilen, danach neue Zufallsfüllung in den verbleibenden lokalen Räumen. Alle Spalten haben mindestens zwei Nichtnullkomponenten. Exakte Restklassenarithmetik. Die Breitenbereiche des ersten Laufs sind e=2: 6–15, e=3: 9–15, e=4: 12–28, e=6: 18–43; Schwerpunkte an der jeweiligen oberen Grenze. Die fokussierten Läufe setzen ell=14,28,43. Die Läufe sind Stichproben, keine Isomorphieklassen oder erschöpfenden Aufzählungen.

Beste direkt blockgeprüfte Paare (x,sigma) nach diesen freien Mutationsläufen, noch vor der gezielten Nachsuche:

| Ziel | GF(7) | GF(11) | GF(13) |
|---|---|---|---|
| e=2, ell=14 | (0,0) | (0,0) | (0,0) |
| e=3, ell=14, m=13 | (2,1) | (2,1) | (2,1) |
| e=4, ell=28 | (2,0) | (1,0) | (1,0) |
| e=6, ell=43 | (1,0) | (1,0) | (1,0) |

Für e=3 beträgt die tatsächliche U-Kodimension x+sigma=3. Die besten e=3-Kerne sind im ZIP gespeichert; keine Tensorverfahren dafür erzeugt. Die e=2-Kerne mit ell=15, m=14 wurden ebenfalls vollständig als Verfahren mit 69 Produkten überprüft.

## 4. Nachsuche aus den kleinen Treffern

`template.py`: Zunächst direkte Summen der bereits geprüften Zwei-Gewichts-Kerne (14+14, 14+14+15 und 14+14+14 Terme). Die lokalen Spaltenräume der blockdiagonalen Gewichtsmatrix bleiben fest. Jede Termspalte wird unabhängig aus dem Schnitt der drei zugehörigen lokalen Spaltenräume gezogen, mindestens zwei Nichtnullkomponenten. Damit werden die Gewichte wirklich neu belegt. Gesucht werden nur Gewichtsmatrizen mit zusammenhängendem Spaltenmatroid (nicht bloß Mischungen der Gewichtsbasis). Test: Basis der Spalten wählen, alle Spalten in dieser Basis ausdrücken und die Basisindizes, die gemeinsam im Träger einer Spalte vorkommen, vereinigen. Eine Komponente ist erforderlich. Das ist keine Behauptung über absolute Unzerlegbarkeit des gesamten Tensors.

Anzahl Ziehungen bis zum zusammenhängenden Volltreffer:

| ell | GF(7) | GF(11) | GF(13) |
|---:|---:|---:|---:|
| 28 | 2 | 6 | 11 |
| 42 | 2 | 9 | 5 |
| 43 | 7 | 5 | 1 |

Alle neun Treffer sind in `connected-*.json` gespeichert. Die endgültigen Tensor-JSONs der größeren Breiten sind aus diesen neu belegten Kernen erzeugt, nicht aus den direkten Summen. Die ursprünglichen direkten Summenkerne sind als Positivkontrollen ebenfalls enthalten.

## 5. Unabhängige Kontrolle

`independent.py` verwendet nur Python-Ganzzahlen, keine NumPy-/Numba-Rangroutine der Suche. Blockränge werden im formalen Raum modulo K^3 tensor N bestimmt, ohne Übernahme der berechneten Quotientenbasis. Prüft lokalen tatsächlichen D-Wert, Rang N, Farb- und W- und U-Ränge, alle rechten Termränge, keine privaten Spalten in der ausgegebenen Basis und Zusammenhang des Spaltenmatroids durch einen unabhängigen Rangtest. Zusätzlich vollständige H-Aufzählung aller 2^14 Teilmengen je 64er-Kern; überall minimale Differenz 0. Für die größeren Breiten wurde H nicht separat vollständig enumeriert; die direkten Blockränge und vollständigen Tensoridentitäten wurden hingegen geprüft.

| m | Matrixeinheitenpaare je JSON | Brent-Gleichungen je JSON | Fehler über alle drei Felder |
|---:|---:|---:|---:|
| 13 | 156 | 6084 | 0 |
| 14 | 168 | 7056 | 0 |
| 26 | 312 | 24336 | 0 |
| 39 | 468 | 54756 | 0 |
| 40 | 480 | 57600 | 0 |

15 Tensorzertifikate insgesamt, darunter 3 Positivkontrollen mit m=14. SHA-256 aller Dateien in `independent.txt`. Die zwölf Zielkerne haben dim W=25,50,75,77 für m=13,26,39,40; dim U=39,78,117,120. Alle Termränge 2. Alle Gewichtsmatrizen haben genau eine Matroidkomponente.

## 6. Reproduktion und Abbruch

ZIP enthält `search_initial.py`, `search.py`, `template.py`, `independent.py`, unveränderte Laufausgaben der abgeschlossenen Hauptläufe, alle besten Kerne sowie alle fertigen JSONs. Python 3, NumPy, Numba. Zeitschranken und feste Seeds sind im Quellcode/Lauflog angegeben. Die zeitschrankenabhängigen Stichprobenzahlen können auf anderer Hardware variieren. Die unabhängige Prüfung der gespeicherten Zeugen ist deterministisch:

```sh
python independent.py
```

Die erste freie Suche wurde mit 12 Sekunden je Feld und Gewichtszahl, die fokussierte mit 14 Sekunden je Feld und Gewichtszahl (bei Treffer früherer Abbruch) ausgeführt, parallelisiert. Die anschließenden Vorlagensuchen liefen höchstens 5 Sekunden je Klasse und endeten sämtlich früh. Das 45-Minuten-Limit wurde nicht ausgeschöpft: Alle geraden Zahlenziele sind erreicht, e=3 ist durch die verlangte Parität ausgeschlossen. Keine globale Ausschlussaussage über andere Breiten oder ungetestete Geometrien. Die Auswahl der Stichprobenstrategie, der Vorlagen-Nachsuche und der Matroid-Zusammenhangskontrolle sind eigene Entscheidungen.
