Außerhalb der Stufen, ungeprüft, kein Status.

# V-SS: Bei Ersparnis eins über F₂ Schlupf und fehlende Punktdirektheit unterhalb von m = 16 ausschließen

- **Ziel:** Die beiden Lücken aus `erkundung/moonshots/claude/fable-sechzehner-satz.md` §8.2 (e_tot ≥ 1) und §8.3 (Schlupf σ > 0) für k = 1 schließen oder verkleinern, ohne R₂(m) = 5m für m ≥ 10. Gehört zu keiner Stufe. Auftrag: `erkundung/moonshots/auftrag-opus-sechzehner-schlupf.md`. Bericht und Programme: `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` und der gleichnamige Ordner.
- **Idee:**
  - Lücke 2 (Schlupf), drei Wege:
    1. **Aussage C ohne Straffheit.** Die Rechnung „Koszul-Syzygie senkrecht auf N(x)“ (Fable §3.2) für Ω-Relationen eines nicht straffen Verfahrens wiederholen und so h\* ≥ b auch dort gewinnen.
    2. **Zur Hülle übergehen.** R̂ = Π⁻¹(D₁ × D₂ × D₃) wird von Rang-eins-Tensoren aufgespannt (Fables Hüllensatz) und hat einen Produkt-Pfadraum. Hoffnung: Die straffe Maschine auf R̂ anwenden.
    3. **Basis wechseln.** Eine Basis desselben Spanns mit σ₁ = 0 suchen; dann wäre sie straff (Bericht S2) und Satz G griffe.
  - Lücke 1 (Punktdirektheit), im Restfall b = 1, drei Wege:
    4. **Verdrehte Realisierung.** Aus Aussage A mit v₀ an binären Punkten Stellenmengen S_v mit Gruppensummen (v·P) w_P gewinnen und mit ihnen den Gruppenrang über die Bilanzgrenze heben (Fables Wiedereinstieg (b) in `V-SZ-sechzehner-satz.md`).
    5. **Zählen mit Defektgleichungen.** Die Gleichungen der Gruppen von T und die linearen Abhängigkeiten der Defektwerte w_P = x(P) + x₀ zusammen gegen 2|Ω| − m stellen.
    6. **Singleton in allen Farben.** b ≤ δ_c − 2 auch für die beiden Farben ohne Defekt auswerten.
- **Woran es scheiterte:**
  1. In jeder Basis eines Spanns mit g = 0 und θ ≥ 1 ist σ₁ ≥ θ ≥ 1 (Bericht §2). Die Klassen der Ω-Stellen sind dann abhängig. Fables Schluss von (4) auf (5) braucht ihre Unabhängigkeit (T2); ohne sie verliert man bis zu σ₁ Relationen. Dazu ist ohne V = ∏ D_c nicht bekannt, ob die Transporter farbunabhängig sind.
  2. R̂ hat die Länge r + θ = 5m − 1 + θ ≥ 5m. Es spart nichts, und alle Schranken der straffen Maschine sind dort leer. Das deckt sich mit `V-M13-beweisarchitektur.md` (Astras Datensatz in der Hülle).
  3. σ₁ ≥ θ gilt in jeder Basis; σ₂ und θ hängen nur vom Spann ab. Ein Basiswechsel kann σ₁ nicht unter θ drücken. Das deckt sich mit `V-M13-beweisarchitektur.md` Nr. 1 (Basiswechsel von 13.3 nach 13.2).
  4. Bei b = 1 ist die Stellenabbildung surjektiv auf den Summenkern. Die S_v existieren dann von selbst und tragen keine Information, die nicht schon in der Surjektivität steckt. Sie sind keine Verfahrensrelationen (Pfadbild Σ_{v·P=1} P ⊗ x(P) ≠ 0 im Defektkanal).
  5. Bei b = 1 ist der Raum aller Abhängigkeiten der rechten Werte genau das Bild der lokalen Kerne (Dimension m + 2 auf beiden Seiten, Bericht §7). Jede Gruppen- oder Defektgleichung liegt darin. Die Bilanz ist also eine Gleichung und kann keinen Widerspruch liefern.
  6. In den Farben ohne Defekt ist δ = 6 bis 8, die Schranke b ≤ δ − 2 ist leer.
- **Was man daraus lernt:**
  - Lücke 2 ist bei k = 1 und m ≤ 15 genau die Klasse g = 0, θ ≥ 1; der übrige Schlupf ist eine Basisfrage und wegtauschbar. Ein Fortschritt braucht eine Aussage über θ selbst, etwa Fables Gerüst (K1)–(K8), (A1)–(A6) mit der Aufzählung P4.
  - Lücke 1 ist unter der Induktionsvoraussetzung auf wenige Profile mit einer einzigen Ω-Relation geschrumpft. Zählen trägt dort nicht mehr; nötig ist (S) für Teilfamilien mit Defekt oder eine endliche Aufzählung (T vom Keimtyp oder mit elf Gruppen, drei Punkte in der Defektfarbe, ein Aff3- oder Aff4-Defekt an mindestens sechs Punkten, höchstens fünf weitere Stellen).
- **Nicht abgedeckt:** k ≥ 2; Spanne mit g ≥ 1 (bei k = 1 erst ab m = 16 möglich); die Profile bei m = 15 mit b = 2.
- **Runde und Datum:** außerhalb der Stufen, 24.12.2026.
