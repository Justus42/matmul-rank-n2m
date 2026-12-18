Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Körperabstand ⟨3,3,m⟩ und Astras Hindernisse

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-koerperabstand-333.md`, und öffne einen Pull Request an `main`. Der Titel nennt Gegenstand, keine Zahlen und keine Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Teil A (Hauptteil).** `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-333.md` (Dot): R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈c(q)m⌉, c(q) = 3/(8A_q + 5). Eingang ist `erkundung/fable-333-plus-eins.md` mit (Bil), (L12), (MAC2), (AS); den Zusammenhang zu B-044 zeigt `erkundung/story/opus-gesamtdarstellung-plus-zwei.md` (R21).
1. Gelten (Bil), (L12), (MAC2) und (AS) in Fables Bericht für beliebigen Überschuss e, oder stillschweigend nur für e = 1 (bzw. kleines e)? Benenne für jede Aussage die Stelle, an der sie bewiesen wird, und jede Annahme über e oder m.
2. Klassenzählung: Bleiben gleiche projektive Klassen der linken Faktoren nach dem generischen Schnitt über F = K(z₁, z₂) gleich? Reichen höchstens M_q = (q⁹ − 1)/(q − 1) Klassen für eine homogene Relation Π vom Grad N mit C(N+2, 2) > M_q?
3. (AS) mit dieser Relation: Darf Π Koeffizienten in F haben? Gilt (AS) für Grad N (beliebig groß), auch in Charakteristik 2 und für reine Charakteristikpotenzen? Folgt C_{N−2} = 0?
4. Kette und Endrechnung: dim V_j ≤ (j+1)g/3 aus (MAC2), die Teleskopsumme, 2s ≥ 3m − e − g, g ≤ 4e, Ergebnis 3m ≤ (8A_q + 5)e und c(2) = 9/3959.

**Teil B (kurz, nur Urteil je Punkt).** `erkundung/moonshots/openrouter/astra-zweiter-term-oben.md` (Astra): §3.2 (dim(W + Σ x_jW) ≥ m + m^{1−1/h} über Loomis–Whitney, insbesondere die Modulkomponenten) und §4 (Kommutator-Lemma ρ ≥ m/(4⌈√(2m)⌉), insbesondere Ungleichung (8)). Rechne das Lemma, wo billig, an kleinen Zufallsbeispielen nach (z. B. Optimierung von ρ für kleine m ist nicht verlangt; prüfe nur die Teilaussagen (7) und (8) an Beispielen).

Programme als Anhang. **Abbruch:** wenn Teil A beurteilt und Teil B mit je einem Satz versehen ist. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen, Kurztabelle oben. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
