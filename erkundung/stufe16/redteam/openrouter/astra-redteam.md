> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.3-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 13.12.2026, 17:42
> - Batch: Auftrag openrouter:batch-1797178378-PoxOo9Vtm69j2VyDdSVf, abgegeben 13.12.2026, 17:12, fertig 13.12.2026, 17:23
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 16.281 · Ausgabe 13.415 (davon Denken 1.505) · gesamt 29.696
> - Kosten laut OpenRouter: 0,33 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

# Referee report

**Recommendation: revise before submission.** The mathematical core of the entry is considerably stronger than some of its surrounding documentation. I found no numerical error in the nine registered statements, no mismatch between their displayed Challenge and Solution signatures, and no vacuous registered theorem. The principal concerns are:

- an ambiguity about the fields over which the exact ranks are determined;
- a misleading description of the field-instantiation tests;
- a potentially inconsistent description of the import guard;
- an overbroad statement about other computational models;
- an imprecise distinction between bounds on a limit and upper and lower limits;
- insufficient separation of formally established results, descriptions of imported proofs, reported verification results, and historical claims;
- some worthwhile mathematical consequences that the entry understates.

I read only the four supplied files. In particular, **I have not run Lean, inspected imported modules, examined the comparator configuration, accessed CI logs, consulted the literature, or inspected the research and provenance records.** References to such material in the supplied files are evidence that the authors report those facts, not independent confirmation of them.

I use **blocking** for a problem that prevents endorsement of a claim as presently formulated, **should fix** for a substantive correction or qualification, and **minor** for improvements in precision or exposition. Findings about unavailable evidence are not assertions that the reported results are false.

Where the public text and YAML contain the same wording with different mathematical typography, a finding applies to both unless specified otherwise.

---

# 1. Agreement between the entry, metadata and Lean statements

## 1.1. Statement-by-statement audit

All nine displayed Challenge signatures agree with their Solution counterparts. The public list in I.2 and the YAML list under `THE NINE STATEMENTS` faithfully reproduce their mathematical content.

| Statement | Formal content and audit | Verdict |
|---|---|---|
| `rank_16` | Every field, \(R_K(16)=79\). | Correct |
| `ranks_13_to_15` | Under \(H_K\), the conjunction of ranks \(64,69,74\) at widths \(13,14,15\). | Correct |
| `upper_floor16` | Every field, natural \(m\ge3\), \(R_K(m)\le5m-\lfloor m/16\rfloor\). Strict saving begins at \(16\) for this bound. | Correct |
| `upper_floor25` | Under \(H_K\), natural \(m\ge3\), \(R_K(m)\le5m-\lfloor2m/25\rfloor\). Strict saving begins at \(13\) for this bound. | Correct |
| `lower_all` | Every field, every natural \(m\), \(165m\le34R_K(m)\). | Correct |
| `lower_ne_two` | Every field with \((2:K)\ne0\), every natural \(m\), \(1626m\le335R_K(m)\). | Correct |
| `rank_25_bounds` | Under \(H_K\), \(122\le R_K(25)\le123\). | Correct |
| `rank_99_bounds` | Under \(H_K\), \(481\le R_K(99)\le486\). | Correct |
| `limit_bounds` | For each fixed field, existence of a real limit with both unconditional bounds and two conditional improvements, all for the same limit. | Correct |

The following arithmetic checks also pass:

\[
\begin{aligned}
\left\lceil\frac{165\cdot25}{34}\right\rceil&=122,\\
\left\lceil\frac{165\cdot99}{34}\right\rceil&=481,\\
5\cdot99-486&=9,\\
\frac{486}{99}&=\frac{54}{11},\\
\frac{63}{13}&<\frac{165}{34}<\frac{1626}{335}.
\end{aligned}
\]

The distinctions between \(H_K\) and characteristic other than two, including the examples GF(3) and GF(4), are mathematically correct. In particular, the text does not mistakenly exclude larger fields of characteristic two from `upper_floor25` or the improved upper bound on the limit.

**No findings** concerning the numerical constants, directions of inequalities, floor expressions, thresholds for the stated upper bounds, or quantifier order in the numbered list.

## 1.2. Findings concerning mathematical scope

### F1. The opening exact-rank claim is ambiguous about fields

**Severity: should fix**

**Quotation — public Abstract; likewise YAML description:**

> “and we determine exact ranks below 5m at widths 13 to 16.”

**Problem:** Read independently, this suggests that exact ranks at all four widths are determined over every field. Only width 16 is unconditional. The next paragraph resolves the ambiguity, but the opening claim should stand on its own, especially in the YAML description, which may be displayed separately.

**Replacement:**

> We determine the exact ranks at widths 13, 14 and 15 over fields with at least three elements, and at width 16 over every field. All four values are below \(5m\).

### F2. “We give exact bilinear algorithms” is stronger than the registered theorem interfaces

**Severity: should fix**

**Quotation — public Abstract:**

> “We give exact bilinear algorithms with fewer than 5m products for this format, for every m ≥ 16 over every field and for every m ≥ 13 over fields with at least three elements”

**Problem:** The registered theorems give numerical upper bounds on a noncomputably defined rank. They do not themselves return algorithms, coefficient tables, or an algorithm generator. The rank bounds imply existence given the intended nonemptiness and minimum interpretation, but the constructive content attributed to the imported proofs cannot be inspected here.

This is not an objection to calling the algorithms *exact*, as opposed to approximate. It is an objection to presenting an existence/result interface as an explicitly exhibited construction without identifying the distinction.

**Replacement:**

> We prove the existence of exact bilinear algorithms using fewer than \(5m\) products for every \(m\ge16\) over every field and every \(m\ge13\) over fields with at least three elements. The registered theorems express these results as tensor-rank bounds.

### F3. The phrase “every m” should explicitly identify the domain

**Severity: minor**

**Quotation — public I.2:**

> “for every field and every m, 165m ≤ 34·R_K(m).”

