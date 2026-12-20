Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Lean-Schätzung für das Bündel m = 9–11

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Keine Lean-Datei unter `lean/` ändern.

## Lage

Justus erwägt ein Einreichungsbündel:
- A9: R(⟨3,2,9⟩) = 45 über jedem Körper, in Lean in der Erkundung;
- R_F₂(⟨3,2,10⟩) = 50 und R_F₂(⟨3,2,11⟩) = 55;
- gegebenenfalls später R_F₂(⟨3,2,12⟩) = 60, falls C₁₂ noch fällt.

Deine Schätzung für m = 10 steht in `erkundung/lean-machbarkeit/opus-machbarkeit-f2-kette.md` (10–18 Sitzungen). Für A9 gilt `erkundung/lean-machbarkeit/opus-machbarkeit-a9-plus-zwei.md`.

Neu seit deiner Schätzung:
- **A₁₁ und A₁₂** fallen über Astras Abstieg (`erkundung/a10-a12/codex-astra-a11-a12-f2.md`). Er braucht nach der Gegenlesung `antigravity-gegenlesung-a11-a12.md` weniger Eingänge als die A₁₀-Kette: kein L, kein AF (9), AF (26) und kein h_ω ≠ 0. Er umfasst m = 8–12, also auch m = 10.
- **E₁₁** fällt in drei Stufen: `chatgpt-e11-f2-fano-gram-filtern.md`, `codex-astra-e11-c12-f2.md` und `chatgpt-e11-f2-letzter-datensatz.md`.

## Fragen

1. Kann Astras Abstieg (A₁₁/A₁₂) auch A₁₀ ersetzen? Dann bräuchte man in Lean nur einen Weg für alle A-Profile. Was spart das gegenüber deiner bisherigen Schätzung?
2. Was kostet E₁₁ in Lean, je Stufe? Welche Bausteine teilt es mit der A-Kette?
3. Gesamtschätzung in Sitzungen für:
   - (a) A9 allein;
   - (b) A9 + m = 10;
   - (c) A9 + m = 10 + m = 11;

   jeweils mit Risiko und mit einer sinnvollen Reihenfolge der Bausteine.
4. Wie würde sich C₁₂ einfügen, falls es später fällt?

## Lieferung

Ein Bericht `erkundung/lean-machbarkeit/opus-schaetzung-m9-11.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-schaetzung-m9-11`.
