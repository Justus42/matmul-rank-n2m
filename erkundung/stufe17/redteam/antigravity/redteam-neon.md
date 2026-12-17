Außerhalb der Stufen, ungeprüft, kein Status.

# Critical Referee Report (Stage 17 Red-Team Reading)

- **Reviewed commit:** `9c44fd567da16c8f67d0daea16ed2411c1051b93` (branch `redteam17-lesestand`)
- **Files read:** `lean/MatMulRank/ChallengePlusOne.lean`, `lean/MatMulRank/SolutionPlusOne.lean`, `lean/palomarPlusOne/formalization.yaml`, `lean/palomarPlusOne/OVERVIEW.md`, `eintragstext-oeffentlich.md` (and only the section "Text der Anfrage" of `erkundung/stufe17/s17-07-auftrag-redteam.md` on `main`).
- **Scope note on checkability:** Because `SolutionPlusOne.lean` is a wrapper that calls theorems imported from modules outside the five attached files (`MatMulRank.Definitions`, `MatMulRank.Solution`, `YangBounds.*`), the five files alone do not establish that the Lean project compiles, that `MatMulRank.Definitions` matches `ChallengePlusOne.lean` character for character, that CI checks (`lean4checker`, Comparator, NanoDa, `con-ron`, `#print axioms`, SHA-256 port check, characteristic probe, Python Brent checker) passed, that the imported proof files match the prose method descriptions, or that the cited literature and `lit/WACHE.md` are complete and accurately quoted. Where a claim depends on material outside the five files, this report flags it as uncheckable from the attached files.

---

## Question 1: Where do the entry text, the overview or the metadata say more than the Lean statements prove, or something different from them?

### Items checked and found consistent

- **Field hypotheses in the statement listings:** In `ChallengePlusOne.lean` (lines 97–126) and `SolutionPlusOne.lean` (lines 52–103), statements 1–4 quantify over `(K : Type u) [Field K]` with no further restriction, and statement 5 adds `(h2 : (2 : K) ≠ 0)`. This matches the statement tables and lists in `OVERVIEW.md` (lines 11–15), `eintragstext-oeffentlich.md` (lines 31–35), and `formalization.yaml` (lines 57–63).
- **Exact theorem signatures and parameter ranges in the statement listings:** The five theorem signatures in `ChallengePlusOne.lean` and `SolutionPlusOne.lean` match each other verbatim, and their parameter ranges (`4 ≤ n ≤ m`, `3 ≤ p`, `2 ≤ p`, `5 ≤ m`, `⟨4, 2, 5⟩`) match the listings in `OVERVIEW.md` (lines 11–15), `eintragstext-oeffentlich.md` (lines 31–35), and `formalization.yaml` (lines 57–63). The line links in `OVERVIEW.md` (lines 11–15) to `SolutionPlusOne.lean` (`#L52`, `#L72`, `#L81`, `#L92`, `#L99`) also match the line numbers of `SolutionPlusOne.lean` at this commit.
- **Natural-number subtraction:** In Lean 4, `+` and `-` on `ℕ` have equal precedence and associate to the left, while `*` binds tighter. In statement 1 (`(n + 2) * m + n - 2`), statement 2 (`(n + p) * m + n - 1`), and statement 3 (`(n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0)`), the hypotheses `4 ≤ n` and `n ≤ m` imply `(n + 2) * m + n ≥ 28 > 2` and `(n + p) * m + n ≥ 28 > 2`, so truncated subtraction on `ℕ` never truncates and agrees with ordinary integer subtraction. Statements 4 and 5 contain no subtraction.
- **Arithmetic of checked concrete values:** `(4 + 2) * 4 + 4 - 2 = 26`, `(4 + 2) * 5 + 4 - 2 = 32`, and for `⟨4, 2, 5⟩` the number of Brent equations is `(4 · 2) · (2 · 5) · (4 · 5) = 8 · 10 · 20 = 1600`.

### Findings

#### Finding 1.1 — Characteristic probe claims all five statements are instantiated over `ZMod 2`

- **Exact quotation (`eintragstext-oeffentlich.md`, line 85):**
  > - **Characteristic probe.** All five statements are instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`.
- **Problem:** Statement 5 (`rank_four_two_five_eq_32`) requires `(2 : K) ≠ 0`, which is false for `K = ZMod 2`, so statement 5 cannot be applied over `ZMod 2`. This directly contradicts `formalization.yaml` (lines 425–427: "applies each one where its hypotheses hold: statements (1) to (4) over all three fields, statement (5) over ZMod 3 and ZMod 5"). The CI probe itself cannot be checked from the five files.
- **Severity:** `blocking`
- **Concrete replacement text:**
  > - **Characteristic probe.** In CI, statements 1 to 4 are instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`, while statement 5 is instantiated over `ZMod 3` and `ZMod 5` (where `(2 : K) ≠ 0` holds).

#### Finding 1.2 — Contradictory description of the Comparator negative control

- **Exact quotation (`eintragstext-oeffentlich.md`, line 83):**
  > - **Comparator.** The Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa; a deliberately altered statement is rejected.
- **Problem:** This contradicts `formalization.yaml` (lines 434–435 and 449–450), which describes the negative control as removing `Classical.choice` from the permitted axioms ("a control run with Classical.choice removed from the permitted axioms is rejected, as intended"), not altering a statement. Neither control run can be checked from the five files, but the two documents disagree on what negative control was actually executed.
- **Severity:** `blocking`
- **Concrete replacement text:**
  > - **Comparator.** In CI, the Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa, and a control run with `Classical.choice` removed from the permitted axioms is rejected as intended.

#### Finding 1.3 — Entry title overstates both the field hypothesis and the comparison with known general bounds

