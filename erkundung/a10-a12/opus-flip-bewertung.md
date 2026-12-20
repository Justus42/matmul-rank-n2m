Außerhalb der Stufen, ungeprüft, kein Status.

# Bewertete Flip-Suche gegen Zufall (Auftrag opus-flip-bewertung)

Lesestand: `main` bei Commit `b2464ee516e0cc8b43e00ad8edb37b9204fbaeef`, dem ersten Commit, der `erkundung/a10-a12/auftrag-opus-flip-bewertung.md` enthält.
Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- die Kopfzeilen von `PROTOKOLL.md`;
- `versuche/README.md`, dazu in `versuche/` eine Suche nach „Flip“ (Treffer: `s4-blind-r1.md`, `s4-blind-r4.md`, `s2-blind-r6.md`, `s2-blind-r7.md`, die Spur-B-Skripte; keiner davon zu einer bewerteten Zugwahl);
- `erkundung/flipgraph/flipgraph.c`;
- `erkundung/flipgraph-m10/` (`startpunkte.py`, `brent.py`, `alle.sh`, `lauf.sh`, `bericht.md`);
- meine Bestandsaufnahme §7–§9 und Anhang A5;
- den Kopf von `erkundung/katalog-export/baue.py`.

arXiv:2612.14593 habe ich nicht gelesen. Übernommen ist nur die Idee aus dem Auftrag, Flips nach einem Vorrang auszuwählen. Code von dort ist nicht verwendet. Ich habe keine Subagenten und keine Fremdmodelle benutzt.

## Ergebnis in Kürze

**Gerechnet:** Keine der getesteten Bewertungen trifft bekannte Ziele bei gleicher Zeit öfter oder schneller als die vorhandene Zufallssuche.
- Bei den leichten Zielen trifft der Zufall am schnellsten.
- Bei den mittleren Zielen trifft er gleich oft oder öfter.
- Am schweren Ziel scheitern beide.

Pro Flip gerechnet gibt es bei m = 6 einen schwachen Vorteil der Reduktions-Vorausschau. Er ist nicht signifikant, und bei m = 5 tritt er nicht auf. Die Bewertung kostet je Schritt das Drei- bis Vierfache an Zeit. Nach den Vorgaben des Auftrags ist sie damit nicht „klar besser“. **Der Lauf auf 49 für ⟨3,2,10⟩ über F₂ (Schritt 3) entfällt deshalb.**

## 1. Die Bewertung

### 1.1 Warum nicht der Brent-Rest selbst (hergeleitet)

Ein Flip führt ein gültiges Schema in ein gültiges über. Der volle Brent-Rest ist deshalb immer null.

Streicht man einen Term t, ist der Rest genau u_t ⊗ v_t ⊗ w_t, hat also immer Rang 1. Als Maß taugt das nicht.

Streicht man zwei Terme i, j, ist der Rest u_i⊗v_i⊗w_i + u_j⊗v_j⊗w_j. Sein Rang ist höchstens 2. Er ist genau dann ≤ 1, wenn die beiden Terme in zwei der drei Faktoren bis auf Skalare übereinstimmen. Das ist bekannt für die Summe zweier Rang-1-Tensoren: Sind in zwei Faktoren beide Vektoren linear unabhängig, hat die Summe Rang 2. Rang ≤ 1 heißt also: Das Paar ist sofort reduzierbar.

Der Rang des Rests nach dem Streichen zweier Terme ist also ein Indikator, nämlich „Paar reduzierbar oder nicht“. Er wird nach jeder Reduktion in `flipgraph.c` wieder null für alle Paare. Daraus ergeben sich zwei billige Maße:
- die reine Vorausschau auf diesen Indikator (S3);
- eine abgestufte Fassung, die misst, wie weit ein Paar von der Reduzierbarkeit entfernt ist (S1).

### 1.2 Festgelegte Maße

Für ein Paar (i, j) von Summanden sei e die Zahl der Faktoren, in denen die beiden bis auf einen Skalar übereinstimmen. Φ ist die Summe über alle Paare.

| Maß | Beitrag eines Paares | Idee |
|---|---|---|
| **S1, Nähe zur Reduktion** | e ≥ 2: 64; e = 1: 2^{−(d−1)}, wobei d der kleinste Hamming-Abstand zwischen den beiden übrigen Faktorpaaren bis auf Skalare ist; e = 0: 0 | d zählt die Stellen, die zur Reduktion fehlen. Viele Paare mit kleinem d sollen eine Reduktion wahrscheinlicher machen. |
| S2, Kollisionen | e ≥ 2: 64; e = 1: 1; e = 0: 0 | Mehr Paare mit gemeinsamem Faktor bedeutet mehr mögliche Flips. Nur in der Kalibrierung benutzt. |
| **S3, Reduktions-Vorausschau** | e ≥ 2: 64; sonst 0 | Der Zwei-Term-Brent-Rest aus 1.1 |

