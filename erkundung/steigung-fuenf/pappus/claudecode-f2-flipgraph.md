Außerhalb der Stufen, ungeprüft, kein Status.

# Flip-Graph-Suche über GF(2) für ⟨3,2,m⟩

Auftrag: über GF(2) ein bilineares Verfahren für ⟨3,2,m⟩ mit r Produkten und 16r < 79m finden. Ziele waren m = 31/153, 32/157, 33/162 und nebenbei m = 13/64, 14/69, 15/74.

**Ergebnis (gerechnet):** Kein Treffer. Keine JSON-Datei, also auch keine SHA-256-Summe und keine Ausgabe von `begleitchat-pruefung-json.py`. Jeder Lauf endete bei der Länge seines Startpunkts. Das gilt auch für die direkten Verfahren mit 79, 84 und 89 Produkten (m = 16, 17, 18) und für die Kalibrierung von 80 auf 79 bei m = 16. Fünf der acht erlaubten Rechenblöcke sind verbraucht. Die restlichen drei habe ich nicht genutzt, weil alle Läufe dasselbe Bild zeigten (Abschnitt 5).

Keine Anfragen an Fremdmodelle, keine Subagenten.

## 1. Lesestand

(gerechnet) Gelesen habe ich `CLAUDE.md` und die Dateien aus dem Auftrag: `versuche/` im Überblick, die drei GF(2)-JSON-Dateien, `antigravity-fano-sat-f2-l14.md` und `begleitchat-pruefung-json.py`. Zu ⟨3,2,m⟩ mit m ≥ 13 über GF(2) gibt es in `versuche/` keinen Flip-Graph-Versuch. Die vorhandenen Flip-Graph-Versuche betreffen ⟨4,2,4⟩ (`s2-blind-r1`, `r10`, `r11`, `r12`, `s2-spurB-r1`) und ⟨3,2,7⟩ (`s4-blind-r1`, `r3`, `r4`, `s4-spurB-r4`, `s4-unabhaengig-r6`). Dort fand die Suche jeweils nur die bekannte Länge. Code aus diesen Versuchen habe ich nicht übernommen, alles ist neu geschrieben.

Die Dateien `3x2x13/14/15-…-f2t.json` liegen über F₂[t, 1/(t(t+1))]. Für t ∈ GF(2) sind sie nicht definiert und taugen daher nicht als GF(2)-Startpunkte.

## 2. Werkzeug

(gerechnet) Der Quellcode liegt in `f2-flipgraph/` (C und Python, eigener Code):

- `fg.c` ist eine Zufallswanderung im Flip-Graphen nach der Idee von Kauers und Moosbauer, mit Plus-Übergängen nach Arai u. a.
  - Terme sind Bitvektoren mit 6, 2m und 3m Bit (128-Bit-Wörter, also m ≤ 42). Die Konvention ist die der Repo-JSON: Bit i·2+j für u, j·m+l für v, i·m+l für w.
  - Flip: (x, y, z) + (x, y′, z′) → (x, y+y′, z) + (x, y′, z+z′), für alle drei Stellen.
  - Reduktion: Nach jedem Flip prüft das Programm in jeder Gruppe mit gleichem Faktor, ob die Faktoren einer anderen Stelle linear abhängig sind (Gauß-Elimination). Wenn ja, fällt ein Term weg. Das schließt das Zusammenlegen zweier Terme mit zwei gleichen Faktoren und das Streichen von Nulltermen ein.
  - Plus-Übergang: nach `plateau` Flips ohne Reduktion, (x,y,z)+(x′,y′,z′) → (x+x′,y,z) + (x′,y+y′,z) + (x′,y′,z+z′). Liegt die Länge bei Bestwert + `slack`, kehrt das Programm zum besten Verfahren zurück.
  - Jeder neue Bestwert wird vollständig gegen den Tensor geprüft (alle 6·2m·3m Koeffizienten), die Eingabe ebenso.
  - Plateaugröße: Bei Länge = Bestwert wird alle 1000 Flips ein reihenfolgeunabhängiger Hash des Verfahrens in eine Menge eingetragen. Die Zahl der verschiedenen Hashes ist eine untere Schranke für die Zahl der besuchten Verfahren auf dem Plateau, ohne Symmetriereduktion.
- `fgsym.c` ist dieselbe Wanderung, aber mit Invarianz unter einer Permutation g von Zeilen, Innenindex und Spalten. Flips und Plus-Übergänge wirken auf ganze Bahnen. Eine Reduktion wird nur angenommen, wenn das Ergebnis g-invariant bleibt.
- `tools.py` macht die Umwandlung JSON ↔ Text und erzeugt das Standardverfahren, direkte Summen entlang der Spalten von B und das Verkleben zweier Verfahren entlang einer gemeinsamen Spalte (mit 6 Ausgleichstermen).
- Aufruf: `gcc -O3 -march=native -o fg fg.c`, dann `./fg m start.txt out.txt ziel samen sekunden plateau slack`.

