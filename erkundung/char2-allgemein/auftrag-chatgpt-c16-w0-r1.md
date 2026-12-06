Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: elementarer Weg für C16, w = 0, R = 1, in Charakteristik 2

Ergebnis als neue Datei `chatgpt-c16-w0-r1.md`; Justus legt sie ab. Ziel ist eine Prosa, die sich mit wenig Aufwand in Lean umsetzen lässt.

## Lage

**übernommen (Quelle)** — Von m = 16 in Charakteristik 2 ist in Lean nur noch ein Zweig offen: B = 3, w = 0, R = 1 (PR #575, `bericht-16.md`, letzter Abschnitt). Folgendes liegt bereits ohne `sorry` vor:

- **`H_le_WP1_of_w0`** — bei w = 0 gilt H ⊆ WP₁. Der Beweis ist elementar, ohne ggT und ohne Primitivität. Er läuft über einen Determinantentrick mit `cubic_form_zero` für vier Richtungen und über die Wachstumssätze `syz_bound` und `degree_two_growth`.
- **`c16_w0_R1_DE_eq_DH'`** — D_E = D_H bei w = 0, R = 1.
- **`syz_pair_triple_mem_DH`** — die Tripel aus (A12) liegen in D_H, in jeder Charakteristik.
- **`triangle_witness`** und die übrigen Sätze von `SlopeSixteenCharTwoClose.lean`.

In der Prosa (`chatgpt-c16-char2-abschluss.md` §1.3) folgt der Widerspruch aus dem Normalformlemma: Der Koeffizientenspann von D_H hat Dimension ≥ 5. Das Lemma braucht ein primitives Kreuzprodukt und unabhängige Komponenten, beides über das ggT-Argument von §1.1, dazu eine Fallteilung über den algebraischen Abschluss. Claude Code meldet: Sein elementarer Weg zu H ⊆ WP₁ liefert weder die Primitivität noch die Unabhängigkeit. Die ggT-Maschinerie in K[X₀, X₁, X₂] wäre in Lean aufwendig.

## Aufgabe

1. **Elementarer Widerspruch.** Gesucht ist ein Weg, der den Zweig w = 0, R = 1 ohne Normalformen, ohne ggT und ohne algebraischen Abschluss ausschließt. Erlaubt sind lineare Algebra, Rang-Nullität, Determinanten fester Größe, die Eingänge oben und die übrigen Bausteine aus `bericht-16.md`. Ein Muster ist der Determinantentrick zu Ziel 1 im letzten Abschnitt von `bericht-16.md`.
2. **Falls das nicht gelingt:** Leite wenigstens die zwei Brückeneigenschaften elementar her, also primitives Kreuzprodukt und unabhängige Komponenten. Oder zeige, dass eine schwächere, elementar erreichbare Fassung für den Koeffizientenspann ≥ 5 genügt.
3. **Lean-Fahrplan.** Liste die nötigen Sätze mit genauen Aussagen, so dass Claude Code sie direkt formalisieren kann. Nenne zu jedem, welche vorhandenen Lean-Sätze (Namen aus dem Bericht) er benutzt.
4. **Kontrolle.** Prüfe deine Herleitung an einem endlichen Beispiel über GF(2) oder GF(4), wo das möglich ist. Ein Skript mit Rohausgabe.

## Lies

- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md`: die beiden letzten großen Abschnitte, „Abschluss in Charakteristik 2“ und den Abschnitt zu `auftrag-lean-c16-char2-abschluss-2.md`
- `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` §0, §1, §3
- `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md` §2, §4, §7, §8
- Bei Bedarf die Satzköpfe in `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzero.lean` und `SlopeSixteenCharTwoClose.lean`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Urteil zu Aufgabe 1: erreicht, teilweise erreicht oder nicht erreicht.
- Skripte mit Rohausgabe im Anhang.
