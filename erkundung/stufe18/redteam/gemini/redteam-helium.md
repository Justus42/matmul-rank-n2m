Außerhalb der Stufen, ungeprüft, kein Status.

> **Gemini-Antwort** (Auftrag S18-07, Red-Team-Lesung, Lesestand `redteam18-lesestand` bei `3cd27a04`; über die Bridge, Werkzeug `ask_gemini`, angefragtes Modell `gemini-4-helium`, sofort, nicht als Batch; Anfrage um die Vorgabe „höchstens acht Funde“ gekürzt, sonst wörtlich wie im Auftrag)
>
> - Datum: 21.12.2026, gegen 08:00
> - Modell: gemini-helium
> - Tokens: Eingabe 19.590 · Antwort 3.353 · Denken 20.377 · gesamt 43.320
> - Kosten unbekannt (kein Preis hinterlegt)
> - Denkstufe: high (thinking_level)
> - Speicherung bei Google: Projekteinstellung
> - finishReason: STOP (vollständig)
> - Eingelesen (5 Dateien, 58.995 Zeichen):
> -   - lean/MatMulRank/ChallengeRankNine.lean (3.898 Zeichen)
> -   - lean/MatMulRank/SolutionRankNine.lean (2.016 Zeichen)
> -   - lean/palomarRankNine/formalization.yaml (29.112 Zeichen)
> -   - lean/palomarRankNine/OVERVIEW.md (9.437 Zeichen)
> -   - eintragstext-oeffentlich.md (14.532 Zeichen)

---

### Summary of the Four Referee Questions

1. **Consistency with the Lean statement:** The mathematical statement matches across all five files: `⟨3,2,9⟩` (`3 × 2` times `2 × 9`), rank `45`, every field `K` (`[Field K]`, arbitrary universe `u`). Checked arithmetic matches (`⌈(24·9+2)/5⌉ = 44`, `⌈(27+9)/2⌉ = 45`, schoolbook `54`, Bläser max `38`, Shitov `⌈63/2⌉ + 9 = 41`, substitution from `m = 7, 8` giving `41, 43`, Brent counts `1296`, `324`, `2916`, and line numbers in `ChallengeRankNine.lean` and `SolutionRankNine.lean`). Permutation invariance (`⟨2,3,9⟩`, etc.) is properly disclaimed as outside the registered statement. Issues with overclaiming, omissions, and unverifiable external claims are detailed in Findings 2, 3, and 5–8.
2. **Quality of the Lean statement:** Nothing found — the statement is neither empty nor trivially true nor misleading: `sInf` ranges over a nonempty set of natural numbers (schoolbook algorithm of length `54`; `r = 0` is impossible over a field since `1 ≠ 0`; empty set would yield `0 ≠ 45`), `→ₗ[K]` enforces `K`-linearity, and `Matrix.Mul` is standard matrix multiplication.
3. **Novelty claim:** The core novelty wording is appropriately cautious (`"to our knowledge, not proved"`, `"found no prior result... with the limitations stated"`, `"original-proof is a statement of provenance, not a consequence of the Lean verification"`), though the literature-check caveats have citation mismatches and missing field hypotheses (Finding 2), and the actual literature cannot be verified from these five files.
4. **Other referee objections:** See Findings 1 (`TO FILL` placeholders), 3 (`OPEN QUESTIONS`), 4 (`authors` vs. AI-only provenance), 5 (unverifiable claims and `native_decide`/`axiom` scan scope), 6 (`characteristic 2` heading and `RatFunc k` phrasing), 7 (dropped reviewer caveat and `"same products"`), and 8 (`"one-line overview"`).

---

### Findings (8 total, most important first)

#### 1. Unfinished `TO FILL` placeholders in `review` metadata (blocking)
- **Exact quotation** (`lean/palomarRankNine/formalization.yaml`, `review.reviewers` and `review.notes`):
  > `- "TO FILL (red team: Gemini 4 Helium, Claude Fable, GPT Astra)"`
  > `RED TEAM. TO FILL after the red-team readings (Gemini 4 Helium, Claude Fable, GPT Astra).`
- **Problem:** Literal placeholder text remains in the registry metadata while `review.status` is set to `agent-reviewed`, and `eintragstext-oeffentlich.md` does not disclose that red-team readings are still pending. In addition, `Gemini 4 Helium` appears here whereas every other mention names `Gemini 4 Neon`, with no explanation of whether these are two different models or a typo.
- **Concrete replacement text:** Either complete the red-team readings and replace both placeholders with the verified results and exact model names before submission, or remove the pending entries and write: `Planned external red-team readings (Gemini 4 Helium, Claude Fable, GPT Astra) have not yet been completed.`

