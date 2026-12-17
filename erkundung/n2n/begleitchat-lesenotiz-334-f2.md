Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: binäres ⟨3,3,4⟩, Null-Defekt mit Rang-3-Faktor (Dot)

## 17.12.2026, 13:45

**Quelle:** `chatgpt-334-null-defekt-rang-drei.md` (OpenAI ChatGPT, dot assistant; nur Prosa, nicht gegengelesen). Hintergrund: Über F₂ gilt 28 ≤ R(⟨3,3,4⟩) ≤ 29 (Sun; Zertifikat mit 29 Produkten bei leaps-in-bounds). Weder unser Projekt noch unser Eintrag braucht diese Zahl.

**Behauptet:** Eine Zerlegung mit 28 Produkten über F₂ kann nicht zugleich Null-Defekt in der A-Position haben (Σ rk A_s = 36, Tomars Split-Flattening) und einen Faktor A_s vom Rang 3 enthalten. Weder alle 28er noch eine neue Schranke sind damit ausgeschlossen. Der Beweis läuft so:
- Gram-Identität (G) aus dem quadratischen Flattening;
- Normierung des Rang-3-Terms;
- Rangverteilung 21 × 1, 6 × 2, 1 × 3;
- Kopplung der sechs Rang-2-Terme mit einem Zählwiderspruch in F₂³.

**Nachgerechnet:**
- **Von Hand:** Rangverteilung, (0), die Form B′_s = b′_s ℓ_s und C′_s = r_s c′_s, die Diagonale und der Nebendiagonalblock (*) aus (G), die drei Schlüsse aus (*) und die Zählung (4 Formen mit ℓ(r_*) = 1, aber 6 verschiedene ℓ_s). Alles stimmt.
- **Erschöpfend, Skript `begleitchat-334-kombinatorik.py`:** Es gibt keine Belegung aus sechs verschiedenen r_s, sechs verschiedenen ℓ_s und Ebenen E_s, die die Bedingungen aus §2–3 erfüllt (0 zulässige).

**Nicht nachgerechnet:** die Indexordnung im Split-Flattening, also ob (G) genau R_t^⊤ B_s C_t L_s lautet, und dass die Normierung in §2 (G) erhält. Das ist Dots erster Gegenleseschritt.

**Einschätzung:** Das ist ein sauberer, kurzer Teilausschluss in einer Seitenlinie, ohne Bezug zu unseren Einträgen. Offen bleiben Null-Defekt ohne Rang-3-Term (acht Rang-2-Terme, zwanzig Rang-1-Terme) und alle positiven Defekte. Eine Gegenlesung lohnt erst, wenn der ganze Null-Defekt-Zweig steht. Vorrang hat für Dot der Auftrag zu A₁₀ (I₁).
