Außerhalb der Stufen, ungeprüft, kein Status.

# Palomar — Pappus entry, second draft

**hergeleitet (Prosa)** — Editorial draft dated 13 December 2026. Scope: Part A of the proposed Stage 16, not Part B. The English text and YAML fragments below are intended for reuse after the stage audit. The German evidence labels are working annotations, not part of the public registry abstract.

**übernommen (Quelle)** — Repository read: [`Justus42/matmul-rank-n2m`, main at `451bf5a26aa605eae98880a96819730e75476452`](https://github.com/Justus42/matmul-rank-n2m/commit/451bf5a26aa605eae98880a96819730e75476452), merge PR #1048. All project sources consulted were read at this fixed revision. No repository changes, Lean execution, new certificate verification or status assignment were made in preparing this draft.

**offen** — Important submission discrepancy: the current `PappusHeadline.lean` contains the stronger lower slope bounds 626/129 and 1626/335 in its two combined slope declarations, while mandatory Part A explicitly requires only 63/13. The existing declaration names are provisional, and the final Challenge, Solution and Comparator must agree on their exact types. The optional 54/11 result is not present in the read headline file. Section I.3 below records this distinction; neither Part B nor the optional result is silently added to the entry.

---

# I. Proposed English registry entry

## Title

**hergeleitet (Prosa)** — **Exact bilinear algorithms below the Hopcroft–Kerr bound for 3 × 2 × m matrix multiplication over every field**

## Abstract

**hergeleitet (Prosa)** — We present explicit bilinear algorithms and exact tensor-rank results for multiplication of a 3 × 2 matrix by a 2 × m matrix. Over every field with at least three elements, the exact ranks at widths 13, 14, 15 and 16 are respectively 64, 69, 74 and 79. Rank 79 at width 16 holds over every field, including the binary field. The classical benchmark of 5m products is strictly exceeded in efficiency at every width m ≥ 16 over every field, and at every width m ≥ 13 over fields with at least three elements. At width 25 the rank lies between 122 and 123 over the latter fields. The normalized ranks converge; their limit lies between 63/13 and 79/16 over every field and is at most 123/25 over every field with at least three elements. The constructions use coupled projective-incidence configurations, explicit coefficient certificates and specialization across characteristics. The results concern exact bilinear tensor rank rather than border rank. The mathematical research and formal development were carried out by AI systems, with human project coordination by Justus Jeserigk.

## I.1. Mathematical setting

**hergeleitet (Prosa)** — Let K be a field and write R_K(m) for the tensor rank of the bilinear map

\[
K^{3\times2}\times K^{2\times m}\longrightarrow K^{3\times m},\quad (A,B)\longmapsto AB.
\]

Thus R_K(m) is the smallest number of products of a K-linear form in the first input and a K-linear form in the second input sufficient to express all output entries by K-linear combinations of these products. Linear operations are not counted. Throughout, the third-element hypothesis means that there exists an element a of K with a ≠ 0 and a ≠ 1. This is equivalent to |K| ≥ 3; it includes fields of characteristic two other than F₂, and includes F₃. All ranks are exact, not border ranks, and no commutative or nonlinear multiplication model is substituted for bilinear rank.

**übernommen (Quelle)** — The Lean statements use `MatMulRank.tensorRank K 3 2 m`, with `[Field K]` and, where needed, the explicit hypothesis `∃ a : K, a ≠ 0 ∧ a ≠ 1`. Source: [PappusHeadline.lean][headline] and [Stage 16 draft][stage]. The common provisional namespace is `MatMulRank.Pappus.Headline`.

## I.2. Main results (mandatory Part A)

### Theorem 1 — Four exact ranks

**hergeleitet (Prosa)** — For every field K containing at least three elements,

\[
R_K(13)=64,\qquad R_K(14)=69,\qquad R_K(15)=74,\qquad R_K(16)=79.
\]

In each case an explicit bilinear algorithm uses one fewer product than 5m, and the matching lower bound identifies the exact rank.

**übernommen (Quelle)** — Field condition: third element. Lean declaration (provisional): `MatMulRank.Pappus.Headline.ranks_13_to_16`. The four equalities are a single conjunction in Lean.

### Theorem 2 — Rank 79 over every field

**hergeleitet (Prosa)** — For every field K,

\[
R_K(16)=79.
\]

In particular, the strict improvement over 80 products is valid also over F₂, without any field-size or characteristic restriction.

**übernommen (Quelle)** — Field condition: none beyond being a field. Lean declaration (provisional): `MatMulRank.Pappus.Headline.rank_16`.

### Theorem 3a — Strict improvement at all widths from sixteen

**hergeleitet (Prosa)** — For every field K and every integer m ≥ 16,

\[
R_K(m)<5m.
\]

**übernommen (Quelle)** — Field condition: none beyond being a field. Lean declaration (provisional): `MatMulRank.Pappus.Headline.rank_lt_five_mul`.

### Theorem 3b — Strict improvement at all widths from thirteen

**hergeleitet (Prosa)** — For every field K containing at least three elements and every integer m ≥ 13,

\[
R_K(m)<5m.
\]

**übernommen (Quelle)** — Field condition: third element. Lean declaration (provisional): `MatMulRank.Pappus.Headline.rank_lt_five_mul_of_third`.

### Theorem 4 — Rank interval at width twenty-five

**hergeleitet (Prosa)** — For every field K containing at least three elements,

\[
122\le R_K(25)\le123.
\]

There is a 123-product bilinear algorithm; no claim that 123 is the exact rank is made.

**übernommen (Quelle)** — Field condition: third element. Lean declaration (provisional): `MatMulRank.Pappus.Headline.rank_25_bounds`.

### Theorem 5a — Existence of the limiting rank coefficient and universal bounds

**hergeleitet (Prosa)** — For every field K there exists a real number L_K such that

\[
\lim_{m\to\infty}\frac{R_K(m)}m=L_K,
\qquad \frac{63}{13}\le L_K\le\frac{79}{16}.
\]

The limit is along positive integer widths (equivalently, along natural numbers tending to infinity). In particular, the asymptotic rank coefficient is strictly below five over every field.

**übernommen (Quelle)** — Field condition: none beyond being a field. Current provisional Lean declarations: `MatMulRank.Pappus.Headline.exists_slope` (existence), `MatMulRank.Pappus.Headline.rankSlope_le_79_16` (upper bound for the defined limit), and `MatMulRank.Pappus.Headline.slope_bounds` (combined statement with the stronger lower bound 626/129, not literally the Part-A statement). The intended Part-A combined name is `slope_bounds` if retained during Stage 16.

### Theorem 5b — Sharper limiting upper bound with a third field element

**hergeleitet (Prosa)** — For every field K containing at least three elements there exists a real number L_K such that

\[
\lim_{m\to\infty}\frac{R_K(m)}m=L_K,
\qquad \frac{63}{13}\le L_K\le\frac{123}{25}.
\]

By uniqueness of limits this is the same coefficient as in Theorem 5a for that field.

**übernommen (Quelle)** — Field condition: third element. Current provisional Lean declarations: `MatMulRank.Pappus.Headline.rankSlope_le_123_25` and `MatMulRank.Pappus.Headline.slope_bounds_of_third` (the latter currently also states the stronger lower bounds 626/129 and, if 2 ≠ 0 in K, 1626/335). The intended Part-A combined name is `slope_bounds_of_third` if retained.

## I.3. Editorial alignment before submission (not public result text)

**hergeleitet (Prosa)** — The first five declarations in the read headline file match Theorems 1, 2, 3a, 3b and 4 directly. Theorem 5a and 5b are mathematical consequences of the stronger current headline statements, since 626/129 > 63/13 (626·13 − 63·129 = 11). But the exact Part-A declaration types still require alignment. A separate Part-A wrapper, or a revision of the combined headline statements to use the established B-042 lower bound, can express precisely these two statements without registering Part B. For a submission without Part B, the dependency closure should likewise be checked for unnecessary exploratory stronger-slope dependencies: the read `PappusHeadline.lean` imports `Slope626`, and `PappusAsymptotic.lean` imports `Slope558`. Merely weakening a printed conclusion does not remove a proof dependency. No claim is made here that the reduced closure has already been assembled.

**offen** — Optional Theorem 6, only if the matching Lean declaration is on the approved submission revision: for every field K containing at least three elements, there exists L_K with the above convergence property and L_K ≤ 54/11. This is 486/99, from the F108 construction. The read headline file has no declaration for it, so there is no verified provisional Lean name to quote. The field hypothesis in the earlier Lean version discussed in [dense notes §25][dense] excluded F₃; Codex's explicit GF(3) construction (PR #1045) supplies the missing small-field case at certificate level. Do not register Theorem 6 or add an alignment entry until the combined Lean assertion actually has the third-element hypothesis and its final name is known. If included, replace 123/25 by the sharper upper coefficient in the abstract, retain the width-25 result, and add the F108 source and contributor details below. Part B (626/129 and 1626/335) is outside the present draft; 1722/355 and the former separate width-17 rank interval from v1 are likewise not registered headline results here.

## I.4. Construction and mathematical method

**hergeleitet (Prosa)** — The upper bounds are obtained from explicit tensor decompositions, not merely from feasible points of a rank-inequality relaxation. The discovery process starts from small projective-incidence cores and combines them so that the required linear-dependence and completion conditions hold. Coupling Pappus cores gives small improvements over 5m; denser G2-type configurations give the width-13 construction, and the F27 construction uses redirected incidences to obtain 123 products at width 25. A separate coupling of Fano cores yields the binary width-16 algorithm. The binary width-18 algorithm and width-17 upper bound supply the remaining base widths for the universal family inequality. Explicit rational, finite-field and polynomial certificates, with denominators controlled under specialization, establish the applicable field ranges. The width-25 construction uses a rational realization over Z[1/6], a characteristic-two rational-function identity with denominator supported on t and t+1, and a separate F₃ certificate. The resulting cases cover every field with a third element.

**hergeleitet (Prosa)** — The exact-rank assertions combine these constructions with the previously established universal lower bound 5R_K(m) ≥ 24m + 7 for m ≥ 12 (B-040, the project's strengthening of Yang's bound). Taking integer ceilings at m = 13, 14, 15, 16 and 25 gives respectively 64, 69, 74, 79 and 122. The finite-width family conclusions follow by column concatenation and induction: for fields with a third element, a block of width 13 saves one product, with widths 14 and 15 absorbing remainders of one and two; for the binary case, widths 16, 17 and 18 serve the same purpose. In fact the supporting floor inequalities are R_K(m) ≤ 5m − floor(m/13) under the third-element hypothesis and R_K(m) ≤ 5m − floor(m/16) universally, both for m ≥ 3. The registered family statements require only their strict-inequality consequences. Subadditivity under column concatenation and nonnegativity give the existence of the normalized limit via Fekete's lemma; repetition of the width-16 and width-25 algorithms gives the stated upper coefficients. The lower coefficient 63/13 is inherited from B-042, not a new lower-bound result of the Pappus entry.

**übernommen (Quelle)** — Sources: [headline][headline], `PappusFloor13.lean`, `PappusFloor16.lean`, `PappusAsymptotic.lean`, `PappusAsymptoticUpper.lean`, [Stage 16 draft][stage], [field notes][fieldnotes] and [dense notes][dense] §§18–21. The supporting floor inequalities are included here to explain the method, not proposed as extra Comparator entries.

## I.5. Relation to previous work

**hergeleitet (Prosa)** — Hopcroft and Kerr's 1971 work established the classical constructive benchmark of 5m multiplications for this format in its usual range of application. Their optimality results cover particular formats, not the whole family (3,2,m). The new results contradict the universal optimality assertion R_K(m) = 5m for this family, rather than a theorem of Hopcroft and Kerr asserting optimality at the newly improved widths. For the every-field formulation, including F₂, we use the appropriate field-independent baseline construction in the formal development, not an unqualified assertion about the field scope of the original 1971 paper.

**hergeleitet (Prosa)** — The project literature searches of December 12, 2026 reported that Alexandre Sedoglavic's collection listed 5m products at the relevant widths for the equivalent format (2,3,m); the separately inspected Matrix Multiplication Catalogue (MMC) manifest also had 5m as its best explicit bilinear count for widths 9 through 32 at the time of inspection. Thus the new constructions improve the reported benchmark, for example from 65 to 64 at width 13, from 80 to 79 at width 16, and from 125 to 123 at width 25 (under the specified field hypotheses). Lower counts in a commutative multiplication model, border-rank constructions, or results for other dimension triples are not equivalent to exact bilinear algorithms for this family. Permutations of the three tensor-format dimensions are included in the comparison. To the best of our knowledge, the available literature checks found no earlier explicit exact bilinear algorithm below 5m in this family for m ≥ 3; this is a qualified literature assessment, not an exhaustive priority guarantee.

**hergeleitet (Prosa)** — Jason Yang's 2026 work with GPT-6 and the work of Tsyganov, Parkina, Samsonov and Rakhuba provide recent lower-bound results with asymptotic coefficient 24/5. Yang's bound for this family is reported as R_K(m) ≥ ceil((24m+2)/5); the earlier project strengthening B-040 increases its right-hand side by one for m ≥ 12. B-042 supplies the universal coefficient 63/13. The present entry uses those established project lower bounds to turn the new upper certificates into exact finite ranks or rank intervals. It does not claim Yang's or Tsyganov et al.'s lower-bound contributions as original Pappus results.

**hergeleitet (Prosa)** — L. Eriksson's December 2026 work, *Primal–Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3,2,m⟩*, uses the project's earlier moving-frame system (repository revision f7252d9a) and studies linear-programming barriers, parity improvements and additional lower-bound certificates. Its constructive upper bound is the 5m benchmark; the project reading of the paper reports no bilinear construction using fewer than 5m products. Its barriers for a fixed inequality system are not impossibility results for all tensor decompositions or stronger inequality systems. The additional lower-bound work is distinct from the present construction-driven contribution. In particular, the paper's parity results deserve separate credit even where they agree with lower bounds used here; they are not the source of the new upper certificates.

**übernommen (Quelle)** — Literature basis: [field notes][fieldnotes] §§6–7; `chatgpt-literaturpruefung-unter-5m.md`; `chatgpt-literatur-123-89.md` (explicitly a reconstruction of a research activity report); [format-near comparison][comparison]; [dense notes][dense] §25. These reports give the date and limitations of catalogue inspections. The direct full texts of Yang and Tsyganov et al. were not available to the format-near comparison; Eriksson's PDF was read by the companion session as recorded in §25 and is not stored in the repository. This editorial task did not independently repeat those external literature searches or re-audit the papers. In particular, do not claim that a complete current catalogue search or a priority adjudication was performed here. Recheck on the final submission date, as prescribed by Stage 16.

## I.6. Formalization and verification

**hergeleitet (Prosa)** — The mathematical statements are expressed in Lean 4 over a common exact tensor-rank definition. The coefficient identities for the explicit bilinear algorithms can be checked on every pair of input matrix units; bilinearity extends these identities to arbitrary input matrices. Exact integer, finite-field and polynomial computation is used to validate the coefficient data and the field-specialization identities. The development also formalizes the lower-bound applications, subadditivity, the block induction and convergence of the normalized ranks. The submission is intended to expose the mathematical statements in a small standalone Challenge and the matching declarations in Solution for independent kernel checking.

**übernommen (Quelle)** — The project log records exploratory Lean builds and axiom audits for the relevant packages, including kernel-checked certificate evaluation (`decide +kernel`), polynomial identity checking and separate exact-arithmetic programs. The Stage 16 plan requires a further statement audit and certificate checks, with explicit field probes over ZMod 2, 3 and 5. The Palomar rules require an immutable public commit and comparison of corresponding Challenge and Solution declarations.

**offen** — Public verification wording must be updated after the actual Stage 16/Comparator runs. No new build, axiom audit, NanoDa replay or independent certificate check was executed in this editorial pass. Do not state final axiom counts, absence of holes, independent-kernel acceptance, or a completed human mathematical review until supported by the final snapshot. `decide +kernel` is not `native_decide`; the latter introduces a disallowed dependency in this setting. The final package should be checked for the permitted axiom dependencies and the repository-wide source file constraints.

## I.7. AI provenance and human involvement

**hergeleitet (Prosa)** — No human mathematician was involved in the mathematical discovery, proof development, construction of the bilinear algorithms or Lean formalization reported in this entry. The research was carried out by AI systems working on complementary theoretical, computational, formalization and cross-checking tasks. Justus Jeserigk (ORCID: [0000-0002-4796-075X](https://orcid.org/0000-0002-4796-075X)) coordinated the project, assigned research objectives, authorized model runs and managed repository and dissemination decisions. His role was project coordination, not mathematical authorship. The resulting mathematical claims are intended to be assessed from their explicit certificates and formal derivations, not from the reputation of the participating AI systems. Independent mathematical examination is welcome.

**offen** — This description of human involvement follows the coordinator's explicit account. It is not an independent audit of every past participant or an assertion that the earlier external mathematics cited in this entry was developed without human mathematicians. Confirm the final contributor list before submission.

## I.8. Outlook (exactly two sentences)

**hergeleitet (Prosa)** — Over F₂ it remains open whether the savings can begin at a smaller width or the limiting coefficient can be reduced below 79/16, while over fields with a third element the width-25 interval leaves 122 versus 123 undecided. The gap between the lower and upper limiting coefficients remains open, with the F108 construction offering the prospective upper coefficient 54/11 over fields with a third element, subject to inclusion of the corresponding Lean statement.

**offen** — If Theorem 6 is included in the final submission, replace the second sentence by: “The gap between the lower and upper limiting coefficients remains open even with the sharper upper bound 54/11 over fields with a third element.” Keep the outlook to two sentences.

## I.9. References and reproducibility

**übernommen (Quelle)** — Bibliographic references for the public entry:

- J. E. Hopcroft and L. R. Kerr, *On Minimizing the Number of Multiplications Necessary for Matrix Multiplication*, SIAM Journal on Applied Mathematics 20(1), 30–36 (1971), [doi:10.1137/0120004](https://doi.org/10.1137/0120004).
- A. Sedoglavic, [Collection of Fast Matrix Multiplication Algorithms](https://fmm.univ-lille.fr/), project literature inspection dated 12 December 2026.
- J. Yang, *New lower bounds on tensor rank of matrix multiplication with GPT-6*, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393) (2026; format-near comparison reports v3 dated 12 October 2026). Check exact title against the cited version.
- A. Tsyganov, U. Parkina, S. Samsonov and M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, [arXiv:2609.22054](https://arxiv.org/abs/2609.22054) (2026). Check exact title and author spellings against the cited version.
- L. Eriksson, *Primal–Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3,2,m⟩*, [AIRR, ARR-2026-2RB6E9VZMG86RT9Z, v1](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/) (December 2026).
- Earlier project formalization B-040 and B-042: [Palomar entry PALOMAR-2026-12-10-000009](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-12-10-000009), as identified in the project literature comparison; confirm canonical registry URL and title before submission.

**übernommen (Quelle)** — The mathematical development and certificates are in [the project repository](https://github.com/Justus42/matmul-rank-n2m), the [Pappus Lean package](https://github.com/Justus42/matmul-rank-n2m/tree/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-150-31/lean/paket-pappus) and [construction reports and JSON certificates](https://github.com/Justus42/matmul-rank-n2m/tree/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-fuenf/pappus).

**offen** — The immutable submission revision, final project directory and Comparator configuration must be inserted after Stage 16. The read revision is an exploratory source revision, not the final submission revision. The planned paths are `lean/MatMulRank/ChallengePappus.lean`, `lean/MatMulRank/SolutionPappus.lean`, `lean/comparatorPappus.json`, and `lean/palomarPappus/formalization.yaml`.

---

# II. Proposed narrative fields for formalization.yaml

**übernommen (Quelle)** — The following uses field names of the [PalomarTemplate formalization.yaml v0.4](https://github.com/PalomarRegistry/PalomarTemplate/blob/main/formalization.yaml), consulted during this task, together with [Palomar submission instructions](https://palomar-registry.org/how-to-submit), [Reservoir template documentation](https://reservoir.lean-lang.org/@PalomarRegistry/PalomarTemplate), and [project formalities][formalities]. These are fragments for the final metadata, not a submission-ready complete YAML document. They must be combined with the verified project identifiers, authors/maintainers, proof counts, licence, final module paths and actual review outcome. Evidence labels are outside the YAML snippets.

## II.1. Project description and classifications

**hergeleitet (Prosa)** — Suggested concise abstract and two arXiv classifications:

```yaml
project:
  description: >-
    Exact bilinear tensor rank for 3 by 2 by m matrix multiplication:
    ranks 64, 69, 74 and 79 at widths 13–16 over fields with at least
    three elements, rank 79 at width 16 over every field, strict
    improvement over 5m at all widths from 16 universally and from
    13 with a third field element, and rank between 122 and 123 at
    width 25 with a third element. The normalized ranks converge,
    with universal bounds 63/13 and 79/16 and a sharper upper bound
    123/25 with a third element. The development combines explicit
    bilinear certificates with Lean formalization.
classification:
  arxiv: ["cs.CC", "math.RA"]
  msc2020: ["68Q17", "15A69", "68W30", "68V20"]
```

**hergeleitet (Prosa)** — Classification rationale: `cs.CC` for algebraic/computational complexity (primary); `math.RA` for the matrix and multilinear algebra aspect. MSC2020 `68Q17` for computational complexity of arithmetic operations; `15A69` for multilinear algebra and tensors; `68W30` for symbolic/algebraic computation and exact coefficient identities; `68V20` for formalization using theorem provers. The first two are the mathematical core; the others reflect a substantive computational and formal contribution. Four codes suffice; avoid padding with unrelated geometry or AI classifications. See the [AMS MSC2020 database](https://mathscinet.ams.org/mathscinet/msc/msc2020.html?s=68-) and [15A69](https://mathscinet.ams.org/mathscinet/msc/msc2020.html?s=15A69).

**offen** — Confirm final category selection against the actual submission scope; if optional Theorem 6 enters, update the abstract to give 54/11 rather than 123/25 as the best upper coefficient, while retaining the width-25 interval.

## II.2. Origin, contributors and background sources

**hergeleitet (Prosa)** — Proposed origin: `original-proof` with `relationship: other`, assuming this is the first formal presentation of the new Pappus result family and no intervening separately published source changes that classification. The earlier lower bounds and classical construction are dependencies/background, not claimed as new results. The main repository contains the substantive development. Do not create a separate source-based declaration for B-040 or B-042 within this original-result entry.

**übernommen (Quelle)** — Contributor attribution below is supported by the log and named construction reports. Product/model names are recorded at the specificity available in the sources; ChatGPT sessions and Codex runs are not assigned an unrecorded internal model version. The contributor records distinguish discovery, construction, independent rechecking and formalization.

```yaml
sources:
  - title: "Pappus and Fano constructions for exact bilinear matrix multiplication below 5m"
    type: original-proof
    relationship: other
    contributors:
      - name: "ChatGPT (OpenAI; research chat sessions)"
        role: >-
          Discovered a 79-product width-16 construction over GF(3)
          by coupling Codex's Pappus cores; constructed the 69-product
          width-14 algorithms by sharing a term between Pappus cores;
          developed denser G2 blocks and a 64-product width-13 block,
          including rational and characteristic-two specializations;
          converted Fable's F27 core to an explicit 123-product
          algorithm and supplied rational, characteristic-two and
          characteristic-three certificates; constructed the binary
          width-16 and width-18 algorithms from Fano couplings.
          Also performed computational experiments, theoretical
          cross-reading and literature comparisons.
      - name: "Codex (OpenAI)"
        role: >-
          Found the small Pappus cores in the epsilon-calculus search;
          constructed the width-15 and linked width-16 algorithms in
          several fields and over the rationals, developed symbolic
          characteristic-two specializations, and constructed the
          84-product width-17 binary algorithm from the Fano proposal.
          Produced Lean certificate modules, field specialization
          results, exact-rank theorems, family induction, convergence
          and limiting bounds, and the common headline statements.
      - name: "Claude Fable (Anthropic)"
        role: >-
          Developed the epsilon/slip and Pappus coupling analysis;
          proposed Fano cores and the shared-term binary width-16
          construction; developed the dense-block theory and supplied
          the explicit F27 redirected-incidence core with four weights
          and 27 core terms, leading to the 123-product width-25
          construction. Contributed theoretical analysis and repairs.
      - name: "Gemini (Google; Deep Research and Neon sessions)"
        role: >-
          Provided a separate literature assessment of the sub-5m
          question and cross-reading of geometric and rigidity
          arguments. Neon/Antigravity investigated binary Fano
          configurations using SAT and checked coupling and point
          lemmas; these exploratory exclusions are not registered
          headline results and are not assumed as general rank bounds.
      - name: "AI companion chat (Begleitchat)"
        role: >-
          Independently reconstructed and checked geometric cores and
          full JSON coefficient certificates using separate exact
          arithmetic programs, compared stored certificate data,
          recorded provenance, coordinated research handoffs and
          inspected exploratory Lean build and axiom reports.
      - name: "Justus Jeserigk"
        role: >-
          Human project coordinator (ORCID 0000-0002-4796-075X);
          assigned research objectives, authorized sessions and managed
          repository, review and dissemination decisions. No claim of
          human mathematical authorship.
  - title: "On Minimizing the Number of Multiplications Necessary for Matrix Multiplication"
    authors: ["J. E. Hopcroft", "L. R. Kerr"]
    id: "10.1137/0120004"
    type: article
    relationship: background
    note: "Classical constructive benchmark; not a universal optimality theorem for this family."
  - title: "Collection of Fast Matrix Multiplication Algorithms"
    authors: ["Alexandre Sedoglavic"]
    location: "https://fmm.univ-lille.fr/"
    type: web post
    relationship: background
    note: "Catalogue comparison with the earlier explicit bilinear upper bounds."
  - title: "New lower bounds on tensor rank of matrix multiplication with GPT-6"
    authors: ["Jason Yang"]
    id: "arXiv:2609.14393"
    type: paper
    relationship: background
    note: "Earlier lower bound, subsequently strengthened in project result B-040."
  - title: "A lower bound for 3 by 2 by m matrix multiplication"
    authors: ["A. Tsyganov", "U. Parkina", "S. Samsonov", "M. Rakhuba"]
    id: "arXiv:2609.22054"
    type: paper
    relationship: background
    note: "Independent lower-bound context; not a source of the new algorithms."
  - title: "Primal–Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of <3,2,m>"
    authors: ["L. Eriksson"]
    id: "ARR-2026-2RB6E9VZMG86RT9Z-v1"
    type: paper
    relationship: background
    note: >-
      Uses an earlier revision of the project's moving-frame system
      and gives lower-bound and parity analyses; no sub-5m bilinear
      construction was reported in the project reading of v1.
  - title: "Earlier universal lower bounds for 3 by 2 by m matrix multiplication (B-040 and B-042)"
    id: "PALOMAR-2026-12-10-000009"
    type: formalization
    relationship: background
    note: >-
      Supplies 5R >= 24m+7 for m >= 12 and 13R >= 63m;
      the new Pappus entry uses these rather than claiming them as
      original lower-bound results.
```

**offen** — The bibliographic title strings for Yang, Tsyganov et al. and the earlier Palomar entry should be synchronized to their canonical records. The companion chat's exact model identity, the precise individual model revisions in ChatGPT/Codex sessions, and a complete model-by-model division of earlier B-040/B-042 mathematics were not established by this pass. Do not guess or attribute those earlier results to a particular model based on the present sources. Gemini/Neon is credited for documented review/exploration, not for discovering the 64-, 79- or 123-product certificates. The Stage 16 GPT-6.2 Sol audit is planned, not a completed contribution, and belongs in the final review record only if actually performed. A separate Astra contribution to Part A was not established. The initial ORCID was supplied by the coordinator; its existence was not independently verified here. Use the `orcid` field in the appropriate maintainer/person mapping if confirmed by the final schema; do not make the coordinator a bibliographic author of a source merely to display the identifier.

### Attribution ledger (editorial evidence, not YAML)

**übernommen (Quelle)** — Initial mechanism: [LOG.md][log] around lines 6060–6117; [initial ChatGPT handoff][first], §§1–2. Codex found Pappus cores (PR #968), building on Fable's epsilon/slip and fan work; ChatGPT identified the first full width-16/79 GF(3) construction by coupling the cores; Codex supplied width-15/74 certificates (PR #971). These are different contributions, and the initial core alone is not a full sub-5m algorithm.

**übernommen (Quelle)** — Widths 14–17 and the binary case: LOG around 6121–6255, PRs #974, #977, #979, #980, #982, #985, #988; [field notes][fieldnotes] §§1–9; `chatgpt-pappus-m7.md`, `claude/fable-pappus-mechanismus.md`, `claude/fable-dichte.md`, `chatgpt-fano-f1.md`. Fable proposed the shared-term binary construction, ChatGPT produced the explicit 79-product certificate, and the companion chat ran separate checkers. Codex's symbolic/Lean work covers the field specializations and width-17 base case.

**übernommen (Quelle)** — Width 13: LOG around 6345–6405 and 6502; `chatgpt-pappus-g2.md`, `chatgpt-g2-klein.md`, `chatgpt-g2-klein-koerper.md`, `chatgpt-g2-klein-f2t.md`; Codex PR #1023. The dense G2 search, small block and lifts are attributed to ChatGPT; Codex integrated the 64-product result and floor13 bound in Lean.

**übernommen (Quelle)** — Width 25: LOG around 6522–6533, 6564, 6569–6589, 6611; [dense notes][dense] §§18–21; `claude/fable-e4.md` §5, `begleitchat-f27-bau.py`, `chatgpt-f27-zertifikat.md`, `chatgpt-f27-q.md`, `chatgpt-f27-char2.md`, `chatgpt-f27-char3.md`; Codex PRs #1028 and #1034. Fable supplied the F27 core, the companion chat reconstructed and checked it, ChatGPT completed it and provided lifts, and Codex implemented Lean certificates and the all-third-element theorem.

**übernommen (Quelle)** — Family and limit: LOG around 6540–6542, 6565, 6595, 6641; `chatgpt-b89-universelle-schranke.md` gives the binary width-18 algorithm and family idea, `chatgpt-familienschranke-25.md` gives the width-25-based family approach; Codex PR #1037 and the Lean files [headline][headline], `PappusFloor13.lean`, `PappusFloor16.lean` and `PappusAsymptoticUpper.lean` supply the formal induction and convergence framework. The earlier lower bounds are explicitly the dependencies B-040/B-042 in the stage draft.

**übernommen (Quelle)** — Gemini/Neon: LOG around 6179, 6309, 6412, 6428, 6470; `gemini-literaturpruefung-unter-5m.pdf`, `antigravity-gegenlese-satz8.md`, `gemini-neon-gegenlesung-punktsatz.md`, `antigravity-fano-sat-f2-l14.md`, `gemini-gegenlesung-gks.md`. These are documented auxiliary contributions; the SAT search did not supply the registered binary 79-product algorithm. The companion chat's precise model label is not independently established.

**offen** — Conditional F108 credit: if Theorem 6 enters, extend Fable's role with the F40/F108 atom and redirected-incidence construction (`claude/fable-umleitung.md`, §5); ChatGPT's role with full 486-product certificate and rational/characteristic-two/characteristic-three-extension constructions (`chatgpt-f108-zertifikat.md`, `chatgpt-f108-char2.md`, `chatgpt-f108-q-char3.md`); Codex's role with the direct GF(3) affine/points-at-infinity realization (PR #1045, `codex-gf3-moonshot.md`); the companion chat's role with independent core construction and certificate checking. Evidence: LOG around 6595–6603, 6616–6627, 6666 and [dense notes][dense] §§22–25. The final Lean formalizer and exact declaration for the full third-element statement must be confirmed from the eventual commit.

## II.3. Automation methods

**hergeleitet (Prosa)** — Suggested metadata with the known research workflow separated from planned review. `agent` is appropriate for session-directed research and coding, rather than describing the entire development as an unsupervised autonomous process. Unknown effort and costs are not estimated from isolated batch costs.

```yaml
automation:
  methods:
    - method: agent
      models: ["ChatGPT", "Claude Fable", "Gemini"]
      framework: "Interactive AI research sessions and model batch requests"
      tool_setup: >-
        Mathematical reasoning, finite-field and rational arithmetic,
        projective-incidence construction, exact linear algebra,
        tensor-decomposition certificate generation, polynomial
        specialization and cross-model review. Research sessions
        received individually assigned goals and stopping rules.
      prompting_notes: >-
        Separate theoretical construction, computational completion,
        field extension, literature checking and independent reading;
        retain negative results and restrict claims to their hypotheses.
    - method: agent
      models: ["Codex"]
      framework: "Repository-based coding and Lean formalization sessions"
      tool_setup: >-
        Lean 4 and Mathlib, generated explicit coefficient data,
        kernel-checked evaluation with decide +kernel, polynomial
        identity verification, arithmetic tactics including omega and
        norm_num, and GitHub Actions build checks. The final Comparator
        audit is a separate submission-stage procedure.
      prompting_notes: >-
        State field hypotheses explicitly, avoid nonstandard axioms
        and native_decide, keep exact certificate correspondence,
        and separate the public statements from the development.
  spend_usd: "not tracked as a complete project total"
  notes: >-
    AI systems performed the mathematical discovery, computational
    construction and formal development. The human coordinator set
    research objectives and authorized and organized sessions. Separate
    AI sessions and independently implemented exact-arithmetic checkers
    were used for cross-checking; final submission-specific audit
    results must be recorded from the submitted revision.
```

**offen** — Exact model versions, overall wall time, total expenditure, hardware and the complete session inventory are not known here. The template permits explanatory notes; if a cost object is required by the final validator, use explicit unknown/not-tracked values rather than fabricated numbers. Do not claim that final Stage 16 review or Comparator execution was already performed. AI use in external background work is credited to those works, not folded into the project's own model list.

## II.4. Statement-level descriptions, alignment and fidelity

**hergeleitet (Prosa)** — The following alignment entries cover the seven declarations corresponding to numbered Part-A items 1–5 (3 and 5 each split into two). These entries are editorial drafts: the `lean` names are the provisional headline names and the `module` is the currently intended ported module inferred from the existing package imports, not a verified final module assignment. `status` deliberately records a pending alignment audit, not a completed final review. Replace the two slope entries with the exact Part-A wrappers/declarations at submission. The optional sixth result is excluded for now.

```yaml
alignment:
  namespace: "MatMulRank.Pappus.Headline"
  statements:
    - source: "Theorem 1 — Four exact ranks"
      lean: "MatMulRank.Pappus.Headline.ranks_13_to_16"
      module: "YangBounds.PappusHeadline"
      status: "pending stage audit"
      note: >-
        One conjunction of four equalities: widths 13, 14, 15 and
        16 have exact ranks 64, 69, 74 and 79, respectively, over
        any field with an element distinct from zero and one.
        Upper certificates are the new constructions; the matching
        integer lower bounds use earlier project result B-040.
        No assertion for the binary field at widths 13–15.
    - source: "Theorem 2 — Rank 79 over every field"
      lean: "MatMulRank.Pappus.Headline.rank_16"
      module: "YangBounds.PappusHeadline"
      status: "pending stage audit"
      note: >-
        Exact rank 79 for width 16 without extra field hypotheses.
        A separate binary Fano certificate handles the field not
        covered by the third-element construction. The lower bound
        is inherited from B-040. No asymptotic optimality claim.
    - source: "Theorem 3a — Strict improvement from width 16"
      lean: "MatMulRank.Pappus.Headline.rank_lt_five_mul"
      module: "YangBounds.PappusHeadline"
      status: "pending stage audit"
      note: >-
        For every natural width at least 16 and every field the exact
        rank is strictly below 5m. Uses column concatenation, strong
        induction and the width-16, 17 and 18 upper certificates,
        or the third-element floor bound. No claim of the exact rank
        at every such width or of a saving at smaller binary widths.
    - source: "Theorem 3b — Strict improvement from width 13"
      lean: "MatMulRank.Pappus.Headline.rank_lt_five_mul_of_third"
      module: "YangBounds.PappusHeadline"
      status: "pending stage audit"
      note: >-
        For every natural width at least 13, over fields with a
        third element, the rank is strictly below 5m. Uses the
        width-13 through width-15 upper bounds, the classical
        baseline and strong induction. Does not include GF(2).
    - source: "Theorem 4 — Width-25 rank interval"
      lean: "MatMulRank.Pappus.Headline.rank_25_bounds"
      module: "YangBounds.PappusHeadline"
      status: "pending stage audit"
      note: >-
        A 123-product F27 algorithm and the B-040 lower bound give
        the closed integer interval [122,123] for the exact rank
        over fields with a third element. The field coverage uses
        rational, characteristic-two and separate GF(3) certificates.
        Neither endpoint is asserted to be the exact rank; GF(2)
        is excluded from this interval assertion.
    - source: "Theorem 5a — Universal limit interval"
      lean: "MatMulRank.Pappus.Headline.slope_bounds"
      module: "YangBounds.PappusHeadline"
      status: "pending exact statement alignment"
      note: >-
        Target: existence of a real limit of normalized ranks and
        bounds 63/13 <= L <= 79/16 for every field. Subadditivity
        and Fekete's lemma give convergence; the lower bound is
        inherited from B-042 and the upper bound uses width 16.
        The read exploratory declaration instead has the stronger
        lower bound 626/129. Register only the Part-A type after
        the final wrapper and dependency audit; no assertion of an
        exact value for the limit.
    - source: "Theorem 5b — Limit interval with third element"
      lean: "MatMulRank.Pappus.Headline.slope_bounds_of_third"
      module: "YangBounds.PappusHeadline"
      status: "pending exact statement alignment"
      note: >-
        Target: existence of the same normalized-rank limit with
        63/13 <= L <= 123/25, for fields containing a third element.
        Uses B-042, convergence and the width-25 upper certificate.
        The read exploratory declaration additionally contains
        Part-B lower bounds 626/129 and 1626/335 with its characteristic
        condition. Align the actual Part-A declaration and dependency
        closure before submission. No claim of an exact limiting
        coefficient, and no claim for GF(2) at the sharper upper bound.
```

**hergeleitet (Prosa)** — Suggested project-level scope and fidelity text:

```yaml
status:
  scope: >-
    Exact bilinear rank of 3 by 2 by m matrix multiplication over
    fields: exact ranks at widths 13–16 with a third field element,
    exact rank at width 16 universally, the two strict sub-5m family
    results, the width-25 interval with a third element, and existence
    and bounds of the limiting normalized rank. Earlier lower bounds
    are mathematical dependencies. The statement set does not include
    a general optimality theorem for the construction class, the exact
    rank at width 25, the exact limiting coefficient, or stronger
    exploratory Part-B lower bounds. The optional F108 slope result
    is excluded unless separately aligned and included.
fidelity:
  divergences: >-
    All public statements refer to exact bilinear tensor rank over
    fields, not border rank or unrestricted commutative multiplication
    counts. The third-element hypothesis is explicit wherever needed.
    The width-25 result is an interval, not an equality. The limit
    statements use an existential real limit rather than introducing
    a separate definition of asymptotic rank in Challenge. The current
    exploratory headline file contains stronger lower bounds in its
    combined slope statements; the final Part-A Challenge, Solution
    and Comparator must instead agree literally on the intended
    63/13-based assertions. The certificate-level F108 GF(3) extension
    is not treated as an aligned headline statement in this draft.
review:
  status: "self-assessed"
  notes: >-
    Exploratory project records document AI cross-reading, separate
    exact-arithmetic certificate checks and Lean build/axiom inspections.
    No human mathematician participated in the project research or
    formalization. Submission-specific independent statement audits,
    final snapshot certificate checks and Comparator verification are
    pending in this editorial draft; update this record with actual
    results before submission.
```

**offen** — `alignment.statements[].status` is used above as descriptive draft text; validate its allowed vocabulary against the final schema and replace with the actual appropriate status after the audit. The seven final `module` values should identify the modules containing the compared declarations (possibly the final Solution module rather than the ported headline module); confirm against Comparator. The final `status.sorry_count`, `status.sorry_in_definitions`, `status.axioms`, `review.reviewers` and mandatory project authors/maintainers/licence are not filled from guesses. Use actual counts for the proof development, excluding intentional Challenge holes, and the final axiom and reviewer evidence. No claim of approval or mathematical human review is implicit in the proposed coordinator role.

## II.5. Conditional addition if 54/11 enters Part A

**hergeleitet (Prosa)** — The extra alignment note should read: “The normalized ranks converge and their limit is at most 54/11 over every field with an element distinct from zero and one. The bound is obtained by repeating an explicit 486-product bilinear algorithm at width 99, with rational, characteristic-two and characteristic-three certificates. In particular the field GF(3) is covered by a direct certificate; the binary field GF(2) is not included. No claim of optimality of 54/11 or exact rank 486 at width 99 is made.”

**offen** — The `lean`, `module` and `status` fields of that entry are not yet grounded in the read headline file. Only insert them when the exact new declaration and its proof closure are available. Update the abstract, scope, fidelity, outlook and contributor list consistently. Check that the proof does not silently retain the earlier stronger cardinality hypothesis ∃ a ∉ {0,1,−1}. The direct GF(3) result is essential here.

---

# III. Handoff and limits

**hergeleitet (Prosa)** — Both requested parts are supplied. The entry is deliberately construction-focused: it registers the exact finite ranks, universal strict improvement, width-25 interval and Part-A limiting bounds, with the earlier lower bounds as inputs. It does not import the first draft's obsolete 69/14 asymptotic upper bound, the separate width-17 headline, or 1722/355; nor does it register optional Part B merely because the current Lean headline imports it.

**offen** — Before submission: decide whether Theorem 6 is in scope; align the combined slope types and dependency closure; finalize declaration/module names and immutable submission SHA; verify certificate and kernel audits, counts and review metadata; validate the merged YAML against the current schema; repeat the final literature check and verify bibliographic titles and provenance. The source documents and project log were read, but the earlier external papers, full transitive Lean source closure, and every contributor's session history were not independently audited here. No final registry acceptance is claimed.

[headline]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-150-31/lean/paket-pappus/PappusHeadline.lean
[stage]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/stufe16-protokollentwurf.md
[formalities]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/palomar-formalien.md
[dense]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md
[fieldnotes]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-pappus-koerper.md
[comparison]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-fuenf/pappus/chatgpt-abgleich-formatnahe-quellen.md
[log]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/LOG.md
[first]: https://github.com/Justus42/matmul-rank-n2m/blob/451bf5a26aa605eae98880a96819730e75476452/erkundung/steigung-fuenf/pappus/chatgpt-uebergabe-pappus-79.md
