Außerhalb der Stufen, ungeprüft, kein Status.

# T-2 und T-3: Schräge Geradenräume über GF(11)

## 0. Ergebnis

**gerechnet (Programm)** — T-2 vollständig: Q11 hat mit den elf vorgegebenen Termen tatsächlich rank G = 6, D = 15, σ_f = −2, x = 2 und s = 0. B1 gilt an sämtlichen farbigen Punkten. Keine Abweichung von Fables Erwartung.

**gerechnet (Programm)** — T-3 Stufe 1 teilweise: 2.989.789 geprüfte Belegungen (Auswertungen über drei Suchläufe; laufübergreifende Doppelzählung der geprüften Belegungen nicht ausgeschlossen), davon 2.988.731 mit 12 ≤ Σw ≤ 26. Insgesamt 37.928 verschiedene Überlebende, davon 3.601 ohne gemeinsame Koordinatenbasis. Unter diesen 3.601 liegen 1.520 bei Σw = 25 und 2.081 bei Σw = 26. Ein konkretes Beispiel mit Σw = 25 erfüllt zusätzlich die stärkere Bedingung, dass die lokalen Relationen tatsächlich den gesamten 13-dimensionalen Kern der Geradenabbildung erzeugen.

**gerechnet (Programm)** — T-3 Stufe 2 teilweise: 369 verschiedene Überlebende mit fest gewählter Geradenbasis und den ursprünglichen Netzfarben untersucht; 368 Suchen innerhalb dieser Einschränkung abgeschlossen. Dieselben ersten 27 zusätzlich mit frei wählbaren Farben an sämtlichen geometrischen Orten untersucht, davon sechs abgeschlossene Suchen. Keine vollständige B1-kompatible Dreifärbung gefunden, kein x = 0-Block. Eine zusätzliche diagnostische Färbung des expliziten Beispiels (ohne B1-Filter) wird separat bilanziert. Keine allgemeine Ausschlussaussage.

**offen** — Die vollständige Stufe 1 ist nicht abgeschlossen. Die interaktive Rechenumgebung gestattet nicht den angeforderten zweistündigen ununterbrochenen Lauf; die Zweistunden-Abbruchmarke wurde nicht erreicht. Die exakte Aufzählung ist mit gespeichertem ordinalen Fortsetzungspunkt reproduzierbar. Keine vollständige Stufe 2, kein Zertifikatsbau, kein Lean, kein Statuswechsel.

## 1. Quelle und Lesestand

