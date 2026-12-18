Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Katalog der offenen Fälle ⟨3,2,m⟩ ab m = 10 und Hebel aus unseren Werkzeugen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Kein Beweisversuch. Ein kurzer Rechenblock für die Tabelle ist erlaubt.

## Ziel

Für ⟨3,2,m⟩ sind bei vielen m untere und obere Schranke nur eins oder zwei auseinander, je nach Körper (alle Körper, |K| ≥ 3, Charakteristik 2). Gesucht ist eine Landkarte: wo genau die Lücken liegen, was je Lücke schon versucht wurde, und welche unserer Werkzeuge einen Hebel haben könnten. Damit Justus entscheiden kann, ob sich eine eigene Story „exakte Ränge ⟨3,2,m⟩“ lohnt.

## Was zu tun ist

1. **Tabelle** für m = 10 bis mindestens 32: beste untere Schranke (B-043 34R ≥ 165m, B-040 5R ≥ 24m + 7, B-036 u. a.) und obere Schranke (5m − ⌊m/16⌋, 5m − ⌊2m/25⌋), getrennt nach alle Körper / |K| ≥ 3 / Charakteristik 2; Lücke; Quelle. Startpunkt: `erkundung/stand.yml` (Einträge `r-32*`, `b043-*`, `b040-*`).
2. **Was je Lücke vorliegt:** Bündel A (A₉, A₁₀, A₁₁, m = 12; `erkundung/char2-allgemein/`, `erkundung/steigung-150-31/`), M17 (`auftrag-opus-m17-defekt.md`, Profile M17a–c), Röntgenbild der Pappus-Verfahren (`auftrag-opus-roentgen-pappus.md`), Flip-Graph-Suchen (`erkundung/flipgraph/`, und `erkundung/flipgraph-m10/`, falls schon zurück).
3. **Hebel:** Für jede Lückenart: Welche Werkzeuge aus unserem Bestand könnten greifen (Pappus/Reye-Konstruktionen nach oben; Yang-Operatorrahmen, A-Familien-Profile, (MM), (RT)/(RI), die Quotientenmethode aus `erkundung/moonshots/chatgpt-m3d-restfaelle.md` nach unten)? Was wäre der kleinste erste Schritt, welches Modell, welcher Aufwand? Gibt es m, bei denen ein neues Verfahren nach oben (Abstieg) die Lücke schließen würde?
4. **Einschätzung:** Lohnt sich eine Story „exakte Ränge ⟨3,2,m⟩ für weitere m“? Was wäre realistisch in einer Woche?

## Form

Eine Datei `erkundung/story/opus-katalog-32m.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Oben die Tabelle und eine Zusammenfassung (fünf Sätze). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