- **Exact quotation (`eintragstext-oeffentlich.md`, line 5; `formalization.yaml`, lines 27 and 156):**
  > Lower bounds one above the known general bounds for the tensor rank of rectangular matrix multiplication, over every field
- **Problem:** First, statement 5 (`R_K(⟨4,2,5⟩) = 32`) is not proved over every field (it requires `(2 : K) ≠ 0`) and is an exact rank rather than only a lower bound. Second, "one above the known general bounds" says more than statement 2 achieves: within statement 2's range (`4 ≤ n ≤ m`, `p ≥ 3`), Bläser's 1999 rectangular bound is already strictly stronger for `p > m`, Bläser's 1999 FOCS bound `5/2 n² − 3n` is already strictly stronger over every field for square formats `n ≥ 8` (and nearby non-square formats by monotonicity; see Finding 3.2), and Landsberg (2014) is stronger in characteristic 0 for `⟨m,n,n⟩` with `8 ≤ m ≤ n`.
- **Severity:** `blocking`
- **Concrete replacement text:**
  > All-field lower bounds one above Yang's and Stapleton's general bounds for rectangular matrix multiplication, and R_K(⟨4,2,5⟩) = 32 for 2 ≠ 0

#### Finding 1.4 — `OVERVIEW.md` gives an impossible padding length `(n + p)·m` for Statement 2

- **Exact quotation (`lean/palomarPlusOne/OVERVIEW.md`, line 28):**
  > **Statement 2** has one chain: `stapleton_rank_ge` → `bound_algorithm` (drop the products with zero left form, pad the decomposition up to length `(n + p)·m`) → `gen_exclusion` at the generic point.
- **Problem:** Statement 2 proves `(n + p) * m + n - 1 ≤ tensorRank K n p m` for `4 ≤ n ≤ m` and `p ≥ 3`, so a proof by contradiction must exclude decompositions of length up to `(n + p) * m + n - 2`. Since `n ≥ 4`, `(n + p) * m + n - 2 ≥ (n + p) * m + 2 > (n + p) * m`, so a decomposition of length `(n + p) * m + n - 2` cannot be padded "up to length `(n + p)·m`" without an unmentioned reduction step. Because `PlusOneEnd.lean` is not among the five files, it cannot be checked whether `(n + p)·m` is a typo for `(n + p)·m + n − 2` or omits a reduction step, contradicting line 3 ("It claims nothing that is not in Lean").
- **Severity:** `blocking`
- **Concrete replacement text:**
  > **Statement 2** has one chain: `stapleton_rank_ge` → `bound_algorithm` (drop the products with zero left form and normalize/pad the decomposition to the target length used in `PlusOneEnd.lean`) → `gen_exclusion` at the generic point.

#### Finding 1.5 — Statement 2 is said to be on "the same range" as Stapleton (Theorem B) and to "re-establish that claim" without restricting the range

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 11 and 63; identically in `formalization.yaml`, lines 34–36 and 103):**
  > Second, R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for all 4 ≤ n ≤ m and p ≥ 3. This is one more than the bound claimed by Stapleton (2026), and in particular it re-establishes that claim with a machine-checked proof.
  >
  > Stapleton (Zenodo 24732045, 2026, Theorem B) proves (n+p)m + n − 2 on the same range.
- **Problem:** According to `formalization.yaml` (lines 217–218), Stapleton's Theorem B is stated for `n ≥ 4`, `l ≥ 3`, and `n − 1 ≤ (l − 1)m`, which is strictly wider than statement 2's range `4 ≤ n ≤ m`, `p ≥ 3` (for example, `⟨6, 3, 3⟩` satisfies `6 − 1 ≤ (3 − 1) · 3` but violates `n ≤ m`). Thus Stapleton's Theorem B is not stated "on the same range", and statement 2 re-establishes it only on the subrange `4 ≤ n ≤ m`, `p ≥ 3` (and Stapleton's preprint itself cannot be checked from the five files).
- **Severity:** `should fix`
- **Concrete replacement text:**
  > Abstract: Second, R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for all 4 ≤ n ≤ m and p ≥ 3, which is one more than Stapleton's claimed Theorem B (2026) and re-establishes it with a machine-checked proof on this range. Section I.4: Stapleton (Zenodo 24732045, 2026, Theorem B) states (n+p)m + n − 2 for n ≥ 4, p ≥ 3 and n − 1 ≤ (p − 1)m, which contains the range of statement 2.

#### Finding 1.6 — Self-contradictory description of the second checking program for Statement 5

- **Exact quotation (`eintragstext-oeffentlich.md`, line 88):**
  > - **Second checking program.** For the rank-32 decomposition behind statement 5, an independent Python program with exact rational arithmetic, written without access to the Lean tables or earlier checkers, verified all 1600 Brent equations, both for the source data and for the Lean tables.
- **Problem:** Claiming the program was "written without access to the Lean tables" contradicts the rest of the same sentence ("verified all 1600 Brent equations, both for the source data and for the Lean tables") and contradicts `formalization.yaml` (lines 462–463), which says "without access to the generators or earlier checkers" (not without access to the Lean tables). It also omits `formalization.yaml`'s disclosure that the program was written by a fresh session of the same AI model (`Claude Opus 5.5`) that wrote the Lean proofs; the checking program cannot be verified from the five files.
- **Severity:** `should fix`
- **Concrete replacement text:**
  > - **Second checking program.** For the rank-32 decomposition behind statement 5, a Python program with exact rational arithmetic (written by a fresh Claude Code session without access to the generators or earlier checkers) verified all 1600 Brent equations on the source data and confirmed that the Lean tables encode the same 32 products after transposing and scaling by powers of 2.

