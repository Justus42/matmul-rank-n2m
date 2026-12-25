Außerhalb der Stufen, ungeprüft, kein Status.

# V-FTZ: Ausschluss der θ ≥ 2-Zweige von 14.3 über die Keilkoordinate, ohne die Länge zu benutzen

- **Ziel:** Die nichtbinären θ ≥ 2-Zweige von Profil 14.3 (H4 außen, H5 bei θ = 2, 3, H6 bei θ ≥ 2) ausschließen, von Opus' Hängestelle aus („Lage von U_σ zu Δ_f“, `versuche/V-TZ-theta-zwei-kopplung.md`). Auftrag: `erkundung/moonshots/auftrag-fable-theta-zwei.md`. Bericht und Programme: `erkundung/moonshots/claude/fable-theta-zwei.md` und der gleichnamige Ordner.
- **Was trägt (siehe Bericht):** die Gradform (Satz G: U ⊆ A ⊗ N mit binärem N, Normalform jedes Produkts), der Normalensatz ohne Binarität (Satz N), das Äquivarianzkriterium (Satz E), der Keilpunkt bei θ ≤ 2 (Lemma S1) und der Normalenpreis mit Keilpunkt (Satz P).
- **Idee und Scheitern, fünf Ansätze:**
  1. **U = A ⊗ M_bin über Kontraktionen beweisen.** Wäre U unter End(A) stabil, so folgte bei m ≤ 14 sofort Binarität (3 h_bin ≤ 14). Rechnet man η(a ⊗ f ℰ(x)) für η ∈ U^⊥ über die Brent-Blöcke und die Normalformen aus, so heben die Y-Produkte den entscheidenden Term genau auf. Übrig bleibt eine Tautologie. Ohne die Y-Terme sah es wie ein Beweis aus; das war der Fehler in meinem ersten Durchgang.
  2. **Dasselbe aus der Universalität.** Hoffnung: In jedem Modell mit U ≠ A ⊗ N hat H_v mehr als vier Erzeuger, im Widerspruch zu a = 4. Scheitert: Im Maximalmodell (Bericht §7) hat H_v für jede geprüfte selbstverträgliche Hyperebene genau drei Erzeuger vom Grad null und einen vom Grad eins.
  3. **Keilpunkt-Starrheit hinzunehmen.** Bei r_σ = 1 und θ ≤ 2 sind die Keilvektoren auf ⟨a₀⟩ oder die Gerade des Produkts festgelegt. Hoffnung: Das verfeinerte Modell hat keine selbstverträgliche Hyperebene. Scheitert: 31 296 von 32 767 Hyperebenen bleiben selbstverträglich.
  4. **Lemma S auf X_σ.** Im Typ (3,1) ist dim X_σ = 5, der Quotient ist ⟨3,2,9⟩ mit mindestens 45 Produkten, also dim(R ∩ A² ⊗ X_σ²) ≤ 24. Wäre dieser Schnitt von Rang-eins-Produkten erzeugt, so enthielte er ein Verfahren für ⟨3,2,5⟩ mit höchstens 24 Produkten, gegen R₂(5) = 25. Scheitert: Lemma S beschränkt nur die Dimension des Schnitts. Er muss nicht von Produkten erzeugt sein. Dasselbe Hindernis hat der Kern jeder farbweise ausgerichteten Abbildung α.
  5. **Normalenpreis mit Keilpunkt allein.** Satz P gibt im Typ (3,1) bei K₂ = 0 die Ungleichung 27 + θ ≥ 28 − ω_L. Scheitert bei θ = 2 um eins.
- **Was man daraus lernt:**
  - Die Hängestelle ist die Länge. Das Maximalmodell erfüllt (R1), die universelle Lage, a = 4, k_H = 12, K₂ = 0 und m = 14 mit nichtbinärem ℰ; ihm fehlt nur dim R = 69 (es hat 128 oder 129). Kein Schluss aus Brent und Ausrichtung allein kann daher helfen, auch keine weitere Kontraktion.
  - Ein Ausschluss braucht einen Eingang, der dim V = 27 sieht: Labelzählungen, \|Ω\|, Lemma S mit einer Aussage über Erzeugung, oder ein Punktpreis.
  - Bei Graden ≤ 1 ist der nichtbinäre Zweig ein binäres Problem in A ⊗ F₂^h mit h > a. Die Werkzeuge der binären Kette lassen sich dorthin übertragen.
- **Wiedereinstieg:**
  - Punktpreis (Satz B) für Produkte der Form x = p ⊗ ν + a₀ ⊗ t, y = q ⊗ ν + a₀ ⊗ s in der fast direkten Lage, die Satz P erzwingt.
  - Vollständige Aufzählung der Teilräume der Kodimension ≥ 2 im verfeinerten Modell bis auf Symmetrie. In den Stichproben fallen Typ (2,2) mit K₂ ≠ 0 ganz und Typ (3,1) mit dim K₂ = 2 fast ganz.
- **Nicht abgedeckt:** Erzeuger vom Grad ≥ 2; die Typen (1,3) und (0,4); θ = 3 ohne Keilpunkt; die binären Masken von H4, H5, H6.
- **Runde und Datum:** außerhalb der Stufen, 25.12.2026.
