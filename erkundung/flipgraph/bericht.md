Außerhalb der Stufen, ungeprüft, kein Status.

# Flip-Graph-Suche ab den eigenen Zerlegungen von ⟨3,2,m⟩, m = 25 … 30

Auftrag außerhalb der Stufen: Ausgehend von den Zerlegungen aus `erkundung/katalog-export/baue.py`
eine Zerlegung von ⟨3,2,m⟩ mit einem Summanden weniger finden, für ein m ∈ {25, 26, 27, 28, 30}.
Gelesen wurden `CLAUDE.md`, `erkundung/katalog-export/bericht.md`, `bausteine/`, `pruefe.py` und
`baue.py`. Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `versuche/`, `pruefvermerke/`,
`archiv/`. Ins Projektgedächtnis wurde nichts geschrieben. Außer `CLAUDE.md` wurde mir nichts aus
dem Repo eingeblendet. Während der Arbeit kam eine Vorgabe von Justus: beide Körper gleich
gewichten, für jedes Ziel-m je einen Lauf über GF(2) und GF(3) mit vergleichbarer Rechenzeit, und
die beste Länge je m und Körper nebeneinander.

## Ergebnis

**Negativ.** Für kein Ziel-m und keinen der beiden Körper hat die Suche eine Zerlegung unter der
Startlänge gefunden. Es gibt keine Treffer-JSON. Die beste erreichte Länge ist überall die
Startlänge:

| m | beste Länge GF(3) | beste Länge GF(2) | Flips GF(3) | Flips GF(2) | 54/11 unterboten ab |
|---|---|---|---|---|---|
| 25 | 123 | 124 | 4.611.513.669 | 5.074.485.237 | 122 |
| 26 | 128 | 129 | 4.766.404.124 | 4.555.852.273 | 127 |
| 27 | 133 | 134 | 4.765.520.637 | 4.817.630.758 | 132 |
| 28 | 138 | 139 | 2.162.797.046 | 2.350.678.266 | 137 |
| 30 | 148 | 149 | 2.168.619.803 | 2.299.653.023 | 147 |

Rechenaufwand: 16 Läufe zu je 30 min auf einem Kern, je m und Körper gleich verteilt (m = 25, 26,
27: zwei Läufe je Körper, m = 28, 30: einer). Zusammen rund 37,6 Mrd. Flips. Einzelheiten:
`laufprotokoll.md`.

Zur Einordnung: Die Steigung 54/11 ≈ 4,909 würde unterboten mit 122 (m = 25), 127 (26), 132 (27),
137 (28) oder 147 (30). Über GF(3) fehlt dazu ein Summand, über GF(2) fehlen zwei, weil die
GF(2)-Startpunkte 5m − ⌊m/16⌋ Summanden haben, einen mehr als die GF(3)-Startpunkte.

## Literatur (Schritt 1)

- **Kauers–Moosbauer**, *Flip graphs for matrix multiplication*, ISSAC 2023: Zufallswanderungen
  über ℤ₂ mit Flips und Reduktionen, Verbesserungen bei (5,5,5) und in dessen Nähe.
- **Arai–Ichikawa–Hukushima**, *Adaptive flip graph algorithm for matrix multiplication*,
  ISSAC 2024: Plus-Übergang und schrittweise Erweiterung (2,2,2) → (2,2,3) → … → (5,5,5),
  Verbesserungen bei (4,5,5) und (5,5,5).
- Beide Arbeiten habe ich nicht selbst gelesen. Die Angaben stammen aus der Darstellung bei
  Kauers–Wood (Einleitung) und Perminov. Keine der beiden Arbeiten meldet eine Verbesserung für
  ⟨2,3,m⟩; der Katalog führt dort weiter 5m.
- **Kauers–Wood**, *Exploring the meta flip graph for matrix multiplication*, arXiv:2510.19787
  (Vorstufe: *Consequences of the Moosbauer-Poole Algorithms*, arXiv:2505.05896): Meta-Flip-Graph
  mit Erweiterung, Projektion und Zusammensetzen. Durchsucht sind alle Formate mit n + m + p ≤ 19,
  also auch ⟨2,3,m⟩ bis m = 14. Die Ergebnistabelle (Abb. 4) enthält keine Verbesserung für
  ⟨2,3,m⟩. Abschnitt 4: Suchen über ℤ₃ und ℤ₅ brachten dort keine einzige Verbesserung.
- **Perminov**, arXiv:2511.20317, arXiv:2603.02398, arXiv:2606.02480 (Rahmenwerk
  `ternary_flip_graph`, Ergebnisse `dronperminov/FastMatrixMultiplication`): alle 680 Formate mit
  Seiten ≤ 16, Ringe ℤ₂, ℤ₃ und {−1, 0, 1}. In `docs/ranks.md` (Stand 14.12.2026) steht für
  ⟨2,3,m⟩, m = 3 … 16, über {−1,0,1}, ℤ und ℚ durchgehend 5m. arXiv:2606.02480, Abschnitt 3.2: Suche
  über ℤ₃ „rarely used because rank reductions in Z₃ are significantly slower to obtain“.