Ein Flip, der einen Summanden zu null macht, bekommt ΔΦ = 64.

**Zugwahl.** Der Zug wird gewählt wie im Zufallsweg von `flipgraph.c`: zufälliger Summand, zufälliger Faktor, zufälliger Partner, zufällige Rolle und zufälliger Skalar. Davon werden K Kandidaten gezogen. Für jeden wird ΔΦ berechnet, und zwar in O(r), weil sich nur die Summanden i und j ändern. Gewählt wird ein Kandidat mit Wahrscheinlichkeit proportional zu exp(β·ΔΦ). Dann folgen die üblichen Reduktionen. Plus-Züge, Neustarts und alle anderen Einstellungen bleiben unverändert.

Mit K = 1 ist das Programm zeichengleich zum Zufallsweg. **Gerechnet:** Bei Seed 7 und m = 5 sind die Ausgaben von `flipgraph.c` und `fgb.c -K 1` bis auf die Zeitangaben gleich.

Bei β > 0 werden höhere Φ bevorzugt, bei β < 0 niedrigere, bei β = 0 keines. β = 0 misst also nur die Kosten der Kandidatenwahl.

**Begründung der Wahl (hergeleitet).** S3 ist das, was der Brent-Rest in einem gültigen Schema überhaupt noch messen kann (1.1). S1 ist die feinste billige Abstufung davon, die ich sehe. S2 dient als Gegenprobe. Alle drei kosten O(r) je Kandidat.

## 2. Messung an bekannten Zielen

Rahmen (gerechnet):
- 4 Kerne, 4 Läufe parallel;
- gleiches **Zeitbudget** je Lauf für alle Varianten, Seeds 1–8;
- „Treffer“ heißt: Das Ziel wurde innerhalb des Budgets erreicht;
- die Medianzeit läuft über alle Seeds, ein Fehlschlag zählt als Budget, „>B“ heißt höchstens die Hälfte getroffen;
- „Flips bis Treffer“ ist der Median über die Treffer;
- „≤ Ziel+1“ zählt die Läufe, die mindestens bis eine Stufe über das Ziel kamen.

Alle Varianten haben die Grundeinstellungen von `flipgraph.c` (L = 200 000, E = 3, R = 2·10⁷).

Die Ziele (Startpunkte mit `brent.py` geprüft, alle in Ordnung):

| Ziel | Start | Ziel­länge | Bekannt aus |
|---|---|---|---|
| m = 4, 5, 6 über GF(2) | Standardverfahren 6m (`--naive`) | 5m | Hopcroft–Kerr-Bausteine `hk3`–`hk5` (übernommen) |
| m = 10 über GF(2) | HK 5+5 (50), mit 6 Plus-Zügen und 10⁶ Flips ohne Reduktion aufgebläht, nach dem ersten Reduktionsdurchgang 52 | 50 | HK |
| m = 16 über GF(2) | binärer 79er `binaryTerms16` (`katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json`), aufgebläht auf 81 | 79 | Baustein (übernommen) |
| m = 16 über GF(2), schwer | HK 4+4+4+4 (80) | 79 | wie oben: Es gibt einen binären 79er |

Der Weg zu m = 16 ersetzt die Kontrolle HK-65 → 64 über GF(3) aus §8.3. Er ist ebenfalls eine Stufe unter Hopcroft–Kerr, liegt aber über F₂, wo auch der 49er gesucht würde. Den GF(3)-Fall habe ich nicht neu gerechnet (`run.sh d2`, nicht ausgeführt). Der Zufall scheiterte dort schon mit 4 × 1500 s, und das Tor zu Schritt 3 war schon vorher nicht bestanden.

### 2.1 Kalibrierung (gerechnet)

m = 4 (24 → 20, 20 s, Seeds 1–4): Alle sechs Varianten treffen 4/4. Der Zufall ist am schnellsten (Median 0,0 s gegen 0,7–3,4 s). Das Ziel ist zu leicht, um Varianten zu unterscheiden.

m = 5 (30 → 25, 60 s, Seeds 1–8):