#### Finding 1.7 — Scope of the `sorry` / `native_decide` / `axiom` check is overbroad and literally false for `ChallengePlusOne.lean`

- **Exact quotation (`eintragstext-oeffentlich.md`, line 81):**
  > No `sorry`, no `native_decide` and no `axiom` declaration occur outside comments; `decide +kernel` occurs once, in the integer check of the rank-32 decomposition.
- **Problem:** `ChallengePlusOne.lean` itself contains five `sorry` occurrences outside comments (lines 99, 106, 114, 120, 126), so the unqualified claim is literally false across the entry's files. Moreover, `formalization.yaml` (lines 413–415) restricts the syntactic check for `native_decide`, `axiom`, and `decide +kernel` to "the ported files" (62 files), whereas `SolutionPlusOne.lean` also imports earlier repository modules whose contents cannot be checked from the five files.
- **Severity:** `should fix`
- **Concrete replacement text:**
  > In the 62 ported files and `SolutionPlusOne.lean`, no `sorry`, `native_decide` or `axiom` declaration occurs outside comments, and `decide +kernel` occurs once, in the integer check of the rank-32 decomposition. Outside statement files, CI checks that no `sorry` occurs anywhere in the project, and `#print axioms` checks the transitive dependencies of all five theorems.

#### Finding 1.8 — Unformalized upper bound `33` in characteristic 2 for `⟨4, 2, 5⟩` is not explicitly marked as external

- **Exact quotation (`eintragstext-oeffentlich.md`, line 75; `formalization.yaml`, lines 128–129):**
  > In characteristic 2 the rank is 32 or 33; we know of no decomposition with 32 products there, and the upper bound 33 goes back to Hopcroft and Kerr (1971).
- **Problem:** Statement 1 proves `R_K(⟨4,2,5⟩) ≥ 32` in characteristic 2, but the upper bound `≤ 33` is not formalized in Lean and cannot be checked from the five files. Whereas Section I.4 explicitly flags the `m ≤ 4` external bounds for `⟨3,3,m⟩` as "not part of our formalization", this sentence states "the rank is 32 or 33" without making equally clear that `≤ 33` is unformalized external literature.
- **Severity:** `minor`
- **Concrete replacement text:**
  > In characteristic 2, statement 1 proves R_K(⟨4,2,5⟩) ≥ 32, while the unformalized upper bound R_K(⟨4,2,5⟩) ≤ 33 goes back to Hopcroft and Kerr (1971), leaving 32 or 33 as the possible values. We know of no 32-product decomposition in characteristic 2.

#### Finding 1.9 — Public entry text omits `formalization.yaml`'s caveat on CI claims, and `formalization.yaml` asserts an unverified field `K(z1, z2)`

- **Exact quotation (`eintragstext-oeffentlich.md`, line 41; `formalization.yaml`, lines 82–83):**
  > All three lower bounds work with a fixed decomposition of the assumed length and derive a contradiction; no finite-field enumeration is used.
  >
  > The proof passes to a generic point over K(z1, z2) and studies a chain of subspaces built from the decomposition
- **Problem:** From the five attached files, none of the internal proof mechanisms (absence of finite-field enumeration across all imported modules, the specific function field `K(z1, z2)` named only in `formalization.yaml` and absent from `eintragstext-oeffentlich.md` and `OVERVIEW.md`, or any of the CI runs listed in Section I.5) can be verified. Unlike `formalization.yaml` (lines 415–416: "The results below are recorded in the repository's GitHub Actions runs; the source files alone do not establish them"), `eintragstext-oeffentlich.md` Section I.5 omits this caveat.
- **Severity:** `minor`
- **Concrete replacement text:**
  > In `eintragstext-oeffentlich.md` Section I.5, add: The verification results below are recorded in the repository's GitHub Actions runs and checking scripts; the statement and wrapper proof files alone do not establish them.
  >
  > In `formalization.yaml` lines 82–83 (unless `K(z1, z2)` is verified in the Lean proof and added to the entry text): The proof passes to a generic point of the decomposition and studies a chain of subspaces built from it.

---

## Question 2: Is any Lean statement empty, trivially true, or likely to be read differently from what it formally says?

### Items checked and found sound

- **Non-vacuity:** None of the five statements in `ChallengePlusOne.lean` is empty or vacuously true. All hypothesis sets (`4 ≤ n ≤ m`, `3 ≤ p`, `2 ≤ p`, `5 ≤ m`, `(2 : K) ≠ 0`) are inhabited by infinitely many parameters and fields.
- **Faithfulness of `BilinearAlgorithm` and `tensorRank`:** `BilinearAlgorithm` quantifies over `K`-linear forms (`Matrix (Fin n) (Fin l) K →ₗ[K] K` and `Matrix (Fin l) (Fin m) K →ₗ[K] K`), not arbitrary functions, so both sides of `correct` are genuine bilinear maps and there is no finite-field function-vs-polynomial loophole. The schoolbook algorithm of length `n * l * m` ensures `{r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}` is nonempty, and as `ChallengePlusOne.lean` (lines 52–54) observes, Mathlib's `sInf ∅ = 0` would make all five statements false (`≥ 26 > 0` or `= 32`), not vacuously true.
- **Operator precedence and `ℕ` subtraction:** All expressions parse as intended and no subtraction truncates on the stated ranges.

### Findings

#### Finding 2.1 — `plus_one_bundle` (Statement 3) is a trivial syntactic wrapper counted as a separate theorem

