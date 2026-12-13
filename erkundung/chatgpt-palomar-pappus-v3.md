Außerhalb der Stufen, ungeprüft, kein Status.

# Palomar — Pappus entry, third draft

**hergeleitet (Prosa)** — Editorial draft, 13 December 2026. Replaces v2 in full. Scope: exactly the nine declarations in Stage 16 (version 0.20). The German evidence labels and editorial instructions are not intended for the public entry. No repository changes, new Lean runs or certificate audits were made.

**übernommen (Quelle)** — Source revision: [`Justus42/matmul-rank-n2m`, main at `6febde17bd4efc762695ed77646117bb4991de1e`][commit]. Read at this immutable revision: [v2][v2], [PROTOKOLL.md, Stage 16][stage], [Codex review, the Challenge and finite-bound sections][codex], [companion notes §§26, 29][dense], and [Palomar formalities][formalities]. The public AIRR v1 landing page, Perminov's rank table, Rosowski's arXiv abstract, Dumitriu et al.'s abstract via alphaXiv, Palomar's submission instructions and its YAML template were also consulted. This is the source revision, not the submission SHA.

**offen** — Release selection: use **one of** the following universal lower coefficients throughout the public text and YAML, never both as separate registered results. Preferred A: 165/34, if the `paket-165-34` Lean run is green on main at Stage 16 start. Fallback B: 626/129 otherwise. The same choice applies to `lower_all` and `limit_bounds`; the 25 and 99 intervals do not change. At the read revision the notes record the 165/34 Lean run as open, so this draft does not choose A as a verified release fact. The primary construction route for width 99 is `paket-kernsatz`; if its Actions run is not green at stage start, PROTOKOLL prescribes the three-certificate route instead. Select the corresponding method wording before release.

---

# I. Proposed English registry entry

## Title

**hergeleitet (Prosa)** — **Bilinear algorithms below 5m products and tensor-rank bounds for 3 × 2 by 2 × m matrix multiplication**

## Abstract

**hergeleitet (Prosa)** — We present bilinear algorithms and tensor-rank bounds for multiplying a 3 × 2 matrix by a 2 × m matrix. Over every field, the rank at width 16 is exactly 79, and for every width m ≥ 3 the rank is at most 5m − floor(m/16). Over fields with at least three elements, the exact ranks at widths 13, 14 and 15 are 64, 69 and 74, respectively; the rank is at most 5m − floor(2m/25) for m ≥ 3, and lies in the intervals [122,123] at width 25 and [481,486] at width 99. The normalized ranks converge, with a universal limiting upper bound 79/16 and a sharper bound 54/11 over fields with at least three elements. The upper bounds combine projective-incidence constructions, a general Lean-formalized core construction on the Pappus net, explicit bilinear certificates and column concatenation. The results concern exact bilinear tensor rank rather than border rank or unrestricted commutative multiplication counts. Mathematical research and formal development were carried out by AI systems, with human project coordination by Justus Jeserigk.

**hergeleitet (Prosa)** — Insert **one of** the following sentences after the sentence on convergence (delete the other):

- **Variant A (preferred):** The universal finite-width lower bound is 165m/34, and in characteristic different from two the lower bound is 1626m/335; these also give the corresponding lower bounds on the limiting coefficient.
- **Variant B (fallback):** The universal finite-width lower bound is 626m/129, and in characteristic different from two the lower bound is 1626m/335; these also give the corresponding lower bounds on the limiting coefficient.

**offen** — The abstract describes the intended Kernsatz route. If the certificate fallback is used, replace “a general Lean-formalized core construction on the Pappus net” in that abstract by “Pappus-net core constructions” and use the alternative method wording below. Do not claim that the final Solution uses the general theorem if the submitted dependency closure instead uses the explicit certificates.

## I.1. Mathematical setting

**hergeleitet (Prosa)** — Let K be a field and let R_K(m) denote the tensor rank of the bilinear map

\[
K^{3\times2}\times K^{2\times m}\to K^{3\times m},\quad (A,B)\mapsto AB.
\]

It is the least number of products of a K-linear form in the first input and a K-linear form in the second input sufficient to express all output entries as K-linear combinations of these products. Linear operations are not counted. Write H_K for the hypothesis that there is an a in K distinct from both 0 and 1. This is equivalent to |K| ≥ 3. It includes GF(3) and fields of characteristic two such as GF(4), but excludes GF(2). The characteristic hypothesis 2 ≠ 0 in K is used separately; it implies H_K but is not equivalent to it. Widths are natural numbers; the lower bounds include m = 0, and the two floor upper bounds are asserted only for m ≥ 3.

**übernommen (Quelle)** — The common Lean rank expression is `MatMulRank.tensorRank K 3 2 m` over `[Field K]`. Stage 16 requires the explicit hypothesis `∃ a : K, a ≠ 0 ∧ a ≠ 1` wherever H_K is used, and `(2 : K) ≠ 0` wherever the characteristic restriction is used. The nine provisional declaration names below are in `MatMulRank`, not the obsolete exploratory namespace `MatMulRank.Pappus.Headline`. Source: [Stage 16][stage], [Codex review][codex].

## I.2. Main results — exactly nine registered declarations

### Theorem 1 — Exact rank at width sixteen

**hergeleitet (Prosa)** — For every field K,

\[R_K(16)=79.\]

**übernommen (Quelle)** — Field condition: none beyond being a field. Provisional Lean name: `MatMulRank.rank_16`.

### Theorem 2 — Exact ranks at widths thirteen to fifteen

**hergeleitet (Prosa)** — For every field K with H_K,

\[R_K(13)=64\quad\land\quad R_K(14)=69\quad\land\quad R_K(15)=74.\]

**übernommen (Quelle)** — Field condition: H_K. Provisional Lean name: `MatMulRank.ranks_13_to_15`. This is one conjunction, not three comparator declarations.

### Theorem 3 — Universal finite-width upper bound

**hergeleitet (Prosa)** — For every field K and every m ≥ 3,

\[R_K(m)\le 5m-\lfloor m/16\rfloor.\]

In particular, R_K(m) < 5m for every m ≥ 16, including over GF(2).

**übernommen (Quelle)** — Field condition: none beyond being a field. Provisional Lean name: `MatMulRank.upper_floor16`.

### Theorem 4 — Sharper finite-width upper bound with a third element

**hergeleitet (Prosa)** — For every field K with H_K and every m ≥ 3,

