Teil I des Eintragstexts, Fassung 4 (17.12.2026), aus erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md (Pull Request 1527), unverändert.

# I. Registry entry

## Title

Lower bounds for the tensor rank of rectangular matrix multiplication over every field, exceeding the general bounds of Yang and Stapleton by one, and R(⟨4,2,5⟩) = 32 when 2 ≠ 0

## Abstract

For a field K, let R_K(⟨n,p,m⟩) denote the tensor rank of multiplying an n × p matrix by a p × m matrix over K, that is, the least number of products in a bilinear algorithm. We prove five statements in Lean 4 with Mathlib: three lower bounds over every field (statements 1, 2 and 4), one statement that combines statements 1 and 2 in a single formula (statement 3), and one exact value over every field in which 2 ≠ 0 (statement 5).

Statement 1: R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 whenever 4 ≤ n ≤ m. This exceeds the general bound of Yang (2026) by one. Statement 2: R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 whenever 4 ≤ n ≤ m and p ≥ 3. This exceeds by one the bound (n+p)m + n − 2 stated by Stapleton (2026, Theorem B); on this range, it also re-proves Stapleton's bound with a machine-checked proof. Statement 4: R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 5, which exceeds by one the bound 6m + 1 stated by Stapleton (Theorem A). Combined with known bounds for 1 ≤ m ≤ 4 (Section I.4), some of which have not yet been refereed and none of which is part of our formalization, this gives R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 1.

Statement 5: R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0. The lower bound is statement 1 at (n,m) = (4,5); the upper bound comes from a decomposition found by AlphaEvolve. Since R_K(⟨4,2,4⟩) = 26 over every field (registered earlier as PALOMAR-2026-11-26-000064), the bound in statement 1 is attained at (4,4), and at (4,5) whenever 2 ≠ 0; hence its additive constant cannot be raised uniformly on the range 4 ≤ n ≤ m.

To our knowledge, statements 1, 2 and 4 are new as general bounds over every field throughout their ranges; this rests on a literature check of 17 December 2026, with the limitations stated in Section I.4. Statement 2 is not new for every individual format: on parts of its range, including all p > n, equal or stronger bounds are known (Section I.4).

The research and the formalization for this entry were carried out by AI systems; the work was coordinated by Justus Jeserigk. According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.

## I.1. Setting

For a field K, R_K(⟨n,p,m⟩) is the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t. Here A is an n × p matrix, B is a p × m matrix, α_t and β_t are K-linear forms, and the C_t are fixed n × m matrices. Each product multiplies one linear form in A by one linear form in B. Linear operations are not counted. Border rank, symmetric rank and non-bilinear algorithms are not used.

In Lean the rank is `MatMulRank.tensorRank K n p m`, the infimum of the lengths of bilinear algorithms over `[Field K]`. The definition block is identical to the one of the earlier entries of this repository (checked in every CI build). Beyond `[Field K]`, the only restriction on K is the explicit hypothesis `(2 : K) ≠ 0` in statement 5.

Tensor rank is invariant under permuting the three dimensions of the format, and R_K ≥ R_L for every field extension L of K. The registered statements use the orientation given. Comparisons with other orientations or with larger fields use these standard facts, which are not registered here.

## I.2. The registered statements

The five theorems are stated in `lean/MatMulRank/ChallengePlusOne.lean` and proved in `lean/MatMulRank/SolutionPlusOne.lean`.

1. `MatMulRank.yang_plus_one_all`: for every field and all 4 ≤ n ≤ m, (n+2)m + n − 2 ≤ R_K(⟨n,2,m⟩).
2. `MatMulRank.stapleton_plus_one_all`: for every field, all 4 ≤ n ≤ m and p ≥ 3, (n+p)m + n − 1 ≤ R_K(⟨n,p,m⟩).
3. `MatMulRank.plus_one_bundle`: for every field, all 4 ≤ n ≤ m and p ≥ 2, (n+p)m + n − 2 + [p ≥ 3] ≤ R_K(⟨n,p,m⟩), where [p ≥ 3] is 1 if p ≥ 3 and 0 otherwise. This is statements 1 and 2 in one formula.
4. `MatMulRank.three_three_plus_one_ge_five`: for every field and every m ≥ 5, 6m + 2 ≤ R_K(⟨3,3,m⟩).
5. `MatMulRank.rank_four_two_five_eq_32`: if 2 ≠ 0 in K, R_K(⟨4,2,5⟩) = 32. The lower bound 32 holds over every field by statement 1; statement 5 asserts nothing about characteristic 2.

