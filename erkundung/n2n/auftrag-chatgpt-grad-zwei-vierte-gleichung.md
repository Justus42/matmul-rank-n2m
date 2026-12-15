Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Grad 2, die vierte Gleichung gegen den Restfall

Repo: github.com/Justus42/matmul-rank-n2m, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies:

- `erkundung/n2n/chatgpt-grad-zwei.md` (dein Bericht), besonders §1, §3.1, §3.2 und §4
- `erkundung/n2n/antigravity-gegenlesung-grad-zwei.md` (Gegenlesung durch Gemini 4 Neon: §1 trägt mit Reparatur, §3.1 und §3.2 tragen)
- `erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md`
- `erkundung/fable-grundfragen.md` §3.6

**Grundlage:** Nimm (V) in der reparierten Fassung der Gegenlesung, §1: (a) alle a_t ≠ 0, (b) (V) mit invertierbarem J(z), (c) die kubische Veronese-Auswertung hat Rang 20. Satz 2 und (Q4) gelten als gegengelesen, insbesondere 𝒦 = P + E(𝒫₂) und 14 ≤ dim 𝒲(P₄) ≤ 15.

**Ziel (eine Frage, Beweis, keine Rechnung):** Satz 2 und (Q4) benutzen die vierte Gleichung von (N4), 𝒲(c_i ⊙ d_f) = 0, nicht. Schließt sie zusammen mit 𝒦 = P + E(𝒫₂) den Restfall aus §4 aus (dim P₄ ∈ {34, 35}, zwei Zusatzrichtungen, Rang mindestens 5 der Abbildung (A/F·1) ⊗ (𝒦/P) → F^r/(P₄ + 𝒦)), oder bleibt ein widerspruchsfreies Restsystem?

**Höchstens zwei Teilfragen:**

1. Was folgt aus c_i ⊙ d_f ∈ 𝒦 = P + E(𝒫₂) für alle i und f über die Räume C = span{c_0, …, c_3} und Δ = span{d_f : f ∈ 𝒫₂}, und über E(𝒫₂) mod P? Nutze dabei, wenn du sie brauchst, die Beziehung c_i = ∂_z q_i + c₀ ⊙ q_i aus deinem §3.4, beweise sie aber zuerst ausdrücklich bei bewegtem J(z); sie ist bisher nicht gegengelesen.
2. Ist das Ergebnis von Teilfrage 1 mit (Q4+) und der Rangbedingung ≥ 5 aus §3.2 verträglich?

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand und hör dort auf; dann keine Teilfrage 2. Keine Computersuche, keine konkreten Punktlisten oder Kandidaten (Rechnungen gehen getrennt an Claude Code), keine anderen Formate, keine Folgerung für Rangschranken.

**Form:** Markdown-Datei `chatgpt-grad-zwei-vierte-gleichung.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst. Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