\[R_K(m)\le 5m-\lfloor 2m/25\rfloor.\]

In particular, R_K(m) < 5m for every m ≥ 13 under H_K.

**übernommen (Quelle)** — Field condition: H_K. Provisional Lean name: `MatMulRank.upper_floor25`. The floor is `(2 * m) / 25` in ℕ, not `2 * (m / 25)`.

### Theorem 5 — Universal finite-width lower bound (one of A or B)

**hergeleitet (Prosa)** — For every field K and every m ∈ ℕ, use **one of**:

- Variant A (preferred): \(165m\le34R_K(m).\)
- Variant B (fallback): \(626m\le129R_K(m).\)

**übernommen (Quelle)** — Field condition: none beyond being a field. Provisional Lean name in either variant: `MatMulRank.lower_all`. Selection is governed by Stage 16 at start; there is one declaration here, not two. The characteristic-two component of variant A is supported by Astra's new linear combination, not by the Pappus upper-bound construction.

### Theorem 6 — Lower bound outside characteristic two

**hergeleitet (Prosa)** — For every field K with 2 ≠ 0 in K and every m ∈ ℕ,

\[1626m\le335R_K(m).\]

**übernommen (Quelle)** — Field condition: `(2 : K) ≠ 0`. Provisional Lean name: `MatMulRank.lower_ne_two`.

### Theorem 7 — Rank interval at width twenty-five

**hergeleitet (Prosa)** — For every field K with H_K,

\[122\le R_K(25)\le123.\]

**übernommen (Quelle)** — Field condition: H_K. Provisional Lean name: `MatMulRank.rank_25_bounds`. Neither endpoint is asserted to be the exact rank.

### Theorem 8 — Rank interval at width ninety-nine

**hergeleitet (Prosa)** — For every field K with H_K,

\[481\le R_K(99)\le486.\]

This gives a 486-product upper bound, nine products fewer than 5·99.

**übernommen (Quelle)** — Field condition: H_K. Provisional Lean name: `MatMulRank.rank_99_bounds`. The lower endpoint follows from either selected universal lower bound, and the upper endpoint is the F108 result. It is not an exact-rank claim.

### Theorem 9 — Convergence and bounds on the limiting coefficient

**hergeleitet (Prosa)** — For every field K there exists a real number L_K such that

\[\lim_{m\to\infty}R_K(m)/m=L_K,\qquad c\le L_K\le79/16,\]

and, for that same L_K,

\[(2\ne0\text{ in }K)\Longrightarrow 1626/335\le L_K,\]
\[H_K\Longrightarrow L_K\le54/11.\]

Here **one of** c = 165/34 (variant A) or c = 626/129 (variant B) is used, matching Theorem 5. The limit is over increasing natural widths for a fixed field, not over tensor powers.

**übernommen (Quelle)** — Provisional Lean name: `MatMulRank.limit_bounds`. No additional field hypothesis is placed on the existential statement. Both improvements are conditional conjuncts inside the same existential conclusion. Stage 16 requests `∃ L : ℝ, Tendsto ... atTop (𝓝 L)` rather than a Challenge definition of `rankSlope`.

## I.3. Consequences and mathematical methods

**hergeleitet (Prosa)** — The two floor bounds strengthen the simple strict-inequality results from the earlier draft. Subadditivity under concatenation of column blocks, R_K(a+b) ≤ R_K(a)+R_K(b), gives the following additional consequence of Theorems 4 and 8: under H_K, for m ≥ 3,

\[R_K(m)\le\lceil54m/11\rceil+1.\]

Indeed, for q ≥ 0 and s = 0 or s ≥ 3, the block estimate is R_K(99q+s) ≤ 486q+5s−floor(2s/25). Choose s in {0,3,…,98,100,101}, using one fewer 99-block when the ordinary remainder is 1 or 2. On this set s−11 floor(2s/25) ≤ 21, so 11R_K(m) ≤ 54m+21, equivalent for integer rank to the displayed ceiling bound. This is a textual corollary, not a tenth registered declaration; no exact optimality at these widths is asserted.

**übernommen (Quelle)** — The block consequence and the remainder correction come from [Codex review, “Eine endliche Schranke mit der Steigung von F108”][codex]. The width-99 block is essential: for example, at width 99 Theorem 4 alone gives 488 rather than 486.

**hergeleitet (Prosa)** — The new upper bounds arise from projective-incidence configurations with compatible linear relations and completions, not from feasible points of a lower-bound inequality relaxation. Couplings of Pappus cores give the small savings, and denser configurations yield the width-13 block. A distinct binary construction using coupled Fano cores handles GF(2) at width 16. The universal floor bound uses width-16, 17 and 18 upper bounds to handle small remainders in the binary case, while the sharper floor bound follows from the width-25 block and the smaller-width base cases (including 26 = 13+13 and 27 = 13+14). The formal development uses the exact bilinear baseline of 5m for m ≥ 3, not an unrestricted arithmetic-operation count.

**hergeleitet (Prosa)** — **Construction theorem (primary release wording).** The upper bounds at widths 25, 37 and 99 follow from a general Lean-formalized construction theorem for cores on the Pappus net (`paket-kernsatz`), developed from the core-to-algorithm method and the network realizations F27, F40 and F108, and the submitted Solution derives the 486-product bound through this theorem (`tensorRank_3_2_99_le`). Width 37, with its 182-product upper bound, is a construction example only, not a separate registered result. This construction theorem gives sufficient conditions for completing the cores to bilinear algorithms; it does not assert that every bilinear algorithm has this form.

**übernommen (Quelle)** — [Companion notes §29][dense]: PRs #1057, #1061 and #1063 record the Lean stages: general Satz A, Satz B for arbitrary cores (`satzB_general`, `satzB_injective`), then the net and Satz F with `tensorRank_3_2_25_le`, `tensorRank_3_2_37_le` and `tensorRank_3_2_99_le` under H_K. Satz C is used in the network case; a general Lean formalization of all of Satz C is not recorded. The construction proof does not depend on embedding the complete F108 coefficient certificates. The relation between the resulting Lean core realizations and the stored coefficient lists has not been checked for literal equality. [Stage 16][stage] specifies the porting and fallback policy.

