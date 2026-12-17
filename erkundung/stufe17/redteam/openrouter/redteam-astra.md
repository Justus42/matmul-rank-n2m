> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.3-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 17.12.2026, 15:54
> - Batch: Auftrag openrouter:batch-1797517652-ec0ciJj9uecogOoYfoe4, abgegeben 17.12.2026, 15:27, fertig 17.12.2026, 15:33
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 22.683 · Ausgabe 16.005 (davon Denken 2.328) · gesamt 38.688
> - Kosten laut OpenRouter: 0,41 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

# Referee report

**Recommendation: revise before registration.** The five mathematical statements are well specified, and their formulations agree across the Challenge, Solution, overview and numbered public statements. I found no vacuous theorem, hidden field restriction, incorrect numerical constant or natural-number subtraction error in those statements.

There are, however, material problems with the public account of verification, the description of the scope of Stapleton's result, and the presentation of novelty. In particular, **the metadata itself supplies enough information to identify an infinite family on which a cited earlier bound already implies statement 2**, but the public comparison does not identify that family.

This is a document-based review, not a Lean build or an independent literature search.

## Scope and conventions

I use the following abbreviations:

- **C** — `ChallengePlusOne.lean`
- **S** — `SolutionPlusOne.lean`
- **Y** — `formalization.yaml`
- **O** — `OVERVIEW.md`
- **E** — `eintragstext-oeffentlich.md`

The distinction between three kinds of evidence is important:

1. **Directly inspectable:** the definitions in C, the five theorem signatures, and the proof scripts in S.
2. **Reported but not independently inspectable:** imported Lean lemmas, CI runs, axiom reports, comparator results, dependency reports, review records and decomposition checks.
3. **External mathematical and historical claims:** the contents of papers, priority, literature coverage, earlier registrations, model provenance and licensing.

The five files support the first category directly. They contain accounts of the other two categories, but not the underlying evidence.

Severity means:

- **Blocking:** resolve before publishing the entry as a verified registry record.
- **Should fix:** substantive correction or qualification needed.
- **Minor:** precision, consistency or editorial improvement.

---

# 1. Comparison with the Lean statements

## 1.1. Mathematical audit of the five statements

The following is what the supplied Lean declarations actually say.

| # | Formal mathematical content | Hypotheses | Assessment |
|---|---|---|---|
| 1 | \(R_K(\langle n,2,m\rangle)\ge (n+2)m+n-2\) | Any field; natural \(4\le n\le m\) | Matches |
| 2 | \(R_K(\langle n,p,m\rangle)\ge (n+p)m+n-1\) | Any field; natural \(4\le n\le m,\ p\ge3\) | Matches |
| 3 | \(R_K(\langle n,p,m\rangle)\ge (n+p)m+n-2+\mathbf1_{p\ge3}\) | Any field; natural \(4\le n\le m,\ p\ge2\) | Matches |
| 4 | \(R_K(\langle3,3,m\rangle)\ge6m+2\) | Any field; natural \(m\ge5\) | Matches |
| 5 | \(R_K(\langle4,2,5\rangle)=32\) | Any field with \((2:K)\ne0\) | Matches |

### Checks on potentially misleading details

- **Field hypotheses:** `[Field K]` occurs in all five declarations. Only statement 5 adds a hypothesis on the field. There is no stated infinitude, algebraic-closure or characteristic-zero assumption in statements 1–4.
- **Range of \(p\):** there is no upper bound on \(p\) in statements 2 and 3. In particular, \(p>m\) is genuinely included.
- **Subtraction:** these are natural-number expressions. In statements 1–3, \(n\ge4\) ensures that subtraction of 1 or 2 from the preceding sum does not truncate.
- **Bundle:** Lean adds the conditional term *after* the subtraction. For \(p\ge3\), this gives exactly statement 2, not a weaker bound.
- **Endpoints:** statement 1 gives \(26\) at \((4,4)\) and \(32\) at \((4,5)\); statement 4 gives \(32\) at \(m=5\) and \(38\) at \(m=6\).
- **Characteristic 2:** statement 1 gives the lower bound \(32\) at \(\langle4,2,5\rangle\) even in characteristic 2. Statement 5 does not give equality there.
- **Definition of rank:** the use of linear forms on the two separate inputs and fixed output matrices agrees with the public description of bilinear complexity. It does not formalize a border-rank or unrestricted arithmetic-complexity assertion.

**No finding in these categories concerning the numbered mathematical statements themselves.**

The proof bodies and theorem signatures in S visibly correspond to the declarations in C. Whether the imported definitions are actually identical, and whether the proof scripts elaborate and pass kernel checking, cannot be established from these files alone.

## 1.2. Verification claims

### F1. The public characteristic probe is materially misstated

**Severity: blocking**

**Quotation — E, I.5:**

