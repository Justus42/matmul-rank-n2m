Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Auftrag S18-14: Sol als eigener Eintrag in automation.methods

Auftrag: `erkundung/stufe18/s18-14-auftrag-sol-eintrag.md` (auf `main`). Zweig `claude/stoic-edison-iyhgad`, abgezweigt von `stufe18` (Commit dcdb6de3). Keine Subagenten, keine Fremdmodelle, keine Einreichung.

## 1. Geänderte Einträge in `lean/palomarRankNine/formalization.yaml`

### Vorher (ein Codex-Eintrag)

```yaml
    - method: agent
      models: ["openai/gpt-6.2-astra"]
      framework: "Codex"
      tool_setup: >-
        GPT 6.2 Astra (OpenAI), used through Codex, wrote the Lean plan for the exclusion of
        case A (erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md). Codex
        (OpenAI; the research log names the model Sol, without version) wrote the Lean files
        of the lower bound for 2 != 0 (erkundung/steigung-150-31/lean/paket-5/ and paket-7/)
        and of the upper bound (lean/YangBounds/Upper3x2x9.lean), from prompts of an earlier
        companion chat.
```

### Nachher (zwei Codex-Einträge)

```yaml
    - method: agent
      models: ["openai/gpt-6.2-astra"]
      framework: "Codex"
      tool_setup: >-
        GPT 6.2 Astra (OpenAI), used through Codex, wrote the Lean plan for the exclusion of
        case A in characteristic 2
        (erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md).
    - method: agent
      models: ["Sol (OpenAI, version unknown)"]
      framework: "Codex"
      tool_setup: >-
        Codex (OpenAI; the research log names the model Sol, without version) wrote the Lean
        files of the lower bound for 2 != 0 (erkundung/steigung-150-31/lean/paket-5/ and
        paket-7/) and of the upper bound (lean/YangBounds/Upper3x2x9.lean), from prompts of
        an earlier companion chat. This model Sol is not to be identified with GPT 6.2 Sol
        (openai/gpt-6.2-sol), which this file names elsewhere as a reviewer.
```

Der Wortlaut ist aus dem bisherigen `tool_setup` übernommen. Neu sind nur „in characteristic 2“ (Präzisierung nach dem Auftrag; der Bauplan betrifft Fall A in Charakteristik 2, vgl. `project.description` und `sources[0].note`) und der Schlusssatz zur Abgrenzung von GPT 6.2 Sol, den der Auftrag verlangt. Die Schreibweise `"Sol (OpenAI, version unknown)"` folgt dem Stil der Datei, die in `models` auch Freitext führt (`"OpenAI ChatGPT (dot assistant; exact model version not verified)"`, `"unknown"`).

### Kopfkommentar

Nach der Zeile zu S18-13 eingefügt:

```
# Revised by task S18-14 (separate entry for Sol).
```

## 2. Fundstellen zu Sol

Suche nach „Sol“ in `LOG.md` und `archiv/`. Für die drei betroffenen Teile nennt das Logbuch das Modell Sol, ohne Version:

- `LOG.md`, Zeile 1440: Überschrift „Lean-Pakete 4 (schlank) und 5 (Sol über Codex, …)“; PR 402 (Codex, Stufe high, Prompt vom Chat) mit `paket-5/SlopeGrowth.lean` und `paket-5/SmallRanks.lean`.
- `LOG.md`, Zeile 1469: Überschrift „Lean-Pakete 6 und 7 (Sol über Codex, …)“; PR 404 (Codex, Stufe high, Prompt vom Chat nach `bauplan-k52-m9.md`) mit `paket-7/SmallRanksNine.lean` (`rank_3_2_9`: 45 ≤ tensorRank K 3 2 9 bei (2 : K) ≠ 0).
- `LOG.md`, Zeile 1488: Überschrift „öffentliche Sätze und Obergrenze (Sol über Codex)“; PR 407 (Codex, Stufe high, Prompt vom Chat) mit `paket-8/Upper3x2x9.lean`.