Natural-number subtraction does not truncate in statements 1 to 3, because n ≥ 4. In statements 2 and 3, p is not bounded above; for p > n the value in the orientation as written is weaker than known bounds (Section I.4). A one-line overview per theorem, with its range, a link to its proof and the lemma that carries it, is in `lean/palomarPlusOne/OVERVIEW.md`.

## I.3. Methods

Only the five statements above are registered and compared. This section summarizes the project's account of the imported proofs; Lean checks the proofs, not this summary. The lemmas named in `lean/palomarPlusOne/OVERVIEW.md` are kernel-checked in the build but not registered. All three lower bounds start from a decomposition of the assumed length and derive a contradiction; no finite-field enumeration is used.

- **Statement 1.** For n ≥ 5 and for n = 4, m ≥ 6, the proof follows Yang's normal form for ⟨n,2,m⟩ (arXiv:2609.14393). After dropping the products with zero left form, it passes to a generic point, that is, a generic change of bases over a field of rational functions over K. There the decomposition defines a pair of subspaces whose dimensions are governed by Yang's inequalities. To exclude length (n+2)m + n − 3, we add a finer accounting: a "star rank" over the first input row, a common kernel of the remaining rows, and a chain of three subspaces. The Lean proof has four cases:
  - n ≥ 5, including the square case n = m;
  - n = 4 and m ≥ 6;
  - (n,m) = (4,5): R_K(⟨4,2,5⟩) ≥ 32, by a separate chain that works in part over the algebraic closure of K;
  - (n,m) = (4,4): R_K(⟨4,2,4⟩) = 26 from our earlier entry PALOMAR-2026-11-26-000064; the proof uses the lower half of this equality.
- **Statement 2.** The same frame, extended to inner dimension p and with its own generic point, gives three estimates:
  - a multiplication budget for products of subspaces;
  - a bound in the dual space;
  - an inclusion obtained from all p − 1 inner slices at once.
  
  Together they re-derive Stapleton's main inequality. One more product is gained from two further estimates: a residual budget on a Segre slice and a barrier that rules out two common kernels. Apart from the formats ⟨4,3,m⟩ (m ≥ 4), which use the same estimates with a pencil normal form, the final case analysis is arithmetic.
- **Statement 4.** The proof passes to a generic point over a field of rational functions over K and studies a chain of subspaces built from the decomposition, with a closure operation that raises the degree by one. A dimension count over this chain excludes most numerical profiles. The remaining profiles are excluded by two lemmas: one produces a subspace defined over K, and the other bounds the rank of the projected rows. For m = 5 and m = 6 two further steps are needed:
  - an analysis of equality in the closure, which leaves a last layer of dimension at most one;
  - a common polynomial representation of the projected rows, which bounds a quotient by m + 2.
- **Statement 5.** The upper bound uses the decomposition of ⟨2,4,5⟩ with 32 products found by AlphaEvolve (Novikov et al., arXiv:2506.13131; data from github.com/google-deepmind/alphaevolve_results, Apache-2.0 / CC-BY-4.0). Its coefficients lie in ℤ[1/2]. In Lean it is rewritten for ⟨4,2,5⟩ by permuting the dimensions and given as integer tables whose 32 products yield 8 times the multiplication tensor. This identity over ℤ is checked by kernel computation (`decide +kernel`); over a field with 2 ≠ 0 one divides by 8. A separate program checks the project's exact-fraction transcription of the AlphaEvolve data and the Lean tables and confirms that both describe the same 32 products (Section I.5). The lower bound 32 is statement 1 at n = 4, m = 5; in Lean both statements use the same lemma `YangBounds.C425.n425_rank_ge_final`.

## I.4. Relation to previous work

A literature check of 17 December 2026 (recorded in the repository in `lit/WACHE.md`) found no prior result that proves statement 1, 2 or 4 on its whole range over every field. The check has limits. It did not read Bläser's original papers; their formulas and field ranges are cited at second hand. It read Stapleton's work and Wu and Peng's work in the versions on interplane.io, GitHub and hexagonmath.org, because Zenodo refused access. It cannot exclude results outside the sources it examined. All comparisons below are subject to these limits. The closest prior results we found that cover a whole range are each one weaker. Comparisons in another orientation use permutation invariance (Section I.1).

