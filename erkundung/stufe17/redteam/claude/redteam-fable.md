> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 17.12.2026, 15:54
> - Batch: Auftrag claude:msgbatch_0165YCfJVQVuWTpJDrBdaFPx, abgegeben 17.12.2026, 15:27, fertig 17.12.2026, 15:32
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 32.921 · Ausgabe 42.091 (davon Denken 35.647)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,97 US-$ (Eingabe 32.921 × 4 $/M, Ausgabe inkl. Denken 42.091 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Referee report on the "plus one" entry (five files)

**Verdict.** The five Lean statements say what the entry's statement list (I.2) says, and none is vacuous. The problems are in the prose: two blocking items (3.1, 4.1), eleven "should fix" contradictions or overclaims, and the rest minor.

**What I could not check.** The imported modules (`YangBounds.*`, `MatMulRank.Definitions`, `MatMulRank.Solution`) are not among the five files. So I cannot check the proofs, the identity of the definition blocks, any CI run, hash or axiom report, or the content of any cited paper.

**Checked and consistent.**
- Arithmetic: 26 and 32 for statement 1 at (4,4) and (4,5); 31, 35 and 43 for statement 2 at ⟨4,3,4⟩, ⟨4,4,4⟩ and ⟨4,4,5⟩; 5m+4; 14 at ⟨3,3,2⟩; the n = 8 threshold for 5/2 n² − 3n; 1600 = 8·20·10.
- Subtraction never truncates (n ≥ 2 would suffice).
- Only statement 5 has a field hypothesis, and the texts say so.
- The Challenge file has 128 lines, and the Overview's line anchors L52/72/81/92/99 match the Solution file.
- The case split in the Solution matches the Overview.

## 1. Where the prose says more than, or something different from, the Lean statements

**1.1 Stapleton's range — should fix.**
- Quote: "Stapleton (Zenodo 24732045, 2026, Theorem B) proves (n+p)m + n − 2 on the same range" and "in particular it re-establishes that claim with a machine-checked proof".
- Problem: The metadata gives Theorem B's range as "n >= 4, l >= 3 and n - 1 <= (l - 1) m", which only "covers" statement 2's range. Lean re-proves the claim only for 4 ≤ n ≤ m.
- Replacement: "Stapleton (Theorem B) states (n+p)m + n − 2 for n ≥ 4, p ≥ 3 and n − 1 ≤ (p − 1)m, a range that contains ours. Statement 2 adds one, and re-proves that claim, only for 4 ≤ n ≤ m."

**1.2 Characteristic probe — should fix.**
- Quote: "All five statements are instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`."
- Problem: Statement 5 assumes `(2 : K) ≠ 0`, which fails in `ZMod 2`. The metadata says statement (5) was probed only over ZMod 3 and ZMod 5.
- Replacement: "Statements 1 to 4 are instantiated over ZMod 2, ZMod 3 and ZMod 5; statement 5 over ZMod 3 and ZMod 5, where 2 ≠ 0."

**1.3 Second checking program — should fix.**
- Quote: "written without access to the Lean tables or earlier checkers, verified all 1600 Brent equations, both for the source data and for the Lean tables"; in I.3: "checks the original data and the Lean tables".
- Problem: This contradicts itself and the metadata ("without access to the generators or earlier checkers"; "It also read the Lean tables as data"). The data checked is the project's JSON rewrite, not AlphaEvolve's notebook, and no comparison with the notebook is recorded. "Independent" hides that the program was written by the same model as the proofs.
- Replacement: "A second exact-arithmetic Python program, written by a fresh Claude Opus 5.5 session without access to the generators or earlier checkers, verified all 1600 Brent equations for the project's exact-fraction transcription of the AlphaEvolve data and for the Lean tables read as data."

**1.4 Comparator control — should fix.**
- Quote: "a deliberately altered statement is rejected".
- Problem: The metadata records a different control: "a control run with Classical.choice removed from the permitted axioms is rejected".
- Replacement: "A control run with Classical.choice removed from the permitted axioms is rejected, as intended."

**1.5 Entry text and metadata differ — should fix.**
- Quote: entry "The proof works at a generic point of the decomposition"; metadata "The proof passes to a generic point over K(z1, z2)"; metadata header "project.description contains its abstract and sections I.1 to I.4, I.6 and I.7".
- Problem: The two versions are not the same text, and "generic point of the decomposition" is not meaningful. Which is right cannot be checked from the files.
- Replacement: "The proof passes to a generic point over the function field K(z1, z2) and studies a chain of subspaces built from the decomposition." (Use this in both places if it matches the Lean source.)

**1.6 Attribution of proof drafts — should fix.**
- Quote: "Statement 1: proof drafts by OpenAI ChatGPT (dot assistant; exact model version not verified) for n ≥ 5, for n = 4 with m ≥ 6 and for ⟨4,2,5⟩ ≥ 32"; "Statement 2: proof draft by OpenAI ChatGPT (dot assistant)."
- Problem: The metadata attributes these drafts to "ChatGPT (OpenAI)" and credits the dot assistant only with "a minors argument for one step (B2)". The summary paragraph of I.6 also omits plain ChatGPT.
- Replacement: "Statements 1 and 2: proof drafts by ChatGPT (OpenAI). For one step of ⟨4,2,5⟩ ≥ 32 the dot assistant proposed a minors argument, which Claude Code (Opus 5.5) repaired."

**1.7 Verified commit differs from the submitted commit — should fix.**
- Quote: "Final run. On commit `db7b16e…` of branch `stufe17`"; metadata "The submission state is the head after the pull request that adds this paragraph".
- Problem: No run is recorded on the commit that would be submitted. The public text does not say this.
- Replacement: "The runs are on commit db7b16e…; the submitted commit differs from it only in formalization.yaml, OVERVIEW.md and one prose report, and in no .lean file."

**1.8 Description of the method — should fix.**
- Quote: "after a generic change of bases, the decomposition defines a pair of subspaces of K^r"; "All three lower bounds work with a fixed decomposition of the assumed length".
- Problem: Over a finite K there is no generic base change inside K. The Overview says the proofs drop products, pad, pass to a generic point over an extension field, and for ⟨4,2,5⟩ work "over the algebraic closure of K in part".
- Replacement: "Each lower-bound proof starts from a decomposition of the assumed length, drops products with zero left form, and passes to a generic point over an extension field of K; the ⟨4,2,5⟩ case works in part over the algebraic closure. No finite-field enumeration is used."

**1.9 "A few small cases" — minor.**
- Quote: "Apart from a few small cases, which use the same estimates with a pencil normal form".
- Problem: The Overview says the exceptional case is (n, p) = (4, 3), that is ⟨4,3,m⟩ for every m ≥ 4, an infinite family.
- Replacement: "Apart from the formats ⟨4,3,m⟩, which use the same estimates with a pencil normal form, the final case analysis is arithmetic."

**1.10 Scope of the no-`sorry` claim and of the dependencies — minor.**
- Quote: "The proof uses 62 Lean files ported unchanged"; "No `sorry`, no `native_decide` and no `axiom` declaration occur outside comments".
- Problem: The Challenge file contains five `sorry` by design. The metadata scopes the claim to the ported files and adds "earlier modules of the repository and MatMulRank.Solution" as dependencies.
- Replacement: "The proof uses 62 ported files, earlier modules of the repository and the bridge in MatMulRank.Solution. No sorry occurs outside the statement files, and no native_decide or axiom declaration occurs in the ported files outside comments."

**1.11 Tool name and module count — minor.**
- Quote: "`leanchecker` replays every module of the project".
- Problem: The metadata's final run says "lean4checker over all 260 project modules", while the repository has 589 `.lean` files. Which name is right cannot be checked.
- Replacement: "lean4checker replays all 260 modules of the Lean project (the repository has 589 .lean files), with --fresh on the Solution module."

**1.12 Overview, padding length — minor.**
- Quote: "pad the decomposition up to length `(n + p)·m`".
- Problem: The length to exclude is (n+p)m + n − 2, which is larger, so one cannot pad up to (n+p)m. This cannot be checked; it is possibly a truncated expression.
- Replacement: "(drop the products with zero left form, then pad to the fixed length required by `gen_exclusion`, quoted exactly from PlusOneEnd.lean)".

**1.13 Overview, self-description — minor.**
- Quote: "It claims nothing that is not in Lean."
- Problem: The file contains prose about proof mechanisms and a dependency list that Lean does not check. "All five proofs start with the bridge" is also not literally true for statement 3.
- Replacement: "It lists the Lean statements and describes, in prose not checked by Lean, how their proofs are assembled."

## 2. Empty, trivial or easily misread Lean statements

**No statement is empty or trivially true.** All hypotheses are satisfiable. With `sInf ∅ = 0` an empty set would make each bound false, not true, and the equality `= 32` forces the set to be non-empty.

**2.1 Count of statements — minor.**
- Quote: "We prove five statements in Lean 4 with Mathlib."
- Problem: Statement 3 follows from statements 1 and 2 by `split_ifs` and `omega`. The lower half of statement 5 is statement 1 at (4,5).
- Replacement: "We register five Lean theorems; the third only combines the first two, and the lower bound in the fifth is the first at (n, m) = (4, 5)."

**2.2 Theorem names — minor.**
- Quote: `yang_plus_one_all`, `stapleton_plus_one_all`, `three_three_plus_one_ge_five`.
- Problem: "all" suggests all formats, or all of Theorem B's range (see 1.1). "ge_five" refers to m ≥ 5, not to a bound.
- Replacement (docstring): "'all' means all 4 ≤ n ≤ m, not all formats and not the full range of Stapleton's Theorem B."

**2.3 Orientation — minor.**
- Quote: "Outside the ranges in the table nothing is claimed."
- Problem: A reader may expect ⟨5,2,4⟩ or other permuted formats to be covered. The entry text says they are not, but the Challenge file does not.
- Replacement: "The statements concern the literal orientation ⟨n,p,m⟩ with n ≤ m; permutation invariance of tensor rank is not stated here."

## 3. The novelty claim

**3.1 Limits of the literature check are missing from the public text — blocking.**
- Quote: "A literature check of 17 December 2026 … found no prior result that proves statement 1, 2 or 4 on its whole range over every field."
- Problem: Only the metadata says the check "did not read Bläser's originals (their formulas are cited at second hand)" and read Stapleton and Wu–Peng in other versions "because Zenodo refused access". Every "stronger/weaker" comparison in I.4 depends on this.
- Replacement: "The check cites Bläser's formulas at second hand and read Stapleton's and Wu and Peng's work in the versions on interplane.io, GitHub and hexagonmath.org, not the Zenodo records. All comparisons below are subject to this."

**3.2 Unconditional "are new" — should fix.**
- Quote: "The statements are new as general bounds over every field, not as values for every individual format." (abstract, and twice in the metadata)
- Problem: A dated literature check supports only "we found none". "The statements" also includes statement 3 (a corollary) and statement 5 (not over every field).
- Replacement: "To our knowledge (literature check of 17 December 2026), statements 1, 2 and 4 are new as general bounds over every field; they are not new at every individual format."

**3.3 Title — should fix.**
- Quote: "Lower bounds one above the known general bounds for the tensor rank of rectangular matrix multiplication, over every field".
- Problem: I.4 itself says known bounds exceed statement 2 for square formats from n = 8 on and on literal triples with p > m. The title also omits statement 5 and its hypothesis.
- Replacement: "Tensor-rank lower bounds for rectangular matrix multiplication over every field, one above the bounds of Yang and Stapleton, and R(⟨4,2,5⟩) = 32 when 2 ≠ 0".

**3.4 Statement 2 has no positive novelty range — should fix.**
- Quote: "Statement 2 is not new on its whole range. Bounds that equal or exceed it are known:".
- Problem: The list omits Bläser's rectangular bound for p > m (named one sentence earlier). It also omits Tomar's GF(2) bounds 31 and 35 (in the metadata sources), which equal statement 2 at ⟨4,3,4⟩ and ⟨4,4,4⟩. The text never says where statement 2 is claimed to be new.
- Replacement: "Bounds we found that equal or exceed statement 2 (the list may be incomplete): Bläser's rectangular bound for p > m, and the following. Outside these cases we found no bound over every field that equals or exceeds it."

**3.5 "Claimed" against "proves" — should fix.**
- Quote: "the bound claimed by Stapleton", "Stapleton's claimed 6m + 1" against "Stapleton … proves".
- Problem: The entry gives the same source two different epistemic statuses, and the cited Zenodo version was not the one read.
- Replacement: "Stapleton (Paper 68, Theorem B; read in the author's repository version) states (n+p)m + n − 2." (Use "states" throughout.)

**3.6 Exhaustive wording for ⟨3,3,m⟩ — minor.**
- Quote: "the previously known general bounds for ⟨3,3,m⟩ are".
- Problem: This asserts a complete list.
- Replacement: "the general bounds for ⟨3,3,m⟩ that we found are".

**3.7 "Cannot be improved" — minor.**
- Quote: "The constant in the first statement cannot be improved in general."
- Problem: Tightness is shown at two formats only, one of them only for 2 ≠ 0.
- Replacement: "The bound is attained at ⟨4,2,4⟩ (every field) and at ⟨4,2,5⟩ (2 ≠ 0), so it cannot be raised uniformly on 4 ≤ n ≤ m."

**3.8 Characteristic 2 — minor.**
- Quote: "In characteristic 2 the rank is 32 or 33".
- Problem: The upper bound 33 is external and not formalised.
- Replacement: "In characteristic 2, statement 1 gives at least 32, and the algorithm of Hopcroft and Kerr (1971), not formalised here, gives at most 33."

**Acceptable as worded, once 3.1 is added.** "we found no bound that equals or exceeds statement 1 on any part of its range" and the same for statement 4 with m ≥ 5 are properly hedged and consistent with every formula quoted in the files. Their truth cannot be checked here. Neither can "in characteristic 0" for Landsberg, the validity ranges of Bläser's bounds, or the 43 at ⟨4,4,5⟩.

**No claim either way for statement 5.** The entry does not say whether the exact value 32 is new. It should say so explicitly, one way or the other.

## 4. Further objections

**4.1 Metadata unfinished — blocking.**
- Quote: "TO FILL (red-team readings)"; "RED TEAM. TO FILL."; "Not submitted".
- Problem: There are placeholders in `review.reviewers` and `review.notes`.
- Replacement: Fill in the readings, or delete both placeholders and write: "No red-team reading has been done."

**4.2 Independence of the statement check — should fix.**
- Quote: "Two readers compared each Lean statement with its intended meaning, independently and without the project history".
- Problem: The metadata admits that the Claude reviewer "is the same model as the authoring sessions" and that the review covers statements only.
- Replacement: "Two AI readers, a fresh Claude Code session (the same model as the authoring sessions) and GPT 6.2 Sol, compared each Lean statement with its intended meaning without the project history. This covers the statements, not the proofs."

**4.3 References — minor.**
- Quote: "J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication"; "and hexagon:2611.00372".
- Problem: The metadata title ends "with GPT-6". The hexagon item is never cited in the text and its identifier is unexplained.
- Replacement: Use one title in both files, and cite Tomar's GF(2) bounds in I.4 (see 3.4) or drop the reference.

**4.4 "Transposed" — minor.**
- Quote: "In Lean it is transposed to ⟨4,2,5⟩".
- Problem: ⟨2,4,5⟩ → ⟨4,2,5⟩ is not a matrix transposition, which would give ⟨5,4,2⟩.
- Replacement: "In Lean it is rewritten for ⟨4,2,5⟩ by a permutation of the tensor factors".

**4.5 "The lemmas named here" — minor.**
- Quote: "The lemmas named here are kernel-checked in the build but not registered."
- Problem: I.3 names no lemmas.
- Replacement: "The lemmas named in OVERVIEW.md are kernel-checked in the build but not registered."

**4.6 Metadata header — minor.**
- Quote: "five compared theorems about lower bounds and one exact value".
- Problem: This reads as six results.
- Replacement: "five compared theorems: four lower bounds and one exact value".

**Underclaiming.** I found nothing material. The entry already notes that the lower bound 32 at ⟨4,2,5⟩ holds in every characteristic.