**Problem:** Lean quantifies over `ℕ`, including zero. The intended domain is evident from matrix dimensions but should be stated once, particularly because the normalized sequence involves division by \(m\).

**Replacement — add to I.1 and YAML `SETTING`:**

> Throughout, the width \(m\) is a nonnegative integer; the two floor upper bounds additionally require \(m\ge3\). Statements about the limit concern \(m\to\infty\) through natural numbers.

### F4. The account of explicit field hypotheses overlooks the logical form of `limit_bounds`

**Severity: minor**

**Quotation — public I.1:**

> “Beyond the type-class assumption `[Field K]`, every restriction on K in the nine registered statements is an explicit hypothesis”

**Problem:** This is substantially correct in the sense intended, but `limit_bounds` has no additional field-hypothesis argument. Its two improvements are implications inside the conclusion, concerning the same existentially quantified limit. This is worth making explicit.

**Replacement:**

> Beyond `[Field K]`, field restrictions are expressed by explicit propositions, either as theorem hypotheses or, in `limit_bounds`, as antecedents of implications concerning the same limit.

### F5. “Upper limits” and “lower limits” are mathematically misleading

**Severity: should fix**

**Quotation — public I.3; likewise YAML:**

> “The upper limits 79/16 and 54/11 = 486/99 follow from the bounds at widths 16 and 99, and the lower limits from statements 5 and 6.”

**Problem:** In mathematical English, upper and lower limits commonly mean limsup and liminf. The theorem proves convergence; it does not assert that either listed number equals the limit, its limsup or its liminf.

**Replacement:**

> The upper bounds on the limit are \(79/16\) over every field and \(54/11=486/99\) under \(H_K\), obtained from widths 16 and 99 respectively. The lower bounds on the limit follow from statements 5 and 6.

### F6. The abstract unnecessarily obscures that the limit can depend on the field

**Severity: minor**

**Quotation — public Abstract:**

> “The normalized rank R(m)/m converges; its limit lies between 165/34 and 79/16 over every field”

**Problem:** This is not false, and I.2 clarifies it. Nevertheless, in an abstract covering several field regimes, \(R(m)\) and “its limit” can suggest a common field-independent limit. Lean proves \(\forall K\,\exists L\), not \(\exists L\,\forall K\).

**Replacement:**

> For each fixed field \(K\), the normalized rank \(R_K(m)/m\) converges to a real number \(L_K\) satisfying \(165/34\le L_K\le79/16\).

---

## 1.3. Findings concerning methods and the description of the proofs

The Solution is primarily a **wrapper around imported mathematics**. It is possible to inspect which imported declarations are invoked, but not to reconstruct the internals of those declarations from the four files.

### F7. The certificate discovery and checking mechanism is not established by the supplied proof file

**Severity: should fix**

**Quotation — public I.3:**

> “The algorithms at widths 13 to 18 and 25 were found from projective incidence configurations”

and

> “Lean verifies each certificate by exact kernel-checked finite computations on pairs of matrix units (`decide +kernel`), using integer-scaled, polynomial or finite-field representations as appropriate.”

**Problem:** The Solution invokes `Pappus.rank16`, `Pappus.rank13_of_third`, `Pappus.rank14_of_third`, `Pappus.ranks_of_third`, and other imported results. It contains none of the claimed certificates, matrix-unit computations, tactics, representation definitions or specialization lemmas.

The Pappus and Fano discovery history, the denser width-13 configuration, the binary certificates at widths 16–18, and the width-25 network therefore cannot be checked. Discovery history is also not a mathematical consequence of a verified certificate.

**Replacement:**

> The project reports that the small-width constructions were discovered using projective incidence configurations and formalized through coefficient certificates in the imported development. The registered Solution invokes the resulting rank theorems; the discovery history and certificate-checking implementation are separate from the nine theorem statements.

### F8. The detailed width-99 account goes well beyond what is visible

**Severity: should fix**

**Quotation — public I.3:**

> “The paired system used here has 18 triangle atoms with 27 redirection pairs and yields a core with 108 terms.”

and

> “No coefficient table for width 99 enters the proof.”

**Problem:** The visible proof of the upper half is simply:

```lean
Kernsatz.tensorRank_3_2_99_le h
```

The nine-point, nine-line net, numbers of atoms and pairs, core size, parameter-family realization, sufficiency theorem, and absence of a coefficient table are all claims about unavailable imported mathematics. None follows from the theorem name or numerical conclusion.

There is no numerical contradiction in the account that can be established from these files.

**Replacement:**

> The width-99 upper bound is obtained from the imported theorem `Kernsatz.tensorRank_3_2_99_le`. The project describes its proof as a construction from paired systems on a realizable net, rather than a direct coefficient-table verification.

### F9. The description of the all-width construction needs a more precise mechanism

**Severity: minor**

**Quotation — public I.3:**

> “Column subadditivity, R_K(a + b) ≤ R_K(a) + R_K(b), combines the saving blocks with the Hopcroft–Kerr bound R_K(m) ≤ 5m, which is formalized for every field and all m ≥ 3 from integer certificates at widths 3, 4 and 5.”

**Problem:** The comparison theorems give both floor bounds, and the Solution visibly invokes a subadditivity result in the limit proof. The proof of the floor bounds themselves is imported.

Furthermore, repeating a width-16 or width-25 saving block and applying a baseline bound only for remainders at least three does not immediately handle every remainder: remainders one and two require additional treatment. The prose skips a mathematically significant detail.

**Replacement:**

> The imported floor-bound theorems give uniform savings for every \(m\ge3\). Their reported construction uses column subadditivity and small-width algorithms, including additional blocks to handle remainders not covered directly by the \(5m\) baseline.

### F10. The lower-bound mechanism is not visible in the Solution

**Severity: should fix**

**Quotation — public I.3:**

> “In characteristic two, the bound 165/34 follows from a weighted combination of three moving-frame inequalities and two dimension identities; in other characteristics it follows from the stronger bound 1626/335.”