- **⟨n,2,m⟩.** Yang (arXiv:2609.14393v3, Theorem 2) proves (n+2)m + n − 3 for m ≥ n ≥ 4 over arbitrary fields. Statement 1 adds one. Apart from our own earlier exact value R(⟨4,2,4⟩) = 26, we found in the sources examined no bound that equals or exceeds statement 1 at any format of its range, over any field; in particular, no earlier lower bound of 32 for ⟨4,2,5⟩.
- **⟨n,p,m⟩, p ≥ 3.** Stapleton (Paper 68, Zenodo 24732045, 2026, Theorem B) states (n+p)m + n − 2 over every field for n ≥ 4, p ≥ 3 and n − 1 ≤ (p − 1)m, a range that contains the range 4 ≤ n ≤ m, p ≥ 3 of statement 2. Statement 2 adds one on its range. It is not new at every format of its range. Bounds that equal or exceed it are known:
  - over every field, for p > n: Stapleton's Theorem B in another orientation. For n < p ≤ m, applied to ⟨p,n,m⟩, it gives (n+p)m + p − 2, which exceeds statement 2 by p − n − 1 ≥ 0. For p > m, applied to ⟨m,n,p⟩, it gives (n+m)p + m − 2, which exceeds statement 2 by n(p − m) + m − n − 1 ≥ 3. For p > m, Bläser's rectangular bound kl + lm + k − l + m − 3 for ⟨k,l,m⟩ with 2 ≤ k ≤ m (Comput. Complexity 8, 1999), with (k,l,m) = (n,p,m), also exceeds statement 2, by (n − 1)(p − m) − 2. Sources differ on whether Bläser states this bound over every field or over algebraically closed fields; a lower bound proved over every algebraically closed field holds over every field, because R_K ≥ R_L for the algebraic closure L of K. So statement 2 can be new only in the orientation 3 ≤ p ≤ n ≤ m;
  - over every field: Peng and Wu (manuscript of 9 December 2026, github.com/zxcipo753/all-field-matmul-lower-bounds, Theorem 1.1) at ⟨4,3,4⟩ (32 > 31) and ⟨4,4,4⟩ (37 > 35);
  - over every field: Bläser's 5/2 n² − 3n (FOCS 1999) for square formats from n = 8 on, and, by monotonicity or substitution, for formats near the diagonal whose smallest dimension is at least 8, for example ⟨10,10,11⟩ (230 > 229; our own computation, recorded in `lit/WACHE.md`);
  - in characteristic 0: Landsberg (SIAM J. Comput. 2014, Theorem 1.1), whose case with parameter 1 gives R(⟨n,n,m⟩) ≥ 3/2·nm + n² − 3n over ℂ; for the formats with dimensions m, n, n and 8 ≤ m ≤ n this exceeds statement 2 in its strongest orientation, n² + mn + n − 1;
  - over GF(2): Tomar (hexagon:2611.00372) with R(⟨3,4,4⟩) ≥ 31 and R(⟨4,4,4⟩) ≥ 35, equal to statement 2 at ⟨4,3,4⟩ and ⟨4,4,4⟩; Wu and Peng (Zenodo 24836644) with R(⟨3,4,4⟩) ≥ 32 and R(⟨4,4,4⟩) ≥ 39, and a lower bound of 43 at ⟨4,4,5⟩, equal to statement 2.
  
  Outside these cases we found in the sources examined no bound that equals or exceeds statement 2.
- **⟨3,3,m⟩.** Over every field, the general bounds for ⟨3,3,m⟩ that we found are Bläser's 2mn + 2n − m − 2 for ⟨n,m,n⟩ with m ≥ n ≥ 3 (J. Complexity 19, 2003), which gives 5m + 4 for ⟨3,m,3⟩, and the bound 6m + 1 for m ≥ 1 stated by Stapleton (Theorem A). We found in the sources examined no bound that equals or exceeds statement 4 for any m ≥ 5, over any field, including GF(2). For 1 ≤ m ≤ 4, known bounds (including manuscripts and repositories that have not been refereed) give at least 6m + 2 over every field; they are not part of our formalization:
  - m = 1: R(⟨3,3,1⟩) = 9 (the rank of matrix–vector multiplication);
  - m = 2: R(⟨3,3,2⟩) ≥ 14 (Bläser 1999, rectangular bound);
  - m = 3: R(⟨3,3,3⟩) ≥ 21 (Ivanov 2026, github.com/AIV5/mmrank21);
  - m = 4: R(⟨3,3,4⟩) ≥ 26 (Peng and Wu, Theorem 1.1).
  
  Together with statement 4 this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1; for 1 ≤ m ≤ 4 this rests on the external results above. Over GF(2) stronger values are known for small m: R(⟨3,3,3⟩) = 23 (Tomar, arXiv:2610.11823) and R(⟨3,3,4⟩) ≥ 28 (Sun, github.com/Lotus-in-Igne/rank334-f2, 3 December 2026).
