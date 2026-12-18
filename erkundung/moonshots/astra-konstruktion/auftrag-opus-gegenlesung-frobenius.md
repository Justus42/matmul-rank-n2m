Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Frobenius-Schnitt bei ⟨3,3,m⟩ über F_q

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-frobenius.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.** `erkundung/moonshots/astra-konstruktion/chatgpt-333-koerperabstand-frobenius.md` (Dot): R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈m/(8q − 3)⌉. Eingang ist Fables Rahmen in `erkundung/fable-333-plus-eins.md` §§1, 3, 4. Dass (Bil), (L12) und (MAC2) für beliebiges e gelten, ist in `opus-gegenlesung-koerperabstand-333.md` (#1596) gegengelesen; das darfst du übernehmen.

**Präzisierung von Dot (vor dem Lesen beachten).** Frobenius wird nur auf die linken Termwerte angewandt, nicht auf die rechte Eingabe. Aus f^q w ∈ J folgt b(η′) = f^q b(η). Weil die linken Koeffizienten in F_q liegen, ist a_p(x)^q = a_{p^{[q]}}(x^{[q]}). Damit darf man Brent zweimal mit demselben neuen Schnitt p^{[q]} anwenden, aber weiterhin mit den ursprünglichen rechten Eingaben η, η′. Beide müssen nicht im Kern des neuen Schnitts liegen. Erst das erzwingt die Gleichheit der Ausgaben bei zwei unabhängigen linken Richtungen. Prüfe genau diese Lesart.

**Prüfpunkte.**
1. **Kette D_j:** C₁ ⊆ D₁ ⊆ C₀, also codim ≤ g nach (L12). Die Abbildung D_j/D_{j+1} → D_{j−1}/D_j, w ↦ fw, ist wohldefiniert und injektiv. Daraus folgt dim D_{q−1} ≥ s − (q−1)g. Prüfe auch, ob f Nullkoordinaten haben darf, und wie f genau definiert ist (Koordinaten a(x₁)_t / a(x₀)_t).
2. **f^q w ∈ J:** Folgt das aus f^{q−1}w ∈ C₀ und der Definition von C₀?
3. **Frobenius-Identität:** Gilt koordinatenweise a_{p′}(x₀^{[q]}) · b(η′) = a_{p′}(x₁^{[q]}) · b(η) mit p′ = p^{[q]}? Benutzt das nur, dass die linken Koeffizientenmatrizen über F_q liegen? Wie genau hängen u, x₀, x₁ und die Frobenius-Twists zusammen?
4. **Brent-Schluss:** Ergibt die volle Brent-Identität x₀^{[q]} ⊗ p′η′ = x₁^{[q]} ⊗ p′η? Daraus p′η = 0. Sind p und p′ unabhängig? Ist dann η auf m Dimensionen beschränkt, sodass s − (q−1)g ≤ m?
5. **Endrechnung:** Mit 3m ≤ 2s + e + g und g ≤ 4e folgt m ≤ (8q − 3)e.
6. **Kurz:** Trägt die Übertragung auf alle n, p ≥ 3 über Zeilen- und Spaltenelimination? Gilt die Behauptung über die Oberseite 6 + 24/q (Injektivität der Auswertung im homogenen Grad q auf dem vollen Gitter)?

Rechne, wo billig, an kleinen Beispielen nach, etwa Punkt 3 über GF(2) und GF(3) mit Zufallsmatrizen. Programme als Anhang.

**Abbruch.** Bei der ersten Lücke in 1–5 (genau benennen) oder wenn alle Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
