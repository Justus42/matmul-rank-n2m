Außerhalb der Stufen, ungeprüft, kein Status.

# Eintragstext für Palomar: R(⟨3,2,9⟩) = 45 über jedem Körper (Fassung 4)

Fassung 1 (Rohfassung): Begleitchat, 21.12.2026, 03:15, `erkundung/stufe18/eintragstext-a9.md` (bleibt unverändert). Vorlage ist der Eintragstext der Stufe 17 (`erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`). Teil I ist der englische Eintrag, Teil II enthält Hinweise für die Bearbeitung.

Fassung 2: Auftrag S18-06, 21.12.2026, `erkundung/stufe18/eintragstext-a9-fassung2.md` (bleibt unverändert). Belege und Begründungen stehen im Bericht `lean/prosa/s18_06_schlusslauf.md` auf `stufe18`.

Fassung 3: Auftrag S18-08, 21.12.2026. Teil I enthält die Korrekturen nach der Red-Team-Runde (S18-07). Jede Änderung ist in `erkundung/stufe18/redteam/antworten.md` begründet; die Liste steht in Teil II unter „Fassung 3“.

Fassung 4: Auftrag S18-11, 22.12.2026, nach Palomars automatischer Durchsicht der Einreichung bei `6f2dd9929d565bb002b6d7248a71e795a0ed6cbe`. Fassung 3 (`erkundung/stufe18/eintragstext-a9-fassung3.md`) bleibt unverändert. Geändert sind in Teil I nur die Herkunft der oberen Schranke im Abstract, in I.3 und in I.6; Grund und Liste in Teil II unter „Fassung 4“.

---

# I. Registry entry

## Title

The tensor rank of 3×2 by 2×9 matrix multiplication is 45 over every field

## Abstract

For a field K, let R_K(⟨n,p,m⟩) denote the tensor rank of multiplying an n × p matrix by a p × m matrix over K, that is, the least number of products in a bilinear algorithm for this multiplication. This entry registers a Lean 4 proof, using Mathlib, that R_K(⟨3,2,9⟩) = 45 for every field K, with no condition on the characteristic.

The upper bound 45 follows Hopcroft and Kerr (1971); its tables are partly verbatim from Lacelle (arXiv:2606.13408v3), partly found in this repository (Section I.3). The contribution is the lower bound 45. The strongest lower bound we found in the literature for this format is 44, from Yang's general bound R_K(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉ over every field (arXiv:2609.14393). Hopcroft and Kerr conjectured that their construction is optimal, which predicts the value 45 at m = 9; we found no earlier proof of this value. The conjecture fails for every m ≥ 16 (Section I.7). These findings rest on literature checks of 20 and 21 December 2026, subject to the limitations stated in Section I.4.

The research and the formalization for this entry were carried out by AI systems; the work was coordinated by Justus Jeserigk. According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.

## I.1. Setting

For a field K, R_K(⟨n,p,m⟩) is the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t. Here A is an n × p matrix, B is a p × m matrix, α_t and β_t are K-linear forms, and the C_t are fixed n × m matrices. Only the products α_t(A) β_t(B) are counted; linear operations, including multiplication by fixed scalars, are free. The statement says nothing about border rank, symmetric rank or non-bilinear (for example commutative) algorithms.

In Lean the rank is `MatMulRank.tensorRank K n p m`, the infimum of the lengths of bilinear algorithms over `[Field K]`. In the registered statement, 2 is the inner dimension: a 3 × 2 matrix is multiplied by a 2 × 9 matrix. The definition block of the statement file is identical to the one in `MatMulRank/Definitions.lean`, which the Solution imports (compared in every CI build); the earlier entries of this repository use the same definitions. There is no restriction on K beyond `[Field K]`.

By the standard symmetry of tensor rank under permutations of the format, which is not formalized in this entry, the same value holds for ⟨2,3,9⟩, ⟨9,2,3⟩ and the other orientations. Only ⟨3,2,9⟩ is registered.

## I.2. The registered statement