- **⟨4,2,5⟩.** The rank 32 over fields with 2 ≠ 0 combines AlphaEvolve's decomposition (2025) with statement 1; the new part is the lower bound 32. In characteristic 2, statement 1 gives R_K(⟨4,2,5⟩) ≥ 32, and the algorithms of Hopcroft and Kerr (1971), not formalized here, give at most 33 over every field. We know of no decomposition with 32 products in characteristic 2.

## I.5. Formalization and verification

The five statements are stated in `lean/MatMulRank/ChallengePlusOne.lean` (128 lines, imports only Mathlib, defines `BilinearAlgorithm` and `tensorRank` itself) and proved in `lean/MatMulRank/SolutionPlusOne.lean`. Toolchain: Lean 4 `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The results below are recorded in the repository's GitHub Actions runs and checking reports; the statement and proof files alone do not establish them.

- **Port.** The proof uses 62 Lean files ported unchanged from the project's exploration package, earlier modules of the repository and the bridge theorem of an earlier entry (`MatMulRank/Solution.lean`). Every ported file is compared with its source by SHA-256 in CI. In the 62 ported files, no `sorry`, no `native_decide` and no `axiom` declaration occur outside comments, and `decide +kernel` occurs once, in the integer check of the rank-32 decomposition. The statement file has its five `sorry` by design; outside the statement files, CI finds no `sorry` in the project.
- **Axioms.** `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound` for each of the five theorems.
- **Comparator.** The Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa. A control run with `Classical.choice` removed from the permitted axioms is rejected, as intended.
- **Independent replay.** `leanchecker`, the kernel replay tool shipped with the Lean toolchain, replays all 260 modules of the Lean project, with `--fresh` on the solution module.
- **Characteristic probe.** Statements 1 to 4 are instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`, statement 5 over `ZMod 3` and `ZMod 5`, where 2 ≠ 0. Over `ZMod 2` its hypothesis fails.
- **Final run.** On commit `db7b16e61a20d8bff30e0326b8e5f6449e40ab77` of branch `stufe17`: Lean build (run 50034335121), Comparator (run 50034335022), second run (run 50034340540) and second run of an earlier entry (run 50034420770), all successful. Details: `lean/prosa/s17_06_schlusslauf.md`. After that commit only the metadata, the overview and prose reports changed, no `.lean` file, workflow or Comparator configuration; the runs after these changes are recorded in the same report.
- **Statement check.** Two AI readers compared each Lean statement with its intended meaning, independently and without the project history: a fresh Claude Code session in a reviewer role (Claude Opus 5.5, the same model as the authoring sessions) and GPT 6.2 Sol (OpenAI). Both confirmed all five statements. This check covers the statements, not the proofs, which rest on the Lean kernel.
- **Second checking program.** For the rank-32 decomposition behind statement 5, a Python program with exact rational arithmetic, written by a fresh Claude Code session (Claude Opus 5.5) without access to the generators or earlier checkers, checked the project's exact-fraction transcription of the AlphaEvolve data (all 1600 Brent equations hold) and read the Lean tables as data (all 1600 monomial equations hold). The 32 Lean products are the 32 products of the data file after permuting the dimensions and scaling each factor by a power of 2.
- **Red-team readings.** Three AI readers, Gemini 4 Neon (Google, in Antigravity), Claude Fable (Anthropic) and GPT 6.3 Astra (OpenAI), read the statement and proof files, the metadata, the overview and this text independently, as critical referees and without the project history. All three found that the five Lean statements say what the list in Section I.2 says and that none is empty or trivially true. Their findings on the text and the metadata are answered one by one in `erkundung/stufe17/redteam/antworten.md`; the corrections are in this version.

## I.6. AI provenance and human involvement

