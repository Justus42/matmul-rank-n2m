Außerhalb der Stufen, ungeprüft, kein Status.

# G2 mit vier Gewichten unter 28 — Löschungen und T4-Rangmustersuche

**Gerechnet, kein Treffer.** Bei ℓ = 27 und anschließend ℓ = 26 ist der beste gemessene Abstand über GF(7), GF(11), GF(13) jeweils **(x, σ_formal) = (1, 0)**. Besonders relevant: Bei beiden Breiten existiert über GF(11) ein Kern mit vier Gewichten, der nach dem T2-Kriterium nicht in eine direkte Summe der Unterraumanordnung zerfällt (Stabilisatoralgebra K·I₄). Die eindeutige Q-Relation hat dort Trägergröße 6 bzw. 8. Alle zehn gespeicherten Zeugen wurden unabhängig im formalen Raum geprüft, einschließlich (H) für sämtliche Teilmengen. Kein Verfahren mit 123 oder 118 Produkten, keine allgemeine Ausschlussaussage.

## 1. Lesestand

Nur Lesezugriffe auf `Justus42/matmul-rank-n2m` @ [`3d7ffc3ba8e9f60f9a8f207c3bbebbc686d7ca4a`](https://github.com/Justus42/matmul-rank-n2m/commit/3d7ffc3ba8e9f60f9a8f207c3bbebbc686d7ca4a). Unter `erkundung/steigung-fuenf/pappus/` gelesen:

- `claude/fable-dichte-bloecke-codes.md`, §§1, 3, 5, 7 (T4), zusätzlich §2 (B1/B2), Blob `67c72393c192646d49320ca06f4fb196aebe5fc8`;
- `chatgpt-t1-t2-dichte-bloecke.md`, §3 G2 und §5 Wτ;
- `chatgpt-g2-erweitert.md`, insbesondere §§2–3, Blob `b6df6a9a5ce28d51b72a6ce9148e38e170986827`;
- `3x2x27-r133-gf7-g2.json`, Blob `91ccdaa6605ed9e7c573cfee57b31e0c26b8e3d1`;
- `chatgpt-g2-erweitert-best-7-12.json` (Schlüsselschema), Blob `c6fd5e5f655fda8f69f58506b98cf79fda9f141b`.

Ergänzend `claude/fable-pappus-mechanismus.md` §1 und `claude/fable-dichte.md` §1 (H), `chatgpt-g2-klein.md` (Vorlagensuche), die 64er-Zertifikate über den drei Primkörpern und die sechs 13er-/12er-Kern-JSONs aus dem erweiterten Lauf. Die Eingangsdaten sind in `seeds.py` kompakt eingefroren: linke Rahmen und Gewichte, nicht die vollständigen Tensorzertifikate. Die Gewichtsmatrizen des 133ers und der drei 64er wurden aus den Eckzeilen der Originalzertifikate durch modulare Nullraumrechnung am Connector erneut gewonnen; GF(7) stimmt mit der T1/T2-Tabelle überein. Alle vier Positivkontrollen ergeben x=0 bei ihren jeweiligen D- und e-Werten. Keine erneute Brent-Prüfung der übernommenen Verfahren. Kein Lift und kein Lean.

## 2. Zielbilanz und Prüfkette

In 𝔐: N_c = M|_{Ω_c}, e=4, D=ℓ+6, D̃=2D, m=2ℓ−D+e=ℓ−2. Das formale σ=2ℓ−2D+3e ist 0. Die tatsächliche Kodimension von U in K³⊗K^m ist x+σ_formal. Die Messung erfolgt über die direkten Blockränge, nicht durch Annahme der gewünschten Bilanz.

| ℓ | D | D̃ | rank N | m | Soll W | Soll U | Soll Q mod W | Ziel r | δ=ℓ−3e | r/m |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 27 | 33 | 66 | 29 | 25 | 48 | 75 | 27 | 123 | 15 | 4,92 |
| 26 | 32 | 64 | 28 | 24 | 46 | 72 | 26 | 118 | 14 | 4,9166667 |

Die Normalform der gefärbten Tripel: A,B,C projektiv normiert (erste Nichtnullkoordinate 1); Rahmen g,h mit g+h=C. Eckzeilen s, −ρ, ρ−s. Eine lokale Gewichtsspalte a_t liegt in K⁴. Der lokale Rang k_c ist der Spaltenrang der Einschränkung von A. Vorfilter: a_t≠0, Rang A=4, Grad≥2k_c, D=ℓ+6, Paarspalten unabhängig. (B1) wird direkt gerechnet: rank(a_t⊗η_t : t∈Ω_c)=2k_c. Damit wird der Punktsatz nicht als ungeprüfter Klassifikationssatz implementiert; seine für B1 relevante Rangbedingung wird auch an Punkten mit mehr als drei Geraden direkt geprüft. Danach N als Spann der Fächerzeilen in K^{2ℓ}; e=D−rank N=4, jede F_t injektiv in F/N; dim W=3ℓ−D; schließlich x=4ℓ−D−dim U. Bei den gespeicherten Kandidaten ist die tatsächliche Gewichtsdimension des Tanner-Codes separat bestimmt worden. Die Unterräume sind über gefärbte Tripel definiert, nicht über geometrische Geraden allein.

## 3. Suchraum und festes Budget

Für jede Breite erst Hauptlauf mit 1.800 Rangmusterziehungen je Primkörper, danach 3.000 gekoppelte Vorlagenziehungen je Primkörper. Erst nach den negativen ℓ=27-Läufen wurde ℓ=26 gerechnet. Seeds: p·10000+10ℓ+4 bzw. p·10000+10ℓ+8. Die folgenden Klassen sind nicht isomorphiefrei.

**A – G2-Kürzungen (nur GF(7)).** Sämtliche 406 Zweifachlöschungen bzw. 3.654 Dreifachlöschungen aus dem 29er, mit unverändertem Gewichtscode auf den verbleibenden Termen. Zusätzlich 360 Stichproben je Breite: zufällige Kürzung, ein bis vier Paarumhängungsversuche (Schnitt zweier verschiedener Geraden, gleiche Farbe, keine kollidierenden anderen Eckpunkte), anschließend Neubelegung der Gewichte in den aus dem veränderten Kern berechneten lokalen Räumen. Kein Kandidat dieser beiden G2-Klassen bestand die vollständige Prüfkette. Das ist keine Aussage über Kürzung mit beliebiger Neuwahl aller V_c.

**B – T4-Rangmuster.** Je 900 Ziehungen auf L9 mit zufälligen Parametern t,v∈K\{0,1}, sowie 900 auf Varianten mit ein bis vier Paarumhängungsversuchen aus vierfachen L9-Zellen (danach verschiedene gefärbte Tripel). Erst k_c wählen (Summe ℓ+6, Werte 1–4), dann V_c (zufällige Unterräume, gelegentlich gemeinsame Räume oder Koordinatenräume); dann Schnitt der drei V_c je τ, dessen Dimension als Kapazität für die Multiplizität. Zufällig auf ℓ Terme reduzieren, Gradfilter, unabhängige Spalten innerhalb des Schnitts ziehen. Nicht jede Rangmusterziehung erreicht die eigentliche Rangprüfung. Bei 27 lieferten diese Muster fast immer x=3, bei 26 überhaupt keinen Kandidaten nach der Prüfkette.

**C – Vorlagenkontrolle.** Direkte Summe eines 14er-Kerns (e=2,x=0) und eines 13er- bzw. 12er-Kerns (e=2,x=1). Der zweite Kern wird projektiv transformiert, bis die farbigen Punkte disjunkt sind. Dadurch gibt es einen kontrollierten Abstand (1,0) bei jeder Feld/Breiten-Kombination. Weitere 180 Vorlagenversuche je Kombination mit zufälliger projektiver Transformation (Kollisionen erlaubt) und Neuziehung der Spalten in den Schnittmengen der lokalen Räume. Diese Klasse ist überwiegend wenig gekoppelt; sie ist als Baseline zu werten.

**D – gekoppelte T4-Vorlagen.** Neue e=2-Kerne der Breite 13 bzw. 12 auf denselben neun Geraden des jeweiligen 64er-Kerns: Multiset aus höchstens zwei Termen je ursprünglicher Zelle, null bis vier Paarumhängungsversuche. Wähle k_c∈{1,2} mit Σ k_c=ℓ_klein+3; vereinige Gewichtskomponenten an Rang-eins-Punkten; höchstens fünf Richtungsbelegungen pro Geometrie, prüfe den ersten tragenden kleinen Kern. Mit dem 64er auf derselben Geometrie vereinigen (anfänglich blockdiagonale Gewichte), lokale V_c bestimmen; pro Vorlage bis zwölf neue Belegungen, unabhängig innerhalb jedes dreifachen Schnittes, mit unabhängigen Spalten je gefärbtem Tripel. Für x≤1 zusätzlich Stabilisatoralgebra berechnen; unter gleichem x wird kleinere Algebradimension bevorzugt. Diese Klasse bringt die GF(11)-Zeugen mit nur skalaren Endomorphismen. Kein Beweis der globalen Nichtexistenz.

## 4. Rohstatistik

„Geprüft“ zählt Aufrufe der vollständigen Filterkette für e=4, „bestanden“ die Kandidaten, die alle Struktur-/W-Rangfilter bestehen; die Q-Rangprüfung ergibt dann x. Nicht darin: gescheiterte Ziehungen vor Erstellung einer Gewichtsmatrix. Wiederholungen und isomorphe Kandidaten sind möglich. A–C zusammen, D getrennt.

| ℓ | p | A–C geprüft | A–C bestanden | davon x=1 | D kleine Vorlagen | D geprüft | D bestanden | davon x=1 | x=0 gesamt |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 27 | 7 | 2342 | 1312 | 181 | 10 | 120 | 92 | 92 | 0 |
| 27 | 11 | 1583 | 1359 | 181 | 1 | 12 | 10 | 10 | 0 |
| 27 | 13 | 1542 | 1288 | 181 | 0 | 0 | 0 | 0 | 0 |
| 26 | 7 | 4232 | 181 | 181 | 0 | 0 | 0 | 0 | 0 |
| 26 | 11 | 212 | 161 | 161 | 31 | 372 | 359 | 350 | 0 |
| 26 | 13 | 216 | 181 | 181 | 2 | 24 | 24 | 22 | 0 |

Aufteilung der T4-Hauptklasse B bei ℓ=27: GF(7) 741/390 bestandene reine/mutierte L9-Rangmuster, GF(11) 752/426, GF(13) 740/367. Alle x=3 außer zwei GF(7)-Kandidaten mit x=4. Bei ℓ=26: null bestandene Kandidaten dieser Klasse in allen drei Feldern (nur 18–24 bzw. 13–17 Ziehungen erreichen überhaupt die Prüfkette). In D wurden bei ℓ=27 über GF(11) acht x=1-Kandidaten mit Stabilisator-Dimension 1 gemessen; bei ℓ=26 22. Das sind keine Zählungen unterschiedlicher Isomorphieklassen. Die vollständigen `run-*.txt` und `coupled-*.txt` sind im ZIP. Technische Positivkontrollen und der Wiederanlauf des durch das Tool-Zeitlimit unterbrochenen GF(13)-26er-D-Laufs zählen nicht als zusätzliche Stichproben; dessen vollständige Wiederholung mit gleichem Seed ist die ausgewiesene Messung.

## 5. Gespeicherte beste Kerne, unabhängige Ränge und Q-Relationen

`best-*` sind die sechs Summenkontrollen (kleinstes x, zuerst gefunden). `coupled-*` sind die vier zusätzlich gespeicherten Vorlagenzeugen gleicher Qualität im Abstand, aber mit geringer Stabilisator-Dimension. Alle zehn haben e=4, tatsächlichen Tanner-Code-Rang 4, B1 an jedem Punkt, Paarspaltenunabhängigkeit, N∩F_t=0, direkte Farben und dim W=3ℓ−D. Die skalare Ganzzahl-Elimination in `check.py` arbeitet unabhängig von der NumPy/Numba-Quotientenbasis, im formalen Raum K³⊗F modulo K³⊗N. Q-Relationen werden durch erneute Rangprüfung direkt verifiziert und bilden den ganzen eindimensionalen Relationsraum modulo W.

| JSON | (x,σ_formal) | W | U | Farbränge | Q-Träger | dim Stab |
|---|---|---:|---:|---|---:|---:|
| `best-7-27.json` | (1,0) | 48 | 74 | 15,17,16 | 5 | 3 |
| `coupled-7-27.json` | (1,0) | 48 | 74 | 16,16,16 | 7 | 3 |
| `best-11-27.json` | (1,0) | 48 | 74 | 15,16,17 | 5 | 3 |
| `coupled-11-27.json` | (1,0) | 48 | 74 | 15,16,17 | 6 | 1 |
| `best-13-27.json` | (1,0) | 48 | 74 | 15,16,17 | 5 | 4 |
| `best-7-26.json` | (1,0) | 46 | 71 | 15,16,15 | 5 | 3 |
| `best-11-26.json` | (1,0) | 46 | 71 | 15,15,16 | 5 | 2 |
| `coupled-11-26.json` | (1,0) | 46 | 71 | 15,15,16 | 8 | 1 |
| `best-13-26.json` | (1,0) | 46 | 71 | 15,15,16 | 5 | 3 |
| `coupled-13-26.json` | (1,0) | 46 | 71 | 15,15,16 | 7 | 3 |

**Q-Relationen** in den Koordinaten der ausgelieferten JSONs: Indexierung 0-basiert, q_t=g_t⊗ρ_t bei g_t+h_t=C_t. Die Liste `t:a` steht für Koeffizient a am Term t in Σ a_t q_t ∈ W, alle anderen Koeffizienten sind 0. Jede Relation ist bis auf einen von null verschiedenen Skalar eindeutig.

| JSON | Nichtnullkoeffizienten | Trägergröße |
|---|---|---:|
| `best-7-27.json` | 14:2, 16:6, 18:5, 19:5, 21:1 | 5 |
| `coupled-7-27.json` | 5:5, 15:2, 17:2, 18:5, 21:4, 22:6, 24:1 | 7 |
| `best-11-27.json` | 14:9, 16:2, 17:2, 25:10, 26:1 | 5 |
| `coupled-11-27.json` | 7:5, 17:8, 19:8, 22:4, 23:5, 26:1 | 6 |
| `best-13-27.json` | 15:4, 19:1, 20:9, 21:5, 23:1 | 5 |
| `best-7-26.json` | 15:4, 16:2, 17:4, 18:5, 20:1 | 5 |
| `best-11-26.json` | 14:10, 17:6, 21:5, 23:10, 24:1 | 5 |
| `coupled-11-26.json` | 0:6, 1:8, 10:2, 15:6, 16:8, 18:6, 19:8, 20:1 | 8 |
| `best-13-26.json` | 14:5, 16:5, 20:7, 21:4, 25:1 | 5 |
| `coupled-13-26.json` | 5:3, 15:5, 16:8, 19:7, 20:12, 22:4, 23:1 | 7 |

### 5.1 Zwei besonders interessante Zeugen (GF(11))

Bei ℓ=27 hat `coupled-11-27.json` lokale Rangverteilung 3×1, 6×3, 3×4 (Summe 33). Bei ℓ=26 hat `coupled-11-26.json` lokale Rangverteilung 2×1, 1×2, 4×3, 4×4 (Summe 32). Die genauen Punktdaten, Ränge, und Relationen stehen in `independent.txt`. Beide haben Stabilisator-Dimension 1, bestimmt durch Rang 15 des linearen Systems bᵀXa=0 für a∈Wτ und b∈Wτ^⊥. Da I₄ dazugehört, ist die Algebra genau K·I₄. Somit gibt es kein nichttriviales Idempotent und nach dem T2-Kriterium keinen Zerfall dieser Unterraumanordnung. Das ist keine Aussage über jede mögliche Darstellung des Tensors.

In beiden Zeugen entsteht die einzige Zusatzrelation erst in Q modulo W. Die direkte Summe der Farben sowie die lokale Fächerbilanz sind intakt. Die Q-Trägergröße ist größer als fünf; das ist ein Unterschied zu den sechs Baseline-Kernen. Aus der Trägergröße folgt nicht, dass die beteiligten Terme für sich allein eine Q-Abhängigkeit tragen: die Relation wird modulo W des Gesamtblocks geprüft.

## 6. Vollständige H-Prüfung

Die zehn gespeicherten Kandidaten haben Σ k_c = ℓ+6 und M=Zeilenraum(A). Für das Komplement T einer Teilmenge S wird D(S)=D−Σ_c rank(A|_{Ω_c∩T}) und e(S)=4−rank(A|_T) gerechnet. Damit ist der doppelte H-Schlupf gleich 2Σ_c rank(A|_{Ω_c∩T})−2|T|−3rank(A|_T). `hcheck.cpp` zählt sämtliche Komplementmengen im Gray-Code auf. Lokale Ränge sind vollständig tabelliert, und nur wenn die obere Schranke rank(A|_T)≤min(4,|T|) den Test noch nicht entscheidet, wird der globale Rang explizit berechnet. Das ist ein exakter Test, keine Stichprobe. Das leere Komplement hat Schlupf null.

| JSON | Teilmengen | H-Verletzungen | minimaler doppelter Schlupf |
|---|---:|---:|---:|
| `best-7-27.json` | 134.217.728 | 0 | 0 |
| `coupled-7-27.json` | 134.217.728 | 0 | 0 |
| `best-11-27.json` | 134.217.728 | 0 | 0 |
| `coupled-11-27.json` | 134.217.728 | 0 | 0 |
| `best-13-27.json` | 134.217.728 | 0 | 0 |
| `best-7-26.json` | 67.108.864 | 0 | 0 |
| `best-11-26.json` | 67.108.864 | 0 | 0 |
| `coupled-11-26.json` | 67.108.864 | 0 | 0 |
| `best-13-26.json` | 67.108.864 | 0 | 0 |
| `coupled-13-26.json` | 67.108.864 | 0 | 0 |

Insgesamt 1.006.632.960 Teilmengenprüfungen. Keine H-Verletzung. Die genauen Zähler der expliziten globalen Rangaufrufe und Rohresultate stehen in `hcheck.txt`. H wurde nicht auf sämtliche nur in der Suchstatistik gezählten Kandidaten angewandt.

## 7. Reproduktion und Lieferdateien

`seeds.py`, `search.py`, `coupled.py` (Sucharithmetik Python 3, NumPy 2.3.5, Numba 0.65.1); `check.py` (separate skalare Elimination); `hcheck.cpp`, `hcheck.py` (vollständige H-Prüfung). Die ZIP enthält außerdem die unveränderten erfolgreichen Lauflogs, `independent.txt`, `hcheck.txt`, Roh-JSONs mit Zusatzmetadaten und im Verzeichnis `beste-kerne/` die zehn JSONs im verlangten Schlüsselschema (`p, ell, points, weights, D, Dt, e, rankN, x, sigma, trial, seed`), jeweils 4×ℓ-Gewichtsmatrix. Die `trial=0` der Summenkontrollen bezeichnet die erste gespeicherte Kontrolle, nicht eine neue Rangmusterziehung.

```sh
export OPENBLAS_NUM_THREADS=1
for L in 27 26; do
  for p in 7 11 13; do
    python -u search.py "$p" "$L" 1800
  done
  for p in 7 11 13; do
    python -u coupled.py "$p" "$L" 3000
  done
done
python -u check.py best-*.json coupled-*.json
g++ -O3 -std=c++17 hcheck.cpp -o hcheck
python -u hcheck.py best-*.json coupled-*.json
```

Die kompakt eingefrorenen Eingaben und die Seeds erlauben die Reproduktion ohne weiteren Repo-Zugriff. Die ausgewiesenen Läufe hatten keinen Volltreffer. Bei einem Volltreffer wäre die Suche abzubrechen und das Tensorzertifikat separat zu ergänzen; hier liegt ein solches nicht vor. `search.py` und `coupled.py` sind für diese negativen Messläufe geschrieben; die Ergänzung zum Tensorverfahren ist nicht Bestandteil des ZIP. Die zehn Kern-JSONs sind keine Multiplikationsverfahren.

## 8. Abbruch und Lücken im Suchraum

Das Hauptbudget beträgt 5.400 T4-Ziehungen + 9.000 gekoppelte Kleinvorlagenziehungen je Breite, zusätzlich die expliziten G2-Löschungen, 360 G2-Mutationsvorlagen und 540 PGL-Vorlagenziehungen je Breite sowie drei Summenkontrollen. Die beiden Breiten wurden nacheinander abgearbeitet. Die Wahl der Familien, Gewichtsverteilung, Budgets, Caps und des Stabilisator-Tie-Breaks sind eigene Entscheidungen. Nicht abgedeckt: beliebige Geradenanordnungen außerhalb L9 und seiner Paarumhängungen (außer den übernommenen Summenkontrollen), größere lokale Umgruppierungen, alle möglichen Unterraummuster und Schnittkonfigurationen, beliebige Gewichtsneubelegung nach G2-Kürzung, gleichzeitige Veränderung mehrerer V_c mit gezielt korrelierten Schnitten, N_c strikt größer als M|_c, nicht fächererzeugtes N. Besonders schwach ist die Ausbeute der freien T4-Muster bei ℓ=26 und der gekoppelten Vorlagen bei GF(13) für ℓ=27 bzw. GF(7) für ℓ=26. Negative Resultate sind nicht erschöpfend.

**Abbruch:** Festes Budget erschöpft; x=0 nirgends erreicht. Bester Abstand (1,0) an beiden Breiten. In den GF(11)-Zeugen ist der Defekt auch ohne Zerfall der Unterraumanordnung vorhanden; insbesondere ist ein Ansatz, der nur einen Zerfall ausschließt, noch nicht hinreichend. Keine Verbesserung der oberen Steigung, kein Tensorzertifikat, kein Lift, kein Lean und keine Änderung im Repository.
