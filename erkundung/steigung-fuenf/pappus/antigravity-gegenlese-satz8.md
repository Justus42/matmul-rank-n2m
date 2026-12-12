Außerhalb der Stufen, ungeprüft, kein Status.

Gegenlesung von Fables Satz 8 (`claude/fable-dichte.md` §2) durch Antigravity (Gemini 4 Neon, Reasoning hoch), unverändert übernommen am 12.12.2026.

Außerhalb der Stufen, ungeprüft, kein Status.

Geprüft wurde ausschließlich §2 (Satz 8, Beweis und Tabelle „Fälle“, [fable-dichte.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L71-L100)) unter Heranziehung der Bezeichnungen aus §1 ([fable-dichte.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L35-L70)).

---

## 1. Kurzantwort auf die Leitfragen

### Gilt die Äquivalenz (i) ⇔ (ii) in beide Richtungen?

- **(ii) ⇒ (i): im Kern korrekt**, aber nur unter impliziten Zusatzannahmen (Präzisierung von „zulässig“ als fächererzeugt mit `x = 0`, `V₀` ist der von `Ω₀` aufgespannte Zeilenraum mit zeilenkompatibler Identifikation, und `σ(Ω₀)` wird als `dim U₀^⊥` gelesen; liest man `σ(Ω₀)` als formales `2ℓ₀ − 2D₀ + 3e₀`, erzwingt `dim U₀^⊥ = 2 − 3r₀ ≥ 0` immerhin `r₀ = 0`).
- **(i) ⇒ (ii): gilt so nicht.**
  - Zwar folgt aus `(i)` (`x = 0`, `σ = 0`, also `dim U^⊥ = 0`) tatsächlich die lineare Unabhängigkeit von `Λ₁|_{K³ ⊗ V₀}` und `Λ₂|_{K³ ⊗ V₀}` (der Beweis führt diese Richtung allerdings nicht aus).
  - **Aber `σ(Ω₀) = 2` folgt nicht ohne Zusatzbedingung.** Sei `ΔD := D − (D₁ + D₂ − D₀) ≥ 0` die Zahl neuer Fächerrelationen über die Verklebung (`ΔD = Σ_c dim((W_{1,c} ∩ W_{2,c})/W_{0,c})` mit `W_{i,c} = span_{t∈Ω_{i,c}}(ŝ_{t,c})`). Aus dem Schlangenlemma für die `4ℓ` Erzeuger folgt (mit `x₁ = x₂ = x₀ = 0` und `r := dim span(Λ₁|_{K³⊗V₀}, Λ₂|_{K³⊗V₀})`):
    $$\dim U^\perp = 2 - r, \qquad x + \Delta D = \dim(U_1 \cap U_2) - \dim U_0 = \dim U_0^\perp - r.$$
    Damit ist `(i)` (`dim U^⊥ = 0` und `x = 0`) exakt äquivalent zu
    $$r = 2 \quad \text{und} \quad \dim U_0^\perp = 2 + \Delta D.$$
    Sobald `ΔD > 0` auftritt, gilt `(i)` bei `dim U₀^⊥ = 2 + ΔD > 2`, also verletzt `(ii)`. Genau das passiert bereits in Zeile 1 der Tabelle („eine Zeile“: `dim U₀^⊥ = 3`, `ΔD = 1`), kann aber auch für nichtleeres `Ω₀` mit `V₀ = span(Ω₀)` auftreten, wenn ein Punkt `c` außerhalb von `Ω₀` in beiden Kernen vorkommt und Zeilenkombinationen an `c` in `V₀ \ W_{0,c}` zusammenfallen.
  - Selbst bei `ΔD = 0` liefert `(i)` nur `dim U₀^⊥ = 2`, nicht zwingend das formale `2ℓ₀ − 2D₀ + 3e₀ = 2`: Hat `V₀ ⊂ V₁` aus `Ω₁ \ Ω₀` geerbte Nicht-Fächer-Zeilenrelationen (`r₀ := dim R_{Ω₀} − (D₀ − e₀) > 0`), so gilt `dim U₀^⊥ = (2ℓ₀ − 2D₀ + 3e₀) − 3r₀`, also `2ℓ₀ − 2D₀ + 3e₀ = 2 + 3r₀ ≠ 2`.