The mathematical arguments and all Lean proofs of this entry were produced by AI systems: Claude (Opus 5.5 in Claude Code; Fable in the Claude app), GPT 6.3 Astra (OpenAI, in Codex), OpenAI ChatGPT (dot assistant; exact model version not verified) and Gemini 4 Neon (in Antigravity). A Claude companion session (Claude Opus 5.5, in the Claude app) drafted this text and coordinated the stage-17 tasks. Statement checks were done by a fresh Claude Code session and by GPT 6.2 Sol, red-team readings by Gemini 4 Neon, Claude Fable and GPT 6.3 Astra (Section I.5). Justus Jeserigk (a physician, not a mathematician) coordinated the work and made the decisions about scope and submission. According to the project's records, no human wrote or checked the mathematical arguments of this entry or its Lean proofs; this does not concern the external results and libraries cited here. By statement:
- Statement 1: proof drafts by OpenAI ChatGPT (dot assistant; exact model version not verified) for n ≥ 5, for n = 4 with m ≥ 6 and for ⟨4,2,5⟩ ≥ 32. For one step of the last, the dot assistant proposed a minors argument, which Claude Code (Opus 5.5) repaired. The case ⟨4,2,4⟩ is our earlier entry PALOMAR-2026-11-26-000064.
- Statement 2: proof draft by OpenAI ChatGPT (dot assistant; exact model version not verified).
- Statement 3: combination of statements 1 and 2 in Lean.
- Statement 4: proof draft by Claude Fable for m ≥ 7, cross-read by Gemini 4 Neon; GPT 6.3 Astra (in Codex) for m = 5 and m = 6.
- Statement 5: the decomposition found by AlphaEvolve (see Section I.3), together with statement 1.

All Lean proofs were written by Claude Code (Opus 5.5).

## I.7. Open questions

- Is (n+p)m + n − 1 attained, over some field, for some format with 4 ≤ n ≤ m and 3 ≤ p ≤ n? For p > n it is not attained, because statement 2 in another orientation gives a larger bound.
- What is R_K(⟨3,3,m⟩) for m ≥ 5? Statement 4 gives the lower bound 6m + 2.
- Does the method give 6m + 3 for ⟨3,3,m⟩ when m is large?
- For fields K of characteristic 2, is R_K(⟨4,2,5⟩) equal to 32 or to 33?

## I.8. References

- J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6, arXiv:2609.14393 (v3, 12 Oct 2026).
- M. Drake Stapleton, Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds: R_K(⟨3,3,m⟩) ≥ 6m + 1 and R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2 (Paper 68), Zenodo 24732045, 2026; read in the version on interplane.io.
- M. Bläser, Lower bounds for the multiplicative complexity of matrix multiplication, Comput. Complexity 8 (1999); A 5/2n²-lower bound for the rank of n×n-matrix multiplication over arbitrary fields, FOCS 1999; On the complexity of the multiplication of matrices of small formats, J. Complexity 19 (2003).
- J. M. Landsberg, New lower bounds for the rank of matrix multiplication, SIAM J. Comput. 43 (2014).
- Q. Peng and P. Wu, All-field lower bounds for three small matrix multiplication tensors, manuscript, 9 Dec 2026, github.com/zxcipo753/all-field-matmul-lower-bounds.
- P. Wu and Q. Peng, Lower bounds of 32 and 39 for binary matrix multiplication, Zenodo 24836644, 2026; read in the versions on GitHub and hexagonmath.org.
- A. Ivanov, mmrank21 (Lean proof of R(⟨3,3,3⟩) ≥ 21), github.com/AIV5/mmrank21, 2026.
- T. S. Tomar, The rank of 3x3 matrix multiplication over F2 is 23, arXiv:2610.11823 (2026).
- T. S. Tomar, The rank of 4 × 4 matrix multiplication over F2 is at least 35, hexagon:2611.00372 (v2, 2026).
- W. Sun, A lower bound of 28 for binary 3×3 by 3×4 matrix multiplication, github.com/Lotus-in-Igne/rank334-f2, 3 Dec 2026.
- A. Novikov et al., AlphaEvolve: A coding agent for scientific and algorithmic discovery, arXiv:2506.13131 (2025).
- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20 (1971).
- J. Jeserigk (AI-assisted), The tensor rank of 4×2×4 matrix multiplication is 26 over every field, PALOMAR-2026-11-26-000064.

---