**offen** — If the stage starts without a green Kernsatz run, replace the primary construction paragraph by: “The bounds at widths 25, 37 and 99 arise from the Pappus-net core construction, for which a general Lean formalization is recorded in the exploratory package `paket-kernsatz`. The submitted Solution establishes the 486-product bound instead through explicit rational, characteristic-two rational-function and GF(3) certificates; the construction theorem explains their geometric origin.” Do not imply that the F108 certificate modules are included on the primary route, or that Satz C is available in full generality. Width 25 may retain its own certificate-based dependency path even when its upper bound is also a consequence of the Kernsatz.

**hergeleitet (Prosa)** — The exact-rank statements combine the upper constructions with the earlier project strengthening of Yang's lower bound, B-040: 5R_K(m) ≥ 24m+7 for m ≥ 12. Taking integer ceilings at widths 13,14,15 and 16 yields 64,69,74 and 79. The stronger lower coefficients in Theorems 5 and 6 are independent of the Pappus construction class: they apply to arbitrary exact bilinear decompositions, using the project's moving-frame and Brent-derived inequalities and characteristic-specific arguments. Both variants of Theorem 5 give the lower endpoints 122 at width 25 and 481 at width 99 by taking ceilings. In particular 626·99 = 61974 > 129·480 and 165·99 = 16335 > 34·480. Subadditivity and nonnegativity give convergence of the normalized ranks by Fekete's lemma; repeating width-16 and width-99 blocks gives the coefficients 79/16 and 486/99 = 54/11. The finite-width lower inequalities imply the corresponding limiting lower bounds.

**übernommen (Quelle)** — [Companion notes §29][dense] record Astra's characteristic-two combination: 5·`brent_row_seven` + 20·`brent_row_eleven_pure` + 5·`quadratic_row_pure` − 40·(first identity) − 12·(second identity from `slope_dimension_identities`), with x = 5r − 24m. The companion session checked the resulting inequality 30g+15v+260e+100h+15a+30T+35p ≤ 680r−3300m, giving 165m ≤ 34r by nonnegativity. The non-characteristic-two coefficient 1626/335 is stronger than 165/34 (1626·34−165·335 = 9). Thus the field split is consistent. This is a report on the recorded derivation, not a new Lean check.

## I.4. Relation to previous work and model distinctions

**hergeleitet (Prosa)** — Hopcroft and Kerr's 1971 work established the classical constructive benchmark of 5m multiplications in the relevant range. The present results refute universal optimality of that benchmark for the format family, not a theorem by Hopcroft and Kerr asserting optimality at these newly improved widths. For the every-field formulation, including GF(2), we use the field-independent baseline in the formal development. The comparison includes all permutations of the three tensor-format dimensions.

**hergeleitet (Prosa)** — The project literature searches of 12–13 December 2026 report that Alexandre Sedoglavic's catalogue lists 5m products for the relevant (2,3,m) family through m = 32, and Andrew Perminov's `docs/ranks.md` lists 5m for 3 ≤ m ≤ 16 in its ZT, Z and Q columns. These are catalogue upper counts, not assertions that 5m is a lower bound. The new constructions improve the reported benchmark, for example from 65 to 64 at width 13, from 80 to 79 at width 16, from 125 to 123 at width 25, and from the classical 495 to 486 at width 99, subject to the stated field conditions. To the best of our knowledge, the available literature checks found no earlier exact bilinear algorithm with fewer than 5m products for this family at m ≥ 3. This is a qualified comparison, not an exhaustive priority guarantee.

**hergeleitet (Prosa)** — In particular, Dumitriu et al., *Fast and Stable Arbitrary Precision Approximate Matrix Multiplication* (arXiv:2610.13905), discuss approximate matrix multiplication; the 24- and 29-term counts for formats (2,3,5) and (2,3,6) reported in the project literature review are border-rank counts, not exact bilinear ranks of those sizes. Rosowski's *Fast Commutative Matrix Algorithm* (arXiv:1904.07683) works in a different model, with the 4m+2 multiplication count for this family in the commutative setting and non-bilinear products. Neither comparison supplies an exact bilinear sub-5m decomposition in the sense used here. The exactification of approximate algorithms at additional cost is likewise distinct from a fixed-length exact tensor decomposition.

**hergeleitet (Prosa)** — Recent lower-bound work by Jason Yang and by Tsyganov, Parkina, Samsonov and Rakhuba provides the context for the coefficient 24/5. Yang's bound for this family is reported as R_K(m) ≥ ceil((24m+2)/5); the earlier project strengthening B-040 adds one to that bound for m ≥ 12, and B-042 establishes the earlier universal coefficient 63/13. The present entry adds stronger finite-width and limiting lower bounds to those dependencies, as well as the construction-based upper improvements. It does not claim the earlier authors' lower-bound mathematics as original Pappus results.

**hergeleitet (Prosa)** — Lluis Eriksson's working paper, *Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of <3, 2, m>* (AIRR, v1, 10 December 2026; not peer reviewed), analyzes the project's earlier moving-frame system at revision `f7252d9a`. It gives parity improvements, characteristic-dependent lower-bound certificates (including 223/46 outside characteristic two), and barriers for the specified inequality system. The 606/125 coefficient there depends on an additional hypothesis. The paper's constructive upper bound is 5m, not a sub-5m bilinear algorithm. Its parity results are separate contributions even when they agree with lower bounds used in this development; its fixed-system barriers do not exclude stronger inequality systems or other constructions. The present lower coefficients are distinguished from those results, and the new upper constructions do not derive from that paper.

**übernommen (Quelle)** — Literature basis: [v2][v2], [companion notes §§26 and 29][dense], the project Gemini Deep Research report `erkundung/literatur/gemini-deep-research-3-2-m-2026-12-13.pdf` as summarized there, [Perminov's table][perminov] (the rows 2×3×3 through 2×3×16 were directly inspected), [Sedoglavic][sedoglavic], [Dumitriu et al.][dumitriu] ([abstract mirror][dumitriu-mirror]), [Rosowski][rosowski], and [Eriksson's permanent v1 page][eriksson]. The AIRR page was accessible during this pass and explicitly records its date, author, screening and non-peer-reviewed status. Its abstract confirms the earlier-revision moving-frame context and 5m upper bound. Rosowski's abstract explicitly describes non-bilinear algorithms and the commutative setting. The two specific Dumitriu et al. format counts and the Sedoglavic range are retained from §29, not independently re-audited row by row in this pass. The ARK was supplied by the coordinator; its resolution was not independently verified. No complete new priority scan was conducted; repeat the literature watch at submission as prescribed by Stage 16.

