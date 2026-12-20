Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Lean-Machbarkeit der F₂-Kette und Zuschnitt einer Einreichung

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Keine Lean-Datei unter `lean/` ändern. Probebauten nur unter `erkundung/`.

## Lage

Die Kette zu R_F₂(⟨3,2,10⟩) = 50 ist zweimal gegengelesen:
- `erkundung/a10-a12/opus-gegenlesung-f2-kette.md`;
- `erkundung/a10-a12/antigravity-gegenlesung-farben.md`.

Die Gegenlesung nennt drei offene Punkte:
- **C₁₀-Abschluss:** Er ist nicht als Lean-Satz zusammengesetzt (Schritt 1.7).
- **Kopplung (8):** Die Dreieckskopplung (8) aus `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` wurde nicht gelesen. Sie steht vermutlich als `triangle_coupling` in `lean/YangBounds/SlopeSixteen.lean`.
- **Prosa:** Lemma F, der A-Rahmen und Astras §§2–4 sind nur Prosa.

Parallel laufen Aufträge zu A₁₁, A₁₂ (Codex), E₁₁, C₁₂ (ChatGPT) und zu anderen Körpern (Fable). Für A9 liegt `erkundung/lean-machbarkeit/opus-machbarkeit-a9-plus-zwei.md` vor: 4–6 Sitzungen.

## Fragen

1. Liefert `triangle_coupling` bei d = 0 genau den Diagonalschritt (Gegenlesung, Schritte 1.8, 1.9)? Falls nicht: Was fehlt?
2. Was kostet jeder Baustein der F₂-Kette in Lean, in Sitzungen, mit Angabe, was schon vorhanden ist? Die Bausteine:
   - Lemma F und κ ≠ 0;
   - der C₁₀-Abschluss;
   - der Diagonalschritt;
   - der A-Rahmen mit den AF-Eingängen (6), (9), (11), (20), (21), (26) und T8;
   - Astras §§2–4;
   - die endliche Fano-Aussage per `decide`.
3. Welche Bausteine würden sich A₁₁ und A₁₂ über F₂ teilen, falls Codex sie ausschließt?
4. Welcher Zuschnitt einer gemeinsamen Einreichung ist realistisch? Zum Beispiel:
   - A9 allein;
   - A9 zusammen mit R_F₂(⟨3,2,10⟩) = 50;
   - später auch m = 11 und 12 über F₂.

   Gib jeweils Aufwand und Risiko an. Eine Empfehlung ist erwünscht, die Entscheidung trifft Justus.

## Lieferung

Ein Bericht `erkundung/lean-machbarkeit/opus-machbarkeit-f2-kette.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-machbarkeit-f2`.
