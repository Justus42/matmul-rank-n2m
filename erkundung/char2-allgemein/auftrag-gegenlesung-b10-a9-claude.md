Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gegenlesung zu B₁₀/B₁₁ (Δ_A = 2) und zu A₉ (u_Ω = 7)

Modell: **Claude Code, Opus 5.5, Denkstufe hoch**, in einer frischen Sitzung. Ergebnisdatei: `erkundung/char2-allgemein/gegenlesung-b10-a9-claude.md`, als Pull Request an `main`. Höchstens zwei Rechenblöcke zu je 30 Minuten.

Beide Texte stammen von ChatGPT (OpenAI). Du liest sie als Modell einer anderen Familie unabhängig gegen. Übernimm nichts ungeprüft.

## Leseliste (nur diese Dateien)

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md` (Teil 1)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (Teil 2)
- als Grundlage: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (§0–§2, §6.1, §9), `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` (§1–§3), `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (§0, §1.3, §2, §3) und `erkundung/char2-allgemein/openrouter/astra-a-familie.md`

Nicht öffnen: die Dateien `pruefung-*.md`, `gegenlesung-*.md`, `LOG.md`, `STATUS.md` und `erkundung/lage-n2m.md`.

## Teil 1: B₁₀ und B₁₁ bei Δ_A = 2, Charakteristik 2

1. §2: Ist dim 𝒟 = 2 mit injektiver erster Projektion (U = 0)? Trägt die Gram-Identifikation bei Überschuss zwei, insbesondere die Funktionale zu (G10)?
2. §3: die Ratio-Sättigung (13) und die gemischte Koszul-Identität (15). Gilt die Sättigung wirklich nur bei Δ_A = 2, wie §6 sagt?
3. §4 und §5: die Ausschlüsse B = 2, R = 0 und B = 1, R = 1 bis zum Schluss c₁(a₂ − α)h₀ = 0 bzw. c₂(a₁ − α)h₀ = 0 gegen die c-Injektivität auf H. Wo wird der Lift auf W = V₀ ≠ 0 benutzt?
4. §8: Führe das Abzählskript aus und vergleiche mit der Rohausgabe.

## Teil 2: A₉ bei u_Ω = 7, Charakteristik 2

1. §3: die lokale Defektabrechnung (C13) und die Tabelle, insbesondere A_n(U_L) = D⁺ und dim(U_L ∩ X_L) = 3 − ρ.
2. §3.1: die Nullstellenaussagen zur Vektorquadrik (C14) für ρ = 1, 2, 3, darunter die Behauptung, dass die Begleitmatrix bei ρ = 1 zwei verschiedene Eigenwerte hat.
3. §3.2: die Trägerschranke (C16) und (C17)–(C19), insbesondere warum Q kein Y-Blockpunkt sein kann.
4. §5.1: das Operatorargument im scharfen Fall b = 8, f = 4 (skalare Operatoren auf Zweierblöcken mit drei Eigenlinien, gleiche Paare (τ, η) auf K, Lage von Q).
5. §4 und §5.2: Rechne alle ganzzahligen Kapazitäts- und Kostenschranken mit einem Skript nach. Das Skript soll für jeden Fall die Annahmen (Zahl der Zweierblöcke, Punkte außerhalb, Abzüge an Schnittpunkten) ausdrücklich aufzählen und die Ungleichung prüfen.

Wo möglich, exakte Rechnung an kleinen Beispielen über GF(4) oder GF(8).

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (wo genau).
- Skripte mit Code und Rohausgabe in der Ergebnisdatei. Commit-Betreff und PR-Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Fremdmodell-Anfragen, keine Subagenten.
