Außerhalb der Stufen, ungeprüft, kein Status.

# Probedurchsicht vor der dritten Palomar-Einreichung (A₉)

- **Anfrage:** Begleitchat über die Gemini Bridge, `ask_openrouter`. Modell openai/gpt-6.2-sol (Betreiber OpenAI), Denkstufe high. Bezahlt, von Justus freigegeben (genau diese eine Anfrage). Kosten laut OpenRouter 0,11 US-$. Eingabe 21 467, Ausgabe 5 843 Tokens, vollständig (finish_reason stop).
- **Stand:** `stufe18` bei 65c5d38936dc7db51dd75dde4158c3c715158893, also nach S18-12. Gegenüber dem eingereichten Commit 926ced2d sind nur die zwei `relationship`-Zeilen in `lean/palomarRankNine/formalization.yaml` geändert, dazu kommt der Bericht von S18-12.
- **Eingelesen:**
  - `lean/palomarRankNine/formalization.yaml`, `lean/palomarRankNine/OVERVIEW.md`;
  - `lean/MatMulRank/ChallengeRankNine.lean`, `lean/MatMulRank/SolutionRankNine.lean`, `lean/comparatorRankNine.json`;
  - `verfahren/3x2x6-r30-hk71.json`.
- **Systemrolle:** „automated reviewer of a registry of formalized mathematical results (Palomar)“.
- **Gefragt** waren zwei Listen, „Blocking problems“ und „Hints“, zu drei Punkten:
  - Aussage gegen Beschreibung;
  - Beschreibung, Notizen und strukturierte Felder untereinander und gegen das Feld `origin` der Datendatei;
  - Belege, Widersprüche, Pfade.

## Antwort (wörtlich)

## Blocking problems

1. **`lean/palomarRankNine/formalization.yaml` → Yang source, `relationship`.** `background` contradicts the note: the lower-bound proof uses Yang's bound, normal form, and lemmas. Reformalizing them locally rather than importing Yang's files does not make them background. Use the registry's direct-use relationship, or `other` with an explicit dependency note if the schema has no more specific value. The Hopcroft–Kerr and Lacelle entries already avoid `background` and distinguish the construction from the verbatim building blocks.

2. **`lean/palomarRankNine/formalization.yaml` → `sources[0].contributors`, `automation.methods`, and `project.description` ("AI PROVENANCE"); `verfahren/3x2x6-r30-hk71.json` → `origin.created_by`, `origin.method`.** The metadata credits Codex for the Lean upper-bound proof but does not account for `Verfahrenssucher, A-10`, the data file's recorded creator. The pair-product search, choice of completion matrix, and exact coefficient solve are distinct from writing the Lean proof. Credit the recorded creator for the data work, document what is known about the agent or human role and any model used, and mark unknowns explicitly. Say that the search script was not retained in the repository. Keep the existing distinction between the 12 products from Lacelle and the 18 pair products found locally.

3. **`lean/palomarRankNine/formalization.yaml` → Stapleton source, `title` and `note`; `project.description` ("RELATION TO PREVIOUS WORK").** The displayed bound, if read without restrictions, gives (3+2)9+3−2 = 46, contradicting the registered equality. The note says the bound does not apply but does not identify the missing hypothesis. Preserve the bibliographic title if accurate, but cite the precise theorem and state which hypothesis rules out its application in every orientation. If the source does not support that explanation, correct the comparison.

## Hints

1. **`ChallengeRankNine.lean` → `BilinearAlgorithm` docstring; `SolutionRankNine.lean`; `comparatorRankNine.json`.** No statement change is needed. The compared declaration quantifies over `K : Type u` with only `[Field K]` and asserts `tensorRank K 3 2 9 = 45`. The definition takes the infimum of lengths of the stated bilinear algorithms; the schoolbook algorithm makes that set nonempty, so the infimum is its minimum. The Solution declares the same theorem, and Comparator names the correct modules and theorem. For precision, change "tensors of rank one" to "tensors of rank at most one" in the shared docstring, since zero summands are permitted. Keep the shared definitions synchronized if making that edit.

2. **Hopcroft–Kerr source, `id` and `location`; description ("RELATION TO PREVIOUS WORK").** The journal DOI identifies the 1971 paper, not the 1969 report used for the conjecture. Give the report its own locator and cite the conjecture's page or section; cite Theorem 1 for the journal construction, as the data file does. Add a full reference for the JaJa–Takche bound, identifying the secondary source actually consulted.

3. **Description ("OPEN QUESTIONS").** Replace "For 10 ≤ m ≤ 12 the question is open" with a statement scoped to the dated literature check. The supplied files establish neither that global open-status claim nor the status over GF(2) for 13 ≤ m ≤ 15. Distinguish those cases and give theorem-level links for the exact ranks attributed to earlier entries.

4. **`project.authors`, `responsible_maintainers`, `automation.methods`.** The prose and contributor role agree that Jeserigk coordinated and maintained the project rather than writing its proofs. Make that distinction in structured credit if the schema supports it. Separately, the Codex `models` list names only Astra, although its `tool_setup` also credits an unversioned Sol model. Record Sol separately without identifying it as the verified GPT 6.2 Sol reviewer, and record both literature-check dates in the ChatGPT automation entry.

5. **`review.notes` ("FINAL RUN", "RED TEAM"); `OVERVIEW.md` → introduction and "Checks".** Pin the actual submission commit and link the run evidence or the diff showing that the checked Lean and Comparator files are unchanged. The supplied files permit a static comparison, not independent confirmation of the reported runs or imported proofs. In the overview, say "axiom report for the Solution theorem," not "axiom report of the statement": the Challenge intentionally contains `sorry`. Also clarify that version 3 records the initial red-team corrections and version 4 supersedes its upper-bound provenance.

## Einordnung (Begleitchat)

- **Punkt 1 (Yang) ist derselbe Fehler wie bei Hopcroft–Kerr und Lacelle.** Die Notiz sagt „The proof starts from this bound and Yang's normal form“, das Feld sagt `background`. S18-12 sollte Yang ausdrücklich unverändert lassen; der Auftrag ist dem Hinweis von Palomar wörtlich gefolgt, statt alle Quellen zu prüfen. Die Prüfliste wird ergänzt: Label gegen Notiz bei **jeder** Quelle prüfen, nicht nur bei den genannten.
- **Punkte 2 und 3** hat Palomars echte Durchsicht in zwei Runden nicht gemeldet. Sie sind aber berechtigt und mit wenig Text zu beheben, deshalb gehen sie mit in S18-13. Punkt 3: Stapletons Schranke ergäbe ohne Einschränkung 46. Die Begründung, warum sie nicht greift, gehört deshalb in die Notiz.
- **Die Hinweise** bleiben bis auf den Schreibfehler im OVERVIEW („axiom report of the statement“) unberührt.
  - Hinweis 1 würde die gemeinsamen Definitionen und damit Lean-Dateien ändern.
  - Die Hinweise 2 bis 5 betreffen Wortlaut und Belege ohne Widerspruch.
  - Jede weitere Änderung birgt das Risiko neuer Folgefehler.