### Stimmen die Dimensions- und Zählformeln?

- **`dim(U₁ ∩ U₂) = 3m₀ − 2`:** **Ja**, unter den Voraussetzungen `dim U₁^⊥ = dim U₂^⊥ = 1` (also `U_i = ker Λ_i`, wofür `x_i = 0` und `σ_i = 1` nötig sind) sowie linearer Unabhängigkeit von `Λ₁|_{K³ ⊗ V₀}` und `Λ₂|_{K³ ⊗ V₀}`. (Sie benötigt `σ(Ω₀) = 2` nicht; bei linearer Abhängigkeit ist `dim(U₁ ∩ U₂) ≥ 3m₀ − 1`.)
- **`m = m₁ + m₂ − m₀`:** **Ja** als Vektorraumdimension des Pushouts `V = V₁ ⊕_{V₀} V₂` (unabhängig von (i)/(ii)). Für die Übereinstimmung mit Satz 7.1 (`m = 2ℓ − D + e`) muss `V` wieder fächererzeugt sein, was erfüllt ist, wenn `V₀ = span_{t∈Ω₀} F_t` zeilenkompatibel identifiziert wird (dann ist der Relationsraum von `V` gleich `R₁ + R₂`). Falls `m₀` dagegen über die Fächerformel `2ℓ₀ − D₀ + e₀` statt als `dim V₀` definiert wäre, gäbe es bei `r₀ > 0` eine Abweichung.
- **`ℓ = ℓ₁ + ℓ₂ − ℓ₀`:** **Ja** für die disjunkte Vereinigung verklebt entlang `Ω₀` (`Ω = Ω₁ ∪_{Ω₀} Ω₂`, ebenfalls unabhängig von (i)/(ii)), sofern geometrisch zusammenfallende Tripel außerhalb von `Ω₀` als getrennte Terme gezählt werden (wie Spiegelstrich 4 verlangt).

---

## 2. Schritt-für-Schritt-Prüfung von Satz 8 und Beweis

### Voraussetzungen und Aussage ([Z. 75–80](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L75-L80))
- **Ungeklärte Begriffe:** „zulässig“ wird in §1–§2 nicht definiert (in Satz 7.4, [Z. 51](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L51), steht nur „farbdirekt mit unabhängigem Q ⇔ x = 0“). Der Beweis verwendet implizit: zulässig ⇒ fächererzeugt mit `x = 0` (damit `dim U_i^⊥ = σ_i = 1`), und schließt umgekehrt aus `dim U^⊥ = 0` und `x = 0` auf „zulässig mit `σ = 0`“. Ob „zulässig“ weitere Bedingungen enthält, bleibt in §1–§2 **offen**.
- **Zeilenraum `V₀` und Identifikation:** Es wird nicht explizit gefordert, dass `V₀` genau der von den Zeilen von `Ω₀` aufgespannte Unterraum von `V₁` bzw. `V₂` ist und die Identifikation `ŝ^{(1)}_{t,i} ↦ ŝ^{(2)}_{t,i}` (zumindest bis auf termweise Skalare) abbildet. Ohne das gelten weder `T_t^{(1)} = T_t^{(2)}` (also `U = U₁ + U₂`) noch die Fächererzeugtheit von `V = V₁ ⊕_{V₀} V₂`.
- **Begriff `σ(Ω₀)`:** Nicht festgelegt, ob `σ(Ω₀) = dim U₀^⊥` oder formal `2ℓ₀ − 2D₀ + 3e₀` gemeint ist (Unterschied bei `r₀ > 0`, s. o.).
- **Notation `Λ_i|_{V₀}`:** Abkürzung für `Λ_i|_{K³ ⊗ V₀}`.

### Beweis, Spiegelstrich 1 ([Z. 84](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L84))
> *`U₁ ∩ U₂` liegt in `K³ ⊗ V₀` und ist dort der gemeinsame Kern der beiden Einschränkungen.*