The theorem is stated in `lean/MatMulRank/ChallengeRankNine.lean` and proved in `lean/MatMulRank/SolutionRankNine.lean`.

- `MatMulRank.rank_three_two_nine_eq_45_all`: for every field K, R_K(⟨3,2,9⟩) = 45.

An overview of the statement, with links to the proof and to the lemmas that carry it, is in `lean/palomarRankNine/OVERVIEW.md`.

## I.3. Methods

Only the statement above is registered and compared. This section summarizes the project's account of the imported proofs; Lean checks the proofs, not this summary. No self-contained, reviewed prose proof accompanies this entry: the prose drafts in the repository are working notes without review status, and the outline below is an orientation, not a proof. The lemmas named in `lean/palomarRankNine/OVERVIEW.md` are kernel-checked in the build but not registered. The lower bound assumes an algorithm with fewer than 45 products and derives a contradiction. The proof is uniform in K; it enumerates neither fields nor algorithms over finite fields.

- **Upper bound.** A 30-product algorithm for ⟨3,2,6⟩ and a 15-product algorithm for ⟨3,2,3⟩ (the first 15 products of the same data, restricted to three columns), placed on disjoint column blocks. The 30 products follow the construction of Hopcroft and Kerr, in two blocks of 15 products for three columns each. In each block, the three diagonal methods (two products each; 12 of the 30 products) are taken verbatim from Lacelle's reproduction of that construction (arXiv:2606.13408v3, Section 7.1(i)). The three products for each pair of rows (Lemma 2 of Hopcroft and Kerr; 18 of the 30 products) were found in this repository by an exhaustive search over linear forms with coefficients −1, 0, 1; the completion matrix was chosen in this repository, and the output coefficients were solved exactly over ℚ. All coefficients lie in {−1, 0, 1}. Lean checks the identities of both blocks over ℤ by kernel computation (`decide +kernel`), maps them into K and joins the blocks. A separate program checks the combined identity over ℤ (Section I.5).
- **Lower bound, 2 ≠ 0** (`YangBounds.rank_3_2_9`). The proof passes to the field of rational functions K(t), which is infinite and over which an algorithm over K stays an algorithm of the same length, and drops the products with zero left form. Yang's bound, which is formalized in this repository (`YangN3.yang_theorem_one_proof` in `lean/YangBounds/YangN3.lean`) and not assumed, leaves at least 44 products, so a shorter algorithm leaves exactly 44. Such an algorithm is brought into Yang's scaled normal form with the fibre property and then into a moving frame, a generic change of bases over a further field of rational functions. There the decomposition defines a chain of subspaces whose dimensions are described by seven integer parameters. A kernel inequality along a generic direction, dimension identities and two defect estimates leave two parameter profiles, both with vanishing defect d = 0. For d = 0 a quadratic bound (in the moving frame all second-order Brent errors vanish) excludes both. The hypothesis 2 ≠ 0 enters through second derivatives; in Lean it is used in the budget of the moving frame, in the kernel inequality and in the quadratic bound. For fields with 2 ≠ 0 the lower bound does not use the rigidity argument below.
- **Lower bound without 2 ≠ 0, and characteristic 2.** The same reduction is carried out for every field, without the hypothesis 2 ≠ 0. A second Hasse derivative takes the place of the second ordinary derivative; for d = 0 it still forces one of the parameters to vanish, which excludes the second profile. One profile remains, called case A. If case A does not occur over K(t), the lower bound 45 holds over K, for every field K (`YangBounds.rank_3_2_9_of_noCaseA`). Over fields of characteristic 2, case A is excluded by a rigidity argument (`YangBounds.noCaseA_charTwo`), formalized in fifteen Lean packages, the last of which also contains the combination of the two cases. The five items below group them:
  - frame dimensions, a diagonal witness and ten distinguished normals, of which at most four pass through any point and on which cubic forms are determined by their values;
  - a 17-dimensional row model with two operators T and N, split into blocks, and an exact dimension budget, which leaves a defect space D of dimension one;
  - global rank statements: T has exactly one singular block, at the intersection of exactly two exceptional lines, and a deformation argument fixes the orbit of a generator of D;
  - the geometry of the two exceptional lines, which gives three outer blocks and at least five defective lines (the lines of the frame correspond to the ten distinguished normals);
  - three coordinate cubics attached to the outer blocks. If their linear parts are dependent, a quadric through eight normals gives a contradiction. If they are independent, an elementary univariate elimination shows that the cubics have at most three common zeros on the torus, fewer than the at least five distinct normals of the defective lines.
