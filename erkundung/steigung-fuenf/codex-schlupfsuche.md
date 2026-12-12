Außerhalb der Stufen, ungeprüft, kein Status.

# Schlupfverbrauch bei ergänzbaren Drei-Punkte-Kernen

**gerechnet (Programm)** — Über F₃ und F₄ liefert derselbe Bauplan einen Kern mit ℓ = 16, m′ = 15, ε = 2 und σ = 0. Die Ergänzung hat **r = 74 bei m = 15**, also r − 5m = −1. Alle 8 100 Brent-Gleichungen stimmen je Körper. Der größte im Lauf beobachtete Wert von ε − σ ist **8** bei vier Kopien dieses Kerns. Kleinere Treffer und das Maximum bei vorgegebenem ℓ bleiben **offen**.

## Stapeln und Verbinden · gerechnet (Programm)

Die Zahlen gelten jeweils für beide Körper. Ausgangspunkt ist `C7-1`, der zweite HIT des jeweiligen Körpers aus [codex-epsilon.md](codex-epsilon.md), also Pappus ohne die letzte Gerade. Die Zeilenkoordinaten zweier Kopien stehen zunächst in getrennten Blöcken. Alle Terme haben A = [g h] und B mit Zeilen ρ, σₜ. Die inneren Punkte sind e₁, e₂ und e₁ + e₂.

| Schritt | ℓ | m′ | dim W | ε | σ | ε − σ | r | r − 5m | Brent je Körper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ausgangskern | 8 | 8 | 15 | 1 | 1 | 0 | – | – | – |
| Zwei Kopien | 16 | 16 | 30 | 2 | 2 | 0 | – | – | – |
| Daraus mit Zeilenrelation (`compact`) | 16 | 15 | 29 | 2 | 0 | 2 | 74 | −1 | 8 100 |
| Alternativ mit Zusatzterm (`linked`) | 17 | 16 | 31 | 2 | 0 | 2 | 79 | −1 | 9 216 |
| Mit gedrehter zweiter Kopie und Zusatzterm | 17 | 16 | 31 | 2 | 0 | 2 | 79 | −1 | 9 216 |
| Vier Ausgangskopien | 32 | 32 | 60 | 4 | 4 | 0 | – | – | – |
| Daraus mit Zusatzterm (`four+`) | 33 | 32 | 63 | 2 | 0 | 2 | 159 | −1 | 36 864 |
| 2 × compact | 32 | 30 | 58 | 4 | 0 | 4 | 148 | −2 | 32 400 |
| 3 × compact | 48 | 45 | 87 | 6 | 0 | 6 | 222 | −3 | 72 900 |
| 4 × compact | 64 | 60 | 116 | 8 | 0 | 8 | 296 | −4 | 129 600 |

**Zeilenrelation.** Bei einbasierter Zählung hat der Raum der y mit e₃ ⊗ y ∈ P₁ im Ausgangskern die Basis e₂, e₄. In der Summe beider Kopien setzt das Programm e₂ der ersten plus e₄ der zweiten Kopie gleich null. Konkret multipliziert es alle rechten Zeilen mit einer 16×15-Matrix, deren Spalten eine Basis des Nullraums der Zeile e₂ + e₁₂ bilden. Dabei fällt nur der erste Farbrang. Die Dimensionen von P₁, P₂, P₃ und Q sind 9, 10, 10 und 16, der Gesamtrang beträgt 45.

**Verbindungsterme.** Bei zwei Kopien findet die Suche g = e₃, h = e₂, ρ = −e₁₄ und σₜ = e₂. Die ersten beiden Ecken liegen in ihren alten Farbräumen. Die vier Ränge sind danach 10, 10, 11 und 17 bei Gesamtrang 48. Der Schritt hat (a,b) = (2,2). Für die gedrehte Variante wirkt auf die linken Spalten der zweiten Kopie (x,y,z) ↦ (x,x+y,z). Bei vier Kopien wählt das Programm g = e₁, h = e₂. Es löst für ρ und σₜ so, dass die vier Produkte der beiden linken und rechten Vektoren auf einer Basis des Annihilators von W + Q die Einheitsmatrix liefern. Der Schritt hat (a,b) = (2,0).

## Anbau an einzelne C7-Treffer · gerechnet (Programm)

Nummerierung ab null je Körper in der Reihenfolge der HIT-Blöcke. Der Anbau bleibt in R und hat daher a = 2. Die Tabelle gibt (ℓ, m′, dim W, ε, σ) an.

| Körper | C7 | Start | nach Anbau | bestes ε − σ |
|---|---|---|---|---:|
| F₃ und F₄ | 0 | (9,10,18,1,3) | (10,10,19,1,1) | 0 |
| F₃ und F₄ | 1 | (8,8,15,1,1) | kein Anbau | 0 |
| F₃ | 2, 4 | (8,8,15,1,1) | kein Anbau | 0 |
| F₃ | 3 | (9,10,18,1,3) | (10,10,19,1,1) | 0 |
| F₃ | 5 | (9,9,17,1,1) | kein Anbau | 0 |