#### 2. Citation mismatches, unverified sources, and missing field hypotheses in literature section (should fix)
- **Exact quotation** (`eintragstext-oeffentlich.md`, Section I.4; substantially identical in `formalization.yaml`, `project.description`):
  > `The check has limits: Bläser's papers and Hopcroft–Kerr 1971 were read only as publisher abstracts (the 1969 technical report of Hopcroft and Kerr in the original scan); formulas from Nazarov were taken at second hand.`
- **Problem:** `"Nazarov"` is mentioned here without any reference or reported bound in Section I.4, Section I.8, or `formalization.yaml` `sources`, and `"Bläser's papers"` is plural although only Bläser (1999) is cited. The text also states unconditionally what Hopcroft–Kerr (1971) prove and conjecture without indicating whether those claims were verified in the 1969 technical report or only in the abstract, and Section I.4 omits field hypotheses for Hopcroft–Kerr's upper bound, Bläser's bound, and Shitov's `R(⟨2,2,m⟩) = ⌈7m/2⌉`. (The cited external works and `lit/WACHE.md` cannot be checked from these five files.)
- **Concrete replacement text:** `The check has limits: Bläser (1999) and Hopcroft–Kerr (1971) were read only as publisher abstracts (Hopcroft–Kerr's 1969 technical report TR 69-44 was read in the original scan), and secondary references were not all checked in the original.` State explicitly alongside each bound in Section I.4 the field hypothesis under which it holds (or note that it was not verified from the full paper).

#### 3. Logical gap and missing citations in `Open questions` (should fix)
- **Exact quotation** (`eintragstext-oeffentlich.md`, Section I.7; identical in `formalization.yaml`, `project.description`):
  > `It does for 3 ≤ m ≤ 9 (m = 7, 8 and 9 from this repository: PALOMAR-2026-11-29-000120, PALOMAR-2026-12-03-000032 and this entry) and fails over every field for every m ≥ 16, where the same repository gives R_K ≤ 5m − ⌊m/16⌋, so that R_K(⟨3,2,16⟩) = 79 (PALOMAR-2026-12-16-000056). For 13 ≤ m ≤ 15 it fails over every field with at least three elements, where the same entry gives the ranks 64, 69 and 74.`