- **Prüfung:** Korrekt. In `V = V₁ ⊕_{V₀} V₂` gilt `V₁ ∩ V₂ = V₀`, daher `(K³ ⊗ V₁) ∩ (K³ ⊗ V₂) = K³ ⊗ V₀`. Mit `U_i = ker Λ_i ⊂ K³ ⊗ V_i` folgt `U₁ ∩ U₂ = ker(Λ₁|_{K³⊗V₀}) ∩ ker(Λ₂|_{K³⊗V₀})`.
- **Implizite Voraussetzung:** `dim U_i^⊥ = 1` (`x_i = 0`, `σ_i = 1`).

### Beweis, Spiegelstrich 2 ([Z. 85](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L85))
> *Bei Unabhängigkeit ist `dim(U₁ ∩ U₂) = 3m₀ − 2`, also `dim(U₁ + U₂) = 3m`.*

- **Prüfung:** Die Vorwärtsrichtung stimmt: Bei Unabhängigkeit hat der gemeinsame Kern zweier Linearformen auf `K³ ⊗ V₀` (Dimension `3m₀`) die Dimension `3m₀ − 2`. Nach Grassmann folgt
  $$\dim(U_1 + U_2) = (3m_1 - 1) + (3m_2 - 1) - (3m_0 - 2) = 3(m_1 + m_2 - m_0) = 3m.$$
- **Lücke 1:** Es wird nicht begründet, dass der Unterraum `U` des verklebten Kerns gleich `U₁ + U₂` ist (folgt aus `T_t^{(1)} = T_t^{(2)}` für `t ∈ Ω₀`).
- **Lücke 2:** Die Rückrichtung für `(i) ⇒ (ii)` fehlt im Text. (Sie ist jedoch leicht reparierbar: allgemein gilt `dim(U₁ + U₂) = 3m − (2 − r)`, also `dim U = 3m ⇔ r = 2`.)

### Beweis, Spiegelstrich 3 ([Z. 86](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L86))
> *Neue Relationen gibt es genau dann nicht, wenn `U₁ ∩ U₂ = Σ_{t∈Ω₀} T_t` ist, also wenn die beiden Einschränkungen `U₀^⊥` aufspannen.*

- **Prüfung:** Der zweite Teilschritt stimmt: Da `U₀ := Σ_{t∈Ω₀} T_t ⊂ U₁ ∩ U₂ ⊂ K³ ⊗ V₀`, gilt `U₁ ∩ U₂ = U₀ ⇔ span(Λ₁|_{K³⊗V₀}, Λ₂|_{K³⊗V₀}) = U₀^⊥`.
- **Lücke 1 (fehlende Herleitung & Erblichkeit von `x = 0`):** Warum `U₁ ∩ U₂ = U₀` mit „keine neuen Relationen“ (`x = 0`) zusammenhängt, wird nicht gezeigt. Man braucht das Schlangenlemma auf `0 → A₀ → A₁ ⊕ A₂ → A → 0` (mit `dim A_i = 4ℓ_i`) und zusätzlich `x₀ = 0` (Erblichkeit von `x = 0` auf `Ω₀`: Da in jedem Term `x_{c_1} ⊗ ŝ_{t,1}, x_{c_2} ⊗ ŝ_{t,2}, x_{c_3} ⊗ ŝ_{t,3}` in `L_t ⊗ F_t` linear unabhängig sind, liegt ein Element aus `ker Φ₁ = ⊕_c N_{1,c}` genau dann in `A₀`, wenn jeder Fächerträger in `Ω₀` liegt).
- **Lücke 2 (inhaltlicher Fehler für `(i) ⇒ (ii)`):** Das Schlangenlemma liefert tatsächlich
  $$x + \Delta D = \dim(U_1 \cap U_2) - \dim U_0.$$
  `U₁ ∩ U₂ = U₀` bedeutet also `x = 0` **und** `ΔD = 0` (weder neue Nicht-Fächer-Relationen noch neue Fächerrelationen über die Verklebung). Die Aussage „Neue Relationen [die Zulässigkeit zerstören, also `x > 0`] gibt es genau dann nicht, wenn `U₁ ∩ U₂ = U₀`“ verwechselt `x = 0` mit `x + ΔD = 0`.
  - Für **(ii) ⇒ (i)** schadet das nicht: `dim U₀^⊥ = 2` und `r = 2` erzwingen `x + ΔD = 0`, wegen `x, ΔD ≥ 0` also automatisch `x = 0` und `ΔD = 0`.
  - Für **(i) ⇒ (ii)** bricht der Schluss, sobald `ΔD > 0` gilt: Dann ist `x = 0` mit `dim(U₁ ∩ U₂) − dim U₀ = ΔD > 0` und `dim U₀^⊥ = 2 + ΔD > 2` verträglich.