## I.5. Formalization and verification

**hergeleitet (Prosa)** — The nine statements are expressed in Lean 4 over a common exact tensor-rank definition. Explicit coefficient identities in the certificate-based portions can be checked on all pairs of matrix units, after which bilinearity extends the identities to arbitrary matrices. Exact integer, finite-field and polynomial computations establish the relevant identities and field specializations. The core-construction route for F108 instead uses general linear-algebraic results and a finite incidence model with a third field element, so it avoids a large embedded 486-term coefficient table in the submitted dependency path. The lower-bound derivations, block induction and convergence argument are also formalized. The intended submission exposes these nine statements in a small standalone Challenge and matching Solution declarations, for comparison using Lean and the independent NanoDa kernel.

**übernommen (Quelle)** — Stage 16 requires exact statement alignment, independent cross-reading, certificate checks and data correspondence where certificates are used, source-port comparison, Lean build and axiom report, a second run, Comparator/NanoDa and field probes over ZMod 2, 3 and 5. Codex additionally recommends a GF(4) or rational-function example in characteristic two with H_K, which would distinguish H_K from the characteristic condition. The project records exploratory checks, not the outcome of the final stage. See [Stage 16][stage], [Codex review][codex], [formalities][formalities] and [Palomar instructions][palomar].

**offen** — Before publishing, replace future/intended verification wording with the actual results for the immutable submission SHA. Final Challenge/Solution type identity, dependency closure, permitted axiom set, intentional Challenge holes versus proof-development holes, independent-kernel replay, certificate-to-Lean correspondence and final reviewers remain to be confirmed. If the F108 fallback route is used, adapt the construction sentence above accordingly and retain the independent certificate checks. Do not claim a completed stage audit, formalization of the entire exploratory theory, or human mathematical peer review.

## I.6. AI provenance and human involvement

**hergeleitet (Prosa)** — The mathematical discovery, computational constructions and formal development reported here were carried out by AI systems. Claude Fable developed the geometric core construction and its principal theoretical steps; ChatGPT contributed constructions, coefficient certificates, independent theoretical cross-reading and literature comparisons; GPT Astra through Codex contributed the new 165/34 linear combination, the direct GF(3) F40/F108 realizations using points at infinity, and the review of the submission plan. Claude Code (Claude Opus 5.5) carried out the documented Lean implementation, including the Pappus headline and core-construction packages. A separate Claude Opus 5.5 companion session reconstructed and checked configurations and recorded the research history. Gemini and Antigravity contributed independent literature checks and exploratory cross-reading and computational investigations. Justus Jeserigk (ORCID 0000-0002-4796-075X) coordinated the project, assigned research objectives, authorized sessions and managed repository and dissemination decisions; according to the coordinator's account, no human mathematician participated in the mathematical research or formalization. Independent mathematical examination is welcome.

**offen** — This is an attribution statement based on the project records and the coordinator's explicit corrections, not an independent audit of every session. In particular, exact model versions of unspecified ChatGPT/Codex sessions and the complete provenance of earlier moving-frame lower-bound developments remain to be checked. The prospective Sol statement audit is not credited as completed. If variant B is selected, keep Astra's submission review and GF(3) credit, but identify 165/34 as exploratory work outside the registered results, not a contribution to the selected lower-bound declaration.

## I.7. Outlook (two sentences)

**hergeleitet (Prosa)** — Over GF(2) it remains open whether the savings can begin at a smaller width or the limiting coefficient can be reduced below 79/16, while under the third-element hypothesis the exact ranks at widths 25 and 99 remain undetermined within the stated intervals. The gap between the lower and upper limiting coefficients remains open, including with the improved upper coefficient 54/11 from the F108 construction.

## I.8. References and reproducibility

**übernommen (Quelle)** — Public bibliography:

