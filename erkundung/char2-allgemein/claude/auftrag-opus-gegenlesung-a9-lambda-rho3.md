Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-lambda-rho3.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-lambda-rho3.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

ChatGPT meldet für A₉ (u_Ω = 7, dim D = 1, Charakteristik 2) bei ρ = 3 den Λ-Satz: keine minimale Paarrelation mit Träger in Λ und Nebenzielgraph K₄ oder K₅ ohne zwei disjunkte Kanten. Daraus r ≤ 7 und R ∩ F^Λ = 0 (LR10). Neu ist die Übertragung der Fernvektoren mit A_{n_H}^{−1} auf eine defekte Gerade H und die Spezialisierung bei x = γ_A.

## Kontrollpunkte

1. **§1:** G §2 benutzt ρ nicht; die Reduktion auf K₄ und K₅ ohne Matching bei ρ = 3 (FP1 bis FP8 ohne den 𝒞-Schritt).
2. **LR3 und §2.1:** Alle Kantenziele liegen in K; die Zielkosten sind disjunkt von den Knotenkosten; dim V ≥ 18.
3. **§2.2:** Alle Markierungen des K₄ liegen in K (k_P ≠ 0 an Grad-drei-Knoten); LR4 bis LR6, insbesondere π_{n_H} v_L^H = π₀ w_L = 0 und die reine Tensorform Q_L² ⊗ ν_L.
4. **LR7:** dim W_H = 8 (Spurkontraktion vom Rang eins), Direktheit von span(v_L^H) und X_H, also d_H ≤ 2.
5. **LR8, LR9:** die Blockgleichung A_{n_H} h_H = s_H K₂, die drei verschiedenen Schnittpunkte Q_L, die Quartikprojektion modulo Fν_H, auch wenn Q_L im Unendlichen liegt oder mit einem Y-Punkt auf H zusammenfällt.
6. **LR10:** r ≥ 8 ⇒ minimale Teilrelation mit s ≤ 8 vom ausgeschlossenen Typ; R ∩ F^Λ = 0; welche Fälle (r, t, e) bei ρ = 3 übrig bleiben.

Rechenblock, falls sinnvoll: LR6, LR7 und die Quartik-Unabhängigkeit aus LR9 an Zufallsdaten über GF(4) und GF(8) prüfen, einschließlich eines Q_L im Unendlichen.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-rho3.md` (Übersicht, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` §0 bis §3
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md` §2
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 und §3
- bei Bedarf: `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