Kontrolle (gerechnet): Vom Standardverfahren aus erreicht `fg` in unter 10 s die Längen 15, 20 und 25 für m = 3, 4, 5, also die Hopcroft–Kerr-Werte. Diese Verfahren sind die HK-Bausteine für die Startpunkte unten (HK13 = 4+4+5, HK14 = 4+5+5, HK15 = 5+5+5, HK16 = 4·4).

## 3. Startpunkte

(gerechnet) Jeder Startpunkt wurde vor dem Lauf gegen den Tensor geprüft.

| Name | m | Länge | Aufbau |
|---|---|---|---|
| hk13, hk14, hk15 | 13, 14, 15 | 65, 70, 75 | direkte Summe der Flip-Graph-Verfahren 15/20/25 |
| hk16 | 16 | 80 | 4 × (m=4, 20) |
| g16, g17, g18 | 16, 17, 18 | 79, 84, 89 | die Repo-Dateien `3x2x16-r79-gf2.json`, `3x2x17-r84-gf2.json`, `3x2x18-r89-gf2.json` |
| s31a, s31b, s31c | 31 | 154 | 79⊕hk15, 84⊕hk14, 89⊕hk13 |
| s32 | 32 | 158 | 79⊕79 |
| s33a, s33b | 33 | 163, 164 | 79⊕84 bzw. 89⊕hk15 (s33b nicht gelaufen) |
| gl_a_b | 31 | 164 (nach Anfangsreduktion 162–164) | zwei 79er verklebt: Spalte a der ersten und Spalte b der zweiten Kopie werden zur gemeinsamen Spalte |

## 4. Läufe

(gerechnet) Rechner: 4 Kerne. Jeder Lauf dauerte 1500 s, außer in Block 3a. Die Zeiten sind in UTC.

**Block 1 (06:45–07:11), plateau 10⁶, slack 2**

| Start | Ziel | erreicht | Flips | Plus | Reduktionen | Ankünfte auf Bestwert | Plateau (Hashes) |
|---|---|---|---|---|---|---|---|
| hk16 (80) | 79 | 80 | 1,58·10⁹ | 1476 | 1287 | 661 | 757 071 |
| hk13 (65) | 64 | 65 | 2,15·10⁹ | 2055 | 1909 | 1086 | 1 158 270 |
| s32 (158) | 157 | 158 | 0,97·10⁹ | 848 | 647 | 314 | 415 000 |
| s31a (154) | 153 | 154 | 0,98·10⁹ | 864 | 666 | 373 | 472 000 |

**Block 2 (07:11–07:36), plateau 10⁵, slack 3**

| Start | Ziel | erreicht | Flips | Plus | Reduktionen | Ankünfte | Plateau |
|---|---|---|---|---|---|---|---|
| g16 (79) | 78 | 79 | 1,94·10⁹ | 18 294 | 17 241 | 9085 | 943 025 |
| g17 (84) | 83 | 84 | 1,89·10⁹ | 17 813 | 16 636 | 7783 | 817 222 |
| g18 (89) | 88 | 89 | 1,77·10⁹ | 16 579 | 15 274 | 6677 | 710 963 |
| s32 (158) | 157 | 158 | 0,97·10⁹ | 8566 | 6332 | 2085 | 282 902 |

**Block 3a (07:36–07:43): Proben**

- Verkleben: vier Paare (a, b) = (0,0), (5,9), (15,15), (3,12), je 90 s, plateau 10⁵, slack 3. Erreicht wurden 158, 158, 159 und 159, also schlechter als die direkte Summe mit 154.
- `fgsym` mit Zeilenzyklus σ = (0→1→2): Vom Standardverfahren für m = 3, 4, 5 aus gab es in je 20 s keine einzige Senkung unter 18, 24 bzw. 30.
- `fgsym` mit anderen Symmetrien bei m = 4: mit Spiegelung τ des Innenindex bester Wert 24, mit Spalteninvolution (0 1)(2 3) bester Wert 22. Die Gegenprobe mit g = id erreicht 20 in 0,5 s.

**Block 3 (07:43–08:08), plateau 10⁵, slack 3**

