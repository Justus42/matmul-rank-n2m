Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning high): gebündelte Gegenlesung

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`). Du bist Prüfer: Lies nur Abschnitt 5 von `PROTOKOLL.md` und die Dateien der Positivliste. Prüfe jeden Punkt einzeln. Urteil je Punkt: „trägt“, „trägt mit Lücke (Art)“ oder „trägt nicht (Gegenbeispiel oder fehlender Schritt)“.

## Positivliste

- `erkundung/format-npm/fable-critical-pairs.md`
- `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1)
- `erkundung/format-npm/antigravity-stapleton-potential.md`
- `erkundung/format-npm/opus-ch-luecken.md`
- `erkundung/format-npm/chatgpt-333-schwelle.md`
- `erkundung/format-npm/chatgpt-333-unter-28.md`
- `erkundung/format-npm/chatgpt-333-schwelle-16.md`
- `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md`
- `erkundung/format-npm/fable-delta-positiv.md`
- `erkundung/format-npm/chatgpt-schwellenrand.md`
- `erkundung/format-npm/opus-plus-zwei-ueberall.md`
- `erkundung/format-npm/chatgpt-quadratischer-preis-hasse.md`
- `erkundung/format-npm/chatgpt-rt-verschaerfung-l5-l6.md`
- `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`

## Punkte, in dieser Reihenfolge

1. **Neuer Filter (RT) und (RI)** (`fable-critical-pairs.md` §§5.1–5.4). Prüfe die Prüfpunkte 1 bis 6 aus §10 der Datei. Zentral: Enthält span{β_t : t ∈ I} den Raum V* ⊗ U* für beliebige I? Ist ρ in den Restlisten (`opus-ch-luecken.md`) wirklich das Maximum über alle x? Hat die Einschränkung von M höchstens den Rang B_*? Ist die Fallliste in §5.4 vollständig? Folgt daraus, dass alle Restprofile von L1 und L3 für jedes m ≥ 5 fallen?
2. **⟨3,3,m⟩ ab 18** (`chatgpt-333-unter-28.md` §§2–3). §2: Liegen beide Kopien im selben konstanten Bild? Gilt (P) für alle Richtungen über dem algebraischen Abschluss? Ist das Büschelargument bei m = 19 richtig? §3: Liegt der Polynombildraum in (DK) wirklich in einem Kanal der Dimension m?
3. **⟨3,3,m⟩ ab 16** (`chatgpt-333-schwelle-16.md` §§1–2): Kürzung eines gewöhnlichen Blocks (K) und die Rückkehrbilanz (R), samt C₀ ⊆ ker F_x.
4. **L6** (`chatgpt-schwellenrand.md`, Zeile zu L6 und §5; `opus-plus-zwei-ueberall.md` §§1 und 3): Gilt die Reduktion auf (u, q, s) = 0 in ganz L6 für p ≥ 4, in der Reihenfolge (K-P+) → u = 0 → (Q-out) → s = 0 → (1) → δ ≥ a → q = 0?
5. **Quadratischer Preis in Charakteristik 2** (`chatgpt-quadratischer-preis-hasse.md` §2): Ist der Rangschritt mit der Auswertung auf der dualen Basis für die Diagonalterme vollständig?

6. **Verschärfung von (RT)/(RI) für L5 und L6** (`chatgpt-rt-verschaerfung-l5-l6.md`): Gilt a·k_ν ≤ d_ν bei ρ = d < am über die Erweiterung I ⊆ I′ (§1)? Gilt j_ν ≥ d_ν und damit ψ ≤ ⌊j/a⌋ (§2)? Trägt die Eingangszeile w ≤ −1 und Δ ≤ d − 1 im reduzierten Profil? Ist die Schlussrechnung (§3) ganzzahlig richtig?

Bleibt dir nach Punkt 1 kein Raum mehr, liefere Punkt 1 vollständig und nenne die übrigen als nicht geprüft.

## Form

Schreibe `erkundung/format-npm/antigravity-gegenlesung-buendel-1218.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil und keine Zahlen. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Danach eine Tabelle: Punkt, Urteil, Begründung in einem Satz. Dann je Punkt die Einzelheiten.