- **Lücke 3:** Dass `dim U₀^⊥ = 2` mit `σ(Ω₀) = 2` übereinstimmt, erfordert entweder die Definition `σ(Ω₀) := dim U₀^⊥` oder `r₀ = 0` (Fächererzeugtheit von `V₀`).

### Beweis, Spiegelstrich 4 ([Z. 87](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L87))
> *Geometrische Übereinstimmungen außerhalb von `Ω₀` spielen keine Rolle, solange dort keine Zeilen identifiziert werden.*

- **Prüfung:** Unbewiesen und in dieser Allgemeinheit **falsch** für die Konstruktion `V = V₁ ⊕_{V₀} V₂` bzw. für `(i) ⇒ (ii)`.
  - Selbst wenn außerhalb von `Ω₀` keine Zeilen explizit identifiziert werden, können Zeilen (oder Zeilenkombinationen) an einem geometrisch zusammenfallenden Punkt `c` in `Ω₁ \ Ω₀` und `Ω₂ \ Ω₀` bereits in `V₀` liegen. Durch die Identifikation von `V₀` fallen sie dann in `V₁ ⊕_{V₀} V₂` automatisch zusammen (`W_{1,c} ∩ W_{2,c} ⊋ W_{0,c}`), was neue Fächerrelationen (`ΔD > 0`) erzeugt.
  - Nur unter **(ii)** (`dim U₀^⊥ = 2`, `r = 2`) folgt `x + ΔD = 0`, sodass tatsächlich `ΔD = 0` erzwungen wird und geometrische Übereinstimmungen außerhalb von `Ω₀` unschädlich bleiben (sofern ein zulässiger Kern mehrfache gefärbte Tripel mit getrennten Zeilen erlaubt).

---

## 3. Prüfung der Tabelle „Fälle“ und der zwei Zusätze ([Z. 89–99](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L89-L99))

### Zeile 1: `eine Zeile (Satz 4a) | – | 0 | Bilder unabhängig` ([Z. 93](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L93))
- **Lücke:** Passt nicht unter Satz 8. Es gibt keinen gemeinsamen Term (`Ω₀ = ∅`, `ℓ₀ = 0`, `m₀ = 1`), `U₀ = 0`, also `dim U₀^⊥ = 3 ≠ 2` (deshalb steht `–` in der Spalte `σ(Ω₀)`).
- Die Zulässigkeit (`x = 0`) entsteht hier gerade durch `ΔD = 1` (eine neue Fächerrelation `ŝ^{(1)}_{t_1,c} = ŝ^{(2)}_{t_2,c}`), **was voraussetzt, dass die identifizierte Zeile in beiden Kernen zur selben Farbe/demselben Punkt `x_c` gehört** (in der Tabelle nicht erwähnt!). Dann liegen beide Bilder in `(K³/K·x_c)^*` (Dimension 2), und Unabhängigkeit ergibt `U₁ ∩ U₂ = K·(x_c ⊗ v₀)` (Dimension `1 = 3m₀ − 2`), `x = 3 − 2 − 1 = 0`. Bei verschiedenen Farben wäre `ΔD = 0` und `x = 1`.
- Der Verweis `(Satz 4a)` liegt außerhalb der gelesenen Datei (**offen**).