**übernommen** — [Justus42/matmul-rank-n2m, main](https://github.com/Justus42/matmul-rank-n2m), fixierter Commit [`da598b0a8b875a56e39131a19e7ccf0e9de5ed05`](https://github.com/Justus42/matmul-rank-n2m/commit/da598b0a8b875a56e39131a19e7ccf0e9de5ed05). Main-HEAD separat durch Vergleich main mit main festgestellt; alle Dateien über diesen Commit gelesen. Pfade relativ zu `erkundung/steigung-fuenf/pappus/`:

- `claude/fable-jenseits-k.md`, insbesondere §§4–5, 7.
- `begleitchat-f40-f108-bau.py` (Netzkoordinaten, Schnittpunkte).
- `chatgpt-gegenlesung-fable-umleitung.md`, §1.3 (B1/B2, Sternrelationen).
- `chatgpt-f108-zertifikat.md`, §2 (direkte Quotienten-Rangrechnung, Definitionen von x, σ_f).

**übernommen** — Alle Rechnungen über GF(11). Das ist die explizite Körperwahl für T-2 und die hier gewählte Fortsetzung für T-3; keine Aussage über andere Körper. Die neun Netzgeraden und alle neun Klassenschnittpunkte aus dem Baucode; der Code prüft, dass alle 18 Orte verschieden sind und die angegebenen Inzidenzen exakt mit den geometrischen Inzidenzen übereinstimmen. Geradenordnung lexikographisch (i,k), i,k = 1,2,3. Keine Symmetriequotientierung der Raumbelegungen.

## 2. T-2: Q11

**gerechnet (Programm)** — `q11.py` baut die elf Terme aus §7 in der angegebenen Reihenfolge. Die drei Orte jedes Terms liegen auf der jeweils angegebenen Gerade. Farbige Punkte werden nach (Farbe, normierter projektiver Koordinate) gruppiert, nicht allein nach der geometrischen Koordinate.

| Größe | Erwartung | Rechnung |
|---|---:|---:|
| ℓ | 11 | 11 |
| rank G | 6 | 6 |
| D | 15 | 15 |
| rank N | – | 13 |
| e = D − rank N | 2 | 2 |
| dim W | – | 18 |
| dim U | – | 27 |
| σ_f = 2ℓ − 2D + 3e | −2 | −2 |
| x = 4ℓ − D − dim U | 2 | 2 |
| s | 0 | 0 |

**hergeleitet (Rechenweg)** — Für jeden Term normiere die drei projektiven Vertreter g,h,c so, dass g+h=c gilt (nichtnull Skalare auf den ersten beiden Vertretern). Im formalen Raum F mit Basis ρ_t,s_t werden die Eckzeilen s_t, −ρ_t, ρ_t−s_t eingesetzt. N besteht aus den je farbigem Punkt gewichteten Summen dieser Eckzeilen. W und U werden in K³⊗F modulo K³⊗N durch direkte modulare Rangrechnung bestimmt. G hat Spalten a_t⊗η_t. Die Sterne liefern einen getrennten B1-Test sowie den Schlupf s aus der Kerndimension der Summenabbildung ihrer lokalen Abhängigkeitsräume. Alle Rechnungen ganzzahlig modulo 11.

**gerechnet (Programm)** — Kein B1-Fehler. Q11 bestätigt damit den Unterschied zwischen lokaler geometrischer Stützung samt Rang und der zusätzlichen Nullbilanz/Nullschlupf-Bedingung. Es handelt sich nicht um einen Block mit x = σ_f = 0. `q11.json` enthält alle Terme und das lokale Profil.

## 3. T-3 Stufe 1: Raumkatalog und Filter

**gerechnet (Programm)** — Vollständiger Katalog aller durch 0/1-Vektoren aufgespannten Unterräume von GF(11)^4. Die 15 nichtnull binären Vektoren werden in allen Teilmengen der Größen 0 bis 4 betrachtet; RREF dedupliziert die Spannräume. Jede solche Spanne hat eine Basis aus der ursprünglichen binären Erzeugermenge, daher erfasst die Katalogbildung alle verlangten Räume.

| Dimension | Anzahl |
|---:|---:|
| 0 | 1 |
| 1 | 15 |
| 2 | 55 |
| 3 | 45 |
| 4 | 1 |
| Summe | 117 |

**hergeleitet (Prosa)** — Ein Raum wird zusätzlich durch seine Menge projektiver Richtungen repräsentiert (1.464 Richtungen im Gesamtraum). Schnitt = Bitmengenschnitt, Dimension aus der exakten Anzahl (11^d−1)/10. Für Summen und beliebige Mengen von Richtungen wird der lineare Spannraum durch modulare RREF ermittelt; insbesondere wird die Kardinalität einer beliebigen Vereinigungsmenge nicht als Dimension missdeutet.

**hergeleitet (Filter)** — Bei Belegung z = (W₁,…,W₉), w = Σ dim W_j, prüfen wir:

1. 12 ≤ w ≤ 26. Die untere Schranke ist wegen des geforderten vollen G-Rangs notwendig.
2. I = Σ_y dim(W_a∩W_b∩W_c) ≥ w−12, summiert über die neun dreifachen Netzorte. An den neun Zweifachorten gibt es keine Normalenrelation.
3. Ungleichung P: 2Σ_{a<b} dim(W_a∩W_b) ≥ 6w−36.
4. Stützung: K_{a,y} ist am Zweifachort der paarweise Schnitt, am Dreifachort die Summe der beiden paarweisen Schnitte. Je Gerade zunächst Σ_y dim K_{a,y} ≥ 3 dim W_a. Zusätzlich der stärkere Basisfilter: Die Vereinigung aller Dreifachschnitte K_{a,y₁}∩K_{a,y₂}∩K_{a,y₃} über drei verschiedene der fünf Orte muss W_a aufspannen. Denn die Gewichte einer stützenden Basis müssen jeweils an wenigstens drei verschiedenen Orten gestützt werden. Dieser Basisfilter erfasst die exakte Stützungsforderung ohne Farben; er fordert nicht, dass die später gewählten Termgewichte binär sind.
5. Voller Rang der aus den Geradenbasen gebildeten Spalten a⊗η_a, genau 12.

**offen** — Die Stufe-1-Summenbedingung in Punkt 2 allein impliziert nicht die tatsächliche Erzeugung des gesamten Relationsraums. Der Test am konkreten Beispiel unten prüft diese stärkere Bedingung separat; sie wurde nicht zusätzlich für alle Überlebenden verlangt.

### 3.1 Umfang der Läufe

**gerechnet (Programm)** — Die exakte Anzahl aller budgetzulässigen geordneten Raumbelegungen ist 4.105.159.247.072.721.205 (Koeffizientensumme der Grade 12 bis 26 in (1+15t+55t²+45t³+t⁴)^9). Eine vollständige rohe Enumeration ist daher auch mit zwei Stunden nicht realistisch. Es wurde zusätzlich zur gezielten Suche ein exakter, fortsetzbarer lexikographischer Anfangsabschnitt berechnet.

| Filter passiert | `t3.py` | `neighbors.py` | `exhaustive.py` |
|---|---:|---:|---:|
| Geprüft | 1.281.574 | 713.679 | 994.536 |
| Budget | 1.280.516 | 713.679 | 994.536 |
| Summe i_y | 6.881 | 76.409 | 8.595 |
| P | 6.017 | 74.905 | 8.595 |
| Stützung, Dimensionen | 5.993 | 57.279 | 8.595 |
| Stützung, Basis | 5.985 | 23.348 | 8.595 |
| Voller Rang | 5.985 | 23.348 | 8.595 |
| Laufzeit (Suchschleife) | 12,00 s | 12,00 s | 8,00 s |

**gerechnet (Programm)** — `t3.py`: alle 512 Null/Vollraum-Belegungen, anschließend die Kombinationen mit Wiederholung von vier der 18 Koordinaten-Dreiecksträger (5.967 neue Belegungen nach Deduplikation mit der ersten Schicht), danach 1.275.095 verschiedene Zufallsbelegungen aus dem vollständigen Raumkatalog (Seed 42, interne Deduplikation). Alle 5.985 Überlebenden stammen aus den ersten beiden Schichten, jeweils w = 24. Keine Zufallsbelegung überlebte.

**gerechnet (Programm)** — `neighbors.py`: Ein-Raum-Austausch in den überlebenden Belegungen des ersten Laufs, Seed 43 für die Reihenfolge der Ausgangsbelegungen; 691 Ausgangsbelegungen vollständig abgearbeitet, ggf. weitere teilweise. Jede geprüfte neue Belegung innerhalb des Laufs nur einmal; die Ausgangsüberlebenden werden nicht erneut gezählt. 23.348 Überlebende. Der Austausch umfasst sämtliche Raumkatalogelemente, sofern das Budget hält.

**gerechnet (Programm)** — `exhaustive.py`: exakte lexikographische Enumeration (Reihenfolge der Raum-IDs absteigend nach Dimension, dann ID aufsteigend) innerhalb des Budgets, ohne Zufall, ohne Symmetrieannahme. Ordinalbereich [0,994536) der budgetzulässigen Belegungen vollständig geprüft. Fortsetzung mit `--start 994536`; Teilintervalle können separat gerechnet werden. 8.595 Überlebende. Die drei Dateien mit Überlebenden sind paarweise disjunkt; die geprüften, nicht überlebenden Belegungen können zwischen den Läufen überlappen. Daher ist die angegebene Gesamtzahl der Auswertungen keine globale Anzahl verschiedener Belegungen. Die Überlebendenzahl ist dagegen global dedupliziert.

### 3.2 Gemeinsame Koordinatenbasis (nachträgliche Klassifikation)

**hergeleitet (Prosa)** — Für jede projektive Richtung v ist ihr Gewicht h(v) die Zahl der Geradenräume, die v enthalten. Eine gemeinsame Koordinatenbasis existiert genau dann, wenn eine Basis von E Gesamtgewicht w erreicht: Pro W_j kann eine Basis höchstens dim W_j ihrer Vektoren in W_j haben; Gleichheit in der Summe erzwingt Gleichheit in allen neun Räumen. Mit dem Greedy-Verfahren für das lineare Matroid ist das maximal erreichbare Basisgewicht gleich Σ_{k=1}^9 rank{v:h(v)≥k}. Die Schwellenmengen werden durch Bitmengenoperationen aufgebaut; die Ränge sind modular exakt. Das testet gemeinsame Koordinatisierbarkeit in beliebiger Basis und nicht nur in der ursprünglichen Standardbasis.

**gerechnet (Programm)** — Alle Überlebenden der ersten beiden Schichten des ersten Laufs sind konstruktionsgemäß koordinatenweise. Die 23.348 Nachbarschaftsüberlebenden und die 8.595 Überlebenden des exakten Intervalls wurden vollständig durch den obigen Test klassifiziert.

| w | gemeinsame Koordinatenbasis | keine gemeinsame Koordinatenbasis |
|---:|---:|---:|
| 24 | 7.880 | 0 |
| 25 | 11.265 | 1.520 |
| 26 | 15.182 | 2.081 |
| Summe | 34.327 | 3.601 |

**offen** — Kein Überlebender mit w < 24 in diesen Läufen. Das schließt solche Belegungen nicht aus. Insbesondere stellt die Zahl 3.601 keine vollständige Klassifikation des Raumproblems dar. Die gefundenen nichtkoordinatenweisen Belegungen haben w > 6e; sie sind keine Verletzung von 6e.

## 4. Konkreter nicht gemeinsam koordinatisierbarer Überlebender mit w = 25

**gerechnet (Programm)** — Raum-IDs `[74,73,74,102,72,72,17,17,72]` in der nullbasierten Katalogliste in `t3-stage1.json`, Geraden L11,L12,L13,L21,L22,L23,L31,L32,L33. In der Standardbasis e₁,…,e₄:

| Gerade | Basis |
|---|---|
| L11 | e₁,e₂,e₃ |
| L12 | e₁,e₂,e₄ |
| L13 | e₁,e₂,e₃ |
| L21 | e₁−e₄,e₂,e₃+e₄ |
| L22 | e₁,e₃,e₄ |
| L23 | e₁,e₃,e₄ |
| L31 | e₂,e₄ |
| L32 | e₂,e₄ |
| L33 | e₁,e₃,e₄ |

**hergeleitet (Prosa)** — Der schräge Raum L21 wird auch von den drei binären Vektoren e₁+e₃, e₂, e₃+e₄ erzeugt. Damit erfüllt er die Katalogvorgabe. Für U = W_L11, V = W_L21, Z = W_L31 gilt dim(U∩(V+Z)) = 3, aber dim((U∩V)+(U∩Z)) = 2; der rechte Raum wird von e₁+e₃ und e₂ erzeugt. Koordinatenräume bezüglich derselben Basis erfüllen die Distributivitätsgleichung. Die Ungleichheit gibt somit einen kurzen, unabhängig vom Matroid-Greedy-Test überprüfbaren Ausschluss einer gemeinsamen Basis.

**gerechnet (Programm)** — Dimensionsvektor (3,3,3,3,3,3,2,2,3), rank G = 12. Dreifachschnittdimensionen an A1,A2,A3,B1,B2,B3,C1,C2,C3: (2,2,1,2,1,1,1,1,2), Summe 13 = w−12. P: 128 ≥ 114. Stützungsbasis auf jeder Gerade vorhanden, explizit in `example.json`. Maximales Basisgewicht 24 < 25.

**gerechnet (Programm)** — Zusätzliche Erzeugungsprüfung: Für jeden der neun Netzorte wird die eindeutige (bis auf Skalierung) Normalenrelation κ₁η₁+κ₂η₂+κ₃η₃=0 bestimmt. Für jeden Basisvektor v des Dreifachschnitts werden die drei Komponenten κ₁v, κ₂v, κ₃v in den direkten Summenraum der neun Geraden eingebettet. Diese 13 Zeilen haben Rang 13 in GF(11)^36. Also spannen die geometrischen lokalen Relationen den gesamten Kern der Geradenabbildung (w−12=13). Das ist keine Aussage über die Realisierung dieser Relationen an farbigen Punkten.

## 5. T-3 Stufe 2: Term- und Farbensuche

**hergeleitet (Suchverfahren)** — Nur Überlebende aus Stufe 1 werden untersucht. Für jeden wird zunächst eine feste, deterministisch gewählte stützende Geradenbasis gesetzt (binäre projektive Richtungen bevorzugt, danach lexikographisch). Eine Gerade der Dimension d erhält genau d Terme; lineare Abhängigkeiten zusätzlicher Terme auf einer Gerade werden hier nicht durchsucht. Je geometrischem Ort werden alle Teilmengen der inzidenten Termbasen aufgezählt. Am Zweifachort ist B1 genau die Gleichheit der beiden lokalen Gewichtsspannräume. Am Dreifachort wird der Rang der Tensor-Spalten gegen zweimal den lokalen Gewichtsrang geprüft. Das liefert die lokalen B1-kompatiblen Teilmengen.

**hergeleitet (Suchverfahren)** — Für jede Farbe muss jeder Term genau einmal vorkommen. Eine Farbe darf pro Ort höchstens eine lokale Teilmenge wählen, verschiedene Farben dürfen denselben Ort verwenden, aber nicht mit demselben Term (drei verschiedene Orte pro Term). Das wird als exakte Überdeckungsaufgabe über Bitmasken gerechnet. Variante `stage2.py` fixiert die neun Netzfarben gemäß Baucode; Variante `stage2free.py` erlaubt jede Farbe an jedem der 18 geometrischen Orte. Für jede vollständige B1-kompatible Belegung würde `q11.compute` D, rank N, dim W, dim U, σ_f und x direkt bestimmen. Stop bei x = σ_f = 0. Die lokale Vorprüfung und beide Suchen arbeiten exakt, nicht mit numerischen Toleranzen.

| Größe | feste Netzfarben | freie Farben |
|---|---:|---:|
| Geradenbelegungen mit je einer gewählten Basis | 369 | 27 |
| davon vollständige Suche für diese Basis und Farbklasse | 368 | 6 |
| Suchknoten | 371.155 | 328.782 |
| vollständige Überdeckungen der ersten Farbe | 269 | 17.338 |
| Überdeckungen der ersten zwei Farben zusammen | 0 | 0 |
| vollständige B1-kompatible Dreifärbungen | 0 | 0 |
| x = σ_f = 0 | 0 | 0 |

**gerechnet (Programm)** — Die freien Farben betreffen dieselben ersten 27 Belegungen des festen Laufs (deterministische Reihenfolge mit Seed 44). Alle untersuchten Fälle sind echte nicht gemeinsam koordinatisierbare Belegungen aus der Nachbarschaftssuche. Die Fall- und Zeitgrenzen beenden die Suche vor den übrigen Überlebenden. Die erste Suche benötigt einschließlich Klassifikation ca. 24,08 s, die zweite ca. 16,00 s. Kein vollständiger B1-kompatibler Aufbau wurde gefunden, deshalb wurde im regulären Suchzweig kein x berechnet.

**offen** — Die negative Farbensuche gilt nur für die tatsächlich gewählten Geradenbasen und bei den abgeschlossenen Fällen nur für die angegebene Farbklasse. Andere Basen, zusätzliche abhängige Terme (bis zum Kostenbudget 26), andere Körper oder andere Geometrien wurden nicht durchsucht. Keine Ausschlussfolgerung für die 3.601 schrägen Stufe-1-Überlebenden insgesamt.

**gerechnet (Programm, Diagnose außerhalb B1)** — Für das konkrete Beispiel aus §4 wurde zusätzlich aus seiner stützenden Basis je Term eine willkürliche vollständige Färbung der ersten drei geometrisch gestützten Orte gesetzt (in der gespeicherten Ortsreihenfolge). Ergebnis: ℓ = 25, rank G = 12, D = 46, rank N = 41, e_actual = 5, dim W = 21, dim U = 27, σ_f (mit e_actual) = -27, x = 27. B1 scheitert an 18 farbigen Punkten. Dieser Wert ist ausdrücklich kein zulässiger Blocktest; er dokumentiert nur die direkte Rangrechnung an einer tatsächlichen Termfärbung. `example.json` enthält die Terme und alle lokalen Profile.

## 6. Reproduktion, Lieferdateien und Abbruch

**gerechnet (Programm)** — Python ≥3.8 mit NumPy; keine Netzverbindung für die Reproduktion nötig. Im entpackten ZIP-Verzeichnis:

```sh
python q11.py
python t3.py --seconds 12 --seed 42
python neighbors.py --seconds 12
python exhaustive.py --seconds 8
python stage2.py --seconds 24 --classify-seconds 5 --per-case 1.5
python stage2free.py --seconds 16 --classify-seconds 4 --per-case 0.6
python classify_exhaustive.py
python example.py
# exakte Enumeration fortsetzen, separates Ergebnisfile:
python exhaustive.py --start 994536 --seconds 7200 --out exhaustive-next.json
```

**übernommen (Implementierungsgrenze)** — Zeitgesteuerte Suchläufe können auf anderer Hardware andere geprüfte Mengen liefern. Die ausgelieferten JSON-Dateien enthalten die tatsächlich ausgewerteten Überlebenden und die exakten Zähler; die exakte Enumerationsreihenfolge ist unabhängig von der Hardware. Der Startordinal des Folgeintervalls muss jeweils aus `next_index` des vorigen Intervalls übernommen werden. `classified.json` und `classified-exhaustive.json` klassifizieren die entsprechenden Überlebenden; Raum-IDs beziehen sich stets auf `t3-stage1.json`. Für die gezielte Suche und Nachbarschaft sind Seeds gespeichert. Die Zähler beziehen sich auf die Suchschleifen, nicht auf den gesamten Chat.

**offen** — Abbruch vor dem vereinbarten Maximalzeitpunkt aufgrund des interaktiven Rechenrahmens; die zweistündige Grenze wurde nicht ausgeschöpft. Eine exakte Fortsetzung ist im ZIP enthalten, aber eine rohe vollständige Aufzählung sämtlicher 4,1·10^18 Belegungen wäre praktisch nicht durchführbar. Die wichtigste weiterverwendbare positive Information ist der explizite schräge 25er-Raum mit vollem lokalen Relationsrang. Die Farben bleiben das Hindernis. Kein Zertifikatsbau, kein Lean, keine Änderung am Repository, kein Push, kein PR.