- **Katalog von Sedoglavic** (fmm.univ-lille.fr, abgerufen am 14.12.2026): ⟨2×3×m⟩ = 5m für alle
  m = 3 … 32, jeweils aus Hopcroft–Kerr zusammengesetzt.

Für die Ziel-m (25 … 30) liegt damit kein veröffentlichtes Verfahren mit weniger Summanden vor. Die
Flip-Graph-Arbeiten erreichen diese Formate gar nicht (Seiten > 16). Der Katalog führt für sie 5m.
Ein Abbruch nach Schritt 1 war daher nicht angezeigt. Nicht geprüft: Zerlegungen, die nur in
Charakteristik 2 oder 3 gelten und nirgends katalogisiert sind, sowie Vorabdrucke nach dem
14.12.2026. Die arXiv-API war wegen Drosselung nicht nutzbar. Gesucht habe ich über alphaXiv,
gelesen habe ich die genannten PDFs dort.

## Verfahren

`flipgraph.c` (C, `gcc -O3`, ein Prozess je Kern) hält ein Schema als Liste von Rang-eins-
Summanden (u, v, w) über GF(p), p = 2 oder 3, mit bitweise gepackten Vektoren.

- **Flip** (Kauers–Moosbauer): Zwei Summanden haben bis auf einen Skalar einen gemeinsamen Faktor,
  X_j = c·X_i. Dann wird Y_i += a·c·Y_j und Z_j −= a·Z_i gesetzt, mit a ∈ GF(p)^× zufällig und
  (Y, Z) in zufälliger Reihenfolge. Gewählt werden ein zufälliger Summand und ein zufälliger
  Faktor, danach ein zufälliger Partner aus derselben Klasse.
- **Reduktion**: Nach jedem Flip prüft das Programm jede Klasse von Summanden mit gemeinsamem
  Faktor, deren Summe sich geändert hat. Sind die Y-Vektoren oder die Z-Vektoren der Klasse linear
  abhängig, hat die Summenmatrix Σ Y_q Z_qᵀ kleineren Rang als die Klasse groß ist. Dann ersetzt
  eine Rangzerlegung aus der reduzierten Zeilenstufenform die Klasse. Das schließt die übliche
  paarweise Reduktion (zwei gemeinsame Faktoren) und das Streichen von Nullsummanden ein und geht
  darüber hinaus (Abhängigkeiten unter drei und mehr Summanden einer Klasse).
- **Plus** (Arai–Ichikawa–Hukushima): Nach L Flip-Versuchen ohne Reduktion werden zwei Summanden
  ohne gemeinsamen Faktor durch drei ersetzt, solange der Rang unter „bester Rang + E“ liegt.
  Rollen und (über GF(3)) ein Vorzeichen sind zufällig.
- **Neustart**: Nach R Versuchen ohne neuen Bestwert geht es zurück zu einem Schema aus dem Vorrat
  der besten Schemata, zu Beginn also zum Startpunkt.
- **Prüfung im Programm**: Jedes Schema mit neuem Bestwert und jede Minute das laufende Schema
  wird gegen alle 36 m² Brent-Gleichungen geprüft (`violated=` im Protokoll). In allen Läufen war
  der Wert 0.

Einstellungen: L = 200 000 Versuche; E = 3, in Block 4 E = 6; R = 2·10⁷ in Block 1, 2·10⁸ in
den Blöcken 2 bis 4. Beide Körper liefen stets mit denselben Einstellungen.
Durchsatz: 1,2 bis 1,4 Mio. Flips/s je Kern, für beide Körper gleich.

Werkzeuge im Verzeichnis:

| Datei | Zweck |
|---|---|
| `flipgraph.c` | Suche (Hot Loop), `-DP=2` bzw. `-DP=3` |
| `startpunkte.py` | erzeugt die Startpunkte mit `baue.assemble` und prüft sie mit `pruefe.py` |
| `lauf.sh` | ein Rechenblock: bis zu vier Läufe parallel, mit Zeitgrenze |
| `export.py` | Ergebnis → JSON im Format von `bausteine/`, prüft mit `pruefe.py` und `pruefe2.py` |
| `pruefe2.py` | eigener zweiter Prüfer: wertet das Verfahren auf allen Paaren von Matrixeinheiten aus |
| `laufprotokoll.md` | Startpunkte, Einstellungen, Flips, Bestwerte, Laufzeiten |
| `protokolle/` | Bildschirmausgaben aller Läufe und Kontrollen |