- J. E. Hopcroft and L. R. Kerr, *On Minimizing the Number of Multiplications Necessary for Matrix Multiplication*, SIAM Journal on Applied Mathematics 20(1), 30–36 (1971), [doi:10.1137/0120004](https://doi.org/10.1137/0120004).
- A. Sedoglavic, [Collection of Fast Matrix Multiplication Algorithms][sedoglavic]. Catalogue comparison reported 12–13 December 2026.
- A. Perminov, [FastMatrixMultiplication, docs/ranks.md][perminov]. Rank table inspected 13 December 2026; pin the catalogue revision if available at submission.
- J. Yang, *New lower bounds on tensor rank of matrix multiplication with GPT-6*, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393) (2026).
- A. Tsyganov, U. Parkina, S. Samsonov and M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, [arXiv:2609.22054](https://arxiv.org/abs/2609.22054) (2026).
- I. Dumitriu, O. Holtz, A. Hsu, N. Liskij, Y. Moran, R. Schneider, O. Schwartz and S. Yuan, *Fast and Stable Arbitrary Precision Approximate Matrix Multiplication*, [arXiv:2610.13905][dumitriu] (2026).
- A. Rosowski, *Fast Commutative Matrix Algorithm*, [arXiv:1904.07683][rosowski] (2019; revised 2020).
- Lluis Eriksson, *Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of <3, 2, m>*, AIRR working paper, 10 December 2026, v1, not peer reviewed. [Permanent versioned page][eriksson]; ARK: `ark:/77985/a1arr20262rb6e9vzmg86rt9z.v1`.
- Earlier project lower bounds B-040 and B-042: [PALOMAR-2026-12-10-000009](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-12-10-000009), as identified in v2's literature comparison.

**übernommen (Quelle)** — Reproducibility sources: [project repository](https://github.com/Justus42/matmul-rank-n2m), [Pappus package][pappus], [Kernsatz package][core], [construction reports and JSON data][data]. The intended submission paths are `lean/MatMulRank/ChallengePappus.lean`, `lean/MatMulRank/SolutionPappus.lean`, `lean/comparatorPappus.json`, `lean/palomarPappus/formalization.yaml`.

**offen** — Verify the exact Yang/Tsyganov bibliographic titles and author spellings, the canonical earlier Palomar record, the ARK and the catalogue snapshot identifiers before submission. The direct arXiv landing page for Dumitriu et al. was inaccessible during this pass; its bibliographic details and abstract were retrieved via alphaXiv. Palomar's current template and instructions were accessible, but the final merged YAML has not been validated against the schema or the submission service.

---

# II. Proposed narrative fields for formalization.yaml

**übernommen (Quelle)** — The fragments use the current [PalomarTemplate formalization.yaml v0.4][template], read during this pass, and the same field organization as v2, corrected to Stage 16. The template permits free-text source contributor roles and requires an origin classification, a scope description, automation and review metadata. The fragment is not a complete submission YAML; comments identify the variant switches and provisional module names. German evidence labels are outside YAML.

## II.1. Project description and classifications

**hergeleitet (Prosa)** — Use the following complete description for variant A. Replace 165/34 by 626/129 if variant B is selected, and make the identical replacement in II.4 and II.5. If the certificate fallback is used, replace “a Lean-formalized core construction” by “Pappus-net core constructions”.

```yaml
project:
  name: "Bilinear algorithms below 5m products and tensor-rank bounds for 3 by 2 by m matrix multiplication"
  description: >-
    Exact bilinear tensor rank for 3 by 2 by m matrix multiplication.
    Rank 79 at width 16 over every field; ranks 64, 69 and 74 at
    widths 13, 14 and 15 with a third field element. For m >= 3 the
    universal upper bound is 5m - floor(m/16), sharpened to
    5m - floor(2m/25) with a third element. The universal lower
    coefficient is 165/34, sharpened to 1626/335 outside characteristic
    two. With a third element, the rank intervals at widths 25 and 99
    are [122,123] and [481,486]. The normalized ranks converge, with
    the same lower coefficients, upper coefficient 79/16 universally,
    and upper coefficient 54/11 with a third element. The development
    combines a Lean-formalized core construction, explicit bilinear
    certificates and lower-bound arguments.
classification:
  arxiv: ["cs.CC", "math.RA"]
  msc2020: ["68Q17", "15A69", "68W30", "68V20"]
```

**offen** — Select one coefficient, not two, in the final description. The classifications are inherited from v2: arithmetic complexity, tensor algebra, symbolic computation and formalization. Final project authors, maintainers, ORCID mapping and licence must be filled from the approved submission metadata. Do not convert AI contribution roles or the human coordinator's role into unsupported bibliographic authorship.

## II.2. Origin, contributors and background sources

**hergeleitet (Prosa)** — Proposed origin: `original-proof` with `relationship: other`, assuming the selected entry is the first formal presentation of the new result family. The submitted repository contains the substantive mathematical development, not merely a thin wrapper. Previously registered project results and classical literature are background dependencies. The new stronger lower-bound declarations are now part of the scope, unlike v2.

**übernommen (Quelle)** — Corrected attribution from the coordinator and [companion notes §§26,29][dense], [Codex review][codex] and [v2][v2]. In particular PRs #1043, #1046, #1047, #1050, #1057, #1061 and #1063 are Claude Code (Claude Opus 5.5), not Codex. The companion chat is Claude Opus 5.5, distinct from Claude Fable and from the Claude Code implementation session. Earlier attributions retained from v2 below are not independently re-audited in this pass; roles with uncertain version or PR-level authorship are stated at the supported level only.

```yaml
sources:
  - title: "Bilinear algorithms below 5m products and tensor-rank bounds for 3 by 2 by m matrix multiplication"
    type: original-proof
    relationship: other
    contributors:
      - name: "Claude Fable (Anthropic)"
        role: >-
          Developed epsilon/slip and Pappus coupling analysis, proposed
          the binary Fano coupling, developed dense-block theory and
          supplied the F27, F40 and F108 core constructions. Developed
          the general core-to-algorithm construction, including
          Theorems A, B, C and F, and the network realizations.
      - name: "ChatGPT (OpenAI; research chat sessions)"
        role: >-
          Coupled the Pappus cores to obtain a 79-product width-16
          construction over GF(3); developed width-14 and denser G2
          width-13 constructions and their field specializations.
          Completed Fable's F27, F40 and F108 cores into explicit
          coefficient certificates, including rational and positive-characteristic variants. Developed binary Fano width-16
          and width-18 algorithms. Performed independent theoretical
          cross-reading of Fable's core construction (including
          Theorems A, B, C and F), computational tests and literature
          comparisons.
      - name: "Codex (OpenAI; earlier research sessions)"
        role: >-
          Found the small Pappus cores in epsilon-calculus searches,
          constructed width-15 and linked width-16 algorithms and
          field specializations, and supplied the binary width-17
          construction. Earlier model revisions and the exact division
          of earlier Lean implementation work are not specified here.
      - name: "GPT Astra (OpenAI, through Codex)"
        role: >-
          Developed the linear combination for the universal lower
          coefficient 165/34, with the new characteristic-two step;
          constructed direct GF(3) realizations of F40 and F108 using
          points at infinity; reviewed the Stage 16 submission plan,
          including the nine-statement scope, rank intervals, joint
          limiting statement and finite-width block corollary.
      - name: "Claude Code (Claude Opus 5.5, Anthropic)"
        role: >-
          Implemented the documented Lean work in PRs 1043, 1046, 1047,
          1050, 1057, 1061 and 1063, including the Pappus headline and
          the three stages of the general core-construction package:
          Theorem A, general Theorem B and the net application of
          Theorem F with the width-25, 37 and 99 upper endpoints.
          Theorem C is formalized only as used in the net application,
          not as a separate general theorem.
      - name: "Claude Opus 5.5 (Anthropic; companion chat)"
        role: >-
          Reconstructed geometric cores, independently checked exact
          arithmetic and coefficient certificates, checked Astra's
          linear combination, recorded provenance and research handoffs,
          and inspected exploratory Lean build and axiom reports.
      - name: "Gemini (Google; Deep Research and Neon/Antigravity sessions)"
        role: >-
          Provided independent literature assessment and exploratory
          cross-reading and SAT investigations of incidence structures
          and binary Fano configurations. Those exploratory exclusions
          are not registered general rank bounds.
      - name: "Justus Jeserigk"
        role: >-
          Human project coordinator (ORCID 0000-0002-4796-075X),
          assigning research objectives, authorizing sessions and
          coordinating repository, review and dissemination decisions.
          No claim of human mathematical authorship.
  - title: "On Minimizing the Number of Multiplications Necessary for Matrix Multiplication"
    authors: ["J. E. Hopcroft", "L. R. Kerr"]
    id: "10.1137/0120004"
    type: article
    relationship: background
    note: "Classical constructive benchmark, not a universal optimality theorem for this family."
  - title: "Collection of Fast Matrix Multiplication Algorithms"
    authors: ["Alexandre Sedoglavic"]
    location: "https://fmm.univ-lille.fr/"
    type: web post
    relationship: background
    note: "Project literature review reports 5m products through width 32 in the relevant format family."
  - title: "FastMatrixMultiplication: rank comparison (docs/ranks.md)"
    authors: ["Andrew Perminov"]
    location: "https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md"
    type: web post
    relationship: background
    note: "The 2x3xm rows for m=3 through 16 give 5m in the ZT, Z and Q columns."
  - title: "New lower bounds on tensor rank of matrix multiplication with GPT-6"
    authors: ["Jason Yang"]
    id: "arXiv:2609.14393"
    type: paper
    relationship: background
    note: "Earlier lower bound, strengthened in project result B-040."
  - title: "A lower bound for 3 by 2 by m matrix multiplication"
    authors: ["A. Tsyganov", "U. Parkina", "S. Samsonov", "M. Rakhuba"]
    id: "arXiv:2609.22054"
    type: paper
    relationship: background
    note: "Independent lower-bound context, not a source of the new algorithms."
  - title: "Fast and Stable Arbitrary Precision Approximate Matrix Multiplication"
    authors: ["Ioana Dumitriu", "Olga Holtz", "Abraham Hsu", "Nicholas Liskij", "Yoav Moran", "Ryan Schneider", "Oded Schwartz", "Shuncheng Yuan"]
    id: "arXiv:2610.13905"
    location: "https://arxiv.org/abs/2610.13905"
    type: paper
    relationship: background
    note: >-
      Approximate matrix multiplication and border-rank comparison;
      the 24- and 29-term counts reported for 2x3x5 and 2x3x6 in the
      project literature review are not exact bilinear decompositions.
  - title: "Fast Commutative Matrix Algorithm"
    authors: ["Andreas Rosowski"]
    id: "arXiv:1904.07683"
    location: "https://arxiv.org/abs/1904.07683"
    type: paper
    relationship: background
    note: "Different multiplication model: commutative arithmetic with non-bilinear algorithms."
  - title: "Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of <3, 2, m>"
    authors: ["Lluis Eriksson"]
    id: "ark:/77985/a1arr20262rb6e9vzmg86rt9z.v1"
    location: "https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/"
    type: working paper
    relationship: background
    note: >-
      AIRR v1, 10 December 2026; screened, not peer reviewed.
      Analyzes the project's earlier moving-frame system and gives
      separate parity and lower-bound results, fixed-system barriers,
      and a constructive upper bound of 5m. Not a source of the
      new sub-5m exact bilinear constructions.
  - title: "Earlier universal lower bounds for 3 by 2 by m matrix multiplication (B-040 and B-042)"
    id: "PALOMAR-2026-12-10-000009"
    type: formalization
    relationship: background
    note: >-
      Earlier project results 5R >= 24m+7 for m >= 12 and 13R >= 63m.
      The former supplies matching lower bounds for the exact small
      ranks; the new entry includes stronger uniform lower bounds.
```

**offen** — If variant B is selected, change Astra's first sentence to “Investigated the exploratory 165/34 coefficient (not selected for this entry), constructed direct GF(3) realizations ...”. If the fallback construction route is selected, retain Fable's discovery and Claude Code's Kernsatz contribution as research provenance, but state that the actual submitted 486 bound uses the three explicit certificates. Verify earlier session-specific attributions and the exact formalizers of the selected lower-bound proof packages; no blanket assignment of the older B-040/B-042, 626/129 or 1626/335 derivations to a specific model is justified by the five requested sources. Verify the canonical bibliographic strings noted in I.8 and the final author/maintainer records.

### Attribution ledger (editorial, not YAML)

**übernommen (Quelle)** — v2 records the early Pappus cores (#968, Codex), width-16 GF(3) coupling (ChatGPT), width-15 certificates (#971, Codex), width-14 and width-13 investigations (ChatGPT), Fable's binary Fano proposal and ChatGPT's explicit binary constructions, and the independent companion checks. Its references to LOG and the construction reports are retained as a trail, not freshly audited here.

**übernommen (Quelle)** — F27/F40/F108: Fable supplied core geometry, the companion chat rebuilt/checked cores, ChatGPT supplied coefficient completions and characteristic lifts. GPT Astra via Codex supplied the direct GF(3) F40/F108 realization with points at infinity and reviewed the final scope (PR #1059). The Kernsatz A, B, C, F is Fable's mathematical contribution; ChatGPT provided the counter-reading. Claude Code (Opus 5.5) implemented the Lean stages #1057, #1061, #1063, with general A and B and the net application of C/F. Source: coordinator's explicit corrections and [notes §§26,29][dense].

**übernommen (Quelle)** — Lean work in #1043, #1046, #1047, #1050 belongs to Claude Code (Opus 5.5), as corrected by the coordinator; do not copy v2's broad assignment to Codex. Astra's #1059 review and linear combination were independently checked symbolically by the Opus 5.5 companion session. Source: [notes §§26,29][dense], [Codex review][codex].

**offen** — No new inspection of all individual PR authorship, exact model logs or transitive declaration provenance was carried out. The final lower-bound package formalizer, especially for variant A, and the actual final-stage reviewers must be added from the release evidence rather than inferred from the model that found the mathematics.

## II.3. Automation methods

**hergeleitet (Prosa)** — Use separate records for mathematical sessions, Astra/Codex and the Lean work. The workflow was session-directed rather than claimed as fully autonomous.

```yaml
automation:
  methods:
    - method: agent
      models: ["ChatGPT", "Claude Fable", "Claude Opus 5.5", "Gemini"]
      framework: "Interactive AI research sessions and model batch requests"
      tool_setup: >-
        Mathematical reasoning, exact rational and finite-field linear
        algebra, incidence constructions, coefficient certificates,
        independent checkers, literature comparison and cross-model
        reading. The Opus 5.5 companion chat also maintained research
        notes and independently checked selected results.
      prompting_notes: >-
        Assign separate theoretical, computational, field-extension,
        literature and review tasks with stated stopping rules; record
        negative results and distinguish hypotheses from conclusions.
    - method: agent
      models: ["GPT Astra", "Codex"]
      framework: "Codex repository research and review sessions"
      tool_setup: >-
        Linear-combination search for lower bounds, projective GF(3)
        realizations with points at infinity, explicit algorithms,
        exact arithmetic and review of the proposed submission scope.
      prompting_notes: >-
        Keep characteristic restrictions explicit; distinguish the
        selected mathematical declarations from textual consequences
        and exploratory results.
    - method: agent
      models: ["Claude Opus 5.5"]
      framework: "Claude Code"
      tool_setup: >-
        Lean 4, Mathlib, general linear-algebraic construction lemmas,
        finite incidence model, certificate modules and kernel-checked
        computation, arithmetic tactics and GitHub Actions. Relevant
        implementation PRs: 1043, 1046, 1047, 1050, 1057, 1061, 1063.
      prompting_notes: >-
        Use explicit field hypotheses; avoid nonstandard axioms and
        native_decide; distinguish general theorems from net-specific
        applications and preserve exact statement alignment.
  spend_usd: "not tracked as a complete project total"
  notes: >-
    AI systems carried out mathematical discovery, construction,
    computational verification and formal development. The human
    coordinator assigned objectives and organized and authorized
    sessions. Separate AI readers and independently implemented exact
    arithmetic checkers provided cross-checks. The final stage audit
    and Comparator results must be recorded for the submitted revision.
```

**offen** — Complete elapsed effort, expenditure, hardware, earlier model revisions and the full session inventory are not established. The final metadata must not invent cost figures or treat the planned Sol audit as already performed. If cost subfields are supplied, use truthful unknown/not-tracked descriptions.

## II.4. Alignment — exactly nine statements

**hergeleitet (Prosa)** — The following names are the Stage 16 target names in `MatMulRank`. `MatMulRank.SolutionPappus` is the provisional module from the planned file path, not a verified final module assignment. `pending stage audit` describes this editorial draft only. In variant B replace the coefficient in the two relevant notes together. No additional entry for the block corollary, width 37, separate limit conjuncts or strict floor consequences is included.

```yaml
alignment:
  namespace: "MatMulRank"
  statements:
    - source: "Theorem 1 — Exact rank at width sixteen"
      lean: "MatMulRank.rank_16"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        R(16) = 79 over every field. The binary Fano construction
        handles GF(2); the matching lower bound uses B-040.
    - source: "Theorem 2 — Exact ranks at widths thirteen to fifteen"
      lean: "MatMulRank.ranks_13_to_15"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        One conjunction: R(13) = 64, R(14) = 69 and R(15) = 74
        for fields with an element distinct from zero and one.
        Matching lower bounds use B-040. No such assertion for GF(2).
    - source: "Theorem 3 — Universal finite-width upper bound"
      lean: "MatMulRank.upper_floor16"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        R(m) <= 5m - floor(m/16) for every field and m >= 3.
        Column concatenation and small-width base cases give the
        family result, including the binary case. Strict improvement
        for m >= 16 is a consequence, not a separate declaration.
    - source: "Theorem 4 — Sharper finite-width upper bound"
      lean: "MatMulRank.upper_floor25"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        R(m) <= 5m - floor(2m/25) for m >= 3 under the third-element
        hypothesis. The quotient is (2*m)/25 in natural arithmetic.
        Uses width-25 blocks and smaller-width base cases. No exact
        rank at arbitrary widths or minimal start width is asserted.
    - source: "Theorem 5 — Universal finite-width lower bound"
      lean: "MatMulRank.lower_all"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        For every field and every natural m, 165m <= 34R(m).
        This is the preferred Stage 16 variant, using the new
        characteristic-two combination and the existing stronger
        bound outside characteristic two. Applies to arbitrary
        exact bilinear decompositions, not only Pappus cores.
    - source: "Theorem 6 — Lower bound outside characteristic two"
      lean: "MatMulRank.lower_ne_two"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        1626m <= 335R(m) for every natural m under the explicit
        hypothesis (2 : K) != 0. This is a lower bound for arbitrary
        decompositions and is not asserted in characteristic two.
    - source: "Theorem 7 — Rank interval at width twenty-five"
      lean: "MatMulRank.rank_25_bounds"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        122 <= R(25) <= 123 under the third-element hypothesis.
        A F27 upper construction, together with the lower bound,
        gives an interval, not a rank equality. GF(2) is excluded.
    - source: "Theorem 8 — Rank interval at width ninety-nine"
      lean: "MatMulRank.rank_99_bounds"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        481 <= R(99) <= 486 under the third-element hypothesis.
        The lower endpoint follows from the selected universal
        lower bound. The upper endpoint uses the general net core
        construction through tensorRank_3_2_99_le. The statement
        is an interval, not an exact rank or a GF(2) assertion.
    - source: "Theorem 9 — Convergence and bounds on the limiting coefficient"
      lean: "MatMulRank.limit_bounds"
      module: "MatMulRank.SolutionPappus"
      status: "pending stage audit"
      note: >-
        One real limit L of R(m)/m as the natural width tends to
        infinity for a fixed field. Universally 165/34 <= L <= 79/16;
        if (2 : K) != 0 then 1626/335 <= L; if a third field element
        exists then L <= 54/11. Uses subadditivity, the lower bounds
        and repetition of width-16 and width-99 constructions. The
        same L occurs in every conjunct. This is not a tensor-power
        asymptotic rank or an assertion of the exact limit.
```

**hergeleitet (Prosa)** — **Variant B replacement** for the `lower_all` note (leave all other keys unchanged):

```yaml
note: >-
  For every field and every natural m, 626m <= 129R(m).
  This is the Stage 16 fallback if the 165/34 package is not green
  at stage start. Applies to arbitrary exact bilinear decompositions,
  not only Pappus cores.
```

**hergeleitet (Prosa)** — For variant B replace `165/34 <= L` by `626/129 <= L` in the `limit_bounds` note. For the F108 certificate fallback replace the sentence about `tensorRank_3_2_99_le` in `rank_99_bounds` by “The upper endpoint uses explicit rational, characteristic-two rational-function and GF(3) certificates.” Neither switch changes the nine names, conditions, rank intervals or 54/11 upper coefficient.

**offen** — Check final declaration and module paths against the actual Solution and Comparator. Do not reuse the obsolete v2 names or split `limit_bounds`. The template provides examples of alignment statuses; replace the pending draft text with the actual audited status before submission.

## II.5. Scope, fidelity, review and acknowledgements

**hergeleitet (Prosa)** — The following assumes variant A and the core theorem route. The substitutions after the block are mandatory if either fallback is selected.

```yaml
status:
  scope: >-
    Nine declarations on exact bilinear rank for 3 by 2 by m matrix
    multiplication over fields: universal rank 79 at width 16;
    ranks 64, 69 and 74 at widths 13, 14 and 15 with a third element;
    floor upper bounds 5m-floor(m/16) universally and
    5m-floor(2m/25) with a third element for m >= 3; finite-width
    lower bounds 165m <= 34R and, outside characteristic two,
    1626m <= 335R; intervals [122,123] and [481,486] at widths 25
    and 99 with a third element; and a single normalized-rank limit
    statement with the matching lower coefficients, upper coefficient
    79/16 universally and 54/11 with a third element. The finite
    ceiling bound from the width-99 block and the width-37 example
    are explanatory consequences, not compared declarations.
    No exact rank at widths 25 or 99 or exact limiting coefficient
    is claimed. No general optimality of the construction class is
    asserted.
fidelity:
  divergences: >-
    All statements use exact bilinear tensor rank, not border rank
    or unrestricted commutative multiplication counts. Field
    hypotheses are explicit. The limiting statement binds one real
    limit and expresses both conditional improvements within the
    same conclusion; it does not use a Challenge definition of
    asymptotic tensor rank. The selected universal lower coefficient
    is 165/34 throughout. The width-99 upper bound in the Solution
    uses the general net core construction, not an embedded full
    F108 certificate table. The construction package formalizes
    general Theorems A and B and the net application of Theorems C
    and F; it does not claim the complete general theory of C or a
    characterization of all bilinear decompositions. The rank
    inequalities themselves need not expose an executable algorithm
    returning coefficient factors for every width.
review:
  status: "self-assessed"
  notes: >-
    Exploratory project records document AI cross-reading, independent
    exact-arithmetic checks and Lean build and axiom inspections.
    ChatGPT cross-read Fable's core construction; Claude Opus 5.5
    companion chat checked configurations and the new lower-bound
    combination; GPT Astra reviewed the submission plan. According
    to the coordinator's account, no human mathematician participated
    in the project research or formalization. Submission-specific
    independent statement audits, certificate-data correspondence
    where applicable, final build, axiom report, independent replay
    and Comparator checks must be recorded from the submission SHA.
acknowledgements: >-
  Lean 4 and Mathlib; Palomar and Comparator/NanoDa; the AI research,
  coding and companion sessions and their independent checks; Justus
  Jeserigk for human project coordination.
```

**hergeleitet (Prosa)** — Variant B: replace `165m <= 34R` by `626m <= 129R` and `165/34` by `626/129` in this block. In `review.notes` describe the new combination check as exploratory if it is not selected. F108 certificate fallback: replace the sentence beginning “The width-99 upper bound in the Solution” with “The width-99 upper bound in the Solution uses explicit rational, characteristic-two rational-function and GF(3) certificates; the general net core construction is described as mathematical context, not as the submitted dependency path.” Retain the qualification about the scope of the general construction package as background, not as a claim about the compared declarations.

**offen** — Fill `status.sorry_count`, `status.sorry_in_definitions`, `status.axioms`, mandatory `project.authors`, `project.responsible_maintainers`, `project.license`, and actual `review.reviewers` using the final snapshot. The template requires numeric counts and a concrete axiom list; no placeholders masquerading as numbers are supplied here. The intended licence is Apache-2.0 according to the formalities; confirm against the root licence. Verify the optional ORCID, final schema conformance, source-origin classification and the actual stage outcomes. A review status should not imply human mathematical peer review.

---

# III. Handoff and limits

**hergeleitet (Prosa)** — Both requested parts are supplied. The entry now follows Stage 16, not the obsolete Part A/Part B split. The nine declarations contain both lower-bound families and a single existential limiting assertion. The universal coefficient is a release-time exclusive choice; the 54/11 upper bound and the 99 interval are in scope in either case. The ceiling corollary, width-37 example and strict floor consequences are prose only. The title no longer attaches an every-field claim to results requiring a third element. Provenance separates Claude Fable's mathematical construction, ChatGPT's counter-reading, Astra's research and review via Codex, Claude Code's Lean implementation, and the Opus 5.5 companion chat's reconstruction and checks.

**offen** — Release checklist: choose A or B based on the actual green run at stage start; select the Kernsatz or certificate route as prescribed; reconcile both choices in every paragraph and YAML field; validate the nine exact signatures and modules; confirm submission SHA, dependencies, reviewer record, counts and axioms; repeat the literature watch and verify remaining bibliographic identifiers and prior contributions. No repository modification, final mathematical status, Palomar acceptance or new Lean execution is asserted by this editorial handoff.

[commit]: https://github.com/Justus42/matmul-rank-n2m/commit/6febde17bd4efc762695ed77646117bb4991de1e
[v2]: https://github.com/Justus42/matmul-rank-n2m/blob/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/chatgpt-palomar-pappus-v2.md
[stage]: https://github.com/Justus42/matmul-rank-n2m/blob/6febde17bd4efc762695ed77646117bb4991de1e/PROTOKOLL.md
[codex]: https://github.com/Justus42/matmul-rank-n2m/blob/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/codex-durchsicht-einreichungsplan.md
[dense]: https://github.com/Justus42/matmul-rank-n2m/blob/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md
[formalities]: https://github.com/Justus42/matmul-rank-n2m/blob/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/palomar-formalien.md
[pappus]: https://github.com/Justus42/matmul-rank-n2m/tree/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/steigung-150-31/lean/paket-pappus
[core]: https://github.com/Justus42/matmul-rank-n2m/tree/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/steigung-150-31/lean/paket-kernsatz
[data]: https://github.com/Justus42/matmul-rank-n2m/tree/6febde17bd4efc762695ed77646117bb4991de1e/erkundung/steigung-fuenf/pappus
[sedoglavic]: https://fmm.univ-lille.fr/
[perminov]: https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md
[dumitriu]: https://arxiv.org/abs/2610.13905
[dumitriu-mirror]: https://www.alphaxiv.org/abs/2610.13905
[rosowski]: https://arxiv.org/abs/1904.07683
[eriksson]: https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/
[palomar]: https://palomar-registry.org/how-to-submit
[template]: https://github.com/PalomarRegistry/PalomarTemplate/blob/main/formalization.yaml