- **Exact quotation (`lean/MatMulRank/ChallengePlusOne.lean`, lines 111–114; `eintragstext-oeffentlich.md`, line 9):**
  ```lean
  theorem plus_one_bundle (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 2 ≤ p)
      (hm : n ≤ m) :
      (n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m := by
    sorry
  ```
  > We prove five statements in Lean 4 with Mathlib. Four of them hold over every field, without any condition on the characteristic.
- **Problem:** `plus_one_bundle` is mathematically redundant: its proof in `SolutionPlusOne.lean` (lines 84–88) is a five-line `split_ifs` dispatch to `stapleton_plus_one_all` (`p ≥ 3`) and `yang_plus_one_all` (`p = 2`). While Section I.2 notes "This is statements 1 and 2 in one formula", announcing "five statements ... Four of them hold over every field" in the abstract (while then skipping statement 3 in the abstract; see Finding 4.3) is likely to be read as claiming four independent all-field results rather than three plus a convenience bundle.
- **Severity:** `should fix`
- **Concrete replacement text:**
  > We prove five Lean 4 theorems with Mathlib: three all-field lower-bound theorems, one convenience bundle combining the first two into a single formula, and one exact rank over every field with 2 ≠ 0.

#### Finding 2.2 — `stapleton_plus_one_all` and `plus_one_bundle` leave `p` unbounded above without noting the asymmetry in the Lean file

- **Exact quotation (`lean/MatMulRank/ChallengePlusOne.lean`, lines 101–105):**
  ```lean
  /-- **Stapleton plus one**: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)`.
  Range: all natural numbers `n, p, m` with `4 ≤ n ≤ m` and `p ≥ 3`. Field: every field `K`. -/
  theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
      (hm : n ≤ m) :
      (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  ```
- **Problem:** A reader seeing `4 ≤ n ≤ m` and `p ≥ 3` may expect `p` to be bounded by `n` or `m`, or expect the bound to be optimal across orientations. Formally `p` is unbounded above (`p > m` is included), where the literal bound `(n + p) * m + n - 1` is strictly weaker than permuting the same theorem to `(n + m) * p + n - 1` and strictly weaker than Bläser's 1999 rectangular bound. While Section I.4 explains this asymmetry, `ChallengePlusOne.lean` itself does not mention it.
- **Severity:** `minor`
- **Concrete replacement text:**
  ```lean
  /-- **Stapleton plus one**: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)` for all `4 ≤ n ≤ m`, `p ≥ 3` and every field `K`.
  Note that `p` is not bounded above; the bound is asymmetric and strongest when a format is oriented so that `p ≤ n ≤ m`. -/
  ```

#### Finding 2.3 — Alignment of `tensorRank` between `ChallengePlusOne.lean` and `SolutionPlusOne.lean` relies on an unattached file

- **Exact quotation (`lean/MatMulRank/SolutionPlusOne.lean`, lines 18–20):**
  > The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from `MatMulRank/Definitions.lean`, whose block of shared definitions is character for character the block of `MatMulRank/ChallengePlusOne.lean`.
- **Problem:** Because `SolutionPlusOne.lean` does not import `ChallengePlusOne.lean` and `MatMulRank/Definitions.lean` is not among the five attached files, a referee reading only the five files cannot directly verify that the `tensorRank` proved in `SolutionPlusOne.lean` is definitionally identical to the `tensorRank` declared in `ChallengePlusOne.lean`; this equivalence rests entirely on the external Comparator and CI checks.
- **Severity:** `minor`
- **Concrete replacement text:**
  > The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from `MatMulRank/Definitions.lean`, whose shared definition block is verified in CI and by the Comparator to match `MatMulRank/ChallengePlusOne.lean` character for character.

---

## Question 3: Is the novelty claim stated correctly?

### Summary of novelty claims checked

