Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gegenlesung zu `chatgpt-c16-char2-abschluss.md`

Modell: **Claude Code, Opus 5.5, Aufwand hoch**, in einer frischen Sitzung. Ergebnisdatei: `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md`, als Pull Request an `main`. Höchstens zwei Rechenblöcke zu je 30 Minuten. Keine Subagenten, keine Fremdmodelle.

Der Text stammt von ChatGPT (OpenAI). Du liest ihn als Modell einer anderen Familie unabhängig gegen. Übernimm nichts ungeprüft. Parallel läuft eine andere Claude-Code-Sitzung an Lean-Paket 17; berühre deren Zweig nicht.

## Leseliste (nur diese Dateien)

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` (Gegenstand, vollständig)
- als Grundlage:
  - `erkundung/char2-allgemein/chatgpt-c16.md` §0, §1, §4
  - `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` §0, §2, §3, §4
  - `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §2, §3
  - `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` (Zweig `claude/auftrag-lean-c16-22b6od`, falls PR #531 nicht gemergt ist)

Nicht öffnen: Dateien `pruefung-*.md`, andere `gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Kontrollpunkte

1. **§0:** η = 0 in allen drei Tabellenzweigen und daraus L ≥ 18. Der vollständige Dreieckszeuge (A5)–(A8), insbesondere der Schritt y = 0 und die Kappen (A8). q_Y = 1 im Zweig ν = 1 (§0.2).
2. **§1.1, w = 0:**
   - Ausschluss von dim WP₁ = 6 über drei Syzygien.
   - Bruchkörperrang zwei und Grad des primitiven Kreuzprodukts.
   - (A9) und die Folgerung W = w₀P₁ ⇒ w₀ ∈ I.
   - Die Diagonalsurjektivität (A10).
3. **§1.2:** Zählung und volle Diagonalsättigung (A11).
4. **§1.3, Normalformlemma:**
   - Regulärer Fall: Zyklizität von T₀ und die fünf Linearformen (A14).
   - Singulärer Fall: Determinantenkoeffizienten, b = 0, binäre Quadriken, (A15) und (A16).
   - Prüfe die beiden Minoren selbst nach und die Zulässigkeit der Basiswechsel in Charakteristik 2.
5. **§2.1, §2.2, Y-Linien-Zweig:**
   - (A17)–(A19) mit der kontrollierten Kodimension.
   - Die drei Quadrat-Koszultripel (A20).
   - Das Kongruenzlemma für alternierende Matrizen und (A21).
6. **§2.3, §2.4:**
   - (A22), (A23) mit 𝓛 = U ⊕ Y₀.
   - (A24)–(A27) und der Schluss f = 0.
   - (A28)–(A30) und der Rangwiderspruch.
   - Wird irgendwo stillschweigend vorausgesetzt, dass Fehler auf Y in K′ liegen?
7. **§3, Lean-Liste:** Sind die angegebenen Anschlusssätze aus Bericht 16 passend, oder fehlt eine Voraussetzung?

Wo möglich, exakte Rechnung an kleinen Beispielen über GF(2), GF(4) oder GF(8). Führe das Skript in Anhang A aus.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (wo genau).
- Skripte mit Code und Rohausgabe in der Ergebnisdatei. Commit-Betreff und PR-Titel ohne Ziffern, Zahlwörter und Urteil.
