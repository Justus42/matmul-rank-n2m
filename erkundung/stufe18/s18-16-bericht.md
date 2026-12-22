Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Auftrag S18-16: Rolle von A-10 auf höchstens 200 Zeichen

Auftrag: `erkundung/stufe18/s18-16-auftrag-rollenlaenge.md` (auf `main`). Zweig `claude/stoic-davinci-n2kb15`, abgezweigt von `stufe18` bei 3d49078c. Pull Request an `stufe18`.

## Änderungen

In `lean/palomarRankNine/formalization.yaml` genau drei Änderungen, sonst nichts:

1. `sources[0].contributors`, sechster Eintrag „Verfahrenssucher, A-10 (…)“: Der Wert von `role` (bisher 380 Zeichen, als gefalteter Block `>-`) ist durch den vorgegebenen Text ersetzt, jetzt als Zeichenkette in doppelten Anführungszeichen wie bei den übrigen einzeiligen Rollen. Der Name des Eintrags bleibt.
2. Kopfkommentar: nach der Zeile zu S18-15 die Zeile `# Revised by task S18-16 (role of A-10 shortened to Palomar's limit of 200 characters).` eingefügt.
3. Erster Eintrag von `automation.methods`: `(S18-10 to S18-15)` durch `(S18-10 to S18-16)` ersetzt.

Der Eintrag mit `models: ["unknown"]` in `automation.methods`, der Hinweis auf Lacelle dort und die Notiz der Lacelle-Quelle sind unverändert.

## Vollständiger Diff (`git diff stufe18 -- lean/palomarRankNine/formalization.yaml`)

```diff
diff --git a/lean/palomarRankNine/formalization.yaml b/lean/palomarRankNine/formalization.yaml
index fde03200..7e93151a 100644
--- a/lean/palomarRankNine/formalization.yaml
+++ b/lean/palomarRankNine/formalization.yaml
@@ -30,6 +30,7 @@
 # Revised by task S18-13 after a probe review (Yang, Stapleton, credit for the data search).
 # Revised by task S18-14 (separate entry for Sol).
 # Revised by task S18-15 (complete list of revising tasks in automation.methods).
+# Revised by task S18-16 (role of A-10 shortened to Palomar's limit of 200 characters).
 # Modelled on lean/palomarPlusOne/formalization.yaml, which stays unchanged. No agent submits.
 # Whether and when this entry is submitted is decided by the repository owner, who alone
 # submits.
@@ -212,12 +213,7 @@ sources:
           Lean proofs of the lower bound for 2 != 0 (paket-5, paket-7) and of the upper bound
           (lean/YangBounds/Upper3x2x9.lean, in the main Lean tree before this entry).
       - name: "Verfahrenssucher, A-10 (a Claude Code session of task A-10; model unknown)"
-        role: >-
-          Data search behind the upper bound (verfahren/3x2x6-r30-hk71.json): the 18 products
-          for pairs of rows by exhaustive search over linear forms with coefficients -1, 0, 1,
-          the choice of the completion matrix and the exact solution for the output
-          coefficients over Q. The 12 products of the diagonal methods are verbatim from
-          Lacelle. The search script was not kept in the repository.
+        role: "Data search for verfahren/3x2x6-r30-hk71.json: the 18 products for pairs of rows (exhaustive search, coefficients -1, 0, 1), completion matrix, exact output coefficients over Q; script not kept."
       - name: "Gemini 4 Neon (Google, gemini-4-neon, in the Gemini app)"
         role: "Cross-readings of the rigidity argument."
       - name: "Claude companion session (Claude Opus 5.5, Anthropic, in the Claude app)"
@@ -382,7 +378,7 @@ automation:
         the transfer of the literature watch and the entry text, the final run, the dependency
         list and the overview (S18-06); the answers to the red-team findings and the
         corrections of this file, the overview and the entry text (S18-08); later revisions
-        of this file and the overview (S18-10 to S18-15). A Claude companion
+        of this file and the overview (S18-10 to S18-16). A Claude companion
         session (Claude Opus 5.5, in the
         Claude app) coordinated the tasks and drafted the entry text.
     - method: agent
```

## Längentabelle aller Rollen

`sources` hat 11 Einträge; nur `sources[0]` hat `contributors` (9 Einträge), die übrigen 10 Quellen haben keine. Gemessen nach `yaml.safe_load` mit `len()` (Zeichen, nicht Bytes):

| Quelle | Beitrag | Name | Länge von `role` |
|---|---|---|---|
| 1 | 1 | Claude Code (Claude Opus 5.5, Anthropic, claude-opus-5-5) | 187 |
| 1 | 2 | OpenAI ChatGPT (dot assistant; exact model version not verified) | 189 |
| 1 | 3 | Claude Fable (Anthropic, claude-fable-5-2) | 156 |
| 1 | 4 | GPT 6.2 Astra (OpenAI, in Codex) | 77 |
| 1 | 5 | Codex (OpenAI; the research log names the model Sol, without version) | 159 |
| 1 | 6 | Verfahrenssucher, A-10 (a Claude Code session of task A-10; model unknown) | 194 |
| 1 | 7 | Gemini 4 Neon (Google, gemini-4-neon, in the Gemini app) | 40 |
| 1 | 8 | Claude companion session (Claude Opus 5.5, Anthropic, in the Claude app) | 72 |
| 1 | 9 | Justus Jeserigk | 51 |

Alle Rollen haben höchstens 200 Zeichen. Die neue Rolle von A-10 stimmt nach dem Einlesen zeichengleich mit dem Text des Auftrags überein (Vergleich mit `==`: wahr).

## Prüfungen

- YAML gültig: `yaml.safe_load` (PyYAML) liest die Datei ohne Fehler.
- Rollenlängen: siehe Tabelle, Höchstwert 194.
- `project.description`: 9 983 Zeichen vor und nach der Änderung (gemessen auf `stufe18` bei 3d49078c und auf dem Arbeitszweig).
- `git diff stufe18 --stat`:

```
 erkundung/stufe18/s18-16-bericht.md     | 92 +++++++++++++++++++++++++++++++++
 lean/palomarRankNine/formalization.yaml | 10 ++--
 2 files changed, 95 insertions(+), 7 deletions(-)
```

  Genau `formalization.yaml` und dieser Bericht.
- `git diff stufe18 -- lean/palomarRankNine/formalization.yaml` zeigt genau die drei Änderungen (oben vollständig wiedergegeben).
- Nicht geändert: `OVERVIEW.md`, keine `.lean`-Datei, keine Comparator-Konfiguration, keine Workflows, nichts unter `verfahren/` und unter `erkundung/` außer diesem Bericht.

Keine Fremdmodelle, keine Einreichung.
