Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung von Astras Ungleichung der zweiten Differenz bei ⟨3,2,m⟩

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/opus-gegenlesung-zweite-differenz.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.**
- `erkundung/moonshots/openrouter/astra-32m-obere-steigung.md` (Astra), §§1–3 und §4 so weit nötig. Behauptet ist für jede exakte Zerlegung von ⟨3,2,m⟩ mit r = 5m − k Produkten: 2k ≤ dim H₂ − 2 dim H₁ + dim H₀ (Ungleichung (10)). Außerdem gilt (2): Die zweite Differenz ist höchstens τ, die Dimension des Anteils, der sich nicht auf Kegelschnitte lokalisieren lässt. Zusammen folgt r ≥ 5m − τ/2.
- `erkundung/moonshots/chatgpt-486er-produktraum.md` (Dot), nur die Zahlen zum Astra-Schnitt (§2) und die Faser-Folgerung (§3). Das Skript hat der Begleitchat schon ausgeführt.

**Prüfpunkte.**
1. **§2.1 Normalisierung:** D(E₀₀) = I über einem unendlichen Erweiterungskörper, die Identitäten (5), dim U = m, dim ker W = 2m − k.
2. **§2.2:** dim E ≥ s + k und dim P ≥ s + 2k. Stimmt der Zielraum ker W / J mit Dimension m − k − s?
3. **§2.3, die zentrale Injektion Φ:** Ist sie wohldefiniert und injektiv? Insbesondere: Liegen ι₁(u), ι₂(v), ι₀(w) in verschiedenen Ausgabezeilen? Ergibt (5) wirklich 0 = ι₁(u) + ι₂(v) − ι₀(w)? Folgt daraus Ungleichung (10) in jeder Charakteristik?
4. **§3, Kegelschnitt-Lokalisierung:** Gelten (11)–(13), gilt U_Q ⊆ N, und folgt (2) mit generischen a, b?
5. **Abgleich mit dem 486er:** Ist (99, 189, 297) mit zweiter Differenz 18 = 2 · 9 genau Gleichheit in (10)? Ist Dots Faser-Folgerung („jede Zerlegung im alten Produktspann braucht ≥ 486“) schlüssig?
6. **Kurz, als Einschätzung:** Liefert (10) zusammen mit einer oberen Schranke für die zweite Differenz aus Brent eine Untergrenze für die Steigung? Wo würde man ansetzen? Keine Ausarbeitung.

Rechne, wo billig, die Ungleichung (10) an kleinen bekannten Zerlegungen nach. Beispiele: ⟨3,2,m⟩ mit 5m Termen (Hopcroft–Kerr), dort ist k = 0; die Zerlegungen bei m = 13–16 aus `lean/MatMulRank/` (Zertifikate), dort ist k ≥ 1. Programme als Anhang.

**Abbruch.** Bei der ersten Lücke in 1–4 (genau benennen) oder wenn alle Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
