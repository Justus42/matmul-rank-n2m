Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei ρ = 3, der Fall (r, t, e) = (7, 1, 2)

Ergebnis als neue Datei `chatgpt-a9-sieben-eins-zwei.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-lambda-rho3.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- **Dein Bericht `chatgpt-a9-lambda-rho3.md` (LR):** Bei ρ = 3 gilt r ≤ 7 und R ∩ F^Λ = 0 (LR10); die Projektion R → F^{Ω∖Λ} ist injektiv, bei r = 7 ein Isomorphismus.
- **Opus-Gegenlesung `opus-gegenlesung-a9-lambda-rho3.md`:** Alle sechs Kontrollpunkte tragen. Bei ρ = 3 bleiben 24 Tripel mit r ≤ 7, t ≥ 1, e ≤ 2; mit t = 1 nur (7, 1, 2). Nicht nachgeprüft ist der FE-Eingang „[a_L] kein Y-Punkt“ (DQ §5.1).
- **RE (`chatgpt-a9-rho3-ersatz.md`) mit Opus-Gegenlesung:** (RE5) bis (RE9) tragen; Indexunabhängigkeit von H nachgetragen; (RE9) verschärft (a_P(c;x) paarweise verschieden).
- Zwei nichtdefekte Ausnahmegeraden, eine defekte Gerade L_*, sieben Λ-Geraden.

## Ein Ziel

**Schließe (7, 1, 2) bei ρ = 3 aus, oder nenne genau, woran es scheitert.** Zwei Teilfragen:

1. **Kompensation.** Bei r = 7 ist R ≅ F^{{L_*, E₁, E₂}}, also gibt es zu jeder Vorgabe der Werte auf der defekten Geraden und den beiden Ausnahmegeraden genau eine Relation. Was erzwingen die drei Basisrelationen (Wert 1 auf genau einer der drei Geraden) jeweils auf ihrem Λ-Teil? Ansatzpunkte: (RE9) mit c_* ≠ 0 (Deckung von K), die Übertragung mit A_{n_H}^{−1} aus LR4 bis LR9 auf L_* als H, die Kosten der Ausnahmegeraden aus DQ, das Blockbudget dim V = 17.
2. **Reichweite.** Nur wenn Teilfrage 1 schließt: Welche der übrigen Tripel (7, t, e) mit t ≥ 2 und welche mit r ≤ 6 fallen mit demselben Argument? Eine Liste genügt.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand, den genau fehlenden Satz und den kleinsten Teilfall (etwa nach d_{L_*} oder der Lage der Ausnahmegeraden), an dem er scheitert. Keine Profil-für-Profil-Arbeit, keine Rechnung; ein endliches System, das eine Rechnung entscheiden könnte, nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-lambda-rho3.md` (Übersicht, §6)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-rho3.md` (Übersicht, §4, §5)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5
- bei Bedarf: `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md`, `erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
