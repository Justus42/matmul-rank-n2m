Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung „⟨5,2,5⟩ bei Länge 38: Dualspalt, konstante Hüllen und Produktwachstum“

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/n2n/chatgpt-525-werkzeuge.md`: 28 der 47 Profile fallen, 19 bleiben. Prüfe in der Reihenfolge von §7 des Berichts:

1. **§3.1:** (FR5), (SV5), (STR5), (ROOT+) für eine konstante Scheibe bzw. ihre konstante Hülle, in jeder Charakteristik. Besonders: die Gruppierung nach Wurzelgeraden in (ROOT+) und die gleichzeitig generische Wahl von v. Danach (KON-F) und (Z3-525) in §3.2 nachrechnen.
2. **§§3.3–3.6:** Punktklassen bei n = 5 und den Ausschluss bei Δ = 0; die Dualklassifikation bei Δ = 1 mit vierdimensionaler Hyperebene A_* und Ausnahmefaser; (CS5) und (G5). Vor allem der neue Hüllenschluss: (PAIR), (PAIR+) und (DELTA+). Die Sternkerne von Produktnormalform und Hülle müssen auf der generischen Zweierscheibe übereinstimmen, nicht nur dieselbe Dimension haben. Danach (H-STR) und (H6).
3. **§2 und §4.1:** die Bilanz (DS5/SB5) mit dim 𝒦 = 13 und der Koszulabbildung (H4) vom Typ U⁶ → L⁴; der V-Filter in §2.3; der Ausschluss des abstrakten Modells (Ex) über (W5).
4. **§5:** (BLOCK5) und (SHELL5); der Ausschluss von Δ = γ = 2 bei l = 4.

Lass das Zählprogramm in §6 laufen und prüfe, dass jede Ausschlussregel im Programm einer bewiesenen Aussage im Text entspricht.

## Eingänge

Wie im Bericht §1. Die Werkzeuge bei ⟨4,2,10⟩ sind gegengelesen (Fundstellen in `erkundung/n2n/opus-kette-4210-63.md` §1). Hier geht es darum, ob die Übertragung auf n = 5 und Länge 38 trägt und ob die neuen Schritte stimmen.

## Form

Datei `erkundung/n2n/opus-gegenlesung-525-werkzeuge.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