- **Title** (`eintragstext-oeffentlich.md` line 5; `formalization.yaml` lines 27, 156): Overclaims; addressed in **Finding 1.3** above.
- **Statement 1 (`⟨n, 2, m⟩`, `4 ≤ n ≤ m`):** The claim "Apart from our own earlier exact value R(⟨4,2,4⟩) = 26, we found no bound that equals or exceeds statement 1 on any part of its range, over any field" (`eintragstext-oeffentlich.md` line 62; `formalization.yaml` lines 100–102) is consistent with all literature cited in the five files (Yang 2026 is 1 smaller everywhere; Bläser's 1999 rectangular bound maximized over permutations gives `(n + 2)m + n − m − 1 < (n + 2)m + n − 2` for `m ≥ 4`; Bläser 2003 gives `6n − 4 < n² + 3n − 2` for `n ≥ 4`). However, completeness of the literature search (`lit/WACHE.md`) cannot be checked from the five files.
- **Statement 4 (`⟨3, 3, m⟩`, `m ≥ 5`):** The claim "We found no bound that equals or exceeds statement 4 for any m ≥ 5, over any field, including GF(2)" (`eintragstext-oeffentlich.md` line 68; `formalization.yaml` lines 117–119) is consistent with all literature cited in the five files (Stapleton Theorem A is `6m + 1`; Bläser 2003 is `5m + 4 < 6m + 2` for `m ≥ 5`; monotonicity from `⟨3,3,4⟩` gives at most `28 < 32 = 6·5 + 2`). Again, completeness of `lit/WACHE.md` cannot be checked from the five files.
- **Statement 2 (`⟨n, p, m⟩`, `4 ≤ n ≤ m`, `p ≥ 3`) and overall novelty claims:** Several inaccuracies and omissions need correction (Findings 3.1–3.4 below).

### Findings

#### Finding 3.1 — "new as general bounds over every field, not as values for every individual format" understates infinite-family exceptions, sweeps in Statements 3 and 5, and drops the literature-check hedge

- **Exact quotation (`eintragstext-oeffentlich.md`, line 15; `formalization.yaml`, lines 40–42 and 168–170):**
  > In parts of these ranges, stronger bounds are known (Section I.4). The statements are new as general bounds over every field, not as values for every individual format.
- **Problem:** First, saying "not as values for every individual format" understates the exceptions for statement 2: prior literature already beats statement 2 on **infinite families** of formats within its range (all `p > m` on the literal triple by Bläser 1999; all square formats `n ≥ 8` and near-square formats by Bläser 1999 FOCS plus monotonicity; and `⟨m,n,n⟩` with `8 ≤ m ≤ n` in characteristic 0 by Landsberg 2014). Second, "The statements" sweeps in statement 3 (a syntactic packaging of 1 and 2) and statement 5 (an exact rank for a single format requiring `2 ≠ 0`, using AlphaEvolve's existing upper bound). Third, asserting unconditionally that the statements "are new" is stronger than the text's own hedged literature check ("found no prior result", Section I.4), especially given that Bläser's originals were not read and Zenodo refused access (`formalization.yaml` lines 472–474).
- **Severity:** `blocking`
- **Concrete replacement text:**
  > Within the range of statement 2, equal or stronger bounds are already known on several individual formats and infinite subfamilies (Section I.4). To the best of our literature check of 17 December 2026, statements 1, 2 and 4 improve by one on the previously known general all-field bounds covering their full stated ranges (Yang 2026 and Stapleton 2026), while statement 5 combines statement 1 with AlphaEvolve's 2025 upper bound for ⟨4,2,5⟩ when 2 ≠ 0.

#### Finding 3.2 — Statement 2's exception list uses an ambiguous negation and omits infinite non-square families implied by Bläser (FOCS 1999) via monotonicity (and Bläser 2003 for `p > n = m`)

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 63–67; `formalization.yaml`, lines 109–115):**
  > Statement 2 is not new on its whole range. Bounds that equal or exceed it are known:
  > - over every field: Peng and Wu (manuscript of 9 December 2026, github.com/zxcipo753/all-field-matmul-lower-bounds, Theorem 1.1) at ⟨4,3,4⟩ (32 > 31) and ⟨4,4,4⟩ (37 > 35);
  > - over every field: Bläser's 5/2 n² − 3n (FOCS 1999) for square formats from n = 8 on;
  > - in characteristic 0: Landsberg (SIAM J. Comput. 2014) for ⟨m,n,n⟩ with 8 ≤ m ≤ n;
  > - over GF(2): Wu and Peng (Zenodo 24836644) with R(⟨3,4,4⟩) ≥ 32 and R(⟨4,4,4⟩) ≥ 39, and a lower bound of 43 at ⟨4,4,5⟩, equal to statement 2.
- **Problem:** First, "Statement 2 is not new on its whole range" is ambiguous in English (it can be read as "nowhere on its range is it new", contradicting line 60). Second, directly from the definition of `BilinearAlgorithm` in `ChallengePlusOne.lean` (restricting matrices by zero-padding), `R_K` is monotone in each dimension: `R_K(⟨n, p, m⟩) ≥ R_K(⟨n, n, n⟩)` whenever `p ≥ n` and `m ≥ n`. Consequently, Bläser's `5/2 n² − 3n` (FOCS 1999) already exceeds statement 2 over every field not only for square formats `n ≥ 8`, but also for an infinite 2-parameter family of **non-square** formats — even in the optimal orientation `p ≤ n ≤ m` — such as `⟨12, 12, 13⟩`, where `5/2 · 12² − 36 = 324 > 323 = (12 + 12) · 13 + 12 − 1`. Third, the bullet list omits Bläser's 1999 rectangular bound for `p > m` (mentioned earlier in the paragraph) and Bläser (2003) (`2mn + 2n − m − 2` for `⟨n,m,n⟩`, cited on line 68), which beats statement 2 on `⟨n, p, n⟩` whenever `p > n` (difference `(n − 1)(p − n) − 1 ≥ 2`). Similarly, monotonicity from Landsberg (2014) may cover further formats in characteristic 0 (uncheckable here because Landsberg's formula is not stated).
- **Severity:** `should fix`
- **Concrete replacement text:**
  > Statement 2 is not new at every format in its range: over every field, equal or stronger bounds are known for p > m (Bläser 1999; and Bläser 2003 for ⟨n,p,n⟩), at ⟨4,3,4⟩ and ⟨4,4,4⟩ (Peng and Wu 2026), and for square formats n ≥ 8 together with near-square formats such as ⟨12,12,13⟩ by monotonicity from Bläser's 5/2 n² − 3n (FOCS 1999). Equal or stronger bounds are also known in characteristic 0 for ⟨m,n,n⟩ with 8 ≤ m ≤ n (Landsberg 2014, plus formats dominating them by monotonicity) and over GF(2) at ⟨3,4,4⟩, ⟨4,4,4⟩ and ⟨4,4,5⟩ (Wu and Peng 2026).

#### Finding 3.3 — Public entry text omits the limitations of the literature check (Bläser's originals unread; Zenodo inaccessible)

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 60 and 63):**
  > A literature check of 17 December 2026 (recorded in the repository in `lit/WACHE.md`) found no prior result that proves statement 1, 2 or 4 on its whole range over every field.
  >
  > Sources differ on whether Bläser states this bound over every field or over algebraically closed fields. Since R_K ≥ R_K̄ for the algebraic closure K̄ of K, a lower bound proved over every algebraically closed field holds over every field.
- **Problem:** `formalization.yaml` (lines 471–474) discloses that the literature check did not read Bläser's original papers (citing their formulas at second hand) and could not access Zenodo (reading Stapleton and Wu & Peng from alternative hosts), yet `eintragstext-oeffentlich.md` omits this caveat. In particular, the argument `R_K ≥ R_K̄` extends a bound to every field only if Bläser's proof holds over algebraically closed fields of *every* characteristic (not only characteristic 0), which cannot be verified without consulting Bläser's original paper.
- **Severity:** `should fix`
- **Concrete replacement text:**
  > A literature check of 17 December 2026 (recorded in `lit/WACHE.md`) found no prior result proving statement 1, 2 or 4 on its whole range over every field. That check did not consult Bläser's original papers directly (citing their formulas second-hand, so their exact characteristic hypotheses were not verified at first hand) and read Stapleton's and Wu and Peng's preprints from mirror repositories because Zenodo refused access.

#### Finding 3.4 — Novelty status of Statement 5 is left unstated in Section I.4

- **Exact quotation (`eintragstext-oeffentlich.md`, line 75; `formalization.yaml`, lines 127–128):**
  > - **⟨4,2,5⟩.** The rank 32 over fields with 2 ≠ 0 combines AlphaEvolve's decomposition with statement 1.
- **Problem:** Unlike statements 1, 2, and 4, Section I.4 does not explicitly state whether the exact rank `R_K(⟨4,2,5⟩) = 32` for `2 ≠ 0` is claimed to be new (combining AlphaEvolve's 2025 upper bound with statement 1's lower bound, which line 62 says was not matched by any bound found in the literature check).
- **Severity:** `minor`
- **Concrete replacement text:**
  > - **⟨4,2,5⟩.** The exact rank 32 over fields with 2 ≠ 0 combines AlphaEvolve's 2025 upper bound with the lower bound 32 from statement 1; our literature check of 17 December 2026 found no prior lower bound of 32 for ⟨4,2,5⟩ over any field.

---

## Question 4: What else would a critical referee object to?

#### Finding 4.1 — Unfinished `TO FILL` placeholders and inconsistent "submission state" claim in `formalization.yaml`

- **Exact quotation (`lean/palomarPlusOne/formalization.yaml`, lines 401, 439–441, and 474):**
  > `- "TO FILL (red-team readings)"`
  >
  > The submission state is the head after the pull request that adds this paragraph; that pull request changes only this file, lean/palomarPlusOne/OVERVIEW.md and lean/prosa/s17_06_schlusslauf.md, and no .lean file.
  >
  > RED TEAM. TO FILL.
- **Problem:** A registry metadata file cannot be submitted with `TO FILL` placeholders in `review.reviewers` and `review.notes`. Furthermore, lines 439–441 declare the head after the PR that added that paragraph to be "The submission state", which is inconsistent with the open `TO FILL` placeholders that require at least one further commit/PR before submission.
- **Severity:** `blocking`
- **Concrete replacement text:**
  > Replace the `TO FILL` placeholders with the completed red-team reading records before submission, and replace lines 439–441 with: The submission state is the commit after all red-team readings and resulting prose updates are merged, provided no `.lean` file changes after commit `db7b16e61a20d8bff30e0326b8e5f6449e40ab77` (otherwise all four CI workflows are re-run).

#### Finding 4.2 — Contradictory AI attribution across `eintragstext-oeffentlich.md` and `formalization.yaml` (and internally within `formalization.yaml`)

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 93–94; `formalization.yaml`, lines 375–382):**
  > - Statement 1: proof drafts by OpenAI ChatGPT (dot assistant; exact model version not verified) for n ≥ 5, for n = 4 with m ≥ 6 and for ⟨4,2,5⟩ ≥ 32; one step of the last was repaired by Claude Code (Opus 5.5).
  > - Statement 2: proof draft by OpenAI ChatGPT (dot assistant).
  >
  > ChatGPT (OpenAI) wrote the proof drafts behind statement (1) for n >= 5 (erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md, erkundung/n2n/chatgpt-rechteck-dreierkette.md), for n = 4 and m >= 6 (erkundung/n2n/chatgpt-n4-beweisfassung.md, erkundung/n2n/chatgpt-moonshot-n4-alle-m.md) and for <4,2,5> >= 32 (erkundung/chatgpt-425-geschlossene-beweisfassung.md), and the draft behind statement (2) (erkundung/format-npm/chatgpt-stapleton-plus-eins.md). OpenAI ChatGPT (dot assistant; exact model version not verified) proposed a minors argument for one step (B2) of <4,2,5> >= 32 (erkundung/dot-vorschlag-425-b2.md)
