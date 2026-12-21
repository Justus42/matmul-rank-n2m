# Auftrag S18-10: Rollen in `formalization.yaml` auf Palomars Grenze kürzen

Stufe 18. Auftrag des Begleitchats vom 21.12.2026 auf Anweisung von Justus vor der Einreichung. Auftragsnummer `S18-10`.

## Anlass

Palomars mechanische Prüfung verlangt für `sources[].contributors` je Eintrag eine `role` mit **höchstens 200 Zeichen** (`PalomarRegistry/PalomarPolicy`, `CONTRIBUTING.md`, Abschnitt „Mechanical requirements“, gelesen am 21.12.2026 bei Commit `ba588aa`). In `lean/palomarRankNine/formalization.yaml` auf `stufe18` (Kopf `09fd6bf29675bc3465615dca15b54ff6f7a327b3`) sind zwei Rollen länger:

- `Claude Code (Claude Opus 5.5, Anthropic, claude-opus-5-5)`: 250 Zeichen;
- `OpenAI ChatGPT (dot assistant; exact model version not verified)`: 346 Zeichen.

Die übrigen sechs Rollen haben höchstens 159 Zeichen.

## Auftrag

Lies `CLAUDE.md`. Ersetze in `lean/palomarRankNine/formalization.yaml` genau diese beiden `role`-Werte, sonst nichts in der Datei und keine andere Datei:

- Opus: `Lean proofs of the reduction to case A (paket-11) and of the exclusion of case A in characteristic 2 with the combination (paket-a9-a to paket-a9-o); Challenge and Solution of this entry.`
- ChatGPT: `Proof drafts and Lean plan for the lower bound when 2 != 0; proof drafts and step plan of the rigidity argument for case A in characteristic 2; literature checks of 20 and 21 December 2026.`

Prüfe danach mit einem kurzen Skript, dass die YAML-Datei sich laden lässt, dass jede `role` höchstens 200 Zeichen hat und dass `project.description` höchstens 10 000 Zeichen hat. Gib die Längen im Pull Request an. Die Einzelheiten, die dabei aus den Rollen herausfallen, stehen weiter in `automation` und in Abschnitt I.6 des Eintragstexts.

## Lieferung

Eigener Zweig von `stufe18`, Pull Request an `stufe18`. Titel: `S18-10: Rollen der Beitragenden auf die Grenze von Palomar gekürzt` (ohne Ziffern im Betreff außer der Auftragsnummer). Commit mit `git commit -F <datei>`. Kein Force-Push. Nichts einreichen; die Einreichung macht Justus selbst.