- **Combination.** `YangBounds.rank_3_2_9_all` distinguishes (2 : K) = 0 from (2 : K) ≠ 0 inside the proof; together with the upper bound this gives the registered equality.

## I.4. Relation to previous work

A literature check of 20 December 2026, recorded in the repository in `lit/WACHE.md` with its sources, search terms, databases and registry queries, found no prior result that proves R_K(⟨3,2,9⟩) ≥ 45, over every field or over any particular field; it was repeated on 21 December 2026 for new versions, papers, registry entries and commits since then, without a new finding (`erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md`). The check has limits: Bläser's papers (1999, 2001, 2003) and Hopcroft–Kerr 1971 were read only as publisher abstracts (the 1969 technical report of Hopcroft and Kerr in the original scan, at the relevant pages); the formulas of JáJá–Takche and of Nazarov were taken at second hand. The search was not exhaustive and cannot exclude results outside the sources it examined.

- **Upper bound.** Hopcroft and Kerr (SIAM J. Appl. Math. 20, 1971) give R(⟨a,2,b⟩) ≤ ⌈(3ab + max(a,b))/2⌉, independently of the field, which is 45 at (a,b) = (3,9). Their 1969 technical report conjectures that this is optimal. The Lille catalogue lists a decomposition of ⟨2,3,9⟩ with 45 products without a claim of minimality.
- **Lower bounds.** Yang (arXiv:2609.14393v3, Theorem 1) proves R(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉ over every field for m ≥ 3, which is 44 at m = 9; the bound R(⟨3,2,m⟩) > 24m/5 of Tsyganov, Parkina, Samsonov and Rakhuba (arXiv:2609.22054v1) also gives 44. Bläser's rectangular bound (Comput. Complexity 8, 1999) gives lower-bound values of at most 38 for this format in any orientation; his other bounds need a square format or two equal dimensions of at least 3. Shitov's R(⟨2,2,m⟩) = ⌈7m/2⌉ over every field gives 32 at m = 9, and one substitution step adds 9, which gives 41. Over F₂, JáJá and Takche (1985) give 42 and Ivanov (PALOMAR-2026-12-19-000146) gives 43; over larger finite fields Ivanov's bound is weaker, and Nazarov's bound for finite fields (2023) gives at most 41. Stapleton's general bounds (Zenodo 24732045) do not apply to this format. In the sources examined we found no result that implies a lower bound of 45 for this format.
- **Our earlier entries.** Lower bounds for ⟨3,2,m⟩ registered earlier from this repository give at most 44 at m = 9. This holds for all eight earlier entries (PALOMAR-2026-11-26-000064 to PALOMAR-2026-12-19-000180): two of them concern other formats (⟨4,2,4⟩ in PALOMAR-2026-11-26-000064; no statement of PALOMAR-2026-12-19-000180 applies to an orientation of ⟨3,2,9⟩), the families for m = 5k + 2 and m = 5k + 3 do not contain m = 9, the exact values at m = 7 and m = 8 give 41 and 43 after substitution, and the slope bounds of PALOMAR-2026-12-10-000009 and PALOMAR-2026-12-16-000056 give 44.

## I.5. Formalization and verification

Toolchain: Lean 4 `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The results below are recorded in the repository's GitHub Actions runs and checking reports; the statement and proof files alone do not establish them.

- **Port.** The proof uses 31 Lean files (13 469 lines) ported unchanged from the project's exploration packages, together with modules of earlier entries. Every ported file is compared with its source by SHA-256 in CI. In the 31 ported files, no `sorry`, no `native_decide` and no `axiom` declaration occur outside comments. The statement file has its `sorry` by design; outside the statement files, CI finds no `sorry` in the project. A custom axiom or a use of `native_decide` anywhere in the dependencies of the theorem would appear in the axiom report below.
- **Axioms.** `#print axioms MatMulRank.rank_three_two_nine_eq_45_all`, in a file that imports only the Solution, lists only `propext`, `Classical.choice` and `Quot.sound`.
- **Comparator.** The Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa, and con-ron accepts the Solution export. A control run with `Classical.choice` removed from the permitted axioms is rejected, as intended.
- **Kernel replay.** `leanchecker`, the replay tool shipped with the Lean toolchain, replays all 293 modules of the Lean project, with `--fresh` on the solution module. It is not an independent implementation; the independent kernel used for this entry is NanoDa (Comparator).
- **Characteristic probe.** The statement is instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`; the probe also derives that a bilinear algorithm of length 45 exists and none of length 44 exists over each of these fields.
- **Final run.** All checks above were run again on the single commit `9a61d1eb2b9d934271d58f07184fea7539b8a1ef` of the branch `stufe18`, in four GitHub Actions runs: Lean build (run 50712901122), second run with `leanchecker` over all 293 modules and `--fresh` on the solution module (run 50712901123), Comparator with the Lean kernel and NanoDa and the control run (run 50712901112), and a further second run (run 50712970753). All four passed. The commits after it up to the red-team corrections change no `.lean` file. After the red-team corrections, the same four checks passed on the head `a907fa1de0260a451e708ae390b8881eee291faa` of `stufe18`: Lean build (run 50787696525), second run (run 50787696495), Comparator (run 50787696514) and the further second run (run 50787760314); see section 12 of the report. Report: `lean/prosa/s18_06_schlusslauf.md`; dependency list: `lean/prosa/s18_abhaengigkeiten.md`.
- **Statement check.** Two AI readers compared the Lean statement with its intended meaning, in separate sessions without the project history: a fresh Claude Code session in a reviewer role (Claude Opus 5.5, the same model as the authoring sessions of most Lean files) and GPT 6.2 Sol (OpenAI). Both confirmed it. The project log also names a Codex model "Sol", without version, behind some Lean proofs (Section I.6). This check covers the statement, not the proof, which rests on the Lean kernel.
- **Second checking program.** A Python program with integer arithmetic, written by a fresh Claude Code session (Claude Opus 5.5) without access to generators or earlier checkers, checked over ℤ all 2 916 Brent equations of the 45-product decomposition of ⟨3,2,9⟩, and those of the 30-product and the 15-product blocks, each on two separately written computations. It confirmed that the Lean tables for ⟨3,2,6⟩ describe the same 30 products as the project's data file; the 15-product block takes their first 15 products on three columns. The 30-product part had already been accepted by two independent checking programs earlier in the project.
- **Red-team readings.** Three AI readers read, independently, as critical referees and without the project history or a desired result, the statement file, the solution file, the metadata, the overview and section I of the entry text (version 2) at commit `3cd27a04f9de68ae5753d6f437bbe7e503349e3f`: Gemini 4 Helium (Google, through an API bridge, short answer), Claude Fable (Anthropic, in Claude Code) and GPT 6.2 Sol (OpenAI, through OpenRouter, batch request). They did not read the imported proofs; this was not a proof review. None found the Lean statement empty, trivially true or different from this text. Their findings concern this text, the metadata and the overview; each is answered in `erkundung/stufe18/redteam/antworten.md`, and this version contains the corrections. Claude Fable and GPT 6.2 Sol also appear in Section I.6 and above, as contributor and as statement checker.

## I.6. AI provenance and human involvement

The mathematical arguments and all Lean proofs of this entry were produced by AI systems: Claude (Opus 5.5 in Claude Code; Fable 5.2), OpenAI ChatGPT (dot assistant; exact model version not verified) and OpenAI Codex (the project log names the model Sol, without version), with a Lean plan by GPT 6.2 Astra (OpenAI, in Codex). Claude Fable 5.2 and Gemini 4 Neon cross-read the rigidity argument. By part of the proof:
- Lower bound for 2 ≠ 0: proof draft (the quadratic bound for d = 0 and the case analysis at m = 9) and Lean plan by OpenAI ChatGPT (dot assistant; exact model version not verified); Lean proof written with Codex (OpenAI; the project log names the model Sol, without version). It builds on modules of the earlier entries of this repository, whose provenance is documented in those entries.
- Characteristic 2, reduction to case A: proof draft (second Hasse derivative) by Claude Fable 5.2; Lean proof by Claude Code (Opus 5.5).
- Characteristic 2, exclusion of case A: proof drafts of the rigidity argument and of its steps, and the step plan, by OpenAI ChatGPT (dot assistant; exact model version not verified), cross-read by Claude Fable 5.2 and Gemini 4 Neon; Lean plan by GPT 6.2 Astra (in Codex); Lean proofs of all fifteen packages by Claude Code (Opus 5.5).
- Upper bound: after the construction of Hopcroft and Kerr; diagonal methods taken verbatim from Lacelle's reproduction (arXiv:2606.13408v3, Section 7.1(i)), products for pairs of rows found in this repository by an exhaustive search (Section I.3); Lean proof written with Codex (OpenAI; the project log names the model Sol, without version) in the project's exploration; the file was in the main Lean tree of the repository before this entry.
- Combination, statement and solution files: Claude Code (Opus 5.5).

The literature check and its repeat (Section I.4) were done by OpenAI ChatGPT (dot assistant; exact model version not verified). A Claude companion session (Claude Opus 5.5, in the Claude app) drafted this text and coordinated the tasks for this entry. Statement checks were done by a fresh Claude Code session and by GPT 6.2 Sol, red-team readings by Gemini 4 Helium, Claude Fable and GPT 6.2 Sol (Section I.5). Justus Jeserigk (a physician, not a mathematician) coordinated the work and made the decisions about scope and submission. In the structured metadata, Justus Jeserigk is listed under authors as the human project coordinator and responsible maintainer, not as the author of the mathematical arguments or Lean proofs. According to the project's records, no human wrote or checked the mathematical arguments of this entry or its Lean proofs; this does not concern the external results and libraries cited here.

## I.7. Open questions

- For which m does R_K(⟨3,2,m⟩) equal the Hopcroft–Kerr value 5m over every field? For 3 ≤ m ≤ 6 it does by Yang's bound and the Hopcroft–Kerr construction, and for m = 7, 8 and 9 by registry entries of this repository (PALOMAR-2026-11-29-000120, PALOMAR-2026-12-03-000032 and this entry). It fails over every field for every m ≥ 16: PALOMAR-2026-12-16-000056 proves R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ over every field for m ≥ 3, and R_K(⟨3,2,16⟩) = 79 over every field. For 13 ≤ m ≤ 15 it fails over every field with at least three elements, where the same entry proves the ranks 64, 69 and 74. For 10 ≤ m ≤ 12 the question is open.

## I.8. References

- J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6, arXiv:2609.14393 (v3, 12 Oct 2026).
- A. Tsyganov, U. Parkina, S. Samsonov and M. Rakhuba, A lower bound for ⟨3,2,m⟩ matrix multiplication, arXiv:2609.22054 (v1, 18 Sep 2026).
- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20 (1971), 30–36; technical report TR 69-44, Cornell University (1969).
- B. Lacelle, A catalog of fast matrix multiplication algorithms with exhaustive derivations, arXiv:2606.13408 (v3, 14 Aug 2026), Section 7.1.
- M. Bläser, Lower bounds for the multiplicative complexity of matrix multiplication, Comput. Complexity 8 (1999), 203–226.
- Y. Shitov, Determining the tensor rank of 2×2×m matrix multiplication, preprint, 30 Aug 2026, doi:10.13140/RG.2.2.29432.61441.
- J. JáJá and J. Takche, Inform. Process. Lett. 21 (1985), 123–127.
- A. A. Nazarov, On a lower bound for the bilinear complexity of matrix multiplication over a finite field, Vestnik Moskov. Univ. Ser. 15 (2023), no. 4, 41–53.
- A. Ivanov, Distinguishing fields by matrix multiplication rank, github.com/AIV5/mmfield, PALOMAR-2026-12-19-000146.
- M. Drake Stapleton, Universal arbitrary-field matrix multiplication tensor rank lower bounds: R_K(⟨3,3,m⟩) ≥ 6m + 1 and R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2, Zenodo 24732045 (1 Dec 2026).
- A. Sedoglavic, Collection of fast matrix multiplication algorithms, fmm.univ-lille.fr, entry 2×3×9 (accessed December 2026).
- J. Jeserigk (AI-assisted), earlier entries of this repository in the Palomar registry:
  - The tensor rank of 4x2x4 matrix multiplication is 26 over every field, PALOMAR-2026-11-26-000064.
  - The tensor rank of 3x2x7 matrix multiplication is 35 over every field, PALOMAR-2026-11-29-000120.
  - A lower bound 24k+11 for the tensor rank of 3x2x(5k+2) matrix multiplication over every field, PALOMAR-2026-11-30-000043.
  - The tensor rank of 3x2x8 matrix multiplication is 40 over every field, PALOMAR-2026-12-03-000032.
  - A lower bound 24k+16 for the tensor rank of 3x2x(5k+3) matrix multiplication over every field, PALOMAR-2026-12-03-000060.
  - Two lower bounds for the tensor rank of 3x2xm matrix multiplication over every field: Yang's bound plus one for m >= 12, and 63m <= 13R, PALOMAR-2026-12-10-000009.
  - Bilinear algorithms below 5m products and tensor-rank bounds for 3x2 by 2xm matrix multiplication, PALOMAR-2026-12-16-000056.
  - Lower bounds for the tensor rank of rectangular matrix multiplication over every field, exceeding the general bounds of Yang and Stapleton by one, and R(<4,2,5>) = 32 when 2 != 0, PALOMAR-2026-12-19-000180.

---

# II. Hinweise für die Bearbeitung (nicht öffentlich)

- **Quellen für I.4:** `erkundung/stufe18/s18-02-literaturwache.md` (Pull Request 1753). Der Schlusslauf überträgt sie nach `lit/WACHE.md`; danach verweist der Text auf `lit/WACHE.md`.
- **I.7:** Die Frage zu m = 10 bis 12 über F₂ ist bewusst weggelassen; die F₂-Ergebnisse kommen in einen eigenen späteren Eintrag (Entscheidung von Justus, 20.12.2026). Der Satz zu m = 16 stützt sich auf B-043 (Pappus-Eintrag); vor der Einreichung prüfen, ob 79 dort über jedem Körper steht.
- **Neuheit:** keine pauschale Neuheitsaussage (Protokoll 0.22, Stufe 18, „Literaturwache“). Der Abstract sagt „we found no earlier proof“ mit Verweis auf I.4.
- **Länge:** `project.description` höchstens 10 000 Zeichen; nach dem Füllen nachzählen.
- **Nicht im Text:** F₂-Ergebnisse für m ≥ 10, das Kubik-Lemma, ⟨3,2,17⟩ über F₂.

## Fassung 3

Änderungen gegenüber Fassung 2, Teil I (Begründung und Leser je Zeile in `erkundung/stufe18/redteam/antworten.md`, Nummer in Klammern):

- **Abstract:** „This entry registers a Lean 4 proof“ statt „We prove“ (Nr. 28); Herkunft der Tabellen der oberen Schranke (Nr. 2); die Vermutung von Hopcroft und Kerr mit Fundstelle und dem Hinweis, dass sie ab m = 16 nicht gilt, statt „was expected“ (Nr. 16).
- **I.1:** was gezählt wird und was der Satz nicht sagt (Nr. 10); innere Dimension (Nr. 27); Definitionsblock gegen `MatMulRank/Definitions.lean` (Nr. 21); andere Orientierungen (Nr. 9).
- **I.2:** „An overview“ statt „A one-line overview“ (Nr. 7).
- **I.3:** Hinweis, dass kein geprüfter Prosa-Beweis beiliegt (Nr. 22); Anfang des Beweises der unteren Schranke (Nr. 13); „uniform in K“ (Nr. 14); obere Schranke mit Herkunft der Tabellen und dem Weg in Lean (Nr. 2, 15); K(t) (Nr. 24); Yangs Schranke ist formalisiert (Nr. 5); weiterer Körper rationaler Funktionen für den bewegten Rahmen (Nr. 24); wo 2 ≠ 0 eingeht (Nr. 25); Fall 2 ≠ 0 ohne Starrheitsargument (Nr. 25); Überschrift „without 2 ≠ 0, and characteristic 2“ (Nr. 12); fünfzehn Pakete (Nr. 8); Geraden und Normalen (Nr. 23).
- **I.4:** Umfang der Suche und Verweis auf die Suchwege (Nr. 17); Grenzen mit den drei Arbeiten Bläsers, JáJá–Takche und Nazarov (Nr. 18); Variablen der Formel von Hopcroft und Kerr (Nr. 11); Körper bei Hopcroft–Kerr und Shitov, Wert 38 als untere Schranke (Nr. 18, 19); Tsyganov et al., JáJá–Takche, Nazarov, Stapleton, Ivanov über größeren Körpern (Nr. 18, 20); „no result that implies a lower bound of 45“ (Nr. 17); die zwei Einträge zu anderen Formaten benannt, Steigungsschranken mit Quelle (Nr. 30).
- **I.5:** Axiom-Bericht deckt alle Abhängigkeiten (Nr. 31); `#print axioms` für den Satz, mit nur der Lösung importiert (Nr. 32); con-ron (Nr. 6); „Kernel replay“ statt „Independent replay“ (Nr. 6); Satz zu späteren Commits (Nr. 34); Aussagen-Abgleich mit Hinweis auf gleiche Modellnamen (Nr. 4); zweites Prüfprogramm mit 30 Produkten und dem Block mit 15 Produkten (Nr. 33); Red-Team-Lesungen gefüllt (Nr. 1).
- **I.6:** Aufzählung der Systeme nach Rolle (Nr. 26); ChatGPT einheitlich als „OpenAI ChatGPT (dot assistant; exact model version not verified)“, mit der Literaturwache (Nr. 26); Herkunft der übernommenen Module (Nr. 29); interne Wörter ersetzt (Nr. 35).
- **I.7:** Belege für 3 ≤ m ≤ 6, die Gleichheit bei m = 16 direkt aus dem Eintrag (Nr. 3).
- **I.8:** Tsyganov et al., Lacelle, JáJá–Takche, Nazarov, Stapleton ergänzt; Seiten bei Bläser; Katalog aus Lille mit Urheber und Abrufdatum (Nr. 18, 36).
- **Nicht geändert:** die Lean-Aussage und alle `.lean`-Dateien.

Nachtrag zu Fassung 3 (21.12.2026, nach den Entscheidungen von Justus zu Nr. 37 und Nr. 38):

- **I.4:** Halbsatz zur Wiederholung der Literaturwache am 21.12.2026 ohne neuen Fund, mit Pfad des Berichts (Nr. 38).
- **I.6:** Satz zur Rolle von Justus Jeserigk unter `authors`, beim Satz zur Koordination (Nr. 37); die Wiederholung der Wache bei der Rolle von ChatGPT.

Nachtrag zu Fassung 3 (21.12.2026, Sprach-Check von Titel und Abstract, `erkundung/stufe18/redteam/claude/sprachcheck-fable.md`; Übernahme nach Entscheidung von Justus):

- **Abstract, Vorschläge 2, 3, 5, 6 und 7 wörtlich:** „that was built in this repository, modeled on the construction of Hopcroft and Kerr (1971)“ (2); „in a bilinear algorithm for this multiplication“ (3); „predicts the value 45 at m = 9“ (5); „The conjecture fails for every m ≥ 16 (Section I.7).“ (6); „using Mathlib“ statt „with Mathlib“ (7).
- **Abstract, Vorschlag 1 in der Fassung von Justus:** „These findings rest on literature checks of 20 and 21 December 2026, subject to the limitations stated in Section I.4.“ statt „This rests on a literature check of 20 December 2026 with the limitations stated in Section I.4.“
- **Abstract, Vorschlag 4 in der Fassung von Justus:** „Yang's general bound R_K(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉ over every field (arXiv:2609.14393)“.
- **Titel:** unverändert.
- **YAML:** derselbe Wortlaut in `project.description` (Pull Request an `stufe18`). Wegen der Grenze von 10 000 Zeichen ist dort der Satz zu den früheren Einträgen gestrafft, ohne Inhalt zu streichen.

Nachtrag zu Fassung 3 (21.12.2026, Läufe nach den Korrekturen):

- **I.5:** Kopf `a907fa1d` von `stufe18` nach den Korrekturen und dem Sprach-Check, mit den vier grünen Läufen; Einzelheiten in Abschnitt 12 von `lean/prosa/s18_06_schlusslauf.md` (Pull Request an `stufe18`).

## Fassung 4

Auftrag S18-11, 22.12.2026. Änderungen gegenüber Fassung 3, Teil I:

- **Abstract:** Der Satz zur oberen Schranke heißt jetzt „The upper bound 45 follows Hopcroft and Kerr (1971); its tables are partly verbatim from Lacelle (arXiv:2606.13408v3), partly found in this repository (Section I.3).“ statt „… that was built in this repository, modeled on the construction of Hopcroft and Kerr (1971); its integer tables were computed here, not copied from their paper.“
- **I.3, obere Schranke:** Die Herkunft der 30 Produkte ist nach Teilen aufgeschlüsselt: Die Diagonalverfahren (12 Produkte) sind wörtlich aus Lacelle, Section 7.1(i), übernommen. Die Paarprodukte (18 Produkte) stammen aus der eigenen erschöpfenden Suche. Die Ergänzungsmatrix wurde selbst gewählt, die Ausgabekoeffizienten wurden exakt über ℚ gelöst. Der übrige Absatz ist unverändert.
- **I.6, obere Schranke:** dieselbe Aufteilung in Kurzform. Der Rest der Zeile ist unverändert.

**Grund:** Die automatische Durchsicht von Palomar (`codex:gpt-6.2-sol`, 22.12.2026) zur Einreichung bei `6f2dd992` fand einen Widerspruch. Der Abstract von Fassung 3 („its integer tables were computed here, not copied from their paper“) und die Quellennotiz in der YAML sagten, alle Produkte seien im Repo bestimmt worden. Das Feld `origin` von `verfahren/3x2x6-r30-hk71.json` sagt dagegen, dass die Diagonalverfahren wörtlich aus Lacelle §7.1(i) übernommen sind. Die Begründung zu Nr. 2 in `erkundung/stufe18/redteam/antworten.md` nennt diese Unterscheidung. Der Abstract-Satz aus Nr. 2 und dem Sprach-Check fasste sie aber zu knapp. Fassung 4 folgt dem Feld `origin` und ist inhaltsgleich mit `lean/palomarRankNine/formalization.yaml` auf `stufe18` nach S18-11. Dort steht Lacelle als eigene Quelle.

- **YAML:** Derselbe Inhalt steht im Abstract und unter METHODS in `project.description`. Wegen der Grenze von 10 000 Zeichen ist der Wortlaut dort kürzer. Die Einzelheiten und die Kürzungen stehen im Bericht `lean/prosa/s18_11_palomar_nacharbeit.md`.
- **Nicht geändert:** alle übrigen Abschnitte von Teil I, die Lean-Aussage und alle `.lean`-Dateien.