`pruefe2.py` teilt keinen Code mit `pruefe.py`. Gegenproben: Es bestätigt `gf3_25` und
`binaryTerms16`. Bei einer verfälschten Stelle meldet es FEHLER (12 falsche Einträge), ebenso bei
einem fehlenden Summanden (392 falsche Einträge).

## Kontrolltests (vor dem ersten großen Lauf)

Die Kontrollen liefen vor Block 1 (Einzelheiten in `laufprotokoll.md`):

1. Aus dem Standardalgorithmus für ⟨3,2,3⟩ (18 Summanden) findet die Suche die 15 von
   Hopcroft–Kerr, über GF(3) in 0,2 s und über GF(2) sofort.
2. Ein absichtlich hinzugefügter Summand, eingebracht über einen Plus-Zug und danach mit bis zu
   10⁵ Flips ohne Reduktion verwischt, wird entfernt:
   - über GF(3) bei m = 25 in 0,1 s (124 → 123) und bei ⟨3,2,3⟩ in 0,5 s;
   - über GF(2) bei m = 25 für drei von vier nicht trivialen Seeds in höchstens 16,4 s, bei
     m = 16 sofort.
3. Ein Fall scheiterte: GF(2), m = 25, Seed 13. In 240 s mit Standardeinstellungen und in vier
   weiteren Einstellungen zu je 90 s kam die Suche nicht von 125 auf 124 zurück. Dieser Fall ist
   offengelegt und nicht umgangen.
4. Ein in zwei Summanden aufgespaltener Summand verschwindet schon bei der ersten
   Klassenprüfung.

Die erste Kontrolle deckte außerdem einen Fehler auf: Hatte ein Schema keine Flip-Paare mehr,
blieb es stecken. Er ist behoben, bevor die Blöcke liefen.

## Offene Punkte

1. **Kein Treffer, also keine Hebung.** Schritt 4 (JSON, zwei Prüfer, Hebung nach ℤ[1/6] oder
   ℤ[1/2]) entfiel. `export.py` und `pruefe2.py` stehen bereit und sind an den vorhandenen
   Bausteinen erprobt.
2. **Umfang.** 8 Kernstunden sind wenig gegen die Literatur. Perminov rechnet Tage bis Wochen
   auf 12 bis 96 Kernen bzw. auf GPUs, mit bis zu 16 384 parallelen Wanderungen. Ein negatives
   Ergebnis dieser Größe sagt nichts darüber, ob 5m − ⌊2m/25⌋ − 1 erreichbar ist.
3. **Verhalten der Wanderung.** Alle Läufe pendeln zwischen Startlänge und Startlänge + E. In
   jedem Lauf gab es weniger Reduktionen als Plus-Züge. Netto kam keine Reduktion über die
   Plus-Züge hinaus. Unter die Startlänge kam kein Lauf, auch nicht über GF(2), wo die
   Startpunkte einen Summanden über den GF(3)-Startpunkten liegen. Über GF(2) wurde nicht einmal
   5m − ⌊2m/25⌋ erreicht.
4. **Andere Startpunkte nicht versucht.**
   - Die GF(3)-Alternativen `q13+q15` (m = 28) sowie `q15+q15` und `q13+q13+hk4` (m = 30) blieben
     ungenutzt, weil je m und Körper nur ein Lauf vorgesehen war.
   - In Charakteristik 2 wäre `terms13` bei t ∈ GF(4) \ {0, 1} der stärkere Startpunkt (5m − ⌊m/13⌋
     statt 5m − ⌊m/16⌋), aber nur über GF(4). Das kann `flipgraph.c` nicht.
5. **Weitere Verfahren, nicht versucht.**
   - Meta-Flip-Graph (Kauers–Wood): Projektion und Erweiterung zwischen benachbarten m.
   - Direkte Suche bei ⟨3,2,13⟩ unter 64. Zwei solche Blöcke ergäben für m = 26 schon 126.
   - Symmetrie-Flip-Graphen (Moosbauer–Poole) und das „serendipitous product“ (Perminov).
   Das liegt außerhalb dieses Auftrags, der von den Zerlegungen der Ziel-m ausgeht.
6. **Kontrolle über GF(2), Seed 13** (siehe oben): ungeklärt, ob die Lage bei m = 25 über GF(2)
   grundsätzlich schwerer ist oder nur dieser Zufallspfad.
7. **Literatur.**
   - Kauers–Moosbauer und Arai–Ichikawa–Hukushima habe ich nur aus zweiter Hand ausgewertet.
   - Die arXiv-Suche war gedrosselt. Vorabdrucke, die alphaXiv nicht findet, könnten fehlen.
   - Nach Zerlegungen, die nur in Charakteristik 2 oder 3 gelten, habe ich nicht gesondert
     gesucht.
