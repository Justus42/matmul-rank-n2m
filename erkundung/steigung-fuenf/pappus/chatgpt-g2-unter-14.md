Außerhalb der Stufen, ungeprüft, kein Status.

# G2 unter ℓ = 14: Messung bei ℓ = 13

**Gerechnet, kein Treffer.** Über GF(7), GF(11), GF(13) ist der beste beobachtete Abstand (x, σ_formal) = (1, 0). Je ein solcher Kandidat pro Feld erfüllt H für alle 8192 Teilmengen. Der Blockrang bleibt 35 statt 36, weil die 13 Q-Erzeuger modulo W genau eine Relation haben. Kein Verfahren mit 59 Produkten. Abbruch beim ersten erfolglosen Breitenlauf, ℓ=13; ℓ=12 und ℓ=11 nicht untersucht. Kein globaler Ausschluss.

## 1. Lesestand

`Justus42/matmul-rank-n2m`, `main` @ [`fd67cc27d9eff6e5d9a80b0ebfb75924311fabbb`](https://github.com/Justus42/matmul-rank-n2m/commit/fd67cc27d9eff6e5d9a80b0ebfb75924311fabbb), Merge #1009. Gelesen am fixierten Commit unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-g2-klein.md`, `chatgpt-pappus-g2.md`, `claude/fable-dichte.md` (§1 Satz 7, Bilanz, H), ergänzend `claude/fable-pappus-mechanismus.md` (§§1–3) und `chatgpt-pappus-m7.md` (Blockkonstruktion). Nur Lesezugriffe, keine Repo-Änderung.

## 2. Ziel und Messgröße

Bei e=2, x=σ_formal=0 muss D=ℓ+3 und m=ℓ−1 gelten. Für ℓ=13 also D=16, Dtilde=32, etilde=6, rank N=14, m=12, dim W=23 und dim U=36. Formales σ=2ℓ−2D+3e, tatsächliche U-Kodimension=3m−dim U=x+σ_formal. Die Ziellänge wäre 6m−ℓ=59.

## 3. Suche

`search.py` ist eine eigenständige Nachimplementierung der beschriebenen G2-klein-Methode, nicht der originale ZIP-Code. Ausgangsgeometrien sind sämtliche (t,v) aus der L9-Familie für t,v≠0,1. Vier Stichprobenmodi: alle neun Zellen plus zufällige Wiederholungen, frei zufällig gewählte Zellen, sieben/acht Zellen mit Wiederholungen, alle neun Zellen mit vier verschiedenen duplizierten Zellen (bei ℓ=13). Bis zu drei disjunkte Termpaare werden an einer Farbe an einen neuen Schnittpunkt umgehängt. Alle Gewichtsspalten haben Form (1,a), a≠0; daher keine privaten Terme in dieser gewählten Basis. Lokale Rang-eins-Punkte erzwingen gleiche projektive Gewichtsspalten; an den übrigen Punkten müssen die lokalen Codes Rang zwei haben. Die Rank-eins-Auswahl ist auf 12 zufällig ausgewählte Möglichkeiten je Geometrie begrenzt, sofern mehr vorhanden sind; je Auswahl sechs Gewichtsziehungen. Es werden D=16, Dtilde=32, tatsächliches e=2, tatsächliche Fächerdimensionen und rechter Termrang zwei geprüft. x folgt aus der Nullität des Schlupfformsystems. Fixierte Seeds, exakte Restklassenrechnung, keine vollständige Enumeration.

| Feld | Geometrieziehungen | vollständig ranggeprüfte Blöcke | x=1 | x=2 | x=3 | x=4 | x=0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GF(7) | 25 000 | 7 259 | 1 540 | 4 931 | 696 | 92 | 0 |
| GF(11) | 20 000 | 7 643 | 1 532 | 5 324 | 690 | 97 | 0 |
| GF(13) | 25 000 | 10 035 | 2 125 | 6 854 | 944 | 112 | 0 |
| Gesamt | 70 000 | 24 937 | 5 197 | 17 109 | 2 330 | 301 | 0 |

Die Zahlen zählen Ziehungen bzw. Rangprüfungen, nicht verschiedene Isomorphieklassen. H wurde nur für ausgewählte gespeicherte beste Kandidaten vollständig geprüft.

## 4. Unabhängige Kontrolle der besten H-geprüften Kerne

`check.py` arbeitet mit einer separaten skalaren Rangroutine und bestimmt die Ränge unmittelbar im formalen Raum modulo K³⊗N, nicht aus dem Schlupfformsystem der Suche. Alle drei gespeicherten Zeugen haben tatsächlich D=16, Dtilde=32, e=2, rank N=14, minimalen rechten Termrang zwei. Alle 8192 Teilmengen erfüllen H; minimaler Slack jeweils 0.

| Feld | Kern-Datei | Farbränge | dim W | dim((W+Q)/W) | dim U | (x,σ_formal) | U-Kodimension |
|---|---|---|---:|---:|---:|---|---:|
| GF(7) | best-7-13-701.json | (7,8,8) | 23 | 12 | 35 | (1,0) | 1 |
| GF(11) | best-11-13-1102.json | (8,7,8) | 23 | 12 | 35 | (1,0) | 1 |
| GF(13) | best-13-13-1303.json | (8,8,7) | 23 | 12 | 35 | (1,0) | 1 |

Die Farben sind direkt. Das Hindernis ist nicht H und nicht die lokalen Rangbudgets, sondern Q-Abhängigkeit. Aus Satz 7 folgt etilde=7 statt 6. Die folgende Relation wurde zusätzlich per Elimination mit Herkunftskoeffizienten konstruiert und im formalen Raum direkt nachgerechnet. Termindex 0–12, q_t=g_t⊗ρ_t, g_t+h_t=normierter dritter Eckpunkt, wie in check.py. Jede Zeile sind die Koeffizienten einer Relation modulo W, d.h. Σ_t a_t q_t ∈ W.

- GF(7): (3,4,4,0,6,0,0,0,0,0,1,0,0).
- GF(11): (5,0,6,0,0,1,0,0,0,8,10,1,0).
- GF(13): (3,6,0,7,0,0,0,0,0,1,0,1,0).

Die Relation ist jeweils bis auf Skalar eindeutig (13 Q-Erzeuger, Quotientenrang 12). Das ist eine exakte Rangschranke für diese drei Zeugen und ein wiederkehrender Messbefund, keine Schranke für sämtliche Geometrien mit ℓ=13. Zwei weitere gespeicherte x=1-Kandidaten verletzen H; sie werden nicht als beste H-geprüfte Zeugen ausgegeben.

**Positivkontrolle:** GF(7), ℓ=14, Seed 714, erster Vollrang bei Ziehung 249. Separat geprüft: D=17, Dtilde=34, e=2, m=13, W=25, U=39, Q-Quotientenrang 14, H über alle 16384 Teilmengen. Diese Kontrolle ist ausschließlich ein Blocktest, kein neu erzeugtes Tensorzertifikat und kein Treffer bei der Zielbreite.

## 5. Abbruch und Reproduktion

Fest gewähltes Stichprobenbudget 70 000 Geometrien, vor 45 Minuten beendet. Gemessene Laufzeiten der Hauptläufe etwa 5,1 / 18,1 / 20,1 / 20,0 / 4,3 Sekunden (teilweise parallel; zuzüglich Kontrollen). Abbruch beim ersten erfolglosen Breitenlauf ℓ=13. Keine Rechnung für ℓ=12 oder ℓ=11. Weil kein Zielblock Vollrang hat, kein Tensor-JSON erzeugt und keine Brent-Prüfung eines Zielverfahrens durchgeführt. Die mitgelieferten JSONs sind ausschließlich Kernzeugen, keine Matrixmultiplikationsverfahren. Keine Lean-Arbeit und kein Statuswechsel.

```sh
python -u search.py 7 13 5000 701
python -u search.py 7 13 20000 702
python -u search.py 11 13 20000 1102
python -u search.py 13 13 20000 1302
python -u search.py 13 13 5000 1303
python -u search.py 7 14 5000 714
python -u check.py best-7-13-701.json best-11-13-1102.json best-13-13-1303.json best-7-14-714.json
```

Python mit NumPy und Numba; unabhängiger Prüfer nur Standardbibliothek. Die Rohdateien und JSONs liegen im ZIP. Die Wahl der Stichprobenmodi, Seeds, Stichprobenumfänge und des vorzeitigen Endes ist eine eigene Entscheidung. Nicht erschöpfend: andere Geometrien, mehr als drei Mutationspaare, alle projektiven Spaltenrichtungen (die Suche nutzt nur (1,a≠0)), sämtliche lokalen Rang-eins-Auswahlen und Gewichtszuweisungen. Eine weitergehende Unmöglichkeitsaussage ist daraus nicht ableitbar.
