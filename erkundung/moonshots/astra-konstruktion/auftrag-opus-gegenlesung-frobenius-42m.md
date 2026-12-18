Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Frobenius-Schnitt bei ⟨4,2,m⟩

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-frobenius-42m.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.** `erkundung/moonshots/astra-konstruktion/chatgpt-42m-koerperabstand-frobenius.md` (Dot): R_{F_q}(⟨4,2,m⟩) ≥ 6m + ⌈4m/(27q − 1)⌉. Rahmen: `chatgpt-koerperabstand-allgemein.md` §3 (Vierer-Zweig, gegengelesen in `opus-gegenlesung-koerperabstand.md`, #1589). Zum Vergleich der analoge Schritt bei ⟨3,3,m⟩: `chatgpt-333-koerperabstand-frobenius.md` mit `opus-gegenlesung-frobenius.md` (#1618).

**Prüfpunkte.**
1. Gilt die Kostenschranke t/2 + κ pro Rückkehrschritt für eine *feste* Richtung u, also ohne den Umlauf über alle q² + q + 1 Richtungen? Nach q − 1 erzwungenen Rückkehren in D folgt T_u^q f_{v₀}(b) = f_{v₀}(b′) mit f_{v₀}(b′) ∈ J.
2. Frobenius-Identität und Brent: Führt die Gleichung unnormiert zu (z^q − z)·u^{[q]} ⊗ b = (z^q − z)·v₀^{[q]} ⊗ b′? Woher genau kommt der Faktor z^q − z (innere Zeile (1, z))? Braucht es nur, dass die linken Koeffizienten in F_q liegen? Folgt b = 0, und damit dim D ≤ (q−1)(t/2 + κ)?
3. Endbilanz 2m ≤ e + t + 3 dim D + 3κ mit κ ≤ t und t + κ ≤ 6e, also 2m ≤ (27q − 1)e/2.
4. Kurz: Trägt die Übertragung auf alle festen n ≥ 4 bei innerer Dimension zwei?

Rechne Punkt 2, wo billig, an kleinen Beispielen über GF(2), GF(3) oder einer Erweiterung nach. Programme als Anhang.

**Abbruch.** Bei der ersten Lücke in 1–3 (genau benennen) oder wenn alle Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