**Problem:** The visible proofs use the bridge `tensorRank_eq_yangBounds` and the imported declarations `YangBounds.lower_bound_slope_165_34_all` and `YangBounds.lower_bound_slope_1626_335`.

The stronger coefficient does imply the weaker coefficient arithmetically. But the claimed characteristic split in the actual proof, the precise count of inequalities and identities, the Brent-equation derivation, and the moving-frame genealogy cannot be verified from these files.

**Replacement:**

> The Solution transfers two imported `YangBounds` inequalities to `MatMulRank.tensorRank` through `tensorRank_eq_yangBounds`. The project attributes their proofs to an extension of moving-frame and Brent-equation arguments, with a separate characteristic-two analysis.

### F11. The exact-rank proof dependency is reported, not demonstrated here

**Severity: minor**

**Quotation — public I.3:**

> “The exact ranks at widths 13 to 16 combine these algorithms with the bound 5·R_K(m) ≥ 24m + 7 for m ≥ 12 from this repository's earlier entry.”

**Problem:** The arithmetic is correct: rounding this inequality gives exactly the four asserted lower bounds. The account of the actual dependency on the earlier entry, however, is hidden inside the imported exact-rank declarations. The earlier entry itself is also unavailable.

**Replacement:**

> The earlier bound \(5R_K(m)\ge24m+7\) for \(m\ge12\), as reported in the related-entry metadata, gives the required lower bounds \(64,69,74,79\) by rounding. The Solution invokes imported exact-rank theorems at these widths.

### F12. The Solution's own introductory description understates its local proofs

**Severity: minor**

**Quotation — Solution:**

> “The proofs only assemble theorems of the imported modules:”

**Problem:** Most of the proofs do, but the file also proves the private lemmas `slope_ge` and `slope_le`, performs the integer rounding at widths 25 and 99, and assembles the limiting inequalities through explicit real-analysis arguments. It is more than a list of aliases.

**Replacement:**

> The proofs use results from the imported modules, together with local arguments for integer rounding and for transferring finite-width bounds to the asymptotic limit.

### What can be checked about the methods

**No findings** concerning the following specific claims, within the limits of source inspection:

- The Solution uses the `tensorRank_eq_yangBounds` bridge in both general lower-bound proofs.
- Statements 7 and 8 derive their lower endpoints from statement 5 using integer arithmetic.
- The limit witness is `Pappus.rankSlope K`.
- The convergence proof is invoked through `Pappus.tendsto_rankSlope K`.
- The private upper-bound argument visibly uses `Pappus.rank_subadditive` and `lim_le_div`, consistent with the stated Fekete argument.
- The private lower-bound argument correctly restricts division by \(m\) to eventually positive widths.
- The improved upper bound \(54/11\) comes from width 99, not merely from the width-25 floor bound.

The implementation of the imported convergence and subadditivity results remains unavailable.

---

## 1.4. Findings concerning verification

### F13. The field-instantiation claim is misleading unless it distinguishes unsatisfied hypotheses

**Severity: blocking**

**Quotation — YAML `review.notes`:**

> “a probe instantiates all nine theorems over ZMod 2, ZMod 3, ZMod 5 and RatFunc (ZMod 2), the last being a field of characteristic two satisfying H_K.”

The public I.5 makes the corresponding claim.

**Problem:** All nine theorem constants can be specialized to these field types while leaving their explicit hypotheses unproved. That is not the same as obtaining all nine conclusions over all four fields.

In particular:

| Field | \(H_K\) | \(2\ne0\) |
|---|---:|---:|
| `ZMod 2` | False | False |
| `ZMod 3` | True | True |
| `ZMod 5` | True | True |
| `RatFunc (ZMod 2)` | True | False |

Thus `ranks_13_to_15`, `upper_floor25`, `rank_25_bounds`, and `rank_99_bounds` cannot be applied with their required hypothesis over `ZMod 2`. Neither can `lower_ne_two` be applied over either characteristic-two field.

`limit_bounds` itself can be specialized over all fields, but its conditional clauses do not thereby supply their conclusions when their antecedents fail.

The probe is unavailable, so I cannot determine what it actually checks. The problem is the suggestion that it tests all nine mathematical conclusions over each field.

**Replacement:**

> The reported probe specializes the theorem declarations to `ZMod 2`, `ZMod 3`, `ZMod 5` and `RatFunc (ZMod 2)`. Conditional conclusions are applicable only where their field hypotheses hold; specialization with an unsatisfied hypothesis does not establish the corresponding conclusion.

### F14. The import-guard claim appears inconsistent with the Solution's imports

**Severity: should fix**

**Quotation — YAML `review.notes`:**

> “an import guard checks that the Solution module is never imported together with another statement or solution file”

**Problem:** The supplied Solution explicitly contains:

```lean
public import MatMulRank.Solution
```

Its own introductory comment identifies that as another solution file, imported for the bridge. The guard may check only particular combinations of top-level imports, or may have an exception for this dependency. Its actual implementation is unavailable.

Under an unrestricted reading, the metadata claims more than is compatible with the visible dependency.

**Replacement:**

> The reported import guard checks the prohibited combinations of statement and solution modules. `SolutionPappus` itself intentionally imports `MatMulRank.Solution` for the rank-definition bridge.

The exact scope of the first sentence should be confirmed against the guard before submission.

### F15. The displayed files do not independently establish successful kernel verification

**Severity: blocking for independent verification; not a demonstrated proof defect**

**Quotation — public I.5:**

> “Lean build (run 49118101300): no sorry outside the statement files, only propext, Classical.choice and Quot.sound for all nine theorems”

and

> “Comparator (run 49118101347): the Solution checked against the Challenge for all nine names with the Lean kernel and with NanoDa; a control run without Classical.choice is rejected.”

**Problem:** The supplied Solution contains no proof `sorry`, and contains nine `#print axioms` commands. But the commands are not their output. The imported proofs, elaboration results, axiom reports, comparator configuration, comparator outputs, and negative-control results are not supplied.

