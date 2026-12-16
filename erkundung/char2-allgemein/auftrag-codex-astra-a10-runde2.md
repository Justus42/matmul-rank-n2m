Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning high): A₁₀, Runde 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

Deine erste Runde steht in `erkundung/char2-allgemein/codex-astra-a10-a11.md` (#1418), noch nicht gegengelesen. Nach deiner Tabelle in §8.2:
- **B₁₀** fällt in Charakteristik 2 (§§1–5).
- **A₁₀ mit L = 17** (nur Charakteristik 2): Die Geradenlage fällt (§7). Offen bleibt u_Ω = 8 mit echter Nichtinzidenz.
- **A₁₀ mit L = 18** (alle Körper): Reine Träger haben genau drei Punkte (§6), und §8.1 schließt einen Teil aus. Offen bleiben die Ausnahmen aus §8.1 und die echte Nichtinzidenz, soweit die älteren Ausschlüsse der Chart-Landkarte nicht greifen.

Ziel bleibt R(⟨3,2,10⟩) ≥ 50 über jedem Körper. m = 11 ruht in dieser Runde.

## Frage

Schließe den Rest von A₁₀, oder komme ihm so nahe wie möglich. Den Weg wählst du selbst. Deine eigenen Vorschläge aus §8.2:
- **Nichtinzidenz im Frobeniuszweig (L = 17):** Dort kann die gemeinsame Defektgerade an vielen Punkten eine der beiden lokalen Richtungen ersetzen, und die Schranke zwei für die Blockdimension fehlt.
- **Gemischter Zweig (L = 18):** Den Rang der Querprojektion bei gemeinsamen Nullstellen und die Doppelbelegungen zuerst getrennt behandeln, danach die Kopplung mit dem Defekt.

Ein Zugang, der beide Reste auf einmal erfasst, ist willkommen. Gleiches gilt, wenn sich eine Annahme aus Runde 1 als unnötig erweist. Prüfe dabei, welche der älteren Ausschlüsse aus `chatgpt-a10-chart-landkarte.md` du wirklich brauchst, und nenne sie einzeln. Die spätere Gegenlesung soll eine kurze, vollständige Liste der Eingänge haben.

Am Ende:
- eine aktualisierte Tabelle wie in §8.2;
- eine neue Schätzung der Runden bis zum Abschluss von m = 10.

## Regeln

- Kennzeichne alles als hergeleitet, übernommen, vermutet oder offen.
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Gescheiterte Ansätze kommen nach `versuche/`.
- Fremder Code nach Lizenzregel 11.3 (`PROTOKOLL.md`).

## Form

Bericht `erkundung/char2-allgemein/codex-astra-a10-runde2.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Skripte unter `erkundung/char2-allgemein/codex-astra-a10-runde2/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