| Start | Ziel | erreicht | Flips | Plus | Reduktionen | Ankünfte | Plateau |
|---|---|---|---|---|---|---|---|
| s33a (163) | 162 | 163 | 0,92·10⁹ | 8104 | 5861 | 2059 | 280 707 |
| s31b (154) | 153 | 154 | 1,04·10⁹ | 9221 | 6893 | 2247 | 302 321 |
| s31c (154) | 153 | 154 | 1,04·10⁹ | 9309 | 7039 | 2316 | 307 208 |
| hk13 (65), plateau 3·10⁵, slack 4 | 64 | 65 | 2,03·10⁹ | 6510 | 5957 | 1708 | 552 304 |

**Block 4 (08:08–08:34)**

| Start | Einstellung | Ziel | erreicht | Flips | Plus | Reduktionen | Ankünfte | Plateau |
|---|---|---|---|---|---|---|---|---|
| hk14 (70) | 3·10⁵ / 3 | 69 | 70 | 2,06·10⁹ | 6569 | 5867 | 2067 | 690 463 |
| hk15 (75) | 3·10⁵ / 3 | 74 | 75 | 1,90·10⁹ | 6008 | 5231 | 1834 | 626 735 |
| g16 (79) | 10⁶ / 5 | 78 | 79 | 1,85·10⁹ | 1786 | 1716 | 1038 | 1 052 001 |
| s32 (158) | 10⁶ / 5 | 157 | 158 | 0,92·10⁹ | 866 | 679 | 101 | 139 001 |

**Zusammenfassung je m (bester erreichter Wert über GF(2) in dieser Suche):** m = 13: 65, m = 14: 70, m = 15: 75, m = 16: 79 (aus HK16 nur 80), m = 17: 84, m = 18: 89, m = 31: 154, m = 32: 158, m = 33: 163. Das sind genau die Startlängen.

**Verbrauch:** 5 Rechenblöcke, davon Block 3a nur rund 7 Minuten. Dazu kamen Vorproben von insgesamt unter 2 Minuten (Kontrolle m = 3, 4, 5 und 15-s-Tests). 16 Hauptläufe zu je 1500 s und 4 Verklebe-Proben, zusammen rund 2,4·10¹⁰ Flips, keine Fremdmodell-Anfragen, keine Subagenten.

## 5. Einordnung

(gerechnet) Die Plateaus sind groß. Fast jede Stichprobe (alle 1000 Flips) war ein neues Verfahren, die Zahlen in der Spalte „Plateau“ sind also nur untere Schranken. Die Wanderung verlässt die Startlänge oft um bis zu slack und kommt tausendfach auf sie zurück, aber nie darunter.

Aussagekräftig ist die Kalibrierung. Von HK16 (80) aus fand die Suche in 1,6·10⁹ Flips kein Verfahren mit 79, obwohl eines existiert. Diese Suche findet die Verfahren mit Steigung unter 5 also nicht einmal dort, wo man sie schon kennt. Ihr Fehlschlag bei 153, 157, 162 und 64 ist deshalb kein Indiz gegen die Existenz solcher Verfahren.

Auch von den direkten Verfahren 79, 84 und 89 aus fand die Suche keine Senkung. Ihre Umgebung im Flip-Graphen enthält in der erreichten Tiefe (slack ≤ 5) kein kürzeres Verfahren.

## 6. Offen

- (offen) Symmetrische Flip-Graphen, richtig gemacht. `fgsym.c` nimmt nur Reduktionen an, deren Ergebnis invariant bleibt, und hat keine bahnweisen Reduktionen, die ein ganzes Orbit auf einen Fixterm zusammenziehen. Die Proben in Block 3a waren deshalb schon bei kleinen m schwach. Ob die Verfahren mit 79, 84 und 89 eine Symmetrie haben, die man vorgeben könnte, z. B. aus der Fano-Struktur, habe ich nicht untersucht.
- (offen) Verkleben mit gezielter Wahl der gemeinsamen Spalte. m = 31 mit 153 hieße, dass die gemeinsame Spalte zweier 79er gar nichts extra kostet. Die vier zufällig gewählten Spaltenpaare kamen nur bis 158. Die Auswahl der Spalten nach der Struktur der Verfahren („Eckzeilen“ wie in der Herkunft der 84er- und 89er-Dateien) ist nicht versucht.
- (offen) Startpunkt s33b (89⊕hk15, 164) ist nicht gelaufen. Längere Läufe, mehr Samen und die drei nicht verbrauchten Rechenblöcke ebenfalls nicht.
- (offen) Die Läufe sind mit dem Code und den Samen aus den Tabellen reproduzierbar. Die Zeitgrenze bestimmt aber den Endpunkt, deshalb weichen Flip-Zahlen bei Wiederholung leicht ab. Startdateien entstehen mit `tools.py std|sum|glue` aus den genannten Repo-JSON-Dateien. Die Protokolle lagen nur im Scratch-Verzeichnis und sind nicht im Repo.