The same limitation applies to the YAML's claims concerning `lean4checker`, `--fresh`, `con-ron`, the additional second run, the dependency list, module counts, file counts, and header and line-count checks.

A referee cannot certify that the development builds, is free of unexpected axioms, or passes the comparator solely by reading these four files.

**Replacement:**

> The project reports successful Lean builds, axiom checks and comparator runs at commit `1a47909bf84b3fef72128aaf38cec9155a4d4cb3`, with the run identifiers given below. These verification results are recorded in the external CI artifacts, rather than established by the source listings alone.

### F16. Equality of the Challenge and Solution definitions is asserted but cannot be checked

**Severity: blocking for independent statement-equivalence sign-off**

**Quotation — Solution:**

> “whose block of shared definitions is character for character the block of `MatMulRank/ChallengePappus.lean`.”

**Quotation — YAML `related_formalizations`:**

> “The block of shared definitions of `MatMulRank/ChallengePappus.lean` is character-for-character identical to that of the other statement files (checked in every build).”

**Problem:** The Challenge supplies definitions directly. The Solution instead imports `MatMulRank.Definitions`, which is not among the four files.

The theorem signatures agree textually, but a textually identical use of `tensorRank` does not by itself demonstrate an identical underlying definition across separately compiled environments. This is precisely an important purpose of definition checks and comparison machinery.

Neither the asserted byte equality nor its enforcement in every build can be checked here.

**Replacement:**

> The Challenge defines `BilinearAlgorithm` and `tensorRank` directly, while the Solution imports them from `MatMulRank.Definitions`. The project reports that the shared definition blocks are identical and that the Challenge and Solution were compared by the configured comparator.

### F17. The submission-commit identity and final-run claims are premature

**Severity: should fix before submission**

**Quotation — YAML `review.notes`:**

> “On the submission commit, all .lean files, the Lake configuration and manifest, lean/comparatorPappus.json and everything under .github/ are byte-identical to that commit (git diff empty); only this file and prose under lean/prosa/ differ.”

and

> “The record of the final run on the head of the submission branch is lean/prosa/s16_05_schlusslauf.md.”

**Problem:** The metadata's own opening comments state that the entry has not been submitted, while the public text identifies a final submission-commit run as pending. Neither the eventual submission commit nor its diff is supplied.

I am not treating the pending item as a finding. The problem is that neighboring completed-tense assertions depend on completion and identification of the final submission state.

**Replacement:**

> The cited runs concern commit `1a47909bf84b3fef72128aaf38cec9155a4d4cb3`. Before submission, the project will record the final commit, its verification results and any differences in verification-relevant files from the cited commit.

### F18. The independent Python certificate check is a separate, unverified empirical claim

**Severity: should fix**

**Quotation — public I.5:**

> “The 18 JSON source certificates listed in the provenance table and the four integer Hopcroft–Kerr certificates for widths 3 to 6 were also checked by a separate exact-arithmetic Python program, written without access to the generators or earlier checkers”

**Problem:** The four files contain neither the claimed 22 certificates nor the checker, hashes, report or a demonstrated correspondence between the external JSON data and the Lean coefficient lists. The independence of the checker and its exact scope also cannot be checked.

There is no inherent inconsistency between checking four baseline certificates at widths 3–6 and using only widths 3–5 in one formal proof. Those are different claims.

**Replacement:**

> The project reports a separate exact-arithmetic Python check of 18 JSON certificates and four baseline certificates, with certificate hashes and results recorded in the cited report. This auxiliary check is distinct from Lean verification of the coefficient lists used in the formal development.

### F19. Agent review should be distinguished from proof review

**Severity: should fix**

**Quotation — YAML:**

> `status: agent-reviewed`

and

> “Two separate AI review sessions compared each Challenge statement with its intended mathematical meaning and confirmed all nine”

**Problem:** The described reviews are statement-adequacy checks, not examinations of the imported proofs. The reviewers are expressly described as having access to the Challenge and a small amount of accompanying material. The review reports and cited SHA-256 digest cannot be checked from the four files.

I cannot determine whether `agent-reviewed` is the correct registry-controlled status without the registry schema. The concern is the interpretation of its scope, not its syntactic validity.

**Replacement:**

> The project reports two AI reviews of the mathematical interpretation of the nine Challenge statements. These were statement checks, not independent reviews of the full Lean proof development.

### F20. Repository-wide and porting claims require attribution to their evidence

**Severity: minor**

**Quotation — YAML `review.notes`:**

> “using 42 files ported unchanged from the project's exploratory packages”

and

> “every .lean file in the repository (372) has a module header and at most 10,000 lines”

**Problem:** The file counts, unchanged port, source correspondence and repository-wide checks cannot be established from the supplied excerpts. In particular, the direct imports of the Solution are not a manifest of the claimed 42-file port.

**Replacement:**

> The project reports that 42 exploratory files were ported unchanged and that the resulting repository passed the file-level checks listed in the cited CI run.

---

# 2. Are any Lean statements empty, trivial, or likely to be misread?

## 2.1. Vacuity and triviality

**No registered theorem is empty or globally trivial.** In particular:

- The field restrictions are meaningful and satisfiable.
- The natural-width domains are not empty.
- Every conjunction has substantive components.
- The existential limit is constrained by genuine convergence, not just numerical inequalities.
- The two conditional improvements in `limit_bounds` concern the same \(L\).
- The natural subtraction in the upper bounds does not create an unintended zero bound through truncation.
- None of the positive-width exact values can be obtained merely from the empty-set convention for `sInf`.

There are, nevertheless, several interpretation issues.

### F21. The rank definition has a real empty-set subtlety that the public entry omits

**Severity: should fix**

**Quotation — Challenge:**

