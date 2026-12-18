Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gesamtdarstellung „plus zwei“ als Grundlage für eine Lean-Schätzung

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Kein neuer Beweis, keine Prüfung im Sinne von Abschnitt 5 des Protokolls. Du stellst zusammen, was vorliegt, und schätzt den Aufwand.

## Ziel

Justus entscheidet in den nächsten Tagen, ob die nächste Palomar-Einreichung die Aussage „plus zwei“ wird:

R(⟨n,p,m⟩) ≥ (n+p)m + n für n ≥ 4, p ≥ 3, m ≥ n, über jedem Körper, dazu ⟨3,3,m⟩ ≥ 6m + 3 ab m = 16.

Dafür braucht er eine vollständige Karte der Beweiskette mit Quellen und eine begründete Schätzung des Lean-Aufwands.

## Was zu tun ist

1. **Kette:** Stelle den Beweis als gerichteten Graph von Bausteinen dar, von der S1-Normalform bis zum Schließen der letzten Lücke. Je Baustein: Aussage in einem Satz, Datei und Abschnitt, Autor, Gegenlesungen (wer, PR), offene Vorbehalte aus den Gegenlesungen. Startpunkte: `erkundung/format-npm/opus-plus-zwei-ueberall.md` (Lückenkarte L1–L6), `erkundung/stand.yml` (Einträge `plus-zwei-*`, `n43m-*`, `n333-*`), die Lesenotiz `erkundung/format-npm/begleitchat-lesenotiz-stapleton-buendelung-potential.md` und die Dateien in `erkundung/format-npm/` (S1, S2, (KD), (K-DG), (MS4), (MM), (KZ), (BLOCK), (RT)/(RI), Schwellenrand, Gegenlesungen).
2. **Was schon in Lean liegt:** Welche Bausteine sind bereits formalisiert (Stufe 17: `stapleton_plus_one_all`, `yang_plus_one_all`, `three_three_plus_one_ge_five` und ihre Vorstufen, Lean-Dateien unter `lean/` auf `main` bzw. `stufe17`)? Was lässt sich wiederverwenden?
3. **Aufwand:** Schätze je neuem Baustein den Lean-Aufwand grob (klein, mittel, groß, mit Begründung: welche Mathlib-Werkzeuge, welche Art Argument, wie viel Fallunterscheidung). Benenne die zwei oder drei teuersten Bausteine. Gibt es eine Teilaussage, die mit deutlich weniger Aufwand formalisierbar wäre (etwa nur L1 und L3, also ⟨4,3,m⟩ und ⟨5,3,m⟩, oder nur große m)?
4. **Risiken:** Stellen, an denen die Prosa für eine Formalisierung zu dünn ist, und Eingänge, die nur ein Leser gesehen hat.

## Form

Eine Datei `erkundung/story/opus-gesamtdarstellung-plus-zwei.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Oben eine Zusammenfassung (fünf Sätze) und eine Tabelle der Bausteine (Baustein, Quelle, gelesen von, Lean vorhanden, Aufwand). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