- **Problem:** `formalization.yaml` (`automation`, lines 373–384) treats `ChatGPT (OpenAI)` and `OpenAI ChatGPT (dot assistant; exact model version not verified)` as two separate contributors (the former wrote the main drafts for statements 1 and 2; the latter only proposed a minors argument for step B2 of `⟨4,2,5⟩ ≥ 32`), whereas `eintragstext-oeffentlich.md` (lines 92–94) drops `ChatGPT (OpenAI)` and attributes all of statements 1 and 2 to `OpenAI ChatGPT (dot assistant)`. Internally in `formalization.yaml`, `project.description` (line 132) also omits `ChatGPT (OpenAI)`, while `sources[0].contributors` (lines 178–199) omits `OpenAI ChatGPT (dot assistant)` completely; in addition, `eintragstext-oeffentlich.md` omits the `Claude companion session` (`formalization.yaml`, lines 196–197), omits the reused base case `⟨4,2,4⟩ = 26` in the per-statement attribution for statement 1, and refers to "GPT models from OpenAI (in Codex, including GPT 6.3 Astra)" without naming any other Codex model. Which attribution matches the actual logs cannot be checked from the five files.
- **Severity:** `blocking`
- **Concrete replacement text:**
  > Statement 1: proof drafts by ChatGPT (OpenAI) for n ≥ 5, for n = 4 with m ≥ 6 and for ⟨4,2,5⟩ ≥ 32 (with a minors argument for step B2 proposed by OpenAI ChatGPT (dot assistant; exact model version not verified) and repaired by Claude Code (Opus 5.5)), plus the earlier entry PALOMAR-2026-11-26-000064 for ⟨4,2,4⟩ = 26. Statement 2: proof draft by ChatGPT (OpenAI), applied consistently across `eintragstext-oeffentlich.md` I.6 and `formalization.yaml`.

