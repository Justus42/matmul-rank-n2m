Außerhalb der Stufen, ungeprüft, kein Status.

# Flip-Graph-Suche bei ⟨3,2,10⟩ (Ziel 49) und ⟨3,2,12⟩ (Ziel 59)

Lesestand: Kopf von `main` beim Start, Commit `f2f840cdcfa1a9c2d09e5e76df2d0f5727271eb3`.
Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/flipgraph/` (Programm und Bericht),
`erkundung/katalog-export/` (`baue.py`, Bausteine). Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`,
`LOG.md`, `archiv/`, `versuche/`. Keine Subagenten, keine Fremdmodell-Anfragen.

## Ergebnis

**Kein Treffer. Die Suche ist unvollständig geblieben.** Von den sechs geplanten Blöcken zu je
30 Minuten auf vier Kernen ist genau einer vollständig gelaufen. In keinem Lauf ging die beste
Länge unter die Startlänge. Es gibt keine Treffer-JSON. Das ist eine Stichprobe und kein Beweis in
die eine oder andere Richtung.

| m | Körper | Startlänge | beste Länge | Ziel | Flips (Block 1, vollständig) | Flips (Teillauf, 962 s) | Seeds |
|---|---|---|---|---|---|---|---|
| 10 | GF(2) | 50 | 50 | 49 | 4.591.986.657 | 1.631.211.544 | 101, 201 |
| 10 | GF(3) | 50 | 50 | 49 | 4.410.003.426 | 1.753.936.039 | 102, 202 |
| 12 | GF(2) | 60 | 60 | 59 | 4.487.015.076 | 1.820.844.430 | 103, 203 |
| 12 | GF(3) | 60 | 60 | 59 | 4.010.628.556 | 1.657.196.807 | 104, 204 |

Rechenzeit insgesamt: Block 1 mit 4 × 1790 s, dazu die Teilläufe mit 4 × 962 s. Gezählt wird bei
den Teilläufen die letzte Fortschrittszeile des Protokolls.

## Was schiefging

Der Container wurde mehrfach zurückgesetzt, und die Hintergrundläufe starben mit ihm. Block 2 wurde
dreimal begonnen und nie fertig. Die erste Fassung brach nach dem ersten Durchgang ab, die zweite
nach etwa 420 s, die dritte nach etwa 962 s. Die Seeds 201 bis 204 sind in allen drei Fassungen
dieselben. Die zweite Fassung ist deshalb nur ein Anfangsstück der dritten und zählt nicht
zusätzlich. Die Blöcke 3 bis 6 sind nie gelaufen. Von den erlaubten acht Blöcken ist einer sauber
gelaufen. Die Protokolle der abgebrochenen Fassungen liegen unter `protokolle/abgebrochen/`
(Präfix `2-` und `3-`, ohne Präfix die erste Fassung).

Folge für die Aussage: Es wurden nur die Startzerlegungen `5+5` und `3x4` (Block 1) sowie
`3+3+4` und `4x3` (Teillauf) tatsächlich durchsucht. Die Startpunkte `4+3+3`, `5+4+3` und `4+5+3`
sowie die Einstellung E = 6 wurden nicht benutzt.

## Startpunkte

`startpunkte.py` setzt Hopcroft–Kerr-Blöcke (`hk3`, `hk4`, `hk5` aus `katalog-export/bausteine/`)
mit `baue.assemble` zusammen. `brent.py` ist ein eigener Prüfer ohne Code aus `pruefe.py` und
`flipgraph.c`. Er prüft alle 36m² Brent-Gleichungen über dem Körper. Alle 14 Startpunkte bestehen.

| m | Zerlegung | GF(2) | GF(3) |
|---|---|---|---|
| 10 | 5+5 | 50 | 50 |
| 10 | 3+3+4 | 50 | 50 |
| 10 | 4+3+3 | 50 | 50 |
| 12 | 3+3+3+3 | 60 | 60 |
| 12 | 4+4+4 | 60 | 60 |
| 12 | 5+4+3 | 60 | 60 |
| 12 | 4+5+3 | 60 | 60 |

Die Reihenfolge der Blöcke bedeutet eine Umordnung der Spalten. Die Startpunkte sind deshalb
bis auf eine Permutation gleich, aber als Zeichenfolgen verschieden.

Gegenprobe des Prüfers: Bei einer verfälschten Stelle meldet `brent.py` 5, bei einem fehlenden
Summanden 12 verletzte Gleichungen.

## Kontrollen

Protokolle unter `protokolle/kontrolle/`.

1. ⟨3,2,3⟩ von 18 auf 15 (`--naive`): über GF(2) in 0,0 s (7.881 Flips), über GF(3) in 0,7 s
   (1.637.054 Flips).
2. Eingefügter Zusatzsummand (`--addplus 1`, dann `--scramble`):
   - m = 10, 4 Seeds je Körper, Scramble 10⁵: alle acht Läufe entfernen ihn, sieben davon schon
     beim ersten Durchgang nach dem Scramble. Das prüft vor allem die Reduktion.
   - m = 12, 4 Seeds je Körper, Scramble 3·10⁶, Limit 120 s: über GF(2) entfernen ihn alle
     vier. Über GF(3) sind es drei von vier. Ein Seed (11) ist nach 120 s und 295 Mio. Flips
     bei 61 geblieben. Die Kontrolle ist dort also nicht in jedem Fall bestanden.

## Verfahren

Programm unverändert aus `erkundung/flipgraph/flipgraph.c` (GF(2) und GF(3), Flips,
Reduktion, Plus-Zug, Neustart; Einzelheiten dort). Einstellungen Block 1 und Teillauf:
L = 200 000, E = 3, R = 2·10⁸, Ziel 49 bzw. 59. Jedes Schema mit neuem Bestwert und jede
Minute das laufende Schema werden im Programm gegen alle Brent-Gleichungen geprüft. In den
Protokollen steht überall `violated=0`.

## Dateien

| Datei | Zweck |
|---|---|
| `startpunkte.py`, `start/` | Startpunkte (Textformat von `flipgraph.c`) |
| `brent.py` | eigener Brent-Prüfer |
| `lauf.sh`, `alle.sh` | Rechenblock bzw. Plan aus sechs Blöcken |
| `protokolle/` | Block 1 vollständig; Teillauf in `abgebrochen/3-*`; Kontrollen in `kontrolle/` |

Offen: Die Blöcke 2 bis 6 des Plans, insbesondere E = 6 und die übrigen Startzerlegungen.
Die Frage nach 49 bei m = 10 und 59 bei m = 12 ist damit nicht beantwortet, nur ein Stück
weit sondiert.