Für jedes linke C7-Tripel testet das Programm Vorgaben von mindestens zwei schon enthaltenen Ecken, bei σ = 1 alle drei. Es bestimmt je Farbe die zulässigen rechten Vektoren durch lineare Gleichungen und koppelt sie durch σₜ + (−ρ) + (ρ−σₜ) = 0. Es verwirft ganze Lösungsräume mit verschwindendem Bild modulo W + Q (`zero_spaces`). Sonst durchläuft es die Koeffizienten bis auf gemeinsamen Faktor und verlangt für die übrigen Ecken und g ⊗ ρ vollen Rang im Quotienten (`rank_fail` bei Ausfall). Nach dem ersten zulässigen Anbau beginnt der nächste Schritt. Es gibt keine Verzweigung über alternative Anbauten. Für jeden ausgegebenen Kern rechnet das Programm die Direktheit nochmals am Gesamtrang nach.

## Freie Suche · gerechnet (Programm)

Je Körper und ℓ von 1 bis 14 gab es 2 000 Ziehungen mit Startwert 10700·q + ℓ, ohne Entfernen von Wiederholungen. Bei ℓ ≤ 2 sind die Matrizen zufällig. Ab ℓ = 3 verwendet jede fünfte Ziehung ein Polygon mit je einer geteilten farbigen Ecke an jedem Knoten. Die übrigen Ziehungen wachsen an einem belegten farbigen Punkt, bevorzugt mit bislang nur einem Vorkommen. Wie in C7 werden rechts Summen je Farbe und Punkt annulliert, teils zusätzlich mit zufälligen Termgewichten. Ein Teil der Ziehungen erhält einen weiteren zufälligen Quotienten mit höchstens ℓ − 1 Koordinaten.

| Körper | bestes ε − σ bei ℓ = 1, 2 | bei jedem ℓ = 3 bis 14 | direkt gesamt | davon ε > σ |
|---|---:|---:|---:|---:|
| F₃ | −2 | 0 | 2 095 | 0 |
| F₄ | −2 | 0 | 2 693 | 0 |

Die letzten vier Spalten der Rohausgabe zählen nur nicht entartete Kandidaten mit ℓ > m′. Über F₃ scheiterten 2 193 bereits an Σ dim Pᵢ + ℓ > 3m′, drei weitere an der Direktheit der Farben und 67 an der Unabhängigkeit von Q modulo W. Über F₄ waren es 1 302, null und 21. Die Prüfungen erfolgen in dieser Reihenfolge. `flat` umfasst fehlende Rahmen und Rangverlust eines Faktors. Die Direktheit ist hier das Kriterium für Ergänzbarkeit aus Fable §4. Welche Werte außerhalb der Stichprobe erreichbar sind, bleibt **offen**.

## Ergänzung und Nachrechnung · gerechnet (Programm)

Das Programm setzt m = m′ und übernimmt die C5-Zerlegung aus [codex-epsilon.py](codex-epsilon.py). Es ergänzt die qₜ = gₜ ⊗ ρₜ erst durch unabhängige Ecken je Farbe, dann durch Matrixeinheiten zu einer Basis. Die dualen Vektoren zu den qₜ liefern die Ausgabekoeffizienten der Kernterme. Für jeden weiteren Basisvektor entstehen zwei Rang-eins-Terme mit den Korrekturen aus C5. Beide Rangsummen werden auf 6m kontrolliert.

Für jedes positive Ergebnis vergleicht das Programm sämtliche Einträge von Σₜ Aₜᵢⱼ Bₜₖₗ Cₜᵤᵥ mit δᵢᵤ δⱼₖ δₗᵥ. Über F₃ verwendet es ganzzahlige Kontraktion modulo drei, über F₄ Polynommultiplikation modulo X² + X + 1. Für m ≤ 16 folgt ein zweiter Test aller Matrixeinheitenpaare mit skalarer Arithmetik, bei F₄ über die zyklische multiplikative Gruppe.

Basis `00eb1d0`, Python 3.12.14, NumPy 2.3.5. Im Verzeichnis dieser Datei lief `timeout 1700 python3 -B codex-schlupfsuche.py` in rund 36 Sekunden. Mit `--dump` statt der freien Suche erscheinen zusätzlich alle vollständigen Verfahren, je Term A, B, C zeilenweise abgeflacht, je Eintrag eine Ziffer. In F₄ stehen 2 und 3 für X und X + 1. Das Programm lädt nur die Klasse Field aus dem C7-Code und die HIT-Daten aus dem zugehörigen Bericht.

**Lesehinweis.** Vor Kenntnis der eingeschränkten Leseliste wurden gemäß der allgemeinen Regel in CLAUDE.md Auszüge aus PROTOKOLL.md, das Ende von LOG.md und Dateinamen aus versuche/ eingeblendet. STATUS.md lief mit LOG.md durch die Ausgabeauswahl. Danach galt die Leseliste des Auftrags.