- **Problem:** No citation is given for `3 ≤ m ≤ 6` (although `⌈(24m+2)/5⌉ = 5m` follows from Yang's bound plus Hopcroft–Kerr). More seriously, an upper bound `R_K ≤ 5m − ⌊m/16⌋` does not by itself imply the equality `R_K(⟨3,2,16⟩) = 79`; the matching lower bound `79` (and `64, 69, 74` for `13 ≤ m ≤ 15`, e.g., from Yang plus one in `PALOMAR-2026-12-10-000009` or from `PALOMAR-2026-12-16-000056`) is not stated explicitly. (None of the earlier Palomar entries can be checked from these five files.)
- **Concrete replacement text:** `It holds for 3 ≤ m ≤ 6 by Yang's lower bound and Hopcroft–Kerr's upper bound, and for m = 7, 8, 9 by PALOMAR-2026-11-29-000120, PALOMAR-2026-12-03-000032 and this entry. It fails over every field for m ≥ 16, where PALOMAR-2026-12-16-000056 gives R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ (and, combined with the lower bound ⌈(24m+2)/5⌉ + 1, R_K(⟨3,2,16⟩) = 79), and over every field with at least three elements for 13 ≤ m ≤ 15, where the same lower bound and upper bounds yield 64, 69 and 74.`

#### 4. Tension between `authors` metadata and AI-only provenance (should fix)
- **Exact quotation** (`formalization.yaml`, `project.authors` and `project.description`):
  > `name: "Justus Jeserigk"`
  > `According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.`
- **Problem:** Structured metadata lists Justus Jeserigk as sole author, while `sources[0].contributors` records his role only as `"Coordination of the project and merging of changes"` and the prose states no human wrote or reviewed the proofs. Without an explicit clarification in `authors` or immediately adjacent to it, downstream registry consumers reading only `project.authors` will misattribute mathematical authorship.
- **Concrete replacement text:** Keep the field compliant with registry policy, and add in `project.description` right after the `authors`/coordination sentence: `In the structured metadata, Justus Jeserigk is listed under authors as the human project coordinator and responsible maintainer, not as the author of the mathematical arguments or Lean proofs.`

#### 5. Incomplete scope of `native_decide`/`axiom` scan and unverifiable proof/CI claims (should fix)
- **Exact quotation** (`eintragstext-oeffentlich.md`, Section I.5):
  > `In the 31 ported files, no sorry, no native_decide and no axiom declaration occur outside comments. The statement file has its sorry by design; outside the statement files, CI finds no sorry in the project.`
- **Problem:** The text covers `native_decide` and `axiom` declarations only for the 31 ported files, leaving unstated whether the other 61 loaded project modules (`92` loaded modules total per `formalization.yaml`) were scanned the same way. Separately, all proof-level and verification claims attached to external files (`YangBounds/*`, `decide +kernel`, SHA-256 hashes, GitHub Actions runs `50712901112`/`50712901122`/`50712901123`/`50712970753`, `#print axioms`, `leanchecker`, Comparator/NanoDa/`con-ron`, and the Python checker report) cannot be verified from the five attached files alone.
- **Concrete replacement text:** `In the 31 ported files, no sorry, no native_decide and no axiom declaration occur outside comments; across the remaining loaded modules, the absence of custom axioms and native_decide rests on the kernel axiom report below.` `The CI runs, imported Lean files and external checking reports cited here are not included in this five-file package and must be inspected at the referenced commit.`

#### 6. Imprecise heading for the any-characteristic reduction and unclear `RatFunc k` remark (minor)
- **Exact quotation** (`eintragstext-oeffentlich.md`, Section I.3; `lean/palomarRankNine/OVERVIEW.md`):
  > `Lower bound, characteristic 2. The same reduction is carried out without the hypothesis 2 ≠ 0.`
  > `From such data, Rigid.diagonal_witness constructs a diagonal witness (this step uses (2 : RatFunc k) = 0), and Rigid.caseA_contradiction derives False from CaseA and the witness.`
- **Problem:** Placing `YangBounds.rank_3_2_9_of_noCaseA` under `"Lower bound, characteristic 2"` blurs the fact that the reduction itself holds for *every* field (only `noCaseA_charTwo` assumes characteristic 2); `OVERVIEW.md` separates the two correctly. In `OVERVIEW.md`, stating `(2 : RatFunc k) = 0` inside `noCaseA_charTwo (k : Type u) [Field k] [CharP k 2] : NoCaseA k` is unclear without explaining why `RatFunc k` rather than `k` appears (this cannot be checked without `RigidWitnessB.lean`).
- **Concrete replacement text:** In Section I.3, rename the bullet to `Lower bound, reduction without 2 ≠ 0 and characteristic 2.` In `OVERVIEW.md`, write: `From such data, Rigid.diagonal_witness constructs a diagonal witness (internally using characteristic 2 on RatFunc k, which follows from [CharP k 2]), and Rigid.caseA_contradiction derives False from CaseA and the witness.`

#### 7. Dropped reviewer-independence caveat and imprecise `"same products"` wording (minor)
- **Exact quotation** (`eintragstext-oeffentlich.md`, Section I.5):
  > `Two AI readers compared the Lean statement with its intended meaning, independently and without the project history: a fresh Claude Code session in a reviewer role (Claude Opus 5.5) and GPT 6.2 Sol (OpenAI). Both confirmed it.`
  > `confirmed that the Lean tables describe the same products as the project's data file.`
- **Problem:** Unlike `formalization.yaml`, the public entry text omits that the Claude Code statement reviewer is the same model (`claude-opus-5-5`) as the authoring sessions of most Lean files. It also writes `"the same products"` rather than `formalization.yaml`'s `"the same 30 products"`, obscuring that the 15-product block is derived by restricting the first 15 products to three columns.
- **Concrete replacement text:** Add after `"Both confirmed it."`: `The Claude Code reviewer uses the same model (Claude Opus 5.5) as the authoring sessions of most Lean files, though in a fresh session without their history.` Replace the second phrase with: `confirmed that the Lean tables for ⟨3,2,6⟩ describe the same 30 products as the project's data file (with the 15-product ⟨3,2,3⟩ block taking their first 15 products on three columns).`

#### 8. Inaccurate description of `OVERVIEW.md` (minor)
- **Exact quotation** (`eintragstext-oeffentlich.md`, Section I.2; identical in `formalization.yaml`, `project.description`):
  > `A one-line overview with a link to the proof and the lemmas that carry it is in lean/palomarRankNine/OVERVIEW.md.`
- **Problem:** `lean/palomarRankNine/OVERVIEW.md` is a multi-section document containing a statement excerpt, a summary table, and six proof-assembly subsections, not a one-line overview.
- **Concrete replacement text:** `A short structured overview with links to the proof and the lemmas that carry it is in lean/palomarRankNine/OVERVIEW.md.`