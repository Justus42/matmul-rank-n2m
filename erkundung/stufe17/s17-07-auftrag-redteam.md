# Auftrag S17-07 (Stufe 17): Red-Team-Runden

Auftraggeber: Begleitchat (Koordination in Stufe 17). Grundlage: Protokoll Abschnitt 3, Stufe 17, „Red-Team-Runden“ und „Budget“. Den Weg je Leser hat Justus am 17.12.2026 festgelegt. Diese Fassung ersetzt die erste Fassung, die mit Opus und Sol vom Protokoll abwich.

Drei Leser, unabhängig voneinander:

| Leser | Weg | Modell |
|---|---|---|
| Gemini 4 Neon | Antigravity (Justus reicht weiter) | Gemini 4 Neon, Reasoning high |
| Claude Fable | Claude Code (alternativ Bridge, Justus wählt beim Start) | Claude Fable, aktuelle Fassung, Denkstufe high |
| GPT Astra | Bridge (OpenRouter, Batch) oder Codex; Justus gibt die Anfrage und den Weg einzeln frei | GPT 6.3 Astra, hohe Denkstufe |

Alle lesen denselben Stand: den Kopf von `stufe17` nach S17-06 (`<COMMIT>`). Herkunft, Vorgeschichte, andere Urteile und ein erwünschtes Ergebnis werden nicht mitgegeben.

## Lesestand

Der Begleitchat legt von `<COMMIT>` aus den Lesezweig `redteam17-lesestand` an. Er fügt nur eine Datei hinzu: `eintragstext-oeffentlich.md`, das ist Teil I des Eintragstexts ohne die deutschen Vorbemerkungen und ohne Teil II. Alle anderen Dateien bleiben byte-gleich mit `<COMMIT>`.

**Dateien** (alle auf `redteam17-lesestand`):

1. `lean/MatMulRank/ChallengePlusOne.lean`
2. `lean/MatMulRank/SolutionPlusOne.lean`
3. `lean/palomarPlusOne/formalization.yaml`
4. `lean/palomarPlusOne/OVERVIEW.md`
5. `eintragstext-oeffentlich.md`

## Startnachrichten

Der Begleitchat schreibt die drei Startnachrichten aus, sobald `<COMMIT>` feststeht. Jede enthält den Text der Anfrage unten und die fünf Dateien. Antworten:
- **Neon:** Antigravity schreibt seine Antwort selbst nach `erkundung/stufe17/redteam/antigravity/redteam-neon.md` und öffnet einen eigenen Pull Request an `main`.
- **Fable:** Die Claude-Code-Sitzung ist Prüfer im Sinne von `CLAUDE.md` Regel 1. Sie liest nur Abschnitt 5 von `PROTOKOLL.md` und die fünf Dateien. Antwort nach `erkundung/stufe17/redteam/claude/redteam-fable.md`, Pull Request an `main`. Geht Fable über die Bridge, legt der Begleitchat die Antwort dort ab.
- **Astra:** Der Begleitchat legt die Antwort unter `erkundung/stufe17/redteam/openrouter/redteam-astra.md` ab. Läuft Astra über Codex, schreibt Codex selbst dorthin und öffnet einen Pull Request an `main`.

Jede Antwortdatei beginnt mit „Außerhalb der Stufen, ungeprüft, kein Status.“

## Text der Anfrage (englisch, für alle drei gleich)

You are a critical referee for a registry of formally verified mathematics. Read only the five attached files: a Lean 4 statement file (Challenge), its proof file (Solution), the registry metadata (formalization.yaml), a short overview (OVERVIEW.md) and the public entry text.

Answer four questions:

1. Where do the entry text, the overview or the metadata say more than the Lean statements prove, or something different from them? Check field hypotheses, numbers, ranges of n, p and m, the subtraction in natural numbers, and every claim about methods, verification, literature and history.
2. Is any Lean statement empty, trivially true, or likely to be read differently from what it formally says?
3. Is the novelty claim stated correctly? Where does the text claim that a bound is new, or that nothing equal or stronger is known, and is that claim worded no more strongly than the cited literature allows?
4. What else would a critical referee object to? Consider precision, overclaiming, underclaiming, missing caveats, attributions, and the description of how the proofs work.

For each finding, give the exact quotation, the problem, its severity (blocking / should fix / minor), and a concrete replacement text of at most two sentences. If you find nothing in a category, say so explicitly. Do not assume facts that are not in the five files. Where a claim cannot be checked from them, say so.

## Danach

Der Begleitchat beantwortet jeden Fund in `erkundung/stufe17/redteam/antworten.md`, mit einer Korrektur oder mit einer Begründung, warum die Stelle trägt (Protokoll). Was in Eintragstext und YAML übernommen wird, entscheidet Justus.
