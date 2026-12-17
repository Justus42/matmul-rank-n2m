# Auftrag S17-07 (Stufe 17): Red-Team-Runden

Auftraggeber: Begleitchat (Koordination in Stufe 17). Grundlage ist die Entscheidung von Justus vom 17.12.2026. Es gibt zwei Leser, unabhängig voneinander:

- **Opus:** eine frische Claude-Code-Sitzung (Opus 5.5) als Prüfer im Sinne von `CLAUDE.md` Regel 1;
- **Sol:** GPT 6.2 Sol (`openai/gpt-6.2-sol`, hohe Denkstufe) über die Bridge. Justus hat diese eine Anfrage freigegeben.

Beide lesen denselben Stand: den Kopf von `stufe17` nach S17-06 (`<COMMIT>`). Herkunft, Vorgeschichte, andere Urteile und ein erwünschtes Ergebnis werden nicht mitgegeben.

## Lesestand

Der Begleitchat legt von `<COMMIT>` aus den Lesezweig `redteam17-lesestand` an. Er fügt nur eine Datei hinzu: `eintragstext-oeffentlich.md`, das ist Teil I des Eintragstexts ohne die deutschen Vorbemerkungen und ohne Teil II. Alle anderen Dateien bleiben byte-gleich mit `<COMMIT>`.

**Positivliste** (alle auf `redteam17-lesestand`):

1. `lean/MatMulRank/ChallengePlusOne.lean`
2. `lean/MatMulRank/SolutionPlusOne.lean`
3. `lean/palomarPlusOne/formalization.yaml`
4. `lean/palomarPlusOne/OVERVIEW.md`
5. `eintragstext-oeffentlich.md`

## Leser 1: Opus (Claude Code)

Startnachricht:

```
Repo: github.com/Justus42/matmul-rank-n2m, Zweig redteam17-lesestand.
Du bist Prüfer im Sinne von CLAUDE.md Regel 1: Lies nur CLAUDE.md, Abschnitt 5 von PROTOKOLL.md und die fünf Dateien der Positivliste unten, sonst nichts im Repo. Beantworte die Anfrage unten auf Englisch. Lege die Antwort als erkundung/stufe17/redteam/claude/redteam-opus.md ab (erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“), auf eigenem Zweig von main, Pull Request an main, Titel „S17-07 …“ ohne Urteil.
Positivliste: lean/MatMulRank/ChallengePlusOne.lean, lean/MatMulRank/SolutionPlusOne.lean, lean/palomarPlusOne/formalization.yaml, lean/palomarPlusOne/OVERVIEW.md, eintragstext-oeffentlich.md
```

Danach folgt der Text der Anfrage unten.

## Leser 2: Sol (Bridge)

Der Begleitchat schickt den Text der Anfrage mit den fünf Dateien von `redteam17-lesestand` (Repo, `ref`, `files`). Die Antwort legt er unter `erkundung/stufe17/redteam/openrouter/redteam-sol.md` ab.

## Text der Anfrage (englisch, für beide gleich)

You are a critical referee for a registry of formally verified mathematics. Read only the five attached files: a Lean 4 statement file (Challenge), its proof file (Solution), the registry metadata (formalization.yaml), a short overview (OVERVIEW.md) and the public entry text.

Answer three questions:

1. Where do the entry text, the overview or the metadata say more than the Lean statements prove, or something different from them? Check field hypotheses, numbers, ranges of n, p and m, the subtraction in natural numbers, and every claim about methods, verification, literature and history.
2. Is any Lean statement empty, trivially true, or likely to be read differently from what it formally says?
3. What would a critical referee object to? Consider precision, overclaiming, underclaiming, missing caveats, the novelty claim, attributions, and the description of how the proofs work.

For each finding, give the exact quotation, the problem, its severity (blocking / should fix / minor), and a concrete replacement text of at most two sentences. If you find nothing in a category, say so explicitly. Do not assume facts that are not in the five files. Where a claim cannot be checked from them, say so.

## Danach

Der Begleitchat stellt beide Antworten in `erkundung/stufe17/redteam/antworten.md` gegenüber, mit Vorschlägen zur Übernahme in Eintragstext und YAML. Was übernommen wird, entscheidet Justus.
