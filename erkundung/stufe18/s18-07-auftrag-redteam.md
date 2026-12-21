# Auftrag S18-07 (Stufe 18): Red-Team-Runde

Auftraggeber: Begleitchat (Koordination in Stufe 18). Grundlage: Protokoll Abschnitt 3, Stufe 18, „Red-Team-Runde“ und „Budget“.

**Abweichung vom Protokoll, von Justus entschieden (21.12.2026, 07:33):** Der dritte Leser ist GPT 6.2 Sol über die Bridge (OpenRouter, Batch) statt GPT Astra über Codex. Damit gibt es in Stufe 18 eine zweite Fremdmodell-Anfrage über die Bridge; Justus hat sie mit derselben Nachricht freigegeben. `PROTOKOLL.md` bleibt unverändert. Sol hat in S18-05 schon den Aussagen-Abgleich gelesen, nur die Aussagen-Datei, ohne YAML, Übersicht und Eintragstext.

Drei Leser, unabhängig voneinander:

| Leser | Weg | Modell |
|---|---|---|
| Gemini 4 Helium | Antigravity (Justus reicht weiter) | Gemini 4 Helium, Reasoning high |
| Claude Fable | Claude Code (Sitzung 5 von 6 der Stufe) | Claude Fable, aktuelle Fassung, Effort high |
| GPT 6.2 Sol | Bridge (OpenRouter, Batch), abgeschickt vom Begleitchat | `openai/gpt-6.2-sol`, Denkstufe high |

Alle lesen denselben Stand. Herkunft, Vorgeschichte, andere Urteile und ein erwünschtes Ergebnis werden nicht mitgegeben.

## Lesestand

Zweig `redteam18-lesestand`, Commit `3cd27a04`. Er geht vom Kopf von `stufe18` nach S18-06 aus (`f47684dd44ca19b3e436f41949f11982df283092`, Merge von Pull Request 1824) und fügt nur `eintragstext-oeffentlich.md` hinzu: Teil I von `erkundung/stufe18/eintragstext-a9-fassung2.md` (mit dem Nachtrag zum Schlusslauf in I.5), ohne die deutschen Vorbemerkungen, ohne Teil II und ohne die Zeile „Red-team readings“, die erst nach dieser Runde gefüllt wird. Alle anderen Dateien sind byte-gleich mit `f47684dd`.

**Dateien** (alle auf `redteam18-lesestand`):

1. `lean/MatMulRank/ChallengeRankNine.lean`
2. `lean/MatMulRank/SolutionRankNine.lean`
3. `lean/palomarRankNine/formalization.yaml`
4. `lean/palomarRankNine/OVERVIEW.md`
5. `eintragstext-oeffentlich.md`

## Antworten

**Nachtrag (21.12.2026, 08:00):** Antigravity war im Nutzungslimit. Auf Justus' Freigabe lief Helium über die Bridge (`ask_gemini`, angefragtes Modell `gemini-4-helium`, Denkstufe high, sofort statt Batch), mit derselben Anfrage plus der Vorgabe „höchstens acht Funde, die wichtigsten zuerst“. Die Antwort liegt unter `erkundung/stufe18/redteam/gemini/redteam-helium.md`. Die Bridge meldet als Modell `gemini-helium`.

- **Helium:** schreibt seine Antwort selbst nach `erkundung/stufe18/redteam/antigravity/redteam-helium.md` und öffnet einen eigenen Pull Request an `main`.
- **Fable:** Die Claude-Code-Sitzung ist Prüfer im Sinne von `CLAUDE.md` Regel 1. Sie liest nur Abschnitt 5 von `PROTOKOLL.md` und die fünf Dateien. Antwort nach `erkundung/stufe18/redteam/claude/redteam-fable.md`, Pull Request an `main`.
- **Sol:** abgeschickt am 21.12.2026 um 07:35, Auftrag `openrouter:batch-1797834916-doPkNmw7xznezOC2yj9m`, Dateien mit `ref` `3cd27a04` (zusammen 58 995 Zeichen). Der Begleitchat legt die Antwort wörtlich unter `erkundung/stufe18/redteam/openrouter/redteam-sol.md` ab, mit Modell, Zeit, Kosten und Auftrags-ID.

Jede Antwortdatei beginnt mit „Außerhalb der Stufen, ungeprüft, kein Status.“

## Text der Anfrage (englisch, für alle drei gleich)

You are a critical referee for a registry of formally verified mathematics. Read only the five attached files: a Lean 4 statement file (Challenge), its proof file (Solution), the registry metadata (formalization.yaml), a short overview (OVERVIEW.md) and the public entry text.

Answer four questions:

1. Where do the entry text, the overview or the metadata say more than the Lean statement proves, or something different from it? Check field hypotheses, numbers, the matrix format and the order of its dimensions, and every claim about methods, verification, literature and history.
2. Is the Lean statement empty, trivially true, or likely to be read differently from what it formally says?
3. Is the novelty claim stated correctly? Where does the text claim that a bound is new, or that nothing equal or stronger is known, and is that claim worded no more strongly than the cited literature allows?
4. What else would a critical referee object to? Consider precision, overclaiming, underclaiming, missing caveats, attributions, and the description of how the proofs work.

For each finding, give the exact quotation, the problem, its severity (blocking / should fix / minor), and a concrete replacement text of at most two sentences. If you find nothing in a category, say so explicitly. Do not assume facts that are not in the five files. Where a claim cannot be checked from them, say so.

## Danach

Der Begleitchat beantwortet jeden Fund in `erkundung/stufe18/redteam/antworten.md`, mit einer Korrektur oder mit einer Begründung, warum die Stelle trägt (Protokoll). Die Korrekturen in YAML, Übersicht und Eintragstext schreibt die Nacharbeit (Claude Code, Sitzung 6 von 6). Was übernommen wird, entscheidet Justus.
