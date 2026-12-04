Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 463 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, N₂ = 3, Reparatur der Teilerklassifikation)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-5.md` und `antigravity-char2-r0-sieben-5-pruefung.py` (Antigravity, Gemini 4 Neon, Prompt vom Chat). Stand des PR wie am 04.12.2026 abgerufen. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler. Die in `pruefung-char2-r0-sieben-4.md` benannte Lücke ist in Prosa geschlossen, für Satz 14 (diag₃) und Satz 15 (J₂ ⊕ J₁), jeweils im kollinearen Fall. Die kleinere Begründungslücke in §2.1 von `-4.md` ist ebenfalls geschlossen. Satz 16 (nichtkollinear) war von der Lücke nicht betroffen. Die Restzweige aus §4.2 von `-4.md` bleiben offen, das sagt auch der Text.

## Nachgerechnet

- **Gradschranken:** deg_{X′}Φ̂₂ ≤ 2 und deg_{Z′}Φ̂₃ ≤ 2 bei diag₃. Grund: M₁(q₂) = 0 tilgt X′² in M₁, und Q₃ liegt in span{X′Y′, Y′Z′, X′Z′}. Entsprechend deg_Y Φ̂₂ ≤ 2 und deg_Z Φ̂₃ ≤ 2 bei J₂ ⊕ J₁, ebenso für Φ̃₂ und Φ̃₃ im nichtkollinearen Fall.
- **Klassifikation (§1.1, §2.1):**
  - Ein irreduzibler Faktor F mit nichtverschwindender Ableitung in der „toten“ Richtung erfüllt F² | Φ̂ und damit F | Q₃. Das ist die alte Liste.
  - Sonst hat F nur gerade Exponenten in dieser Variable. Wegen der Gradschranke ist dann der Grad genau 2, also F = X′²A + B. Davon gibt es höchstens einen Faktor.
  - m₂(F) = k − 2 folgt aus dem tiefsten Anteil A.
  - ∂_{Z′}F ≠ 0: Sonst wäre F ein Quadrat (k gerade) oder durch Y′ teilbar (k ungerade).
  - F ∤ Φ̂₃: Sonst F | Q₃, aber deg_{X′}F = 2 > deg_{X′}Q₃.
  - Typ B: Die Schranke k − 2 ≤ w₁(F) ≤ 2(k − 2) gilt für k ≤ 4. Nur dort wird sie gebraucht.
- **Überschüsse:**
  - Δ = m₂ − m₁ = (k − 2) − m₁(F) bei diag₃.
  - Δ_A = (k − 2) − ⌈w₁/2⌉ und Δ_B = ⌊w₁/2⌋ − m₂ bei J₂ ⊕ J₁.
  - Δ_A = (k − 2) − w₁/2 und Δ_B = w₁/2 − m₂ im nichtkollinearen J₂ ⊕ J₁-Fall.
  - (k − 2) − m₁ im nichtkollinearen diag₃-Fall.
  - Alle aus der Differenz der jeweiligen Bézout- bzw. Hilfssatz-14a-Schranke zum Term der Grundungleichung.
- **Die positiven Einzelfälle** (k = 3 mit m₁ = 0, w₁ = 0, (w₁, m₂) = (2, 0) usw.):
  - Bei d = 4 widersprechen sie jeweils m₁(G) ≥ 2, w₁(G) ≥ 3 bzw. m₂(G) ≥ 2, weil eine Gerade höchstens 1 (gewichtet 2) beiträgt.
  - Bei d = 3 decken die Reserven der Grundungleichung den Überschuss. Nachgerechnet:
    - 2·0 + f₁(0) = 6 gegen Minimum 4, also |S| ≤ 7.
    - g₁(0) = 10 gegen 7, also |S| ≤ 6.
    - g₂(0) = 6 gegen 4, also |S| ≤ 7.
    - 3·0 + f₁(0) = 6 gegen 5, also |S′| ≤ 8.
    - g̃₁(0) = 10 gegen 8 und g̃₁(1) = 8,5, also |S′| ≤ 8.
- **d = 4, q₃ ∈ P₁, Gleichheit 10 (§1.2):**
  - Die Faktoren F₂, F₃ vom Grad 2 und 3 fallen durch die erzwungenen Vielfachheiten (Rest Y′ bzw. Y′² mit Reserve).
  - Für G = F₂ vom Grad 4 gilt T_{q₃}(F₂) = L_ν. Φ̂₃ hat in q₃ Tangentialkegel L_ν² oder Vielfachheit ≥ 3, also I(q₃; F₂, Φ̂₃) ≥ 3 und on(F₂) ≤ 9. Das ist derselbe Schluss wie in `-4.md` für G₀, jetzt mit Φ̂₃ statt Φ̂₂, weil F₂ | Φ̂₂.
- **ε_Z = 1, m₃ = 1, G′ = F₂ vom Grad 3:** on(F₂) ≤ 15 − 6 − 1 = 8 aus Φ̂₃. Im Gleichheitszweig folgt Z′² | Φ̂₃, und Bézout von F₂ mit Φ̂₃/Z′² (Grad 3, Vielfachheit ≥ 3 in q₁) gibt on(F₂) ≤ 3.
- **ε_X = ε_Z = 1:** Ein irreduzibler Kegelschnitt G″ hätte m₂ = 0 oder m₁ = 0. Richtig.
- **ε_Y = 1 bei J₂ ⊕ J₁ (§2.2 Punkt 3):** beide Umformungen auf das Zielfunktional (9/2)k − (3/2)w₁ − 2m₂, einschließlich der Gleichheit 4k − (3/2)w₁ − (k − 2) = 3k + 2 − (3/2)w₁.
- **§1.3 und §2.3 Punkt 1:** Eine Gerade, die Φ̌₂ und Φ̌₃ teilt, ist L₃. Dann teilt Q₃ alle drei Kubiken, und r_λ ≤ 2 widerspricht Satz 8. Das ist genau der Schluss, den meine Lesung zu `-4.md` vorgeschlagen hatte.
- **§2.3 Punkt 2:** die Zahlen 10, 8, 7, 9 sowie L = Y aus w₁(L) ≥ 2.
- **§3.2, J₂ ⊕ J₁, Typ A, k = 4, w₁ = 3:** Die Geraden A und B schneiden sich in q₁, also nicht in p*. Damit m_p(F) ≥ 1 und on(F) ≤ 9.
- **Korrektur zu L_{q₁} (§2.1):** Richtig, dass L_{q₁} = aY + bX mit ab ≠ 0 den Faktor Q₃ = cX·L_{q₁} teilen kann. Die Schranke ≤ 3 bleibt, wie im Text begründet.
- **Skript:** im Chat selbst mit `python3 -I -B` gelaufen, Exitcode 0. Die SHA-256 stimmt mit dem PR überein (`8dbcf314…`). Nur Standardbibliothek (math, random, time). Teil 1b lässt bei q₃ ∈ P₁ acht ganzzahlige Fälle übrig. Die Prosa schließt sie mit den Schnittmultiplizitäts- und Z′²-Schlüssen.

## Nur gelesen

- Im Fall ε_Z = 1, m₃ = 1 der Schritt von e′₀₁(v₂) = e′₀₂(v₂) = 0 zu Z′ | M₂. Er hängt an der Notation von `-4.md` §2. Plausibel, nicht nachgerechnet.
- Das Gerüst von `-4.md` (Grundungleichung, off_G, Lage von P₁, Satz 8) wird übernommen. Gelesen habe ich es in der Lesung zu `-4.md`.

## Stand N₂ = 3

- Kollinear (Satz 14 und 15): ausgeschlossen (Prosa), einmal gelesen.
- Nichtkollinear: Satz 16 und die Bemerkung in §4.2 Punkt 1 bleiben bestehen. Die Restzweige aus `-4.md` §4.2 sind offen.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Abschnitt trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Nichts außerhalb des Ordners ist geändert. Titel und Commit des PR nennen keine Zahlen und keine Urteile.