## Unveränderte Rohausgabe des Standardlaufs

```text
case F ell m W eps sig difference
C7-0 3 9 10 18 1 3 -2
attach add {'rank_fail': 1}
C7-0+ 3 10 10 19 1 1 0
attach stop {'zero_spaces': 12}
C7-1 3 8 8 15 1 1 0
attach stop {'zero_spaces': 9}
C7-2 3 8 8 15 1 1 0
attach stop {'zero_spaces': 9}
C7-3 3 9 10 18 1 3 -2
attach add {'zero_spaces': 3, 'rank_fail': 513}
C7-3+ 3 10 10 19 1 1 0
attach stop {'zero_spaces': 12}
C7-4 3 8 8 15 1 1 0
attach stop {'zero_spaces': 9}
C7-5 3 9 9 17 1 1 0
attach stop {'zero_spaces': 12}
pair 3 16 16 30 2 2 0
linked 3 17 16 31 2 0 2
Brent F r m r-5m equations errors 3 79 16 -1 9216 0
turned 3 16 16 30 2 2 0
turned+ 3 17 16 31 2 0 2
Brent F r m r-5m equations errors 3 79 16 -1 9216 0
four 3 32 32 60 4 4 0
four+ 3 33 32 63 2 0 2
Brent F r m r-5m equations errors 3 159 32 -1 36864 0
compact 3 16 15 29 2 0 2
Brent F r m r-5m equations errors 3 74 15 -1 8100 0
compact*2 3 32 30 58 4 0 4
Brent F r m r-5m equations errors 3 148 30 -2 32400 0
compact*3 3 48 45 87 6 0 6
Brent F r m r-5m equations errors 3 222 45 -3 72900 0
compact*4 3 64 60 116 8 0 8
Brent F r m r-5m equations errors 3 296 60 -4 129600 0
free F ell flat space colors Q direct best target(space colors Q direct)
3 1 966 0 0 0 1034 -2 0 0 0 0
3 2 919 71 60 937 13 -2 0 0 0 0
3 3 1479 12 35 138 336 0 12 0 37 0
3 4 1384 88 2 411 115 0 88 0 3 0
3 5 1388 81 0 388 143 0 81 0 4 0
3 6 1315 141 1 453 90 0 141 1 3 0
3 7 1260 165 6 487 82 0 165 0 6 0
3 8 1199 185 9 530 77 0 185 1 1 0
3 9 1159 224 10 556 51 0 224 0 4 0
3 10 1128 244 16 566 46 0 244 1 1 0
3 11 1093 257 12 610 28 0 257 0 2 0
3 12 1088 252 11 617 32 0 252 0 4 0
3 13 1082 264 10 627 17 0 264 0 2 0
3 14 1132 280 9 548 31 0 280 0 0 0
case F ell m W eps sig difference
C7-0 4 9 10 18 1 3 -2
attach add {'rank_fail': 1}
C7-0+ 4 10 10 19 1 1 0
attach stop {'zero_spaces': 11}
C7-1 4 8 8 15 1 1 0
attach stop {'zero_spaces': 9}
pair 4 16 16 30 2 2 0
linked 4 17 16 31 2 0 2
Brent F r m r-5m equations errors 4 79 16 -1 9216 0
turned 4 16 16 30 2 2 0
turned+ 4 17 16 31 2 0 2
Brent F r m r-5m equations errors 4 79 16 -1 9216 0
four 4 32 32 60 4 4 0
four+ 4 33 32 63 2 0 2
Brent F r m r-5m equations errors 4 159 32 -1 36864 0
compact 4 16 15 29 2 0 2
Brent F r m r-5m equations errors 4 74 15 -1 8100 0
compact*2 4 32 30 58 4 0 4
Brent F r m r-5m equations errors 4 148 30 -2 32400 0
compact*3 4 48 45 87 6 0 6
Brent F r m r-5m equations errors 4 222 45 -3 72900 0
compact*4 4 64 60 116 8 0 8
Brent F r m r-5m equations errors 4 296 60 -4 129600 0
free F ell flat space colors Q direct best target(space colors Q direct)
4 1 681 0 0 0 1319 -2 0 0 0 0
4 2 550 70 75 1300 5 -2 0 0 0 0
4 3 1568 6 24 70 332 0 6 0 14 0
4 4 1542 27 4 239 188 0 27 0 0 0
4 5 1522 42 0 251 185 0 42 0 1 0
4 6 1487 67 0 314 132 0 67 0 0 0
4 7 1457 75 2 352 114 0 75 0 1 0
4 8 1417 110 6 380 87 0 110 0 0 0
4 9 1393 122 3 404 78 0 122 0 2 0
4 10 1358 142 7 432 61 0 142 0 1 0
4 11 1323 157 6 448 66 0 157 0 0 0
4 12 1280 182 6 480 52 0 182 0 2 0
4 13 1265 174 6 512 43 0 174 0 0 0
4 14 1231 198 2 538 31 0 198 0 0 0
```
