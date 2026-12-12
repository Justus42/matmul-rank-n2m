Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (oder Claude Code): ε-Kalkül, Fächerbeispiel und Suche zu Frage (Q)

Außerhalb der Stufen. Lies zuerst `CLAUDE.md`; seine Regeln gelten für dich wie für jede Claude-Sitzung. Regel 1 gilt in der Form der Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste. Die Regeln 3 und 4 gelten hier nicht, die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/steigung-fuenf/claude/fable-faecher.md`: §1 (Rahmen), §2 (Fächerbeispiel), §3 (ε, σ, Schrittlemma, Lemma H), §6 (Frage (Q)) und §7 (Messauftrag C1–C7).
- `erkundung/steigung-fuenf/claude/fable-n3-zutat.md`: §1 (Bezeichnungen und die Umkehrung, mit der ein Kern zum Verfahren ergänzt wird).
- `erkundung/steigung-fuenf/pruefung-fable-faecher.md`: was schon nachgerechnet ist.
- Code und Daten als Vorbild:
  - `erkundung/steigung-fuenf/codex-schnittgraph.py` mit seinen Ladern für HK, die Sechserkerne, Kern 24 und ⟨4,2,5⟩;
  - `begleitchat-faecherbeispiel.py`.

## Aufgaben, in dieser Reihenfolge

1. **C5 aus Fable §7, Pflicht.**
   - Baue das Verfahren aus Fable §2 (⟨3,2,5⟩, 27 Terme) über F₂, F₃ und F₁₀₁.
   - Prüfe alle Brent-Gleichungen.
   - Gib aus: Δ_A, Δ_B, n_ij, s, θ, ob (U) verletzt ist, ε und σ.
   - Gelingt die Ergänzung nicht, beschreibe genau, woran sie scheitert.
2. **C1, Pflicht.**
   - ε, σ, ρ_W und ρ_R für HK3–HK8, alle 30 Sechserkerne, Kern 24 und ⟨4,2,5⟩.
   - Je Term (a_u, b_u) gegen den Rest.
   - An den Sechserkernen alle 64 Teilmengen: die minimalen mit ε > 0, und ob sie total redundant sind (W_u ⊂ Σ_{t≠u} W_t und R_u ⊂ Σ_{t≠u} R_t für jedes u).
3. **C7, Pflicht, die Hauptfrage.** Suche Gegenbeispiele zu (Q) über F₂, F₃ und F₄ mit n = 3 und ℓ ≤ 9 in der Normalform von Fable §2: (g_t, h_t, ρ_t, σ_t), Punkte e₁, e₂, e₁ + e₂.
   - Verlangt sind:
     - P₁ ⊕ P₂ ⊕ P₃ ⊕ Q direkt (Bezeichnungen nach Fable);
     - ε ≥ 1 für eine Teilmenge.
   - Beginne mit Fables Startkandidaten (Inzidenzkonfigurationen mit drei Punkten je Gerade, mindestens drei Geraden je Punkt, dreifärbbar, etwa Pappus). Danach Zufalls- oder SAT-Suche, soweit es die Zeit erlaubt.
   - Gib aus: gefundene Beispiele mit allen Daten, oder die durchsuchten Klassen und Größen ohne Fund.
4. **Optional:** C2 (ν(ψ) gegen Fables Vorhersagen), C4 (Lemma D am HK5-Rahmen und am F₄-Rahmen von HK4), C3, C6.

## Ablage

- Programm: `erkundung/steigung-fuenf/codex-epsilon.py` (Python 3, Code englisch).
- Bericht: `erkundung/steigung-fuenf/codex-epsilon.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Je Aufgabe eine Tabelle, dazu die unveränderte Rohausgabe. Marken „gerechnet (Programm)“ oder „offen“. Keine Folgerungen über allgemeine Verfahren.

## Grenzen und Abgabe

- Jeder Rechenblock dauert höchstens 30 Minuten. Keine Beweise.
- Öffne einen Pull Request an `main` nur mit den beiden Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Epsilon-Kalkül und Suche zu Frage Q“. Lesenotiz und LOG schreibt der Begleitchat.