Die Einträge selbst nennen „Codex, Stufe high“ und keine Modellversion. „Prompt vom Chat“ trägt die Angabe „from prompts of an earlier companion chat“.

Zur Abgrenzung, ohne Änderung an der Datei:

- An anderen Stellen nennt das Logbuch für Codex-Läufe ausdrücklich GPT 6.2 Sol: Zeile 1176 (PR 358, „nach seiner Angabe GPT 6.2 Sol“, Angabe von Justus), Zeilen 1797 und 1829 (PR 437 und PR 441, „Codex, GPT 6.2 Sol, Reasoning high“), Zeilen 5485 und 5501 (`codex-a9-rahmen-lean.md`, „GPT 6.2 Sol in Codex“). Für PR 402, 404 und 407 fehlt eine solche Angabe. Der neue Eintrag setzt das Modell deshalb nicht mit GPT 6.2 Sol gleich, behauptet aber auch nicht, dass es ein anderes ist.
- Zeilen 5200, 6996, 9700 und `archiv/STATUS-bis-stufe-6.md` Zeile 62 sowie `archiv/LOG-bis-stufe-6.md` Zeile 3381 nennen `codex:gpt-6.2-sol` bzw. `codex:gpt-6-sol` als Prüfmodell der automatischen Prüfung bei Palomar; das betrifft diesen Eintrag nicht.
- In `archiv/` gibt es keine Fundstelle zu Sol als Autor der Pakete 5, 7 oder 8.
- Astra: `LOG.md`, Zeile 5634 (Bauplan von GPT 6.2 Astra in Codex, PR #920, Datei `codex-astra-a9-lean-bauplan.md`).

## 3. Weitere Erwähnungen von Sol und Astra

| Stelle | Wortlaut (Auszug) | Widerspruch? | Geändert? |
|---|---|---|---|
| `project.description`, AI PROVENANCE | „OpenAI Codex (the project log names the model Sol, without version), with a Lean plan by GPT 6.2 Astra (OpenAI, in Codex)“ | nein | nein |
| `project.description`, AI PROVENANCE | „Statement checks (a fresh Claude Code session, GPT 6.2 Sol) and red-team readings (…, GPT 6.2 Sol)“ | nein; das ist der Prüfer GPT 6.2 Sol, auf den der neue Eintrag verweist | nein |
| `sources[0].contributors` | „GPT 6.2 Astra (OpenAI, in Codex)“: Lean-Plan für Fall A in Charakteristik 2 | nein | nein |
| `sources[0].contributors` | „Codex (OpenAI; the research log names the model Sol, without version)“: Lean-Beweise der unteren Schranke bei 2 ≠ 0 und der oberen Schranke | nein | nein |
| `lean/palomarRankNine/OVERVIEW.md` | keine Erwähnung von Sol, Astra oder Codex | – | nein |

`OVERVIEW.md` ist daher nicht geändert.

## 4. Prüfungen vor dem Pull Request

- YAML gültig: `yaml.safe_load` (PyYAML) lädt die Datei ohne Fehler; `automation.methods` enthält danach in dieser Reihenfolge Claude Code (`claude-opus-5-5`), Codex (`openai/gpt-6.2-astra`), Codex (`Sol (OpenAI, version unknown)`), Claude Code (`unknown`) und den Eintrag der Gegenlesungen.
- Länge von `project.description` nach dem Laden: 9.983 Zeichen (höchstens 10.000); unverändert, da `project.description` nicht geändert ist.
- `git diff origin/stufe18 --stat` zeigt nur `lean/palomarRankNine/formalization.yaml` und diesen Bericht.
- Nicht geändert: `relationship`-Werte, `.lean`-Dateien, Comparator-Konfiguration, Workflows, `verfahren/`, Eintragstext; keine weiteren Hinweise der Probedurchsichten umgesetzt.
