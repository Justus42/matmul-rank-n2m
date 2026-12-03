Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu gemini-14 (Charakteristik 2, m = 9, Fall A, Y↔Ω-Kopplung)

Gegenstand: `gemini-14-char2-m9-kopplung-fragmente.md`, vier Python-Ausschnitte aus Geminis Denkschritten. Die Antwort wurde abgebrochen, die Prosa dazu fehlt. Gelesen vom Chat außerhalb des Projekts am 03.12.2026, mit `gemini-13-char2-m9-fallA.md` als Bezug.

**Ergebnis der Lesung:** Die Ausschnitte enthalten weder einen Ausschluss von Fall A noch eine vollständige Gleichungsliste. Sie enthalten zwei wiederholbare Rechnungen, eine bedingte Folgerung und zwei Voraussetzungen ohne Herleitung.

## Nachgerechnet

Läufe mit `python3 -I -B <Datei>`, nur Standardbibliothek, je unter einer Sekunde, Exitcode 0.

- **Ausschnitt 1:** Ausgabe `rank Sym^3: 10`, `rank J|_Omega: 8`, `rank K'|_Omega: 10`. Dasselbe mit den Startwerten 2 bis 6 statt 1. Das ist ein Beispiel über GF(64) mit der einen aufgeprägten Relation a₁c₂² + c₁² = 0 auf Ω, keine allgemeine Aussage.
- **Ausschnitt 4:** Ausgabe `Desargues 10 lines Sym^3 rank: 9`. Dasselbe mit den Startwerten 1 bis 8 statt 99. Die zehn Geraden einer Desargues-Konfiguration (Schnitt der zehn Ebenen durch je drei von fünf Punkten des P³ mit einer Ebene) liegen in allen neun Läufen auf einer dualen Kubik. Verlangt man wie in gemini-13, dass Sym³(c₁, c₂, Δ) auf Ω Rang 10 hat, scheidet diese Konfiguration als Geradenkonfiguration aus. Nur über GF(64) gerechnet, keine Herleitung.
- **Ausschnitt 2, Formel für L:** Mit T(f·h_Y) = f·v(h)|_Y, v(h) = π(h) + b₀h, und den Bedingungen (a) bis (e) aus gemini-13 gilt L = M∘T mit L(f·h_Y) = (D_c f)(a^Ω)·h_Ω, D_c = c₁∂_X + c₂∂_Y. Von Hand: D_c(1) = 0, D_c(X) = c₁, D_c(Y) = c₂, D_c(X²) = D_c(Y²) = 0 in Charakteristik 2, D_c(XY) = c₁Y + c₂X, an der Stelle a^Ω also Δ. T ist auf W wohldefiniert, sobald v(h₀) + a₁²v(h₁₁) + a₂²v(h₂₂) = 0 auf Y gilt, weil K₂(H) eindimensional ist und c₁, c₂ auf Y verschwinden.
- **Ausschnitt 3, Zwei-Punkte-Rechnung:** Unter den beiden Voraussetzungen unten stimmt die Rechnung. In Koordinaten mit L_ω: Y = 0 ist m_ω(0, 0, f₂) = λ·f₂(a, 0). Liegen höchstens zwei Punkte x₁, x₂ von Y auf L_ω, so verschwindet f₂ = (X + x₁)(X + x₂) auf allen Fasern über L_ω; m_ω verlangt dann a ∈ {x₁, x₂}, und l_ω gibt λ·c₁·(x₁ + x₂) ≠ 0. Mit einem oder keinem Punkt geht dieselbe Rechnung mit f = X + x₁ bzw. f = 1. Also bräuchte jede der zehn Geraden L_ω mindestens drei verschiedene Punkte von Y.

## Ohne Herleitung in den Ausschnitten

- **T blockdiagonal, also T(W_p) ⊆ W_p.** Aus T(f·h) = f·T(h) für Grad f ≤ 2 folgt nur, dass T auf (H·P₁)|_Y mit A₁, A₂ vertauscht. Die Faserprojektoren sind Polynome höheren Grades in A₁, A₂. Ob T auf ganz W mit A₁, A₂ vertauscht, steht nirgends.
- **„m_ω ist auf den Fasern über L_ω getragen“.** In Ausschnitt 3 steht das als Bedingung („IF“). Sicher ist nur: m_ω und l_ω verschwinden auf ℓ_ω·P₁·H_Y mit ℓ_ω = c₂X + c₁Y + Δ, denn ℓ_ω(a^ω) = 0 und D_c ℓ_ω = 2c₁c₂ = 0. Das ist schwächer, weil K′ unter A₁, A₂ nicht invariant ist (K″ = K′ ⊕ K^Ω).
- **dim J₀ ≥ 1 + e_K, dim J₀ ≤ 4, rk Ψ ≤ dim J₀ − 1 − e_K ≤ 3** (Ausschnitt 4, als früher hergeleitet bezeichnet). Ψ und e_K sind in den Ausschnitten nicht erklärt; die Herleitung liegt nicht vor.

## Was daraus folgt

- Für gemini-13 ändert sich nichts: Fall A bleibt auf die Quadratrelation h₀ + a₁²h₁₁ + a₂²h₂₂ = 0 reduziert und offen.
- Hielte man beide Voraussetzungen für gegeben, bliebe eine endliche Frage: N Punkte von Y (N zwischen 9 und 17, Faserdimensionen 1 oder 2 mit Summe 17) und zehn Geraden mit je mindestens drei dieser Punkte, deren Koordinaten (c₂, c₁, Δ) nicht auf einer Kubik liegen. Desargues erfüllt das nicht.
- Vor einer Suche wären die beiden Voraussetzungen herzuleiten oder zu widerlegen.
