Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Nacharbeit an der neuen README

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei und die neue README aus Pull Request 1744 enthält; nenne ihn im Pull Request. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11). Auftragsnummer `opus-readme-nacharbeit`.

## Grundlage

Heliums Gegenlesung `erkundung/readme/antigravity-gegenlesung-readme.md` (Pull Request 1748). Urteil: trägt, mit Korrekturen.

## Aufgabe

Arbeite in `README.md` und `ergebnisse/einzelheiten-lean.md` ein:

1. **Teil 1, Punkt 1 (Richtigkeit):** Bereiche bei Yangs Schranken (m ≥ 3; 4 ≤ n ≤ m), B-001 als R(⟨3,2,5⟩) = 25, Körperbedingung bei der AlphaEvolve-Zerlegung (2 ≠ 0, aus ⟨2,4,5⟩, Koeffizienten in ℤ[1/2]), Plattformen und Modelle sauber getrennt, vorsichtige Formulierung zu den Sitzungen bis Stufe 15, Titel von Wang wie in `lit/WACHE.md`, Gemini 4 Helium in §4 der Einzelheiten.
2. **Punkt 2 (Überdehnung):** „R ≥ 32 over every field“ ausdrücklich als Folge von `yang_plus_one_all`; die Einschränkung beim Zweitprüfer von B-043 (JSON gegen Lean-Tabellen nicht abgeglichen) in einem Halbsatz.
3. **Punkt 3 (Verständlichkeit):** alle sieben Stolperstellen, soweit sie den Text nicht verlängern als nötig; den Link zum Eintragstext von B-043 auf `lean/palomarPappus/formalization.yaml` umstellen oder als deutschen Entwurf kennzeichnen; den Hinweis, dass `lean/README.md` den Stand des ersten Eintrags beschreibt.
4. **Punkt 5 (Nichts verloren):** die drei kleinen Lücken (Vorab-Einschließung 63/13 ≤ R/m ≤ 5, Prüfcommit von B-043, Link auf die KI-Offenlegung in `ergebnisse/rang-444.md` §8).

Die README bleibt bei höchstens etwa 130 Zeilen. Jede neue Angabe prüfst du gegen ihre Quelle.

Nicht Teil dieses Auftrags: `lean/README.md`, `STATUS.md`, `pruefvermerke/README.md` (Teil 2 der Gegenlesung).

## Lieferung

Geänderte `README.md` und `ergebnisse/einzelheiten-lean.md`. In der Beschreibung des Pull Requests eine Liste: Punkt der Gegenlesung → wie umgesetzt oder warum nicht. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-readme-nacharbeit`, ohne Zahlwörter.