> All five statements are instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`.

**Contrasting quotation — Y, review.notes:**

> statements (1) to (4) over all three fields, statement (5) over ZMod 3 and ZMod 5.

**Problem:** The public sentence naturally suggests successful application of all five results over all three fields. The hypothesis of statement 5 is false in `ZMod 2`. One can technically specialize a conditional theorem to an impossible hypothesis, but that is not a successful characteristic-2 application, and it is not what the metadata reports.

**Replacement:**

> The reported characteristic probe applies statements 1–4 over `ZMod 2`, `ZMod 3` and `ZMod 5`, and statement 5 over `ZMod 3` and `ZMod 5`. Statement 5 is not applicable over `ZMod 2`.

---

### F2. The public Comparator negative-control claim differs from the recorded test

**Severity: blocking**

**Quotation — E, I.5:**

> The Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa; a deliberately altered statement is rejected.

**Contrasting quotation — Y, review.notes:**

> a control run with Classical.choice removed from the permitted axioms is rejected, as intended.

And for the final run:

> the control run without Classical.choice was rejected.

**Problem:** These are different tests. Altering the allowed axioms tests the axiom policy; altering the theorem statement tests statement matching. The metadata records the former and does not document the latter. The alleged altered-statement test cannot be confirmed from any supplied file.

**Replacement:**

> The reported Comparator runs accepted all five statements with the Lean and NanoDa kernels. A negative control removing `Classical.choice` from the permitted axioms was rejected.

---

### F3. The scope of the `sorry` claim needs to be explicit

**Severity: should fix**

**Quotation — E, I.5:**

> No `sorry`, no `native_decide` and no `axiom` declaration occur outside comments; `decide +kernel` occurs once, in the integer check of the rank-32 decomposition.

**Contrasting quotation — C:**

> The five theorems below have `sorry`

**Problem:** In context the public sentence may intend the 62 ported files, but it can easily be read as applying to the formalization generally. C contains five actual `sorry` proof bodies. S visibly contains none of the prohibited constructs as executable proof code, but the imported files are unavailable.

**Replacement:**

> The Challenge deliberately contains five `sorry` placeholders. The reported source audit found no `sorry`, `native_decide` or `axiom` declaration in the 62 ported proof files outside comments, and one use of `decide +kernel`.

---

### F4. Kernel checking and the axiom audit are reported results, not demonstrated by the attachments

**Severity: should fix**

**Quotations — E, I.3 and I.5:**

> The lemmas named here are kernel-checked in the build but not registered.

> `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound` for each of the five theorems.

**Problem:** S consists principally of applications of imported results. Neither their definitions nor their axiom dependencies are available here. An absence of explicit axioms or `sorry` in S alone does not establish their absence from the transitive proof dependencies. The recorded CI results are relevant evidence, but the actual reports are not supplied.

**Replacement:**

> According to the cited build and axiom reports, the imported proofs passed kernel checking and each of the five final theorems depends only on `propext`, `Classical.choice` and `Quot.sound`. Only the five final statements are submitted for comparison.

---

### F5. The checker name and replay description are inconsistent

**Severity: should fix**

**Quotation — E, I.5:**

> `leanchecker` replays every module of the project, with `--fresh` on the solution module.

**Contrasting quotation — Y, review.notes, final run:**

> lean4checker over all 260 project modules with no failure, lean4checker --fresh on the Solution module with exit 0

**Problem:** The metadata also uses `leanchecker` for the earlier run, but `lean4checker` for the final run. The files do not establish whether these are aliases, separate tools or a naming error. The public account should identify the actual tool and command used.

**Replacement:**

> The final-run report records replay of all 260 project modules and a separate `--fresh` replay of the Solution module. Give the exact checker executable and version used in that run.

---

### F6. The independence claim for the Python checker is stronger in the public entry

**Severity: should fix**

**Quotation — E, I.5:**

> an independent Python program with exact rational arithmetic, written without access to the Lean tables or earlier checkers, verified all 1600 Brent equations, both for the source data and for the Lean tables.

**Contrasting quotation — Y, review.notes:**

> written by a fresh Claude Code session (Claude Opus 5.5) without access to the generators or earlier checkers

**Problem:** The metadata says *generators*, not *Lean tables*. These are different independence conditions. Reading the tables later as input would be consistent with either claim, but the stronger development-history assertion is not established here. Y also distinguishes Brent equations for the source data from monomial equations for the Lean tables.

**Replacement:**

> According to the checking report, a fresh Claude Code session wrote an exact-arithmetic Python checker without access to the generators or earlier checkers. It checked 1600 equations for each representation and compared the 32 products after the reported transformation and scaling.

The count \(1600\) is dimensionally consistent: \(8\cdot10\cdot20=1600\). That arithmetic does not establish that the equations were actually checked.

---

### F7. The checked commit and the proposed submission commit are different

**Severity: should fix**

**Quotation — Y, review.notes:**

> The submission state is the head after the pull request that adds this paragraph; that pull request changes only this file, lean/palomarPlusOne/OVERVIEW.md and lean/prosa/s17_06_schlusslauf.md, and no .lean file.

**Problem:** The recorded final runs concern `db7b16e61a20d8bff30e0326b8e5f6449e40ab77`, whereas the proposed submission state is a later, unspecified commit. No diff or final submission hash is supplied. The difference may be harmless, but that cannot be verified here.

**Replacement:**

> The cited final checks ran on commit `db7b16e61a20d8bff30e0326b8e5f6449e40ab77`. Identify the submitted commit separately and document or recheck that its proof, dependency and Comparator inputs match those of the checked commit.

---

### F8. The port, shared definitions and historical identity assertions cannot be audited here

**Severity: should fix**

**Quotations — E, I.1 and I.5:**

> The definition block is identical to the one of the earlier entries of this repository.

> The proof uses 62 Lean files ported unchanged from the project's exploration package; every file is compared with its source by SHA-256 in CI.

**Quotation — S:**

> The five proofs are those of `PlusOneFamilySolution.lean` of the package `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`, character for character, with the same imports.

**Problem:** None of the comparison targets is among the supplied files. C does visibly import only Mathlib and define its own `BilinearAlgorithm` and `tensorRank`; S visibly imports `MatMulRank.Definitions`. Their claimed identity is crucial to the verification story but cannot be checked directly here. The same limitation applies to the package history and hash comparisons.

**Replacement:**

> The project reports that CI compares the Challenge definition block with `MatMulRank.Definitions` and checks the 62 ported files against their exploratory sources. The corresponding comparison reports and source versions are the evidence for these identity claims.

---

### F9. The metadata contains unfinished review placeholders

**Severity: blocking**

**Quotations — Y:**

> `- "TO FILL (red-team readings)"`

> RED TEAM. TO FILL.

**Problem:** The metadata advertises `status: agent-reviewed` while retaining a placeholder reviewer and an unfinished review disclosure. The two completed statement checks are separately described, so the status need not be false, but a placeholder is not a reviewer and should not appear in a submission.

**Replacement:**

> Remove the placeholder reviewer and state which reviews have actually been completed, with their scope. If further red-team reviews are pending, say so explicitly rather than listing them as completed reviews.

## 1.3. Mathematical claims beyond the five registered theorems

### F10. The extension to every positive \(m\) is external, and “\(m\le4\)” needs a lower endpoint

**Severity: should fix**

**Quotation — E, I.4; substantially repeated in Y:**

> For m ≤ 4, known bounds (including manuscripts and repositories that have not been refereed) give at least 6m + 2 over every field; they are not part of our formalization:

**Problem:** Since the formal dimensions are natural numbers, the literal range \(m\le4\) includes \(m=0\). At \(m=0\), the multiplication has empty output, the zero-length algorithm suffices, and \(6m+2=2\) is false as a lower bound. The four listed positive cases and the eventual conclusion for \(m\ge1\) make the intended meaning clear.

The external values \(9,14,21,26\) do numerically suffice at \(m=1,2,3,4\), respectively, since the required values are \(8,14,20,26\). Their literature provenance cannot be checked here.

**Replacement:**

> For \(1\le m\le4\), the cited external results give at least \(6m+2\) over every field. Conditional on those results, including the cited unrefereed work, statement 4 extends to all positive \(m\).

---

### F11. The characteristic-2 upper bound is external

**Severity: should fix**

**Quotation — E, I.4:**

> In characteristic 2 the rank is 32 or 33; we know of no decomposition with 32 products there, and the upper bound 33 goes back to Hopcroft and Kerr (1971).

**Problem:** The formalized part is only the lower bound \(32\) in characteristic 2. The upper bound \(33\), its field generality and its history depend on the external attribution. Y identifies the paper, but its algorithm is not supplied.

**Replacement:**

> In characteristic 2, statement 1 gives \(R_K(\langle4,2,5\rangle)\ge32\); the upper bound of 33 is attributed to Hopcroft and Kerr (1971) and is not registered here. We have not identified a 32-product decomposition in characteristic 2.

---

### F12. Earlier equality and optimality should be distinguished from what statement 1 proves

**Severity: minor**

**Quotation — E, Abstract:**

> The constant in the first statement cannot be improved in general. R_K(⟨4,2,4⟩) = 26 over every field (registered earlier, PALOMAR-2026-11-26-000064), and our fifth statement gives R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0.

**Problem:** The arithmetic and the uniform optimality conclusion are correct. But the earlier exact equality is not one of these five conclusions: S uses an imported equality to derive the lower bound at \((4,4)\). The content of the earlier registration is not independently available here. Statement 5 alone already witnesses that the all-field uniform constant cannot be raised.

**Replacement:**

> Statement 5 attains statement 1 at \((n,m)=(4,5)\) whenever \(2\ne0\), so the uniform additive constant cannot be increased. The earlier entry PALOMAR-2026-11-26-000064 is cited for attainment at \((4,4)\) over every field.

---

### F13. Permutation and extension-of-scalars comparisons are not registered results

**Severity: minor**

**Quotations — E, I.1 and I.4:**

> Tensor rank is invariant under permuting the three dimensions of the format.

> Since R_K ≥ R_K̄ for the algebraic closure K̄ of K, a lower bound proved over every algebraically closed field holds over every field.

**Problem:** These are mathematical comparison principles beyond the five statements. The entry already acknowledges that permutation invariance is not registered; the same distinction should be explicit for scalar extension. The stated direction of the rank inequality is correct: an algorithm over \(K\) extends to a larger field.

**Replacement:**

> The comparisons use permutation invariance of matrix-multiplication tensor rank and the inequality \(R_L\le R_K\) for field extensions \(L/K\). These comparison principles are not among the five registered conclusions.

---

# 2. Are any Lean statements empty, trivial or misleading?

## 2.1. Vacuity and triviality

**No theorem is empty or vacuously true as a general statement.**

- Statements 1–4 have admissible natural-number parameters, including their displayed endpoints.
- Statement 5 has a genuine restriction on \(K\), but admissible fields exist. It is not a general statement restricted to an impossible hypothesis.
- The rank definition uses `Nonempty (BilinearAlgorithm ...)`, not a vacuous universal assertion over algorithms.
- The `correct` field quantifies over all input matrices and requires an actual multiplication identity.
- Natural-number truncation cannot make any of the claimed lower bounds zero in the stated ranges.

There is, however, one theorem that is mathematically an immediate repackaging, and two definitional subtleties worth recording.

### F14. Statement 3 is logically redundant

**Severity: minor**

**Quotation — E, Abstract:**

> We prove five statements in Lean 4 with Mathlib. Four of them hold over every field, without any condition on the characteristic.

**Problem:** This is factually correct as a count of declarations, but it may give an impression of four independent all-field results. Statement 3 is exactly the case split combining statements 1 and 2. Its S proof confirms this directly with `split_ifs`, applications of the two earlier theorems and arithmetic.

The numbered list already discloses this properly.

**Replacement:**

> We formalize three substantive all-field lower bounds, a single theorem combining two of them, and one exact rank under \(2\ne0\).

---

### F15. The definition of `tensorRank` relies on nonemptiness for its least-length interpretation

**Severity: minor**

**Quotation — C:**

> The set is never empty (the schoolbook algorithm has length `n * l * m`), so the infimum is its least element; Mathlib's convention `sInf ∅ = 0` is never used.

**Problem:** This is a valid ordinary mathematical explanation, but the supplied definition block contains no theorem proving the schoolbook construction or the least-element characterization. These facts may be proved in imported files, which cannot be inspected.

This is not a loophole making the lower bounds trivial: under the stated empty-infimum convention, emptiness would make their positive lower bounds fail.

**Replacement:**

> `tensorRank` is defined as `sInf` of attainable natural-number lengths; the schoolbook construction gives an attainable length \(npm\), justifying the least-length interpretation. The five registered statements do not separately assert this general existence result.

---

### F16. “Rank-one tensors” is slightly too strong for the allowed summands

**Severity: minor**

**Quotation — C, `BilinearAlgorithm` documentation:**

> this is a decomposition of the matrix multiplication tensor `⟨n, l, m⟩` into `r` tensors of rank one.

**Problem:** The structure does not require `alpha k`, `beta k` or `coeff k` to be nonzero. An individual summand may therefore be zero and have rank zero. This matters for the description of dropping or padding products, although it does not affect the minimum length.

**Replacement:**

> This is a decomposition into \(r\) simple tensors of rank at most one; zero summands are permitted. Allowing them does not change the minimum length.

---

### F17. Statement 5 says nothing about equality in characteristic 2

**Severity: minor, apart from the blocking probe error F1**

**Quotation — E, I.2:**

> if 2 ≠ 0 in K, R_K(⟨4,2,5⟩) = 32.

**Problem:** The statement itself is correct. The possible misreading is that excluding characteristic 2 establishes a different rank there, or that the lower bound also needs this hypothesis. Neither follows.

**Replacement:**

> If \(2\ne0\) in \(K\), then \(R_K(\langle4,2,5\rangle)=32\). The lower bound \(32\) holds over every field by statement 1; no equality in characteristic 2 is asserted.

---

# 3. Novelty, literature and historical comparisons

## 3.1. Overall assessment

**The novelty claim is not consistently stated at the evidentiary strength supported by the five files.**

There is a material distinction between:

1. the project having found no earlier proof of a uniform statement;
2. no earlier proof actually existing;
3. a bound being new at every individual format;
4. the proof being original, even where the inequality was already known.

Y occasionally makes these distinctions very well, particularly here:

> The classification original-proof is a statement of provenance, not a consequence of the Lean verification.

That qualification should govern the title, abstract, source note and literature section consistently.

### F18. The title suggests a stronger best-known-bound comparison than is established

**Severity: should fix**

**Quotation — E title; Y project.name and first source title:**

> Lower bounds one above the known general bounds for the tensor rank of rectangular matrix multiplication, over every field

**Problem:** “The known general bounds” suggests comparison with the best existing general bounds, possibly pointwise. The supplied evidence supports comparison with particular formulas attributed to Yang and Stapleton. The entry itself acknowledges stronger competing results.

**Replacement:**

> All-field tensor-rank lower bounds for rectangular matrix multiplication improving the cited Yang and Stapleton bounds by one on the stated ranges

---

### F19. The abstract converts a negative literature search into an affirmative priority claim

**Severity: should fix**

**Quotation — E Abstract; Y project.description and first source note:**

> The statements are new as general bounds over every field, not as values for every individual format.

**Problem:** The supplied materials contain the project's summary of a search, not the search record or the papers. A failure to identify an earlier result is not proof of priority. In addition, “the statements” could include the redundant bundle and the characteristic-restricted equality, neither of which is an independent new all-field general bound.

**Replacement:**

> In our literature search dated 17 December 2026, we identified no earlier result establishing statement 1, 2 or 4 over every field throughout its stated range. We do not claim pointwise novelty throughout those ranges or independent novelty for the bundle.

---

### F20. The dated literature-search claim is appropriately qualified but not independently verifiable

**Severity: minor**

**Quotation — E, I.4; repeated in Y:**

> A literature check of 17 December 2026 (recorded in the repository in `lit/WACHE.md`) found no prior result that proves statement 1, 2 or 4 on its whole range over every field.

**Problem:** This is substantially better wording than the affirmative abstract claim. It reports a search result rather than proving nonexistence. However, `lit/WACHE.md` is not supplied, so its scope, search method, cutoff and conclusions cannot be assessed.

**Replacement:**

> According to the project's literature-search record dated 17 December 2026, no earlier result was identified establishing any of statements 1, 2 or 4 over every field on its entire stated range. This is a report of the search, not a certified priority claim.

---

### F21. The negative claim for statement 1 is much broader than the uniform novelty claim

**Severity: should fix**

**Quotation — E, I.4; Y project.description:**

> Apart from our own earlier exact value R(⟨4,2,4⟩) = 26, we found no bound that equals or exceeds statement 1 on any part of its range, over any field.

**Problem:** This claims a search covering not just all-field general formulas but every individual format, every subfamily and every possible field. “We found no” is appropriately epistemic, but the extraordinary breadth deserves a clear search-scope caveat. The five files do not establish it.

**Replacement:**

> Apart from the cited earlier equality at \(\langle4,2,4\rangle\), our search identified no published or otherwise located lower bound matching or exceeding statement 1 at another admissible format and field. We cannot exclude results outside the sources and searches recorded in our literature review.

---

### F22. The analogous negative claim for statement 4 also needs its search scope stated

**Severity: should fix**

**Quotation — E, I.4; Y project.description:**

> We found no bound that equals or exceeds statement 4 for any m ≥ 5, over any field, including GF(2).

**Problem:** This is again a very broad negative search assertion. The references supplied for small binary formats do not establish exhaustive coverage of all \(m\ge5\) or all fields.

**Replacement:**

> Our dated literature search identified no earlier lower bound of at least \(6m+2\) for an individual \(m\ge5\) over a specified field, including \(\mathrm{GF}(2)\). This is limited to the sources examined.

---

## 3.2. The most important missing comparison: permuted Stapleton bounds

### F23. The entry misses an infinite family already covered by its own cited prior result

**Severity: should fix — major substantive issue**

**Quotation — E, I.4:**

> Statement 2 is not new on its whole range. Bounds that equal or exceed it are known:

**Related quotation — Y, Stapleton source note:**

> Theorem B gives (n + l) m + n - 2 <= R_K(<n,l,m>) for n >= 4, l >= 3 and n - 1 <= (l - 1) m over every field

**Problem:** Combining this cited formula with the entry's own permutation-invariance principle yields a much more systematic prior comparison than the entry provides.

Write the new literal bound as

\[
B(n,p,m)=(n+p)m+n-1.
\]

If \(n<p\le m\), apply the cited Stapleton bound in the orientation \(\langle p,n,m\rangle\). Its hypotheses hold, and it gives

\[
(n+p)m+p-2.
\]

The difference from statement 2 is

\[
\bigl((n+p)m+p-2\bigr)-B(n,p,m)=p-n-1.
\]

Consequently:

- when \(p=n+1\), the prior bound matches statement 2;
- when \(p\ge n+2\) and \(p\le m\), it is strictly stronger.

For \(p>m\), use the orientation \(\langle m,n,p\rangle\). The cited bound becomes

\[
(m+n)p+m-2,
\]

whose difference from the new literal bound is

\[
n(p-m)+m-n-1>0
\]

throughout the stated range.

Thus **every literal triple with \(p>n\)** is already covered by a matching or stronger permuted version of the very Stapleton result against which the improvement is advertised, assuming the metadata's account of that result.

This does not disprove novelty of the new *uniform* statement. It materially changes how its pointwise improvement should be presented.

**Replacement:**

> Assuming the cited Stapleton Theorem B and permutation invariance, an earlier bound already matches or exceeds statement 2 whenever \(p>n\): for \(n<p\le m\) its advantage is \(p-n-1\), and for \(p>m\) it is strictly stronger. The pointwise improvement over optimally oriented Stapleton bounds should therefore be discussed in the normalized range \(3\le p\le n\le m\), \(n\ge4\), subject to the other known exceptions.

---

### F24. “Re-establishes that claim” overstates the range of the formal result

**Severity: should fix**

**Quotation — E Abstract; Y project.description:**

> This is one more than the bound claimed by Stapleton (2026), and in particular it re-establishes that claim with a machine-checked proof.

**Quotation — E, I.4:**

> Stapleton (Zenodo 24732045, 2026, Theorem B) proves (n+p)m + n − 2 on the same range.

**Problem:** According to Y, Stapleton's Theorem B assumes \(n-1\le(p-1)m\), not \(n\le m\). The former permits additional triples. Statement 2 implies the weaker bound on its own range, but does not literally formalize the entirety of the cited Theorem B.

For example, \(n=5,p=3,m=3\) satisfies the stated Stapleton condition but not the Lean hypothesis \(n\le m\).

**Replacement:**

> Statement 2 improves by one the bound attributed to Stapleton's Theorem B on the subrange \(4\le n\le m,\ p\ge3\). It therefore also establishes the weaker inequality on that subrange, not necessarily the full parameter range attributed to Theorem B.

---

### F25. “Not new on its whole range” is ambiguous

**Severity: should fix**

**Quotation — E I.4 and Y:**

> Statement 2 is not new on its whole range.

**Problem:** This can mean either that the entire uniform statement was previously known or that it is not pointwise new everywhere. The former conflicts with the entry's principal novelty assertion; the intended meaning is apparently the latter.

**Replacement:**

> Statement 2 is not pointwise new throughout its range: earlier bounds match or exceed it for some fields and formats, including the permuted Stapleton comparisons above.

---

### F26. The list of prior matches omits examples present in the metadata itself

**Severity: minor**

**Quotation — Y, second Tomar source note:**

> Over GF(2) R(<3,4,4>) >= 31 and R(<4,4,4>) >= 35.

**Problem:** These are exactly the statement-2 thresholds at the corresponding orientations, whereas the public list of matching or stronger results gives the later or stronger \(32\) and \(39\) examples. This omission does not invalidate the listed stronger bounds, but an apparently comprehensive novelty discussion should either acknowledge the earlier matching bounds or state that the examples are selective.

**Replacement:**

> Examples of matching or stronger results include the following; this is not an exhaustive list. The metadata also cites Tomar for the matching binary bounds \(31\) at \(\langle3,4,4\rangle\) and \(35\) at \(\langle4,4,4\rangle\).

---

### F27. The Bläser rectangular comparison needs its substitution and hypotheses

**Severity: should fix**

**Quotation — E, I.4:**

> For p > m, Bläser's rectangular bound lk + kr + l − k + r − 3 (Comput. Complexity 8, 1999) is stronger on the literal triple.

**Problem:** The formula alone does not state which dimension is \(k\), what order conditions apply or which source establishes them. With \((l,k,r)=(n,p,m)\), the algebraic difference from statement 2 is

\[
(n-1)(p-m)-2,
\]

which is positive for \(n\ge4,\ p>m\). The arithmetic checks out, conditional on the cited bound being applicable with that substitution.

Y explicitly admits that the original was not read. Moreover, F23 gives an alternative comparison using Stapleton throughout this region.

**Replacement:**

> With \((l,k,r)=(n,p,m)\), the rectangular formula attributed to Bläser exceeds statement 2 by \((n-1)(p-m)-2>0\) when \(p>m\), provided the cited formula applies under these dimension conditions. This comparison is based on secondary sources and should be checked against the original theorem.

---

### F28. The completeness wording for earlier general bounds is too strong

**Severity: should fix**

**Quotation — E, I.4:**

> Over every field, the previously known general bounds for ⟨3,3,m⟩ are Bläser's 2mn + 2n − m − 2 for ⟨n,m,n⟩ (J. Complexity 19, 2003), which gives 5m + 4 for ⟨3,m,3⟩, and Stapleton's 6m + 1 (Theorem A).

**Problem:** “The previously known general bounds ... are” is an exhaustive historical claim. The files establish neither completeness nor the precise source hypotheses. The substitution \(n=3\) does correctly give \(5m+4\).

**Replacement:**

> The earlier all-field general bounds identified in our search include the formula attributed to Bläser, giving \(5m+4\) after permutation and specialization, and Stapleton's claimed \(6m+1\).

---

### F29. The advertised exact value should not be presented as an independently discovered decomposition

**Severity: minor**

**Quotation — Y, first source note:**

> The project identifies statements (1), (2) and (4) and the lower bound in statement (5) as original work developed in this repository

**Problem:** This is reasonably careful already. Nevertheless, the lower bound in statement 5 is a specialization of statement 1, not an additional independent bound, and the corresponding upper construction is expressly attributed to AlphaEvolve. The entry should maintain this distinction in all originality summaries.

**Replacement:**

> The project claims original lower-bound arguments for statements 1, 2 and 4. Statement 5 combines the specialization of statement 1 at \((4,5)\) with the previously attributed AlphaEvolve upper construction.

---

## 3.3. Numerical checks on the cited comparisons

The following comparisons are arithmetically consistent **assuming the cited external formulas and results are correct**:

| Comparison | Arithmetic | Finding |
|---|---|---|
| Yang versus statement 1 | Difference \(1\) | Correct |
| Stapleton B versus statement 2, same orientation | Difference \(1\) | Correct |
| Stapleton A versus statement 4 | Difference \(1\) | Correct |
| \(\langle4,3,4\rangle\) | New threshold \(31\), cited \(32\) | Correct |
| \(\langle4,4,4\rangle\) | New threshold \(35\), cited \(37\) or \(39\) | Correct |
| \(\langle4,4,5\rangle\) | New threshold \(43\), cited \(43\) | Correct |
| Bläser square formula | Difference \(\frac12 n^2-4n+1>0\) for \(n\ge8\) | Correct |
| Bläser specialization to \(\langle3,m,3\rangle\) | \(5m+4\) | Correct |
| Small \(m\) extension | \(9\ge8,\ 14\ge14,\ 21\ge20,\ 26\ge26\) | Correct for \(1\le m\le4\) |

**No further numerical discrepancy found in these comparisons.**

The Landsberg comparison cannot be numerically checked from the five files because no actual Landsberg inequality is supplied.

---

# 4. Additional objections a critical referee should raise

## 4.1. Description of proof methods

### F30. The overview incorrectly says that all five proofs start with the bridge

**Severity: minor**

**Quotation — O:**

> All five proofs start with the bridge `MatMulRank.tensorRank_eq_yangBounds`

**Problem:** Statement 3 starts with `split_ifs`. Statement 1 starts by splitting the \(n\)-range. Statements 2, 4 and 5 start with the bridge rewrite. The parenthesis following the overview sentence partially acknowledges the indirect use by statement 3, but “start with” remains inaccurate.

**Replacement:**

> Statements 1, 2, 4 and 5 use `MatMulRank.tensorRank_eq_yangBounds` directly; statement 3 uses it indirectly through statements 1 and 2. Statement 1 first splits on \(n\).

---

### F31. The stated padding length for statement 2 appears insufficient

**Severity: should fix — potentially substantive**

**Quotation — O:**

> `bound_algorithm` (drop the products with zero left form, pad the decomposition up to length `(n + p)·m`)

**Problem:** To prove a lower bound of

\[
(n+p)m+n-1,
\]

a contrary natural-number length can be as large as

\[
(n+p)m+n-2.
\]

For \(n\ge4\), that is strictly larger than \((n+p)m\). Padding to \((n+p)m\) alone therefore cannot describe a general reduction of all potential counterexamples. Perhaps the imported proof pads only shorter decompositions, first reduces their length by another argument, or uses a different parameterization. The imported lemma is unavailable.

This is a conspicuous point requiring checking against the actual source, not evidence by itself of a Lean proof error.

**Replacement:**

> The imported `bound_algorithm` reduces a hypothetical short decomposition to the normalized form used by `gen_exclusion`, including removal of zero left forms and a padding step. State the exact padded length and the conditions for padding after checking the imported lemma.

---

### F32. The public method description risks suggesting generic choices inside arbitrary \(K\)

**Severity: should fix**

**Quotation — E, I.3:**

> after a generic change of bases, the decomposition defines a pair of subspaces of K^r whose dimensions are governed by Yang's inequalities.

**Related quotation — O:**

> with their own generic point (`PlusOne.genAlg` over `PlusOne.GField`), padding and exclusion.

**Problem:** For an all-field theorem, especially one encompassing finite fields, the coefficient field of a generic construction matters. O mentions generic points, Y describes a rational-function field in statement 4, and O mentions an algebraic closure in part of the \(\langle4,2,5\rangle\) proof. The phrase “subspaces of \(K^r\)” after a generic change may obscure an extension of scalars. The supplied proof scripts do not resolve this.

**Replacement:**

> The project describes a generic change-of-basis argument applied to a decomposition over \(K\), using suitable extension fields where necessary. The resulting subspaces are considered over the relevant working field; the final lower bound concerns the original field \(K\).

---

### F33. The public and metadata descriptions of the generic point for statement 4 differ

**Severity: minor**

**Quotation — E, I.3:**

> The proof works at a generic point of the decomposition

**Quotation — Y, project.description:**

> The proof passes to a generic point over K(z1, z2)

**Problem:** The YAML gives a more specific and potentially important coefficient field than the public statement. There is no logical contradiction, but the specificity cannot be checked here, and the two descriptions should be aligned.

**Replacement:**

> The project describes the proof as passing to a generic point over the rational-function field \(K(z_1,z_2)\) and analyzing a chain of subspaces there. The registered lower bound itself holds over \(K\).

---

### F34. The top-level proof structure and the mathematical case grouping differ

**Severity: minor**

**Quotation — E, I.3:**

> The proof splits into three cases:

**Quotation — O:**

> **Statement 1** splits in `SolutionPlusOne.lean` into four cases:

**Problem:** The public entry groups the two base cases together, whereas S has four terminal branches. Both descriptions can be understood correctly, but a referee comparing the entry with the code should not have to reconcile two case counts.

**Replacement:**

> The Lean proof has four terminal cases: \(n\ge5\); \(n=4,m\ge6\); \((n,m)=(4,5)\); and \((n,m)=(4,4)\). The last two are the base cases.

---

### F35. Statement 5 does not directly invoke statement 1 in Lean

**Severity: minor**

**Quotation — E, I.3:**

> The lower bound 32 is statement 1 at n = 4, m = 5.

**Problem:** Mathematically correct, but S directly invokes `YangBounds.C425.n425_rank_ge_final`, which also supplies the corresponding branch of statement 1. It does not call `yang_plus_one_all`.

**Replacement:**

> The lower bound is the \((4,5)\) instance of statement 1. In Lean, both statements use the imported lemma `YangBounds.C425.n425_rank_ge_final` directly.

---

### F36. The scaling description can be read as an integer identity involving \(1/8\)

**Severity: should fix**

**Quotation — E, I.3:**

> In Lean it is transposed to ⟨4,2,5⟩, scaled to integer tables with a common factor 1/8, and checked by kernel computation (`decide +kernel`) as an identity over ℤ.

**Contrasting quotation — O:**

> over `ℤ`, 32 products giving 8 times the tensor, checked with `decide +kernel`

**Problem:** O gives the clearer formulation. A factor of \(1/8\) is not an integer coefficient. The intended two-stage argument appears to be an integer identity for eight times the tensor, followed by division by eight over a field in which 2 is invertible. This distinction explains the field hypothesis in statement 5.

**Replacement:**

> The project reports that the transformed integer tables satisfy an identity expressing eight times the multiplication tensor as a sum of 32 products, checked over \(\mathbb Z\) by `decide +kernel`. Over a field with \(2\ne0\), division by eight yields the required upper bound.

---

### F37. The table-transformation and external-data correspondence are not themselves proved by the displayed Lean theorem

**Severity: should fix**

**Quotation — E, I.3:**

> An independent exact program checks the original data and the Lean tables and confirms that both describe the same 32 products.

**Problem:** The precise relationship involves a dimension permutation and rescalings, acknowledged in Y. More importantly, even a formally verified integer table identity would not by itself verify the historical provenance of the tables, their fidelity to the AlphaEvolve notebook, or the independent program's execution. None of those resources is supplied.

**Replacement:**

> A separately reported Python check compares the external data with the Lean tables after the stated dimension permutation and factor rescalings. This provenance comparison is distinct from Lean's verification of the integer identity.

---

### F38. Detailed method and dependency claims go substantially beyond the visible proof scripts

**Severity: should fix**

**Quotations — E, I.3:**

> All three lower bounds work with a fixed decomposition of the assumed length and derive a contradiction; no finite-field enumeration is used.

> Together they re-derive Stapleton's main inequality without dividing by a coordinate.

> One more product is gained from two further estimates: a residual budget on a Segre slice and a barrier that rules out two common kernels.

> The remaining profiles are excluded by two lemmas: one produces a subspace defined over K, and the other bounds the rank of the projected rows.

**Problem:** None of these substantive proof mechanisms appears in the supplied S proof bodies. The same is true of the star-rank analysis, the three-subspace chain, pencil normal forms, numerical-profile exclusions, last-layer dimension bound, polynomial representation and quotient bound \(m+2\). They may all be correct descriptions of the imported development, but they cannot be checked from theorem names or final applications.

The statement about not using finite-field enumeration also requires a transitive source audit, not just reading these wrappers.

**Replacement:**

> The following is the project's mathematical account of the imported lower-bound proofs, rather than additional content of the five registered statements. The final Solution file assembles those proofs through named imported lemmas; the detailed mechanisms and absence of enumeration require inspection of the underlying modules.

---

### F39. The overview overstates its evidentiary scope

**Severity: should fix**

**Quotation — O:**

> It claims nothing that is not in Lean.

**Problem:** O makes historical and build claims, reports a computed dependency list, identifies shared and exclusive dependencies, describes generic-point arguments, and links to external project reports. These are not all mathematical conclusions expressed in Lean. Even statements about the exact dependency graph require access to the external computation.

**Replacement:**

> This overview lists the five Lean statements and summarizes their proof dependencies and methods as recorded by the project. Its dependency, build and source-location claims also rely on the linked repository files and reports.

---

### F40. The detailed dependency graph cannot be verified from the five files

**Severity: minor**

**Quotation — O:**

> Source: the dependency list `lean/prosa/s17_abhaengigkeiten.md` (task S17-05), computed by a Lean program over the constants each statement reaches.

**Problem:** The directly invoked final lemmas agree with S. The deeper claims involving `gen_exclusion`, `rowsDichotomy`, `gen_no_short_decomp_five_of`, `Lemma13Prime.lemma13Prime`, the `N4` family and the shared/exclusive file lists cannot be checked. Also, “Only statement 1” and “Only statement 2” must mean relative to those two statements, not relative to all five: statement 5 visibly shares the \(\langle4,2,5\rangle\) lower-bound lemma with statement 1.

**Replacement:**

> The following dependency comparison is reported from `s17_abhaengigkeiten.md` and concerns statements 1 and 2 relative to each other. “Only” does not exclude use of the same dependencies by statements 3–5.

---

## 4.2. Literature, attribution and provenance

### F41. The public account omits important limitations of the literature review

**Severity: should fix**

**Quotation — Y, review.notes:**

> It did not read Bläser's originals (their formulas are cited at second hand), and it read Stapleton's work and Wu and Peng's work in the versions on interplane.io, GitHub and hexagonmath.org, because Zenodo refused access.

**Problem:** This is an important disclosure and a strength of the metadata. It should not be confined to a long review note while the public entry presents theorem formulas, ranges and priority comparisons as established from the cited papers.

**Replacement:**

> The literature comparison relies on secondary accounts for the Bläser formulas and on accessible repository versions of the Stapleton and Wu–Peng works rather than their Zenodo copies. The cited versions and original theorem hypotheses should be checked before relying on the comparison for priority.

---

### F42. Yang's bibliographic title is inconsistent

**Severity: minor**

**Quotation — E, I.8:**

> New lower bounds on tensor rank of (n,2,m) matrix multiplication

**Quotation — Y, Yang source:**

> New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6

**Problem:** The titles differ, although both identify arXiv:2609.14393. The files do not establish which is the exact title of version 3.

**Replacement:**

> J. Yang, arXiv:2609.14393v3, Theorem 2 (12 October 2026). Use the exact title of the cited version consistently in both files.

---

### F43. “Claimed” and “proves” are used inconsistently for Stapleton

**Severity: should fix**

**Quotations — E Abstract and I.4:**

> the bound claimed by Stapleton (2026)

> Stapleton (Zenodo 24732045, 2026, Theorem B) proves

**Problem:** The public text alternates between reporting an asserted result and endorsing its proof. The supplied files include neither that proof nor an independent assessment of its validity. The description “without dividing by a coordinate” should also not insinuate a defect in Stapleton's argument without documenting one.

**Replacement:**

> Stapleton's Theorems A and B state the preceding bounds in the cited repository version. Our formalization independently establishes the stronger inequalities on the parameter ranges specified here; we do not assess the validity of Stapleton's full proofs.

---

### F44. The Landsberg comparison is insufficiently specified

**Severity: should fix**

**Quotation — Y, Landsberg source note:**

> In characteristic 0 stronger than statement (2) for <m,n,n> with 8 <= m <= n.

**Problem:** No actual formula is supplied, so the alleged strict improvement, endpoint \(8\), applicable fields and relevant orientation cannot be checked. The reuse of \(m,n\) in a different orientation also makes it unclear whether the comparison is with the literal or the strongest permuted statement-2 bound.

**Replacement:**

> The project cites Landsberg's Theorem 1.1 for a stronger characteristic-zero bound on formats \(\langle a,b,b\rangle\), \(8\le a\le b\). Give the theorem's exact inequality and compare it explicitly with statement 2 in the orientation \(\langle b,a,b\rangle\).

---

### F45. The AI contribution descriptions do not distinguish the ChatGPT identities consistently

**Severity: should fix**

**Quotation — E, I.6:**

> Statement 1: proof drafts by OpenAI ChatGPT (dot assistant; exact model version not verified) for n ≥ 5, for n = 4 with m ≥ 6 and for ⟨4,2,5⟩ ≥ 32

**Contrasting quotations — Y, automation:**

> ChatGPT (OpenAI) wrote the proof drafts behind statement (1)

> OpenAI ChatGPT (dot assistant; exact model version not verified) proposed a minors argument for one step (B2) of <4,2,5> >= 32

**Problem:** Y distinguishes “ChatGPT (OpenAI)” from the “dot assistant”, including separate model-list entries and a specific attribution of B2 to the latter. E appears to conflate these for statements 1 and 2. The five files do not establish that the labels refer to the same sessions or model.

**Replacement:**

> The project records ChatGPT proof drafts for statements 1 and 2, and separately attributes a proposed minors argument for step B2 of the \(\langle4,2,5\rangle\) proof to a ChatGPT dot-assistant session of unverified model version. Claude Code is credited with repairing that step and writing the Lean proofs.

---

### F46. The “no human” and all-AI claims need a defined scope

**Severity: should fix**

**Quotations — E Abstract and I.6:**

> No human wrote or reviewed the mathematical arguments or the Lean proofs.

> The mathematical arguments and all Lean proofs were produced by AI systems

**Problem:** These are categorical statements about research history, not facts inferable from the Lean code. They should be limited to the project's own contributions, excluding the external work and existing libraries on which the project expressly relies. They should also be attributed to project records rather than presented as independently established facts.

**Replacement:**

> According to the project's records, AI systems produced this project's new mathematical arguments and Lean proofs, and no human reviewed those arguments or proofs. Justus Jeserigk coordinated the work and made the scope and submission decisions; this account does not concern authorship of external mathematical results or libraries.

---

### F47. The scope and independence of the AI reviews should be prominent

**Severity: should fix**

**Quotation — E, I.5:**

> Two readers compared each Lean statement with its intended meaning, independently and without the project history

**Quotation — Y, review.notes:**

> This review covers only the match between statements and intended meaning; the proofs rest on the Lean kernel.

**Problem:** The metadata is clearer. These were AI statement reviews, not independent reviews of the mathematical derivations, imported proofs, literature or priority. One reviewer used the same model as the authoring sessions. Fresh-session independence is useful, but not the same as independence of model or research group.

**Replacement:**

> Two separate AI sessions checked the correspondence between the five Challenge statements and their intended meanings; one used the same model as the authoring sessions. These checks did not independently review the complete mathematical arguments, imported proof development or novelty claims.

---

### F48. The historical, licensing and attribution details are not independently auditable

**Severity: minor**

**Quotations — Y:**

> Copyright 2025 Google DeepMind Technologies Limited; software under Apache-2.0, other materials under CC-BY-4.0

> Taken over with source, copyright notice and change note, as recorded in lit/LIZENZEN.md

**Problem:** The notebook, licensing documents, source JSON, repository history and change notices are not supplied. The presence of a SHA-256 string is not verification of the corresponding file. Likewise, the specific model names and versions, dates, earlier registry entries, Git commits, toolchain pins and source-package histories cannot be authenticated from the five documents.

I find no internal basis for declaring those particulars false, but they remain reported provenance.

**Replacement:**

> The project identifies the source notebook, commit, data hash, copyright and reported licence terms in the metadata. The linked source and licensing records should be checked separately, including the attribution and licence treatment of the transformed tables.

---

## 4.3. Open questions, precision and presentation

### F49. The first open question omits essential hypotheses

**Severity: should fix**

**Quotation — E, I.7; Y project.description:**

> Is (n+p)m + n − 1 attained for some format with p ≥ 3?

**Problem:** The question omits \(4\le n\le m\) and does not specify the field quantifier. Moreover, F23 shows that \(p>n\) is not a reasonable candidate for attainment of the literal new bound in most of that region, and permutation of statement 2 itself rules out equality whenever \(p>n\).

Indeed, the permuted new bound is strictly greater by \(p-n\) when \(n<p\le m\), and also strictly greater when \(p>m\).

**Replacement:**

> Does there exist a field \(K\) and a format with \(3\le p\le n\le m\), \(n\ge4\), for which \(R_K(\langle n,p,m\rangle)=(n+p)m+n-1\)?

---

### F50. The statement about known upper bounds is unsupported and may suggest an exact value

**Severity: should fix**

**Quotation — E, I.7:**

> What is R(⟨3,3,m⟩) for m ≥ 5? Statement 4 gives 6m + 2; the known upper bounds are larger.

**Problem:** Statement 4 gives a *lower bound*, not the rank itself. No relevant upper-bound source or formula is provided here. The phrase “the known upper bounds” is another historical completeness claim, and the rank may depend on \(K\).

**Replacement:**

> For a given field \(K\) and \(m\ge5\), what is \(R_K(\langle3,3,m\rangle)\)? Statement 4 gives the lower bound \(6m+2\), not an exact value; the schoolbook construction gives the elementary upper bound \(9m\).

---

### F51. The characteristic-2 open question should quantify over fields

**Severity: minor**

**Quotation — E, I.7:**

> What is R(⟨4,2,5⟩) in characteristic 2, 32 or 33?

**Problem:** This reads as though there must be a single common rank for all fields of characteristic 2. No such field-independence result is registered or justified by the five files.

**Replacement:**

> For which fields \(K\) of characteristic 2, if any, is \(R_K(\langle4,2,5\rangle)=32\)? For the remaining fields, does the externally cited upper bound of 33 give the exact value?

---

### F52. The small-format references sometimes compare a tensor directly with a number

**Severity: minor**

**Quotations — E, I.3 and I.4:**

> the base cases ⟨4,2,4⟩ = 26

> m = 3: ⟨3,3,3⟩ ≥ 21

> m = 4: ⟨3,3,4⟩ ≥ 26

**Problem:** The notation was defined for the tensor or multiplication format. It is its rank, rather than the format itself, which equals or exceeds an integer. This shorthand is avoidable in a formal registry.

**Replacement:**

> Write \(R_K(\langle4,2,4\rangle)=26\), \(R_K(\langle3,3,3\rangle)\ge21\), and \(R_K(\langle3,3,4\rangle)\ge26\), respectively. Use the same convention throughout the entry.

---

### F53. “Registered” describes a future status as though already achieved

**Severity: minor**

**Quotation — E, I.3:**

> Only the five statements above are registered and compared.

**Contrasting quotation — Y header:**

> Not submitted; no agent submits. Whether and when this entry is submitted is decided by the repository owner.

**Problem:** The public text is plainly drafted for publication, but as supplied it describes registration as accomplished while Y explicitly says it has not been submitted. CI comparison is not identical to registry acceptance.

**Replacement:**

> The proposed entry covers exactly the five statements above, which the project reports were compared in its Comparator runs. The imported auxiliary lemmas are not separately proposed for registration.

---

# 5. What can and cannot be concluded from the five files

## Directly supported

I found **no objection** to the following:

- The mathematical content and parameter ranges of the five numbered Lean declarations.
- The match between their Challenge and Solution signatures.
- The distinction between arbitrary fields and the \(2\ne0\) equality.
- The natural-number subtraction explanation.
- The indicator expression in statement 3.
- The numerical constants \(26,32,6m+2\) and the displayed specialization arithmetic.
- The description of statement 3 as the combination of statements 1 and 2.
- The direct final-lemma applications described in S.
- The four terminal branches of the proof of statement 1.
- The use of `le_antisymm` to combine two inequalities in statement 5.
- The distinction between bilinear tensor rank and the other complexity notions identified in C.

## Not independently checkable from these files

The following are neither disproved nor independently established by this review:

- Successful Lean elaboration, kernel checking, axiom dependencies and Comparator acceptance.
- The identity of the imported definitions with C.
- The reported Lean and Mathlib versions, file hashes, CI outputs, module counts and commit history.
- The contents and mathematical correctness of the imported proof development.
- The full dependency graph and the use or absence of particular proof techniques.
- The integer decomposition identity and separate Python verification.
- The fidelity of the decomposition to the AlphaEvolve source and its licensing history.
- The exact statements, hypotheses, proof validity, publication dates and priority of the external literature.
- The completeness or outcome of the literature search.
- The earlier registry entries and their verification status.
- The human and AI contribution history, model identities and review independence.

These limitations should not be confused with findings that those claims are false.

---

# 6. Recommended replacement for the central public claim

A concise version that would avoid the most important scope and novelty problems is:

> We formalize three lower bounds for the bilinear tensor rank of rectangular matrix multiplication over arbitrary fields, together with a theorem combining two of them and an exact rank result when \(2\ne0\). On the stated ranges, the three lower-bound formulas improve by one the corresponding formulas attributed to Yang and Stapleton in the same orientation.
>
> Our literature search dated 17 December 2026 identified no earlier result establishing any of these three bounds over every field throughout its stated range; this is a search-based assessment, not a consequence of Lean verification. Earlier results match or exceed the new formulas on some subranges, notably the permuted Stapleton bound for \(p>n\), as well as several cited small-format and field-specific results.
>
> The registered mathematical conclusions are restricted to the five stated theorems. Comparisons with prior literature, the extension to \(1\le m\le4\), characteristic-2 upper bounds, proof provenance and independent checking reports rely on additional sources identified separately.

## Final disposition

**Mathematical statement quality: good.**  
**Evidence of actual verification from the supplied material: insufficient for independent certification.**  
**Public verification narrative: requires correction.**  
**Novelty assessment: plausible as a reported uniform-bound search result, but overstated in places and missing an important systematic comparison.**

The immediate registration blockers are **F1, F2 and F9**. The most important further mathematical and scholarly corrections are **F19, F23, F24, F31, F36 and F41**. None of these findings, on the evidence available, establishes a defect in the five Lean theorem statements themselves.
