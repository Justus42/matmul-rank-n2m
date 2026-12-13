> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 13.12.2026, 17:42
> - Batch: Auftrag claude:msgbatch_018Lk95mFoL7Ehnk41Ad71zy, abgegeben 13.12.2026, 17:12, fertig 13.12.2026, 17:17
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 24.081 · Ausgabe 40.274 (davon Denken 32.819)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,90 US-$ (Eingabe 24.081 × 4 $/M, Ausgabe inkl. Denken 40.274 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Referee report: ChallengePappus / SolutionPappus / formalization.yaml / public entry text

**Verdict.** The nine statements in the entry text and metadata match the Lean statements exactly: field hypotheses, numbers, ranges of m and the limit all agree. I found no blocking mismatch in the mathematics. The problems are in the framing: one unconditional sentence in the abstract, an open-question range the entry's own citations contradict, a verification claim that is premature, and gaps in attribution.

**What I confirmed from the files**
- All nine Solution statements are textually identical to the Challenge statements, and the Solution contains no `sorry`.
- The arithmetic is consistent:
  - ⌈165·25/34⌉ = 122 and ⌈165·99/34⌉ = 481.
  - 486/99 = 54/11.
  - ⌈(24m+7)/5⌉ = 64, 69, 74, 79 for m = 13 to 16.
  - ⌊2m/25⌋ ≥ 1 exactly when m ≥ 13, and ⌊m/16⌋ ≥ 1 exactly when m ≥ 16.
  - 63/13 < 165/34 < 1626/335 < 54/11 < 79/16.
- "2 ≠ 0 implies H_K but not conversely" and "H_K means |K| ≥ 3" are correct.
- The Fekete description of the limit matches the visible Solution code.

**What cannot be checked from the four files**
- Verification record: run numbers, the commit, the sha256, the axiom output, the counts 42 / 18 / 196 / 372, the identity of the definition blocks, and the use of `decide +kernel`.
- Mathematical content of imported modules: everything under `YangBounds.*` and `Pappus.*`, including the characteristic-two argument and the width-99 construction.
- Literature and history: all bibliographic claims, what the catalogues list, the geometric discovery story, and who did what.

## 1. Entry text or metadata versus the Lean statements

**1.1 Field condition dropped in the lead paragraph** — should fix
- Quote: "and we determine exact ranks below 5m at widths 13 to 16."
- Problem: Widths 13 to 15 are proved only under H_K. Over GF(2) they are open, as I.7 itself says. This sentence also opens `project.description`.
- Replacement: "and we determine the exact rank at width 16 over every field (79) and at widths 13, 14 and 15 over fields with at least three elements (64, 69, 74)."

**1.2 Open-question range contradicts the entry's own citations** — should fix
- Quote: "does not settle whether a saving occurs for some 3 ≤ m < 16"
- Problem: Yang's bound as quoted, ⌈(24m+2)/5⌉, equals 5m for 3 ≤ m ≤ 6. The related entries state R(⟨3,2,7⟩) = 35 and R(⟨3,2,8⟩) = 40. So widths 3 to 8 are settled, provided those results cover GF(2); the field scope is not stated for 7 and 8. The H_K question for widths 9 to 12 is missing.
- Replacement: "No saving is possible for 3 ≤ m ≤ 6 (Yang's bound) or, by the earlier entries, for m = 7, 8 [confirm field scope]. It is open whether a saving occurs for 9 ≤ m ≤ 15 over GF(2) and for 9 ≤ m ≤ 12 under H_K."

**1.3 Verification claim that is premature** — blocking until reconciled
- Quote (yaml): "The record of the final run on the head of the submission branch is lean/prosa/s16_05_schlusslauf.md." and "On the submission commit, all .lean files … are byte-identical to that commit (git diff empty)".
- Problem: The public text marks the same item "[TO FILL: final run on the submission commit.]". The yaml header's list of open items omits it. The yaml therefore asserts as done something that cannot have happened yet.
- Replacement: "[TO FILL: record of the final run on the submission commit <hash>, confirming that all .lean files, Lake files, comparatorPappus.json and .github/ are byte-identical to 1a47909…]." Also add this item to the header's open list.

**1.4 "Overlapping widths" overclaims and misplaces width 25** — should fix
- Quote: "Our algorithms improve the listed bounds at the overlapping widths, … and improve the Hopcroft–Kerr bound at larger widths, including 123 instead of 125 at width 25".
- Problem: Nothing is improved at widths 3 to 12, which also overlap. Width 25 lies inside the stated range of Sedoglavic's catalogue (3 ≤ m ≤ 32), so it is not a "larger width".
- Replacement: "Our bounds are below the listed ones at widths 13 to 32 under H_K (16 to 32 over every field), e.g. 64/65 at width 13, 79/80 at width 16 and 123/125 at width 25. Beyond the catalogues they improve Hopcroft–Kerr, e.g. 486/495 at width 99 under H_K."

**1.5 Hopcroft–Kerr certificates: three or four?** — should fix
- Quote: "integer certificates at widths 3, 4 and 5" versus "the four integer Hopcroft–Kerr certificates for widths 3 to 6".
- Problem: The two counts are not reconciled.
- Replacement: "…from integer certificates at widths 3, 4 and 5; a fourth certificate at width 6 was also checked by the Python program but is [not] used in the Lean proof."

**1.6 Novelty claim depends on a pending item** — should fix; premature until filled
- Quote: "the catalogues and searches we surveyed list no better count" / "In our literature search on [TO FILL …] we found no earlier…".
- Problem: The lead sentence is premature until the watch date exists. Sedoglavic's site and Perminov's `ranks.md` are mutable but are cited without access date or commit. No coverage range is given for Kauers–Moosbauer, Arai et al. or AlphaTensor.
- Replacement: "As of [date], the following sources (Sedoglavic, accessed [date]; Perminov ranks.md at commit [id]; …) list 5m at the widths stated for each."

**1.7 "We give algorithms" versus existence statements** — minor
- Quote: "We give exact bilinear algorithms with fewer than 5m products … for every m ≥ 16".
- Problem: The registered statements are rank inequalities, so they prove existence. By I.3, no coefficient table exists for width 99, and general m comes from subadditivity.
- Replacement: "We prove that exact bilinear algorithms with fewer than 5m products exist …; explicit coefficient certificates are supplied only at widths 13 to 18 and 25."

**1.8 Method facts that are not registered statements** — minor
- Quote: "Column subadditivity, R_K(a + b) ≤ R_K(a) + R_K(b)", "5·R_K(m) ≥ 24m + 7 for m ≥ 12", "`tensorRank_3_2_99_le`".
- Problem: These are library lemmas, not among the nine compared theorems. The last name lacks its namespace `MatMulRank.Kernsatz`.
- Replacement: "These auxiliary facts are proved in the imported library (e.g. `MatMulRank.Pappus.rank_subadditive`, `MatMulRank.Kernsatz.tensorRank_3_2_99_le`) and are kernel-checked, but they are not among the nine registered statements."

**1.9 "General" construction theorem and "no coefficient table"** — minor
- Quote: "together with a general construction theorem"; "No coefficient table for width 99 enters the proof."
- Problem: I.3 describes a theorem for "a specified class of paired systems on a net with nine points and nine lines", used once. I.6 says that "coordinates from a ChatGPT report" do enter.
- Replacement: "together with a construction theorem for cores on a nine-point net, used at width 99. No table of algorithm coefficients enters at width 99; the net realization uses explicit coordinates from a parameter family."

**1.10 Probe over ZMod 2** — minor
- Quote: "a probe instantiating all nine theorems over ZMod 2, ZMod 3, ZMod 5 and RatFunc (ZMod 2)".
- Problem: Over ZMod 2 the hypotheses of statements 2, 4, 6, 7 and 8 are false. The probe only type-checks them there.
- Replacement: "a probe type-checks all nine theorems at these four fields; over ZMod 2 the statements assuming H_K or 2 ≠ 0 are vacuous."

**1.11 Import guard wording** — minor
- Quote: "the Solution module is never imported together with another statement or solution file".
- Problem: SolutionPappus itself imports `MatMulRank.Solution`, the solution file of another entry.
- Replacement: "no module imports this Solution together with a statement file, or with a solution file other than `MatMulRank.Solution`, which this Solution imports for the bridge lemma."

**1.12 Counts 372 and 196** — minor
- Quote: "every .lean file in the repository (372)" / "lean4checker over all 196 project modules".
- Problem: The gap is unexplained. It is not stated that the Solution's whole import closure lies within the 196.
- Replacement: "lean4checker over all 196 modules of the `lean` project, which contain the full import closure of the Solution; the other 176 .lean files belong to [exploratory packages]."

**1.13 Source-of-record file name** — minor
- Quote: "transferred from erkundung/stufe16/eintragstext-pappus.md (version 2)".
- Problem: The attached public file is `eintragstext-oeffentlich.md`. Its abstract paragraphs 2 and 3 are not in the yaml.
- Replacement: Name the file of record and its version in the yaml header, and state that `project.description` omits the summary paragraphs.

## 2. Are any Lean statements empty, trivial or easy to misread?

No statement is empty or trivially true. The reading caveats below are all minor.

**2.1 Empty-set remark covers only lower bounds**
- Quote (Challenge): "an empty set would make the lower bounds and the exact values false … The set is not empty (schoolbook algorithm)."
- Problem: The upper bounds (statements 3 and 4 and the upper halves of 7 and 8) would be vacuously true for an empty set. Non-emptiness is asserted in a comment, not stated as a theorem. It does follow from `lower_all`: R(m) > 0 for m ≥ 1 forces the set to be non-empty. Editing the Challenge file would change its sha256, so the caveat belongs in the entry text.
- Replacement (entry, I.1): "The upper bounds are not vacuous: by statement 5 the rank is positive for m ≥ 1, so the set of lengths is non-empty and the infimum is attained."

**2.2 Statements 7 and 8 are narrower than what is proved, and partly redundant**
- Quote: "under H_K, 122 ≤ R_K(25) ≤ 123".
- Problem: The lower halves do not use H_K; the Solution derives them from `lower_all`. Statement 7 follows entirely from statements 4 and 5. Over GF(2), statements 3 and 5 already give 122 ≤ R(25) ≤ 124 and 481 ≤ R(99) ≤ 489.
- Replacement: "The lower endpoints hold over every field; H_K is needed only for the upper endpoints. Statement 7 is a corollary of statements 4 and 5."

**2.3 `limit_bounds`**
- Quote: "∃ L : ℝ, Tendsto … ∧ … ((2 : K) ≠ 0 → …) ∧ ((∃ a …) → …)".
- Problem: L is chosen per field, which the entry says correctly. Both implications are vacuous over GF(2). The statement does not expose L = inf R(n)/n, although the Solution proves L ≤ R(n)/n privately. No registered finite-m bound has slope 54/11; statement 4 gives 488 at m = 99.
- Replacement: "L may depend on K. The statement does not record that L ≤ R_K(n)/n for every n ≥ 1, and L ≤ 54/11 does not give R_K(m) ≤ 54m/11 for individual m."

**2.4 "Every m" in the lower bounds**
- Quote: "for every field and every m, 165m ≤ 34·R_K(m)".
- Problem: This is true but trivial at m = 0. It exceeds the earlier bound 24m + 7 ≤ 5R only for m ≥ 27 (9m ≥ 238), and likewise for 1626/335. For example, at m = 14 it gives 68, not 69.
- Replacement: "Statements 5 and 6 improve on the earlier bound 24m + 7 ≤ 5·R_K(m) only for m ≥ 27; for 12 ≤ m ≤ 26 the earlier bound is at least as strong."

## 3. What a critical referee would object to

**3.1 Lineage of the lower bounds is not named in the public text** — should fix
- Quote: "they extend the moving-frame inequalities of earlier work on this format".
- Problem: The yaml says the bounds "use the normalisation and lemmas" of the formalisation of Yang's Theorem 1, and the Lean names live in `YangBounds`. The public text names no one.
- Replacement: "They build on the normalisation and lemmas of Yang's proof (arXiv:2609.14393), as formalised and extended in this repository's entry PALOMAR-2026-12-10-000009, and add further inequalities derived from the Brent equations."

**3.2 The bound 1626/335 has no described proof and no attributed origin** — should fix
- Quote: "in other characteristics it follows from the stronger bound 1626/335"; contributors: "the linear combination behind the characteristic-two case of 165/34".
- Problem: Nothing says how statement 6 is proved, where 2 ≠ 0 is used, or who derived it. The Solution cites `YangBounds/Slope558.lean`, which no attribution mentions.
- Replacement: "Statement 6 is proved in `YangBounds/Slope558.lean` ([author]) by [combination]; the hypothesis 2 ≠ 0 is used in [step]."

**3.3 Relation to Eriksson is left vague** — should fix
- Quote: "conditional optimality barriers for that system … The present leading lower-bound coefficients are larger".
- Problem: No coefficient of Eriksson is given. The text does not say how the new bounds pass a "barrier", or whether the characteristic split in statement 6 draws on his "characteristic-dependent certificates".
- Replacement: "Eriksson obtains coefficient [x] and shows, conditionally, that the earlier system cannot exceed [y]; statements 5 and 6 exceed this because they use inequalities outside that system. [No / the following] result of that paper is used here."

**3.4 Catalogue comparison ignores coefficient rings** — should fix
- Quote: "64 instead of 65 at width 13".
- Problem: The entry does not state over which rings the catalogues list 5m. It also does not say whether the new H_K algorithms have integer coefficients or need denominators or a parameter. Neither can be checked here.
- Replacement: "The catalogued values are for [rings]; our width-13 to 15 algorithms require an element a ≠ 0, 1 and have coefficients in [ring], so the comparison is of ranks over fields with at least three elements."

**3.5 Scope and independence of review** — should fix
- Quote: "status: agent-reviewed"; "RED TEAM. [TO FILL: … Claude Fable and GPT Astra …]".
- Problem: The two reviews cover statement meaning only. One reviewer is the same model family (Claude Code) that wrote the Challenge and Solution. Two of the planned red-team models are listed as mathematical contributors. Sections I.3 and I.4 are checked by no one. If the red team changes the Challenge file, the statement check and its hash must be redone.
- Replacement: "Agent review covers only the match between the nine Lean statements and their intended meaning; proofs rest on the Lean kernel, and the Methods and Relation sections are the project's unreviewed account. One reviewer uses the same model as the authoring sessions, and two red-team models also contributed mathematics."

**3.6 Size of the improvement is not shown** — minor
- Quote: "The two new leading coefficients improve on 63/13".
- Problem: The gains are 3/442 ≈ 0.0068 and a further 9/11390 ≈ 0.0008. The gap to the upper bound remains about 0.055.
- Replacement: "63/13 ≈ 4.8462 < 165/34 ≈ 4.8529 < 1626/335 ≈ 4.8537, against upper limits 54/11 ≈ 4.9091 and 79/16 = 4.9375."

**3.7 Lower endpoint 122 is not new** — minor
- Quote: "The lower endpoints 122 and 481 … follow from statement 5 by rounding up."
- Problem: 122 already follows from the earlier bound, since (24·25 + 7)/5 = 121.4. Only 481 is new; the entry's two cited earlier bounds give 477 and 480.
- Replacement: "The endpoint 481 is new (the earlier bounds give 480); the endpoint 122 also follows from the earlier bound 24m + 7 ≤ 5·R_K(m)."

**3.8 Cryptic "+1"** — minor
- Quote: "contains the bound with "+1" for m ≥ 12 and the coefficient 63/13".
- Problem: A reader cannot tell what the "+1" is added to.
- Replacement: "proves 5·R_K(m) ≥ 24m + 7 for m ≥ 12 (Yang's bound plus one) and 13·R_K(m) ≥ 63m."

**3.9 Python second check is not linked to the Lean data** — minor
- Quote: "The 18 JSON source certificates … were also checked by a separate exact-arithmetic Python program".
- Problem: The text does not say that the JSON files agree with the coefficient lists Lean verifies. The check adds nothing to the Lean proof.
- Replacement: "This check concerns the JSON sources and is independent of the Lean proof; agreement between the JSON files and the Lean coefficient lists is [checked by … / not checked]."

**3.10 Internal labels and undefined terms** — minor
- Quote: "theorems A, B and F of the construction theorem"; "Brent rows (7) and (11)"; "18 triangle atoms with 27 redirection pairs".
- Problem: The numbering refers to documents not cited. "Core", "saving block" and "moving-frame" are undefined. Nothing explains how a 108-term core gives 486 products.
- Replacement: Give the document and path for each label, or replace it with a one-line description such as "two inequalities derived from the Brent equations (rows (7) and (11) of [file])".

**3.11 Discovery account presented as fact** — minor
- Quote: "found through projective incidence constructions of Pappus and Fano type".
- Problem: This history is not verified by anything in the entry. The proof uses only the certificates.
- Replacement: "According to the project's research notes, the certificates were found through …; the formal proof does not depend on this account."

**3.12 Citation details** — minor
- Quote: "Hopcroft and Kerr … (1971), doi:10.1137/0120004"; "(AIRR, v1, …, not peer reviewed)".
- Problem: The yaml says the result was read in Technical Report 69-44, not the SIAM version. Only Eriksson is flagged as not peer reviewed, although several other references are preprints. The field scope of Yang's theorem (written "R_K") is not stated.
- Replacement: "The formula was read in Cornell TR 69-44, Theorem 1 (hdl:1813/5902). arXiv and AIRR items are preprints."

**3.13 Model identifiers** — minor
- Quote: `models: ["Codex (OpenAI)"]`, "ChatGPT (OpenAI)", "openai/gpt-6.2-sol"; reviewer "GPT 6.2 Sol (OpenAI)".
- Problem: Product names appear without model versions, and one model is named two ways. Gemini 4 Neon must be added once the red-team item is filled.
- Replacement: Give one identifier with version per model, and use it consistently in `contributors`, `automation` and `review`.

**3.14 "Other models" sentence** — minor
- Quote: "Results in other models do not bound the exact bilinear rank considered here."
- Problem: Only upper bounds fail to transfer. The text does not say whether the cited approximate lengths are below 5m.
- Replacement: "Upper bounds in approximate or commutative models do not give upper bounds on the exact bilinear rank; [Dumitriu et al. report lengths below 5m for this format only approximately]."

**3.15 Permuted formats** — minor
- Quote: "Sedoglavic's catalogue for (2, 3, m)"; "or any permutation of its dimensions".
- Problem: The registered statements concern `tensorRank K 3 2 m` only. Invariance under permutation is standard but is not among the nine statements.
- Replacement: "The registered statements are for ⟨3,2,m⟩; comparison with ⟨2,3,m⟩ uses the standard invariance of tensor rank under permuting the format, which is not registered here."