### Zeile 2: `ein Term t | 2 | 1 | λ¹_t, λ²_t unabhängig in F_t*` ([Z. 94](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L94))
- **Prüfung:** Korrekt (für einen nicht-entarteten Term mit `m₀ = dim F_t = 2`, `dim T_t = 4`, `dim U₀^⊥ = 6 − 4 = 2`, `U₀^⊥ ≅ F_t^*`).
- **Kleine Notationslücke:** `F_t*` ist in §1 nicht eingeführt (dort steht nur `F` und `λ ∈ K^{3ℓ}` mit Summe null je Term, [Z. 37](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L37), [Z. 55](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L55)).

### Zeile 3: `Kante (voller Zweierfächer) | 2 | 2 | Endwerte (a₁:b₁) ≠ (a₂:b₂)` ([Z. 95](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L95))
- **Prüfung:** Bei zwei Termen `t₁, t₂` mit einem Zweierfächer an `c` und zwei verschiedenen Geraden `η_{t₁} ∦ η_{t₂}` („voller“ Zweierfächer, also `dim L_c = 2`) und keinen weiteren Zeilenrelationen (`r₀ = 0`, `m₀ = 3`) erzwingt [Z. 55](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L55) `λ_{t₁,c} = λ_{t₂,c} = 0`. Wegen Summe null je Term bleiben genau zwei freie Skalare `(a, b) ∈ K²`, also `dim U₀^⊥ = 2`.
- **Lücke (Schreibweise / Nullfall):** `(a₁ : b₁) ≠ (a₂ : b₂)` setzt implizit `(a₁, b₁) ≠ (0, 0)` und `(a₂, b₂) ≠ (0, 0)` voraus. Korrekt (wie in Zeile 4) ist lineare Unabhängigkeit in `K²`, d. h. `a₁ b₂ − a₂ b₁ ≠ 0`.
- **Begriffslücke:** „voller Zweierfächer“ ist in §1–§2 nicht explizit definiert (gemeint ist `η_{t₁} ∦ η_{t₂}`, sonst wäre `dim L_c = 1` und `dim U₀^⊥ = 3`).

### Zeile 4 & Zusatz 1: `Pfad aus j Termen über Kanten | 2 | j | Endwerte unabhängig` ([Z. 96, 98](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L96-L98))
> *Auf einem Pfad verschwindet jede Schlupfform an den inneren Termen. Es bleibt je ein Wert an den beiden Endtermen.*

- **Lücke 1 (fehlende Bedingung an inneren Termen):** Das Verschwinden an einem inneren Term `t_k` folgt aus `λ_{t_k, c_{k-1}} = 0`, `λ_{t_k, c_k} = 0` und Summe null **nur dann, wenn die beiden inzidenten Kanten an verschiedenen Farben/Punkten von `t_k` ansetzen (`c_{k-1} ≠ c_k`)**. Setzen zwei Kanten am selben Punkt `c` an (`[3, 2]`-Punkt), wird an `t_k` nur eine Komponente null, `λ` verschwindet dort nicht, und es entsteht `2D − D̃ ≥ 1` (`x₀ ≥ 1`, `dim U₀^⊥ = 3`).
- **Lücke 2:** Implizit wird vorausgesetzt, dass der Pfad keine zusätzlichen Fächer- oder Zeilenrelationen in `V₀` besitzt (`D₀ = j − 1`, `e₀ = 0`, `r₀ = 0`, kein Kreis) und `j ≥ 2` ist (für `j = 1` gibt es keine zwei Endterme, sondern Zeile 2).

### Zusatz 2 ([Z. 99](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L99))
> *Ein Term, dessen drei Eckzeilen alle Kanten sind, kommt in keinem zulässigen Kern vor. Für die drei Fächer gibt es dort vier unabhängige Relationen statt drei. Gemeinsame Bäume sind also Pfade.*