```lean
noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

**Quotation — public I.1:**

> “the least number r of products in a bilinear algorithm”

**Problem:** An infimum of a set of natural numbers represents its least element when the set is nonempty. With the convention documented in the Challenge, an empty set instead produces zero.

The schoolbook-algorithm explanation is mathematically convincing, but no general schoolbook-existence proof is displayed in the supplied files. Importantly, `lower_all` rules out the empty-set interpretation for the registered format at every positive width, assuming the imported and Challenge definitions agree.

Thus this is not a vacuity defect in the package. It is a useful caveat to make explicit in a registry concerned with definition adequacy.

**Replacement:**

> Lean defines the rank as the infimum of the natural lengths of bilinear algorithms; the schoolbook algorithm makes this set nonempty. In particular, the convention for an empty infimum cannot explain the positive-width results, since the general lower bound forces positive rank there.

### F22. The lower bounds include a trivial zero-width instance

**Severity: minor**

**Quotation — Challenge:**

```lean
theorem lower_all (K : Type u) [Field K] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m
```

**Problem:** At \(m=0\), this is simply \(0\le34R_K(0)\), and the same observation applies to `lower_ne_two`. Neither theorem determines \(R_K(0)\). This is harmless but should not be confused with a substantive small-width lower-bound result.

**Replacement:**

> Both general lower bounds hold for every natural width, with the zero-width instances being trivial.

### F23. The formal quotient is total at zero

**Severity: minor**

**Quotation — Challenge:**

```lean
Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L)
```

**Problem:** The mathematical expression \(R_K(m)/m\) is normally considered only for positive \(m\). Lean's real division is total, with division by zero giving zero. This does not affect convergence along `atTop`. The Challenge already explains this correctly; the public entry does not.

**Replacement:**

> The normalized sequence is interpreted at positive widths; Lean's value for division by zero at \(m=0\) has no effect on the limit.

### F24. An algorithm of length \(r\) need not contain exactly \(r\) nonzero rank-one terms

**Severity: minor**

**Quotation — Challenge, `BilinearAlgorithm` documentation:**

> “a decomposition of the matrix multiplication tensor `⟨n, l, m⟩` into `r` tensors of rank one.”

**Problem:** The Lean structure permits zero linear forms and zero coefficient matrices. Consequently, individual summands may be zero, of rank zero rather than rank one. This is harmless for minimal length and upper bounds, but the documentation is slightly stronger than the structure.

**Replacement:**

> In tensor language this is a decomposition into \(r\) simple tensor terms, allowing zero terms, or equivalently into at most \(r\) nonzero rank-one tensors.

### F25. “Non-commutative” needs an explanation of the computational model

**Severity: should fix**

**Quotation — Challenge:**

> “the least number of multiplications of a bilinear (non-commutative) algorithm”

and

> “not commutative algorithms.”

**Problem:** Lean assumes `[Field K]`, so the coefficient field is commutative. The formal distinction is that every counted multiplication is a separated product of a linear form in \(A\) and a linear form in \(B\). The supplied definition does not formalize a general model of algorithms over noncommutative rings, nor a competing model of commutative algorithms.

A reader could otherwise mistake this for a theorem quantified over noncommutative coefficient fields or rings. The public setting explains the separation considerably better than the Challenge commentary does.

**Replacement:**

> Each counted multiplication is a product of a linear form in the first input and a linear form in the second input. The definition does not cover unrestricted multiplication counts for circuits that exploit commutativity by mixing the two inputs.

### F26. The Challenge's blanket statement about instances is literally too broad

**Severity: minor**

**Quotation — Challenge:**

> “Every condition on the field is a hypothesis of the theorem, never an instance.”

**Problem:** `[Field K]` is itself an instance argument. The intended assertion concerns *additional* field restrictions. The public entry and YAML are better on this point.

**Replacement:**

> Apart from the type-class argument `[Field K]`, all additional field restrictions are expressed as explicit propositions rather than type-class instances.

### F27. The interval theorem does not assert both endpoint values are attainable

**Severity: minor**

**Quotation — public I.2:**

> “The statement leaves the choice between 122 and 123 open.”

**Problem:** This is fundamentally correct. A more exact formulation would avoid any possible suggestion that both values occur somewhere, that the answer is independent of \(K\), or that the question is known to be open in all literature.

**Replacement:**

> For each field satisfying \(H_K\), the theorem restricts \(R_K(25)\) to \(\{122,123\}\) without deciding which value occurs or whether it depends on the field.

**No further findings** concerning vacuous hypotheses, accidental natural-number subtraction, empty conjunctions, incorrect matrix dimensions, scalar actions, quantification over inputs, or the finite indexing of products.

---

# 3. Other objections a critical referee would raise

## 3.1. History, novelty and comparisons with earlier work

### F28. The novelty claim is appropriately qualified, but the final-search assertion is premature

**Severity: should fix before submission**

**Quotation — public Abstract:**

> “We are not aware of any earlier exact bilinear algorithm for this format with fewer than 5m products.”

**Quotation — public I.4:**

> “we found no earlier published exact bilinear algorithm for ⟨3, 2, m⟩, or any permutation of its dimensions, with fewer than 5m products for any m ≥ 3.”

**Problem:** The distinction between “we are not aware” and “there is no earlier algorithm” is good and should be retained. However, neither the literature nor the search record is supplied. The final literature watch is explicitly pending, so a report of its completed outcome is premature until it occurs.

The stronger search scope involving every permutation and every \(m\ge3\) should be supported by a search record, not inferred from the finite coverage of the named catalogues.

**Replacement:**

> In the sources surveyed to date, we have not identified an earlier published exact bilinear algorithm for this family, including equivalent permutations of the dimensions, using fewer than \(5m\) products for any \(m\ge3\). This is a report of our search, not a proof of historical priority or an exhaustive literature claim.

### F29. “Exactly 5m wherever they cover this family” is a much stronger historical assertion than necessary

**Severity: should fix**

**Quotation — public I.4:**

> “The sources we surveyed list exactly 5m wherever they cover this family”

**Problem:** This requires verification of each relevant table entry, search output, dimensional convention, field, and model. None of the surveyed sources is supplied.

It also conflates several different possibilities: a catalogue listing a best known upper bound, a search finding an algorithm of that length, and a publication establishing an optimal rank. The mere absence of a better algorithm requires a weaker claim than uniform exact equality of all listings.

**Replacement:**

> Among the surveyed sources and widths, we found no reported exact bilinear construction below \(5m\) in the corresponding field and computational model. The cited catalogue and search results are upper-bound comparisons, not proofs of optimality.

### F30. The historical Hopcroft–Kerr attribution needs the consulted version distinguished from the published article

**Severity: minor**

**Quotation — public I.4:**

> “Hopcroft and Kerr (1971) gave bilinear algorithms with ⌈(3pn + max(p, n))/2⌉ products”

**Quotation — YAML `sources`:**

> “read in the form of Cornell University, Department of Computer Science, Technical Report 69-44 (September 1969), hdl:1813/5902, Theorem 1 (p. 8)”

**Problem:** The specialization to \(5m\) for \(p=3,n=m\ge3\) is arithmetically correct. The original formula, computational model, field scope, and correspondence between the 1969 report and the 1971 publication cannot be checked.

The YAML commendably identifies the version actually consulted. The public references should do the same.

**Replacement:**

> We use the Hopcroft–Kerr bound as stated in Theorem 1 of their 1969 Cornell technical report, associated with their 1971 publication. Its stated expression specializes to \(5m\) for \(p=3\) and \(n=m\ge3\).

### F31. Permuting dimensions requires an explanation of why the comparisons are relevant

**Severity: minor**

**Quotation — public I.4:**

> “Sedoglavic's catalogue for (2, 3, m), 3 ≤ m ≤ 32”

**Problem:** The registered format is \((3,2,m)\), not \((2,3,m)\). The equivalence of tensor-rank problems under the relevant symmetries is mathematically justifiable, but the entry does not explain it, and the nine Lean statements do not themselves assert permutation invariance.

**Replacement:**

> We also compare catalogues using permuted dimensions, since the matrix-multiplication tensor has the corresponding symmetries under permutation of its three factors, together with transposition where necessary. This comparison concerns exact bilinear tensor rank over the same field.

### F32. The comparison with other computational models is overbroad

**Severity: should fix**

**Quotation — public I.4:**

> “Results in other models do not bound the exact bilinear rank considered here.”

**Problem:** This is a universal assertion about other models, not justified by the supplied mathematics. A result in another model can sometimes imply a bound in this model through an inclusion, conversion, or independent argument. What matters here is that the particular reported product counts do not automatically supply exact bilinear algorithms of the same length.

The subsequent, narrower statement about approximate decompositions is much better.

**Replacement:**

> Product counts for approximate decompositions or for unrestricted commutative algorithms do not, by themselves, give exact bilinear algorithms of the same length in the model used here. Comparisons across these models require a separate argument.

### F33. The claims concerning approximate and commutative algorithms cannot be independently checked

**Severity: minor**

**Quotation — public I.4:**

> “Dumitriu et al. (arXiv:2610.13905) study approximate matrix multiplication”

and

> “Rosowski (arXiv:1904.07683) gives 4m + 2 multiplications for this format in a commutative, non-bilinear model.”

**Problem:** The numerical count, attribution, precise model, and applicable dimension ranges are all external claims. Neither paper is among the supplied files. The distinction between such a model and the displayed Lean definition is important, but the characterization of the papers themselves cannot be verified here.

**Replacement:**

> The cited results of Dumitriu et al. and Rosowski are discussed as comparisons with different computational models, not as exact bilinear upper bounds in the present formalization.

### F34. The earlier lower-bound history is not independently established

**Severity: should fix**

**Quotation — public I.4:**

> “Yang (arXiv:2609.14393) proves R_K(m) ≥ ⌈(24m + 2)/5⌉ for m ≥ 3, and Tsyganov, Parkina, Samsonov and Rakhuba (arXiv:2609.22054) also prove lower bounds with leading coefficient 24/5.”

**Problem:** The cited theorems, their hypotheses, field coverage and priority cannot be checked. Nor can the YAML's statements that Yang's theorem is formalized as `YangBounds.yang_theorem_one` and that this entry builds on its normalization and lemmas.

The numerical comparisons are correct conditional on the reported earlier results. This does not independently verify their attribution.

**Replacement:**

> For historical comparison we cite the reported lower bounds of Yang and of Tsyganov, Parkina, Samsonov and Rakhuba, with leading coefficient \(24/5\). The new coefficients are numerically larger; the applicable field conditions should be compared with those of the cited results.

### F35. The unexplained “+1” is insufficiently precise

**Severity: minor**

**Quotation — public I.4:**

> “contains the bound with ‘+1’ for m ≥ 12 and the coefficient 63/13.”

**Problem:** “+1” is not a self-contained bound. The metadata supplies the intended expression, and its relation to the previously quoted Yang bound is arithmetically correct:

\[
\left\lceil\frac{24m+7}{5}\right\rceil
=
\left\lceil\frac{24m+2}{5}\right\rceil+1.
\]

**Replacement:**

> The earlier entry reports \(5R_K(m)\ge24m+7\) for \(m\ge12\), improving the preceding rounded bound by one product, and \(13R_K(m)\ge63m\) for every width.

### F36. The Eriksson comparison is too difficult to evaluate as written

**Severity: should fix**

**Quotation — public I.4:**

> “Eriksson's working paper (AIRR, v1, 10 December 2026, not peer reviewed) studies an earlier version of this repository's moving-frame system, with characteristic-dependent certificates and conditional optimality barriers for that system; its constructive upper bound is the classical 5m.”

and

> “The present leading lower-bound coefficients are larger”

**Problem:** The paper is not supplied. Its publication status, version, relation to the project, barriers, coefficients, and upper bound cannot be checked. Moreover, the claimed larger coefficients are not compared with any explicit Eriksson coefficient in the entry.

A comparison with a conditional barrier should make clear whether the newer analysis changes the inequality system, hypotheses or optimization problem rather than implying that a proved barrier has been contradicted.

**Replacement:**

> We cite Eriksson's working paper as related work on an earlier moving-frame system. Any comparison with its coefficients or conditional barriers should specify the corresponding hypotheses and the differences between the two systems.

### F37. The metadata's originality wording can inadvertently include inherited constructions

**Severity: should fix**

**Quotation — YAML `sources[0].note`:**

> “The algorithms, the construction theorem and the lower bounds of statements (5) and (6) were developed in this repository”

and

> “They are not taken from a published source.”

**Problem:** Elsewhere the entry acknowledges a classical upper-bound construction, earlier repository results and Yang-derived infrastructure. The intended scope of “the algorithms” is presumably the new saving constructions, not every algorithm used in establishing the uniform bounds.

The historical originality of those constructions cannot be established from these four files. The source classification `original-proof` is a claim of provenance, not a consequence of Lean verification.

**Replacement:**

> The project identifies the new saving constructions, the general construction theorem and the additional lower-bound arguments for statements (5) and (6) as original work developed in this repository. These contributions build on the earlier constructions, lower bounds and formal infrastructure identified separately below.

### F38. The other related-entry descriptions cannot be checked

**Severity: minor**

**Quotation — YAML `related_formalizations`:**

> “the tensor rank of <4,2,4> is 26 over every field.”

and

> “the tensor rank of <3,2,7> is 35.”

and

> “the tensor rank of <3,2,8> is 40.”

**Problem:** Neither these exact results nor the two related parametric lower-bound entries are supplied. The claimed shared definitions, shared library and formalization history likewise cannot be verified from a list of registry identifiers.

The visible import of `MatMulRank.Solution` supports the narrow claim that the named bridge is used; it does not verify the registry history of that module.

**Replacement:**

> The following related registry entries are identified by the project as using the same rank definition and shared infrastructure; their results are cited for context. The present Solution explicitly uses `MatMulRank.tensorRank_eq_yangBounds` from `MatMulRank.Solution`.

**No additional numerical contradiction** was found in the historical comparisons as presented. The bibliographic accuracy of the titles, authors, dates, publication statuses, identifiers, URLs and source coverage cannot be checked from the four files.

---

## 3.2. Underclaiming and missing mathematical consequences

### F39. The binary-field open question includes widths that the current statements already settle

**Severity: should fix**

**Quotation — public I.7:**

> “does not settle whether a saving occurs for some 3 ≤ m < 16”

**Problem:** As an existential statement about the whole interval, this is not false. But it misses a consequence of the very theorems being registered.

For \(3\le m\le6\),

\[
\frac{165m}{34}=5m-\frac{5m}{34}>5m-1.
\]

Integrality and `lower_all` therefore give \(R_K(m)\ge5m\), while `upper_floor16` gives \(R_K(m)\le5m\). Thus \(R_K(m)=5m\) for all four widths over every field.

Moreover, the metadata reports exact earlier results at widths 7 and 8, though their underlying proofs cannot be checked here.

**Replacement:**

> Over GF(2), the present bounds imply \(R_K(m)=5m\) for \(3\le m\le6\), and the cited earlier entries report the same equality at widths 7 and 8. The entry does not settle whether a saving occurs at any width from 9 through 15.

### F40. The interval results obscure unconditional bounds at those same widths

**Severity: minor**

**Quotation — public I.2:**

> “under H_K, 122 ≤ R_K(25) ≤ 123.”

and

> “under H_K, 481 ≤ R_K(99) ≤ 486”

**Problem:** These are faithful reports of statements 7 and 8. However, the lower endpoints do not need \(H_K\), and the unconditional floor bound gives informative intervals even over GF(2):

\[
122\le R_K(25)\le124,\qquad
481\le R_K(99)\le489.
\]

This follows from the registered general inequalities, independently of any external source.

**Replacement:**

> Over every field the general bounds imply \(122\le R_K(25)\le124\) and \(481\le R_K(99)\le489\). Under \(H_K\), statements 7 and 8 improve the respective upper endpoints to 123 and 486.

### F41. The new general lower bound itself already suffices at width 13

**Severity: minor**

**Quotation — public I.3:**

> “The exact ranks at widths 13 to 16 combine these algorithms with the bound 5·R_K(m) ≥ 24m + 7 for m ≥ 12 from this repository's earlier entry.”

**Problem:** Even if this correctly describes the imported proof dependencies, the nine registered results provide an independent route to the width-13 equality:

\[
\left\lceil\frac{165\cdot13}{34}\right\rceil=64,
\qquad
5\cdot13-\left\lfloor\frac{26}{25}\right\rfloor=64.
\]

Thus `lower_all` and `upper_floor25` alone imply the width-13 equality under \(H_K\).

**Replacement:**

> At width 13, the equality \(R_K(13)=64\) under \(H_K\) also follows directly from the two general bounds in statements 4 and 5. The stronger earlier finite-width lower bound supplies the remaining exact lower endpoints at widths 14–16.

### F42. The two upper-bound methods have different asymptotic strengths

**Severity: minor**

**Quotation — public I.3:**

> “The upper limits 79/16 and 54/11 = 486/99 follow from the bounds at widths 16 and 99”

**Problem:** Apart from the terminology in F5, the account misses an instructive feature: the width-99 construction improves what the second uniform floor bound alone gives asymptotically.

Indeed,

\[
\frac{54}{11}<\frac{123}{25}=5-\frac2{25}.
\]

This explains why width 99 has a distinct mathematical role beyond being another finite-width example.

**Replacement:**

> Under \(H_K\), width 99 gives the asymptotic upper bound \(54/11\), strictly improving the coefficient \(123/25\) obtained from the uniform floor bound alone.

### F43. The binary-field open question has two mathematically related parts

**Severity: minor**

**Quotation — public I.7:**

> “whether a saving occurs for some 3 ≤ m < 16 or whether the limiting coefficient is strictly below 79/16.”

**Problem:** The questions are legitimate, but they are not independent. The visible private lemma `slope_le` shows that a saving at a positive width \(n<16\) would imply

\[
L_{\mathrm{GF}(2)}
\le \frac{5n-1}{n}
=5-\frac1n
<5-\frac1{16}
=\frac{79}{16}.
\]

The converse is not established by that argument.

**Replacement:**

> Over GF(2), a saving at any positive width below 16 would imply a limiting coefficient strictly below \(79/16\), by subadditivity. Neither such a saving in the remaining small-width range nor the strict asymptotic improvement is established here.

---

## 3.3. Attribution, authorship and provenance

### F44. The claim that all model contributions are listed is not literally borne out by the metadata

**Severity: minor**

**Quotation — YAML description:**

> “the contributions of each model are listed under sources[0].contributors.”

**Problem:** `automation.methods` and `review.reviewers` also identify GPT 6.2 Sol as performing statement checks, but that model is not listed in `sources[0].contributors`. The latter list may intentionally cover research and development rather than all review participants, but then “each model” is too broad.

**Replacement:**

> The principal research, formalization and drafting contributions are listed under `sources[0].contributors`; additional review and automation roles are recorded under `automation` and `review`.

### F45. Specific mathematical and formal attributions are project reports, not results of formal verification

**Severity: should fix**

**Quotation — public I.6:**

> “GPT Astra (OpenAI) supplied the derivation of Brent rows (7) and (11) used for the lower bounds and the linear combination behind the characteristic-two case of 165/34.”

and

> “Codex (OpenAI) produced the other coefficient certificates at widths 14 to 17 and wrote most of the certificate and bound files in Lean.”

**Problem:** The same evidentiary issue applies to the detailed Claude Fable, ChatGPT, Claude Code and companion-session roles, the stated theorem labels A, B and F, the model-specific certificates, and the automation history. The supplied files contain a narrative attribution but not the underlying provenance material.

The acknowledged uncertainty in some file-level attributions should be reflected in the introduction to this section, rather than appearing only at its end.

**Replacement:**

> According to the project's research log and provenance records, the following models contributed to the mathematics, certificates, formalization and presentation. These are project-reported attributions, with some file-level assignments marked as uncertain in the provenance table.

### F46. Human involvement and AI authorship should be consistently attributed

**Severity: minor**

**Quotation — public Abstract:**

> “The mathematical research and the formal development were carried out by AI systems; the project was coordinated by Justus Jeserigk, and according to the project's account no human mathematician took part in the mathematical or formal work.”

**Problem:** The first two clauses are presented as unqualified facts, while only the last is explicitly attributed. The underlying logs are unavailable. Also, directing work, setting rules and merging changes are meaningful human contributions, even if the project distinguishes them from mathematical and formal authorship.

The YAML's inclusion of a human author and maintainer is not itself evidence of a contradiction; the respective roles simply need to be clearly distinguished.

**Replacement:**

> According to the project's account, AI systems performed the mathematical research and Lean development, while Justus Jeserigk directed the project and merged changes. The project reports that no human mathematician participated in the mathematical or formal work or reviewed the proofs.

### F47. The owner’s professional status is an unnecessary, uncheckable assertion

**Severity: minor**

**Quotation — YAML `automation.notes`:**

> “The repository owner, who is not a mathematician, directed the work and set the rules”

**Problem:** The owner's qualifications are not established by the supplied material, and professional identity is less relevant to provenance than the actual division of labor.

**Replacement:**

> The repository owner directed the work and set the project rules; the project reports that mathematical research and formal development were assigned to AI systems.

**No finding** of an internal contradiction concerning the principal model assignments. For example, attributing the binary width-16 certificate to ChatGPT and other width-16 certificates to Codex is not inconsistent. The existence and accuracy of the assignments remain uncheckable.

---

# 4. Overall assessment and submission priorities

## What is solid in the supplied material

The following aspects deserve positive assessment:

1. **The registered mathematical scope is clearly delineated.** The hypotheses for field cardinality and characteristic are separated correctly.
2. **The nine numerical statements agree throughout the Challenge, Solution and numbered descriptions.**
3. **The rank definition is substantively appropriate for the advertised separated bilinear model.**
4. **The limiting theorem is particularly well formulated:** it proves actual convergence for each fixed field, with both conditional improvements applying to the same limit.
5. **The Solution visibly identifies the bridge between the two rank formalizations**, rather than silently mixing rank definitions in its local arguments.
6. **The interval lower endpoints and limiting estimates are supported by intelligible local proof arguments.**
7. **The Challenge explicitly recognizes several potentially troublesome Lean conventions**, including the empty infimum, natural subtraction and division at zero.
8. **The historical novelty language already contains useful qualifications.** It should be made more consistently evidential, not replaced by an unconditional priority claim.

## What I would require before endorsing the submission

In descending order of importance:

1. **Correct the probe claim** so that specialization is not confused with discharging the field hypotheses.
2. **Establish the actual verification record** through the final commit, imported definition equivalence, axiom outputs and comparator results. These are indispensable for independent formal-verification sign-off, although their absence from this four-file review is not evidence of failure.
3. **Clarify the import guard** in light of the explicit dependency on `MatMulRank.Solution`.
4. **Correct the opening field qualification and the limit terminology.**
5. **Separate mathematical consequences from reported implementation, discovery and historical details.**
6. **Complete the literature review before presenting its result as final**, and avoid the universal claim about other computational models.
7. **Narrow the binary-field open question** in light of the already established small-width consequences.

The pending red-team material does not invalidate the two already reported statement checks, and I make no finding merely because it is pending. It does mean that any suggestion of a completed broader red-team review would be premature.

**Bottom line:** I see no mathematical reason in the supplied statements to reject this entry. I would, however, withhold an unconditional recommendation for acceptance until the verification claims are substantiated and the identified scope and evidentiary ambiguities are corrected. The principal risk is not that the nine formal statements say something different from the advertised numerical results; it is that the surrounding prose invites readers to attribute considerably more to those nine statements than they themselves establish.