| Variante | K, β, Maß | Treffer | Medianzeit (s) | Median Flips bis Treffer | Flips/s |
|---|---|---|---|---|---|
| Zufall | K = 1 | 8/8 | 5,4 | 1,26·10⁷ | 2,4·10⁶ |
| nur Kosten | K = 4, β = 0 | 6/8 | 24,1 | 2,31·10⁷ | 1,2·10⁶ |
| S1 | K = 4, β = 1 | 6/8 | 37,5 | 2,68·10⁷ | 1,1·10⁶ |
| S1, gierig | K = 8, β = 4 | 0/8 | >60 | – | 5,9·10⁵ |
| S2 | K = 4, β = 1 | 2/8 | >60 | 2,01·10⁷ | 1,1·10⁶ |
| S3 | K = 4, β = 4 | 6/8 | 18,1 | 1,29·10⁷ | 1,2·10⁶ |
| S1, umgekehrt | K = 4, β = −1 | 7/8 | 15,8 | 1,33·10⁷ | 1,2·10⁶ |
| S2, umgekehrt | K = 4, β = −1 | 8/8 | 20,8 | 2,52·10⁷ | 1,2·10⁶ |

Beobachtung (gerechnet): Die gierige Wahl (K = 8, β = 4) machte in einem Vorlauf jeden Plus-Zug sofort rückgängig. Bei m = 5 und Seed 7 waren es 41 Plus-Züge und 41 Reduktionen, und der Lauf blieb bei 30. **Hergeleitet:** Nach einem Plus-Zug teilen die neuen Summanden Faktoren mit den alten. Die Vorausschau findet deshalb zuerst den Rückweg.

Für die Hauptmessung habe ich drei bewertete Varianten behalten: S1 mit β = +1, S1 mit β = −1 und S3. Die gierige Fassung und S2 habe ich verworfen.

### 2.2 Hauptmessung (gerechnet)

Budget je Lauf 120 s (m = 16, HK: 600 s). Spalten wie oben.

**⟨3,2,6⟩ über GF(2), 36 → 30, Seeds 1–8**

| Variante | Treffer | Medianzeit (s) | Median Flips bis Treffer | Flips/s |
|---|---|---|---|---|
| Zufall | 8/8 | 6,1 | 1,50·10⁷ | 2,6·10⁶ |
| S1, β = 1 | 8/8 | 20,4 | 1,92·10⁷ | 8,7·10⁵ |
| S1, β = −1 | 8/8 | 9,1 | 0,96·10⁷ | 9,9·10⁵ |
| S3, β = 4 | 8/8 | 8,6 | 0,84·10⁷ | 9,9·10⁵ |

Pro Flip liegt S3 vorn: Median 8,4 gegen 15,0 Mio. Flips. Der Rangsummentest mit exakter Permutation über die acht gegen acht Werte gibt aber U = 45 von 64 und p ≈ 0,19 zweiseitig. Das ist nicht signifikant. Nach Zeit ist S3 langsamer.

**⟨3,2,10⟩ über GF(2), aufgebläht 52 → 50, Seeds 1–8**

| Variante | Treffer | ≤ 51 | Medianzeit (s) | Zeit / Flips des Treffers |
|---|---|---|---|---|
| Zufall | 1/8 | 6/8 | >120 | 35,4 s / 8,4·10⁷ |
| S1, β = 1 | 1/8 | 6/8 | >120 | 26,6 s / 2,1·10⁷ |
| S1, β = −1 | 0/8 | 3/8 | >120 | – |
| S3, β = 4 | 0/8 | 6/8 | >120 | – |

**⟨3,2,16⟩ über GF(2), binärer 79er aufgebläht auf 81 → 79, Seeds 1–8**

| Variante | Treffer | ≤ 80 | Medianzeit (s) | Zeit / Flips der Treffer |
|---|---|---|---|---|
| Zufall | 2/8 | 5/8 | >120 | 12,2 s / 2,5·10⁷; 31,4 s / 6,1·10⁷ |
| S1, β = 1 | 0/8 | 0/8 | >120 | – |
| S1, β = −1 | 0/8 | 0/8 | >120 | – |
| S3, β = 4 | 1/8 | 2/8 | >120 | 0,8 s / 5,9·10⁵ |

**⟨3,2,16⟩ über GF(2), HK 80 → 79 (schwer), Seeds 1–2, 600 s**

| Variante | Treffer | Medianzeit (s) | bester Wert | Flips/s |
|---|---|---|---|---|
| Zufall | 0/2 | >600 | 80 | 2,1·10⁶ |
| S3, β = 4 | 0/2 | >600 | 80 | 6,4·10⁵ |