- **Prüfung Teil 1 (4-Term-Stern):** Die Aussage stimmt! Für einen Zentralterm `t₀` mit drei vollen Zweierfächern an seinen drei Ecken zu `t₁, t₂, t₃` gilt `ℓ = 4`, `D = 3`, `e = 0`, `m = 5`, aber `λ_{t₀} = 0` und je ein Parameter an `t₁, t₂, t₃`, also `dim U^⊥ = 3`, `dim U = 12` statt `4ℓ − D = 13`, somit `x = 1` (äquivalent in Satz 7: `(1, 0, 0, 0) ∈ M̃`, also `ẽ = 1 > 3e = 0`).
  - **Lücke 1:** Weder die Berechnung der 4. Relation (`x = 1`) noch die Erblichkeit `x(Ω') > 0 ⇒ x(Ω) > 0` wird im Text bewiesen (§1 formuliert nur die schwächere Erblichkeit (H), [Z. 65–69](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L65-L69), die für `ℓ = 4, D = 3, e = 0` erfüllt ist und den 4-Term-Stern nicht ausschließt).
- **Lücke 2 („Gemeinsame Bäume sind also Pfade“):** Unvollständige Fallunterscheidung. Ein Baum aus Kanten, der kein Pfad ist, hat einen Term `t₀` vom Grad `≥ 3`. Entweder liegen drei Kanten an den drei verschiedenen Ecken von `t₀` (hier ausgeschlossen) **oder mindestens zwei Kanten liegen an derselben Ecke `c`** (`[3, 2]`-Punkt). Dieser zweite Fall wird in Z. 99 nicht erwähnt; er lässt sich aber ebenfalls über Satz 7 ausschließen, da an einem `[3, 2]`-Punkt `dim Ñ_c ≤ |Ω_c| = 3 < 4 = 2 dim N_c`, also `2D − D̃ ≥ 1` und damit `x ≥ 1` gilt.

---

## 4. Übersicht aller Lücken und Reparaturen