#### Finding 4.3 — Broken statement numbering in the Abstract ("First", "Second", "Third", then "our fifth statement")

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 9–13; identically in `formalization.yaml`, lines 31–40):**
  > We prove five statements in Lean 4 with Mathlib. Four of them hold over every field, without any condition on the characteristic.
  > First, R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 for all 4 ≤ n ≤ m. ... Second, R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for all 4 ≤ n ≤ m and p ≥ 3. ... Third, R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 5, ...
  > ... and our fifth statement gives R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0.
- **Problem:** The abstract says "five statements ... Four of them hold over every field", lists only three all-field results ("First", "Second", "Third", where "Third" is actually Statement 4 in Section I.2), omits Statement 3 (`plus_one_bundle`) entirely, and then refers to "our fifth statement". This creates an immediate numbering mismatch with Section I.2 and `OVERVIEW.md`.
- **Severity:** `should fix`
- **Concrete replacement text:**
  > Statement 1 gives R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 for 4 ≤ n ≤ m, statement 2 gives R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for 4 ≤ n ≤ m and p ≥ 3, statement 3 bundles statements 1 and 2 into one formula, and statement 4 gives R_K(⟨3,3,m⟩) ≥ 6m + 2 for m ≥ 5. Statement 5 gives R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0.

#### Finding 4.4 — Mathematical imprecision in Statement 1's proof summary (`K^r` after a "generic change of bases", and omission of the algebraic-closure step for `⟨4,2,5⟩`)

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 43–46; `formalization.yaml`, lines 70–76):**
  > The proof follows Yang's normal form for ⟨n,2,m⟩ (arXiv:2609.14393): after a generic change of bases, the decomposition defines a pair of subspaces of K^r whose dimensions are governed by Yang's inequalities. To exclude length (n+2)m + n − 3, we add a finer accounting: a "star rank" over the first input row, a common kernel of the remaining rows, and a chain of three subspaces. The proof splits into three cases:
  > - n ≥ 5, including the square case n = m;
  > - n = 4 and m ≥ 6;
  > - the base cases ⟨4,2,4⟩ = 26 (our earlier entry PALOMAR-2026-11-26-000064) and ⟨4,2,5⟩ ≥ 32.
- **Problem:** First, over a finite field `K` (such as `GF(2)`), a "generic change of bases" does not exist in `K^r` itself; one must pass to a generic extension (function field) `L` of `K`, giving subspaces of `L^r` (consistent with `OVERVIEW.md` line 23: "at the generic point"). Second, the paragraph reads as if one uniform three-subspace method applies to all cases, whereas `OVERVIEW.md` (lines 21–26) shows `SolutionPlusOne.lean` splits into four cases, with `⟨4,2,5⟩ ≥ 32` working in part over the algebraic closure of `K` (`IsAlgClosed`) and `⟨4,2,4⟩` imported directly from stage 5. (The underlying Lean proof modules cannot be checked from the five files.)
- **Severity:** `should fix`
- **Concrete replacement text:**
  > For n ≥ 5 and for n = 4, m ≥ 6, passing to a generic extension L of K yields subspaces of L^r governed by Yang's inequalities, and length (n+2)m + n − 3 is excluded via star-rank accounting, a common kernel and a chain of three subspaces. The two base cases are proved separately: ⟨4,2,4⟩ ≥ 26 is imported from our earlier entry PALOMAR-2026-11-26-000064, and ⟨4,2,5⟩ ≥ 32 uses a dedicated chain working in part over the algebraic closure of K.

#### Finding 4.5 — Statement 2's proof summary calls an infinite family "a few small cases" and uses unexplained phrasing ("without dividing by a coordinate")

- **Exact quotation (`eintragstext-oeffentlich.md`, line 52; `formalization.yaml`, lines 78–82):**
  > Together they re-derive Stapleton's main inequality without dividing by a coordinate. One more product is gained from two further estimates: a residual budget on a Segre slice and a barrier that rules out two common kernels. Apart from a few small cases, which use the same estimates with a pencil normal form, the final case analysis is arithmetic.
- **Problem:** First, `OVERVIEW.md` (lines 28 and 42) states that `gen_exclusion` splits into the entire infinite family `(n, p) = (4, 3)` (`⟨4,3,m⟩` for all `m ≥ 4`, handled via `gen_last_exclusion` and `N4.delta_one_false`) and all other formats (`gen_general_exclusion`); describing an infinite family as "a few small cases" is misleading (and if "a few small cases" instead refers to subcases inside `PlusOneExclusion`, that cannot be checked from the five files). Second, "without dividing by a coordinate" is opaque without Stapleton's paper and uncheckable from the five files.
- **Severity:** `should fix`
- **Concrete replacement text:**
  > Together these estimates re-derive Stapleton's main inequality directly within the generic-point framework, and a residual budget on a Segre slice plus a two-kernel barrier gain one more product. Apart from the boundary family ⟨4,3,m⟩ (handled via `N4.delta_one_false` and a pencil normal form), the final exclusion is an arithmetic case analysis.