Alle Läufe hatten in allen Prüfungen `violated=0`. Jeder Treffer auf Zielhöhe, 104 Dateien unter `opus-flip-bewertung/treffer/`, besteht `brent.py` (`treffer/pruefung.txt`). Die Zwischenstände über dem Ziel habe ich gelöscht.

Die vollständigen Tabellen mit allen Spalten stehen in `opus-flip-bewertung/tabellen.md`. Sie werden aus den Logs mit `auswertung.py` erzeugt.

## 3. Folgerung

1. **Gerechnet:** An keinem der fünf Ziele trifft eine Bewertung bei gleicher Zeit öfter oder schneller als der Zufall.
   - Leichte Ziele (m = 4, 5, 6): Der Zufall hat die kürzeste Medianzeit.
   - Mittlere Ziele (m = 10: 52 → 50, m = 16: 81 → 79): Die Trefferzahlen liegen zwischen 0 und 2 von 8. Der Zufall hat in Summe die meisten Treffer (3 von 16 gegen 1, 0 und 1 von 16).
   - Schweres Ziel: Beide scheitern.
2. **Gerechnet:** Pro Flip ist S3 bei m = 6 schwach im Vorteil, nicht signifikant. Bei m = 5 ist es kein Vorteil (1,29 gegen 1,26·10⁷). Die Kandidatenwahl kostet den Faktor 2,5–3,5 an Durchsatz, und das frisst den möglichen Gewinn auf.
3. **Hergeleitet:** Gerade die Bevorzugung von Reduktionen schadet nach Plus-Zügen, weil sie den Rückweg findet (2.1). Ein Maß, das die Rückkehr zum gerade verlassenen Schema bestraft, etwa durch eine Tabu-Liste, könnte das ändern. Das habe ich nicht getestet.
4. **Schritt 3 entfällt.** Das Tor „klar besser“ ist nicht bestanden. Einen Lauf auf 49 für ⟨3,2,10⟩ habe ich nicht gemacht.
5. Am Rande (gerechnet): Die vorhandene Zufallssuche findet über F₂ den binären 79er bei m = 16 aus einem aufgeblähten 81er in 2 von 8 Läufen. Von HK-80 aus findet sie ihn in 2 × 600 s nicht. Das ist dieselbe Lage wie bei GF(3) und m = 13 (§8.3 der Bestandsaufnahme). Die Positivkontrolle „eine Stufe unter Hopcroft–Kerr von HK aus“ ist auch über F₂ nicht bestanden. **Hergeleitet:** Die Empfehlung aus §9.2, Punkt 6 der Bestandsaufnahme bleibt. Eine Flip-Suche nach 49 sagt mit diesem Werkzeug nichts, ob mit oder ohne die hier getesteten Bewertungen.

Grenzen: acht Seeds je Ziel; ein fester aufgeblähter Startpunkt je Ziel; nur K = 4 (bzw. 8) und drei Werte von β. Andere Bewertungen, etwa gelernte nach Fu und Mortazavi oder Tabu-Varianten, sind damit nicht ausgeschlossen. Der Ausschluss gilt nur für die billigen Maße aus §1.

## 4. Dateien

`erkundung/a10-a12/opus-flip-bewertung/`:

| Datei | Zweck |
|---|---|
| `fgb.c` | Kopie von `erkundung/flipgraph/flipgraph.c` plus bewertete Zugwahl (`-K`, `-B`, `-S`) und `--dump` |
| `startpunkte.py`, `start/` | Startpunkte (HK-Bausteine, `binaryTerms16`, aufgeblähte 52er/81er), alle mit `brent.py` geprüft |
| `treiber.py` | ein Versuch: Varianten × Seeds, 4 parallel, Logs und `meta.json` |
| `auswertung.py`, `tabellen.md` | Tabellen aus den Logs |
| `run.sh` | alle Schritte: `bau`, `kal`, `a`, `b`, `c`, `d` (ausgeführt), `d2` (nicht ausgeführt), `tab` |
| `logs/` | alle Läufe |
| `treffer/` | Schemata auf Zielhöhe, `pruefung.txt` |

## 5. Verbrauch

- Keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenzeit auf 4 Kernen, als Wanduhrzeit:
  - Kalibrierung etwa 17 min (m = 4 0,3 min, m = 5 zwei Blöcke 10 und 6 min);
  - Block a 2 min;
  - Block b 16 min;
  - Block c 16 min;
  - Block d 10 min.
- Kein Block länger als 30 min.
