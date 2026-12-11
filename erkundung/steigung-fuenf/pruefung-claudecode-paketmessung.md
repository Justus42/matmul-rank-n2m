Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zur Paketmessung (`claudecode-paketmessung.md` und `.py`, PR #937)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code (Sonnet) und die Dateiliste des PR. Das Programm habe ich nicht gelesen und nicht ausgeführt.

**übernommen (Quelle)** — Zehn Verfahren bestehen die vollständige Brent-Prüfung: HK3, HK5 bis HK8, Summen, eine Mischung, HK8⊕naiv1 und die beiden Testfälle aus Fables §2.5. Die Ergebnisse sind für zwei zulässige Paare (f₀, f₁) gleich.

- Überall ist h₂ = 𝔥₂ = 0. Bei d = 0 (HK3, HK5, HK6, HK7) gilt damit die Gleichheit aus FB §2.1.
- HK8 und Summen: Jede Basisrelation hat 8 Träger und 5 Richtungen. Alle k_ω sind null.
- **Testfall η > 0:** η = 2, d = 1, u = 7, G_∞ = 1, τ_w injektiv, h = h₂ = 0.
- **Testfall B_f ≠ 0:** η = 0, d = 3, h₂ = 0, rang B_f = 2.
- HK8⊕naiv1 mit Standardbasis: τ_w ist nicht injektiv.

Alle Erwartungen aus FB treffen zu. Die Nullität h ist numerisch über vier t-Werte bestimmt und stimmt mit dim R − rk 𝓛_f überein.

**hergeleitet (Prosa)** — Die Messung bestätigt Programm und Formeln, einschließlich der beiden Testfälle mit η > 0 und B_f ≠ 0. Über (VD₀) sagt sie nichts: Alle Verfahren haben ℓ ≤ m, und dort gilt h₂ ≤ 4η + d ohnehin (FB §2.0). Ob der Lift-Term bei d > 0 nötig ist (𝔥₂ > h₂), zeigen die Daten nicht, weil 𝔥₂ überall null ist. Ein echter Prüfstein bleibt ein nicht zerfallendes Verfahren mit einer Relation kleinen Trägers. Solche haben wir nicht. Der kleinste Relationsträger der Daten (8 Geraden, 5 Richtungen) liegt knapp oberhalb der Größe, die ChatGPT mit (V5) ausgeschlossen hat (höchstens 7).
