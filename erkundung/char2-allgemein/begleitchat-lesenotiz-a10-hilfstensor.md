Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: A₁₀, Hilfstensoren und kubische Sättigung

Bericht: `chatgpt-a10-hilfstensor.md` (ChatGPT, nur Prosa, Lesestand cc2afa13). Justus hat ihn außerhalb eines Auftrags eingereicht.

**Ergebnis laut Bericht:** Kein Ausschluss von A₁₀, keine neue Schranke. Zwei Angriffe über Hilfstensoren sind negativ:
- Der Paartensor X: Sein Funktionalwert ist höchstens 9m², bei m = 10 also 900. Das Budget ist binom(49, 2) = 1176, der Angriff greift also nicht.
- Der gerichtete Fehlertensor: Er ist bei g = d = 0 identisch null.

Positiv ist nur die kubische Sättigung:
- Der Kern von E₃ → C ist genau 𝒫₁ · span(R₁, R₂).
- dim HP₃ = 29.
- C/HP₃ wird durch den Punkt {L₁ = L₂ = 0} beschrieben.
- Dazu kommt die Rückkehrformel Θ(j_α) = π(z)L_α(a) + zL_α(b) auf Ω.

**nachgerechnet:**
- dim E₂ = 3 · 6 + 3 = 21 gegen dim S = 19, also Kern 2.
- dim E₃ = 3 · 10 + 6 = 36 gegen 30, also Kern 6 = 3 · 2.
- Das z-Bild hat Dimension 3 + 3 − 1 = 5, damit dim HP₃ = 30 − 1 = 29.
- 9 + 2 = 11 = |Ω|.
- binom(79, 2) = 3081.

**Neuheit (Abgleich des Begleitchats, ohne Beweiskraft):** Die beiden Linearformen und der Punkt P_* = {ℓ₁ = ℓ₂ = 0} sind schon in AF §4.1–4.2 enthalten, wie `chatgpt-a10-chart-landkarte.md` sie übernimmt (dort ℓ_i, κ, P_* = (1:0:0)). Neu sind nur drei Punkte:
- die Unabhängigkeit der sechs Produkte X_iR_α, also die volle Sättigung in Grad 3;
- dim HP₃ = 29;
- die Rückkehrformel.

Keiner davon liefert eine siebte kubische Relation. Der Bericht empfiehlt selbst, nur dann weiterzumachen, wenn sich eine neue Kopplung findet.

**Folge:** Kein Folgeauftrag und keine Gegenlesung. Der Bericht dient als Beleg dafür, dass Hilfstensoren dieser Art bei A₁₀ nicht greifen.
