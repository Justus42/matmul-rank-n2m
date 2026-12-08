Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Paartest am Sechserkern über F₄ (Fable R1, R2)

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens zwei Rechenblöcke zu je 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-paartest-f4.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Fable (`claude/fable-biorthogonalitaet.md`, ungeprüft) behauptet:
- **Lemma C:** Ein Konik-Rahmen, in dem alle B_s Rang eins haben (Δ_B = 0), ist dasselbe wie eine Paarzerlegung X = ⊕ Y_{ik}.
- **(P2):** Daraus folgt d ≤ Σ_{Paare} c_{ik} mit c_{ik} = d − dim(W_{y_i} + W_{y_k}).
- **Folgerung für den Kern m = 24, ℓ = 25 über F₄:** Er trägt nur dann einen Rahmen mit Δ_B = 0, wenn am eingebauten Sechserkern Σ_{zehn Paare} s_{ik}(6) ≥ 20 gilt, wobei s_{ik}(6) = 12 − r_{ik}.

Diese Rechnung prüft die Folgerung. Sie ersetzt keine Gegenlesung von Lemma C.

## Schritte

1. **Positivkontrolle an HK5** über F₂, an den drei F₂-Punkten. Fable sagt voraus: Paarkapazitäten c = (4, 3, 3) und (P1) mit Dimension 10, also ∩_{Paare}(W_{y_i}+W_{y_k}) = 0 und dim Σ (W_{y_i}+W_{y_k})^⊥ = d. Weicht das ab, beschreibe die Abweichung und höre auf.
2. **R1:** Sechserkern mit Kernindex 0 aus `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`. Prüfe zuerst, dass es derselbe Kern ist, der in `claudecode-kern-24-f4.md` eingebaut wurde. Dann für jedes der zehn Paare von Punkten aus P¹(F₄):
   - den Rang r_{ik} der 12×18-Matrix mit den Zeilen vec(A_t w_{y_i} y_i B_t) und vec(A_t w_{y_k} y_k B_t) über F₄;
   - s_{ik}(6) = 12 − r_{ik};
   - zur Kontrolle der Frobenius-Symmetrie: s_{01,12} = s_{01,13} und entsprechend für die Punkte 10 und 11.

   Melde die zehn Werte und ihre Summe. Ist die Summe ≤ 19, ist Fables Folgerung „kein Rahmen mit Δ_B = 0 über F₄“ erfüllt; dann Schritt 4 überspringen.
3. **Am Kern 24 direkt:** Rechne c_{ik}(24) für die zehn Paare und prüfe s_{ik}(24) = 4·s_{ik}(6) (Fable §4). Prüfe außerdem (P1): ∩_{Paare}(W_{y_i}+W_{y_k}) = 0.
4. **Nur wenn die Summe ≥ 20:** Prüfe (P3) mit f ≥ (8, 12, 8, 4, 4) aus `claudecode-kern-24-f4.md` §2.2 gegen die Paarkapazitäten.
5. **R2, falls Zeit bleibt:** Bestimme am Sechserkern den generischen Wert von dim(W_y + W_{y′}), über F₆₄ an zufälligen Punktepaaren oder als Rang über F₂(s, t). Prüfe (P1) für eine Auswahl von Paaren über F₆₄.

Kannst du einen Schritt nicht ausführen, sag genau, warum, und gehe zum nächsten.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md` §0, §2, §4, §5
- `erkundung/steigung-fuenf/claudecode-kern-24-f4.md` §1, §2 und deine Skripte dort
- `erkundung/steigung-fuenf/claudecode-kern-24-schritt3.py` (HK-Kontrollen)
- `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Skript mit SHA-256, Aufruf, Laufzeit und Rohausgabe.
- Den Wortlaut einer Folgerung für den Kern 24 nur übernehmen, nicht verschärfen. Ein Ergebnis gilt nur für Rahmen mit Δ_B = 0.
