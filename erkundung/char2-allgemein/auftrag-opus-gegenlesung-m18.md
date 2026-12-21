Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Dot, binäres m = 18 und die Steigung 327/67

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-gegenlesung-m18`.

## Gegenstand

Dots Bericht `erkundung/char2-allgemein/chatgpt-m18-f2-fortsetzung.md` mit Prüfer unter `chatgpt-m18-f2-fortsetzung/`. Er behauptet:

- **A (§1):** R_{F₂}(⟨3,2,18⟩) = 89. An Länge 88 bleiben nach DIM1/DIM2, s = 0 (Lemma F) und den Gleichungen (1) nur (g, d, e, h*, n) = (0, 0, 0, 2, 6) und (1, 0, 0, 0, 7); beide fallen an 6n ≤ dim S. Oben B-043.
- **B (§2):** 2m ≥ 19k + 7g + 6e bei d = 0, m ≥ 8k + 3 bei d > 0 (k = 5m − r), also eins über 39/8 in den Klassen 0, 1, 2 mod 8 ab m = 16.
- **C (§3):** 67·R ≥ 327m für alle m, mit einem zusätzlichen Prosa-Eingang (Budgets aus `chatgpt-restprofile.md` und `chatgpt-kernungleichung.md`).

Dazu als Anhang `chatgpt-m19-f2.md` (§§2–3): Dort behauptet Dot keinen Ausschluss, aber Strukturaussagen über das straffe Tupel bei m = 19, Länge 93, unter zusätzlichen Null-Defekt-Eingängen.

## Teil 1: Urteil (zuerst und vollständig)

Für A, B und C getrennt: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel). Besonders:
- Gilt die Null-Defekt-Fassung L = dim HP₂ = 6n und HP₂ ⊆ S in genau der Allgemeinheit, in der Dot sie bei A benutzt, also auch bei g = 1, d = 0? Wo steht sie, in Lean (Hauptbaum oder `erkundung/`) oder nur in Prosa?
- Trägt Lemma F (`erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`) die Aussagen s = 0, n = v und δ_T = 0 so, wie Dot sie benutzt?
- Bei C: Welche der übernommenen Budgets sind schon geprüft oder gegengelesen (etwa in `antigravity-gegenlesung-m17-eingaenge.md`), welche nicht? Stimmt die Elimination von h* bis 67k + 7g + 24e + 5h* ≤ 8m?
- Lass `pruefer.py` laufen und rechne die Profilarithmetik bei (18, 88) und (19, 93) unabhängig nach.

Für den Anhang m = 19: nur, ob die Strukturaussagen (J = HP₁ ⊕ Fτ, Basis des kubischen Kerns, direkter Zerfall von H über die Fano-Punkte, Linienbedingung Q(x) = xℓ(x)) aus den genannten Eingängen folgen. Kurz.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen, etwa für die Länge 93 bei m = 19. Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-m18.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigene Programme, falls nötig, mit Ausgaben in `erkundung/char2-allgemein/opus-gegenlesung-m18/`.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
