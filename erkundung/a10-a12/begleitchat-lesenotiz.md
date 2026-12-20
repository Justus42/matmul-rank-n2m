Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz (Begleitchat): Opus-Bestandsaufnahme A₁₀, A₁₁, m = 12

**übernommen (Quelle).** `opus-bestandsaufnahme-a10-a12.md` (Claude Code, Opus, Pull Request 1677).

**Kern.**
- **Alle drei Werte:** Das Material spricht bei allen drei für die Untergrenze (50, 55, 60). Die Flip-Graph-Negativbefunde sind dafür kein Beleg: Opus' eigene Positivkontrolle fand den bekannten 64er bei m = 13 über GF(3) in 12 Mrd. Flips nicht.
- **m = 10:** Bei 2 ≠ 0 bleibt nur A₁₀; der Kartenbaum hat 8–10 offene Blätter, der harte Kern ist die Nichtinzidenz (f). In Charakteristik 2 bleiben A₁₀ mit L = 17 und 18 sowie B₁₀ (Prosa).
- **m = 11 und m = 12** sind mit den vorhandenen Mitteln derzeit nicht abschließbar.
- **Neuer Hebel:** der binäre Frobenius-Schritt aus der ⟨3,2,13⟩-Kette (s = 0 über F₂). Er wurde bei m = 10–12 nie benutzt. Über F₂ würden die Restlisten auf 1/2/3 Profile schrumpfen, und B₁₀ fiele.
- **Empfehlung von Opus:**
  1. kurze Prüfung, ob der binäre Schritt bei m = 10–12 wörtlich gilt;
  2. Lean für Profilbilanz und binären Schritt bei r = 49;
  3. A₁₀ über F₂ mit binären α_t (Algebra Dot, Aufzählung Claude Code);
  4. für 2 ≠ 0 die Nichtinzidenz (f).
- **Nicht empfohlen:** SAT über den ganzen Tensor, Grenzrangargumente, neue Flip-Graph-Suchen.

**Einordnung (Begleitchat).** Dots Brent-Außenquotient (`erkundung/moonshots/3213-fanokern/chatgpt-3213-brent-aussenquotient.md`) zielt auf dasselbe: Ein binärer 64er für m = 13 erzwingt in einem Zweig einen binären 49er für m = 10. R_F₂(⟨3,2,10⟩) = 50 wäre damit ein Ziel, das zwei offene Fragen zugleich voranbringt.