| # | Ort ([fable-dichte.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md)) | Lücke | Reparatur |
|---|---|---|---|
| 1 | [Z. 75–78](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L75-L78), [Z. 86](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L86) | **(i) ⇒ (ii) falsch bei `ΔD > 0`:** `U₁ ∩ U₂ = U₀` entspricht `x + ΔD = 0`, nicht `x = 0`. Bei neuen Fächerrelationen über die Verklebung (`ΔD > 0`) gilt `(i)` mit `dim U₀^⊥ = 2 + ΔD > 2`. | Entweder `ΔD = 0` (d. h. `W_{1,c} ∩ W_{2,c} = W_{0,c}` für alle `c`) in die Voraussetzungen von Satz 8 aufnehmen, oder `(ii)` ändern zu `dim U₀^⊥ = 2 + ΔD` und Unabhängigkeit von `Λ₁|_{K³⊗V₀}, Λ₂|_{K³⊗V₀}` (das deckt auch Zeile 1 der Tabelle mit ab). |
| 2 | [Z. 75, 78](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L75-L78) | **Mehrdeutigkeit von `σ(Ω₀)` bei `r₀ > 0`:** Wenn `V₀ ⊂ V₁` Nicht-Fächer-Zeilenrelationen aus `Ω₁ \ Ω₀` erbt (`r₀ > 0`), gilt `dim U₀^⊥ = (2ℓ₀ − 2D₀ + 3e₀) − 3r₀ ≠ 2ℓ₀ − 2D₀ + 3e₀`. | In Satz 8 explizit `σ(Ω₀) := dim U₀^⊥` definieren (oder zusätzlich fordern, dass `V₀` fächererzeugt ist, also `r₀ = 0`). |
| 3 | [Z. 75–77](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L75-L77) | **Begriff „zulässig“ und kompatible Identifikation von `V₀` fehlen:** „zulässig“ ist in §1–§2 nicht definiert; außerdem fehlt die Forderung `V₀ = span_{t∈Ω₀} F_t` mit `ŝ^{(1)}_{t,i} ↦ ŝ^{(2)}_{t,i}` (damit `U = U₁ + U₂` und `V` fächererzeugt bleibt). | „zulässig“ explizit als fächererzeugt mit `x = 0` (falls weitere Bedingungen gemeint sind: **offen**) sowie `V₀ = span_{t∈Ω₀} F_t` mit zeilenkompatibler Identifikation und `R = R₁ + R₂` festhalten. |
| 4 | [Z. 85](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L85) | **Rückrichtung für Unabhängigkeit fehlt:** Spiegelstrich 2 zeigt nur „Unabhängigkeit ⇒ `dim(U₁ + U₂) = 3m`“, nicht die Umkehrung für `(i) ⇒ (ii)`. | Mit `r = dim span(Λ₁|_{K³⊗V₀}, Λ₂|_{K³⊗V₀})` direkt `dim(U₁ + U₂) = 3m − (2 − r)` schreiben; damit `dim U = 3m ⇔ r = 2`. |
| 5 | [Z. 86](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L86) | **Fehlende Begründung für `x` und `x₀ = 0`:** Der Übergang von `U₁ ∩ U₂ = U₀` zu `x = 0` (inkl. Erblichkeit `x₁ = 0 ⇒ x₀ = 0`) wird nicht bewiesen. | Schlangenlemma auf `0 → A₀ → A₁ ⊕ A₂ → A → 0` mit `0 → U₁ ∩ U₂ → U₁ ⊕ U₂ → U → 0` und Nachweis von `x₀ = 0` (lineare Unabhängigkeit der drei `x_{c_i} ⊗ ŝ_{t,i}` in `L_t ⊗ F_t`) ergänzen. |
| 6 | [Z. 87](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L87) | **Spiegelstrich 4 zu pauschal und unbewiesen:** Geometrische Übereinstimmungen außerhalb von `Ω₀` können über `V₀` implizit Zeilen an `c` identifizieren und `ΔD > 0` erzeugen. | Einschränken: Unter `(ii)` folgt automatisch `ΔD = 0`; allgemein gilt Unschädlichkeit nur, sofern `W_{1,c} ∩ W_{2,c} = W_{0,c}` für alle `c` (und mehrfache Tripel mit eigenen Zeilen zulässig sind). |
| 7 | [Z. 93](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L93) | **Tabelle Zeile 1 („eine Zeile“):** Kein Fall von Satz 8 (`Ω₀ = ∅`, `dim U₀^⊥ = 3`, `ΔD = 1`), und es fehlt die Bedingung gleicher Farbe `c` für die identifizierte Zeile. | Als Sonderfall mit `ΔD = 1, dim U₀^⊥ = 3` (s. Reparatur zu #1) markieren und „gleiche Farbe/Punkt `x_c`“ ergänzen. |
| 8 | [Z. 94–96, 98](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L94-L98) | **Tabelle Zeilen 2–4 & Zusatz 1:** `F_t*` und „voller Zweierfächer“ undefiniert; in Zeile 3 fehlt `(a_i, b_i) ≠ (0, 0)`; in Zeile 4/Zusatz 1 fehlt, dass aufeinanderfolgende Kanten an verschiedenen Ecken innerer Terme ansetzen (`c_{k-1} ≠ c_k`), `j ≥ 2` und `r₀ = 0, D₀ = j − 1` gelten. | Begriffe kurz definieren; Zeile 3 zu `a₁ b₂ − a₂ b₁ ≠ 0` (wie Zeile 4: „unabhängig“) korrigieren; in Zeile 4/Zusatz 1 `c_{k-1} ≠ c_k`, `j ≥ 2` und keine zusätzlichen Relationen in `Ω₀` ergänzen. |
| 9 | [Z. 99](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md#L99) | **Zusatz 2 („Gemeinsame Bäume sind also Pfade“):** Beweis für die 4. Relation und Erblichkeit von `x > 0` fehlt; zudem wird der Fall zweier Kanten an derselben Ecke (`[3, 2]`-Punkt) vergessen. | Für den 4-Term-Stern `ẽ ≥ 1 > 3e = 0` (also `x ≥ 1`) und für zwei Kanten an derselben Ecke `2D − D̃ ≥ 1` (also `x ≥ 1`) zusammen mit der Erblichkeit `x(Ω') > 0 ⇒ x(Ω) > 0` ergänzen. |