#### Finding 4.6 — Missing variable mappings for Bläser (1999) and Landsberg (2014), missing formula for Landsberg, and inconsistent epistemic hedging ("claimed" vs. "proves")

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 11, 63, and 66; `formalization.yaml`, lines 35–36, 103, 105, and 113):**
  > This is one more than the bound claimed by Stapleton (2026) *(line 11)* vs. Stapleton (Zenodo 24732045, 2026, Theorem B) proves (n+p)m + n − 2 *(line 63)*
  >
  > For p > m, Bläser's rectangular bound lk + kr + l − k + r − 3 (Comput. Complexity 8, 1999) is stronger on the literal triple.
  >
  > - in characteristic 0: Landsberg (SIAM J. Comput. 2014) for ⟨m,n,n⟩ with 8 ≤ m ≤ n;
- **Problem:** First, `lk + kr + l − k + r − 3` never states which of `l, k, r` maps to `n, p, m` (the comparison for `p > m` holds under `(l, k, r) = (n, p, m)`, giving difference `(n − 1)(p − m) − 2 ≥ 1`). Second, Landsberg (2014) swaps the variable names to `⟨m,n,n⟩` (`8 ≤ m ≤ n`) and omits Landsberg's bound formula altogether, so a reader cannot check the inequality from the five files. Third, the abstract hedges Stapleton's Zenodo preprint as "claimed", while Section I.4 drops the hedge and writes "proves" for both Stapleton (Zenodo) and Yang (arXiv).
- **Severity:** `should fix`
- **Concrete replacement text:**
  > For p > m, Bläser's rectangular bound np + pm + n − p + m − 3 (Comput. Complexity 8, 1999, with (l,k,r) = (n,p,m)) is strictly stronger on the literal triple ⟨n,p,m⟩, and in characteristic 0 Landsberg (SIAM J. Comput. 2014, Theorem 1.1) states a stronger bound [insert Landsberg's explicit formula] for ⟨p,n,n⟩ with 8 ≤ p ≤ n. Use "states" or "claims" consistently throughout Section I.4 for unrefereed preprints.

#### Finding 4.7 — Bibliographic and naming inconsistencies across the files

- **Exact quotation (`eintragstext-oeffentlich.md`, lines 84, 110, 117; `formalization.yaml`, lines 200, 301–306, 428–430, 445):**
  > - J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication, arXiv:2609.14393 (v3, 12 Oct 2026). *(vs. `formalization.yaml` line 200:* `title: "New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6"`*)*
  >
  > - T. S. Tomar, arXiv:2610.11823 (2026), and hexagon:2611.00372.
  >
  > `leanchecker` *(`eintragstext-oeffentlich.md` line 84; `formalization.yaml` lines 428–430)* vs. `lean4checker` *(`formalization.yaml` line 445)*
- **Problem:** Yang's paper title omits `"with GPT-6"` in `eintragstext-oeffentlich.md` (which title is accurate on arXiv cannot be checked from the five files). Tomar's two entries in Section I.8 omit their titles, and `hexagon:2611.00372` (`R(⟨3,4,4⟩) ≥ 31` and `R(⟨4,4,4⟩) ≥ 35` over `GF(2)` in `formalization.yaml` lines 301–306) is never cited in the body text of `eintragstext-oeffentlich.md` or `project.description`. Additionally, the replay tool is called `leanchecker` in some places and `lean4checker` in the final-run paragraph.
- **Severity:** `minor`
- **Concrete replacement text:**
  > Use the exact arXiv title of Yang (2026) in both files, give full titles for Tomar's works in Section I.8 (either citing `hexagon:2611.00372` in Section I.4 or removing it from I.8), and write `lean4checker` consistently in both files.

#### Finding 4.8 — Unnecessary upper-bound dependency in Statement 1 and pre-submission commit links in `OVERVIEW.md`

- **Exact quotation (`lean/MatMulRank/SolutionPlusOne.lean`, line 60; `lean/palomarPlusOne/OVERVIEW.md`, lines 5 and 44):**
  ```lean
  have h := (YangBounds.Gleich444.rank_four_two_four_eq_26 K).ge
  ```
  > Links point to the final-run commit [`db7b16e61a20d8bff30e0326b8e5f6449e40ab77`](https://github.com/Justus42/matmul-rank-n2m/tree/db7b16e61a20d8bff30e0326b8e5f6449e40ab77/lean) of the branch `stufe17`.
- **Problem:** Proving the `(4, 4)` case of `yang_plus_one_all` via `(rank_four_two_four_eq_26 K).ge` pulls the upper-bound module `Upper4x2x4` into Statement 1's dependency closure (`OVERVIEW.md` line 44) even though Statement 1 only needs the lower bound `26 ≤ tensorRank K 4 2 4`. Separately, `OVERVIEW.md` points to commit `db7b16e61a20d8bff30e0326b8e5f6449e40ab77` of branch `stufe17` rather than the final submission commit; clarifying that this commit is the last commit modifying `.lean` files avoids ambiguity once `OVERVIEW.md` itself is edited in later commits. Also, in `eintragstext-oeffentlich.md` line 104 ("the known upper bounds are larger"), no upper bound for `⟨3,3,m⟩` (`m ≥ 5`) is cited anywhere in the five files, so that remark cannot be checked from them.
- **Severity:** `minor`
- **Concrete replacement text:**
  > Links point to commit `db7b16e61a20d8bff30e0326b8e5f6449e40ab77`, the last commit touching `.lean` files on which the four final-run CI workflows ran. (Note that `yang_plus_one_all` uses `.ge` of the equality `rank_four_two_four_eq_26`, which places `Upper4x2x4` in its transitive dependencies.)
