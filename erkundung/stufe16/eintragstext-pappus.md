Außerhalb der Stufen, ungeprüft, kein Status.

# Eintragstext für Palomar: Pappus-Sätze (Endfassung zur Red-Team-Lesung)

**übernommen (Quelle)** — Grundlage:

- ChatGPT-Entwurf `erkundung/chatgpt-palomar-pappus-v3.md` (SHA-256 beginnt mit `451ece87418ddf84`);
- die Korrekturen aus Lesenotiz §30 (`erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md`);
- die Herkunftstabelle `erkundung/stufe16/herkunftstabelle-pappus.md`;
- `lean/MatMulRank/ChallengePappus.lean` aus S16-01 (Pull Request 1072, Kopf `be22c61`).

Festgelegt nach der Startnachricht: Variante A (165/34) und der Weg über den Konstruktionssatz.

**hergeleitet (Prosa)** — Geschrieben hat den Text der Begleitchat (Claude Opus 5.5). Gegenüber v3 hat er Folgendes geändert:

- nur Variante A und den Kernsatz-Weg behalten;
- die Fundstelle des früheren Eintrags berichtigt;
- die Lean-Arbeit nach der Herkunftstabelle zugeordnet (Codex bzw. Claude Code);
- die Folgerung ⌈54m/11⌉ + 1 gestrichen, weil sie kein Lean-Satz ist;
- den Abschnitt zur Prüfung auf den heutigen Stand gebracht.

Die Abschnitte I und II sind der öffentliche Text. Findet die Literaturwache ein früheres Verfahren unter 5m, fallen der dritte Satz des Abstracts und der Prioritätssatz in I.4 weg, und es gilt Abbruchregel 3.

**übernommen (Quelle)** — Fassung 2 (13.12.2026, nachmittags): eingearbeitet ist die Gegenlesung durch ChatGPT, `erkundung/stufe16/chatgpt-gegenlesung-eintragstext.md`. Übernommen sind A1–A4, B1–B4, M1–M6, L1–L5, V1–V5, P1–P6 und O1–O2. Die Befunde M3 (F108: 18 Dreiecke, 27 Paare, 108 Kernterme; keine 108 Punkte; Realisierung je Körper), M5 (`hopcroft_kerr` für alle m ≥ 3) und M6 (165/34 nur in Charakteristik 2 über die Dreizeilenkombination, sonst über 1626/335) habe ich in `KernsatzEnd.lean`, `PappusHopcroftKerr.lean` und `Slope165.lean` nachgesehen; alle drei stimmen. Yangs Titel und Schranke habe ich auf arXiv nachgesehen. Fassung 3 (13.12.2026, abends): eingearbeitet sind die Red-Team-Runden, siehe `erkundung/stufe16/redteam/antworten.md`. Abweichend von ChatGPTs Vorschlag zu A2 steht der Prioritätssatz weiter im Abstract, als „We are not aware of …“, zusammen mit den Breiten, ab denen die Ersparnis gilt. Alles in eckigen Klammern mit „TO FILL“ wird nach dem Schlusslauf und der Literaturwache ersetzt.

**offen** — Die Red-Team-Runden nach Protokoll Abschnitt 3, Stufe 16, lesen diesen Text zusammen mit Aussagen-Datei, Lösungsdatei und `formalization.yaml`. Den Text in `lean/palomarPappus/formalization.yaml` überträgt eine Lean-Sitzung der Stufe, nicht der Begleitchat.

---

# I. Registry entry

## Title

Bilinear algorithms below 5m products and tensor-rank bounds for 3 × 2 by 2 × m matrix multiplication

## Abstract

Hopcroft and Kerr (1971) gave bilinear algorithms for multiplying a 3 × 2 matrix by a 2 × m matrix using 5m products, for every m ≥ 3. The catalogues and searches we surveyed list no smaller count for this format. We prove that fewer than 5m products suffice for every m ≥ 16 over every field, and for every m ≥ 13 over every field with at least three elements. We are not aware of any earlier exact bilinear algorithm for this format with fewer than 5m products.

Write R(m) for the rank of this format over the field in question, that is, the least number of products in such an algorithm. Together with the earlier lower bound 5R(m) ≥ 24m + 7 for m ≥ 12, our upper bounds determine the rank exactly in four cases: R(16) = 79 over every field, and R(13) = 64, R(14) = 69 and R(15) = 74 over every field with at least three elements.

For every m ≥ 3 and every field, R(m) ≤ 5m − ⌊m/16⌋. Over fields with at least three elements, R(m) ≤ 5m − ⌊2m/25⌋ for every m ≥ 3; over the same fields, 122 ≤ R(25) ≤ 123 and 481 ≤ R(99) ≤ 486, where the lower bounds 122 and 481 hold over every field. In the other direction, for every m, R(m) ≥ 165m/34 over every field and R(m) ≥ 1626m/335 in characteristic other than two. For each field K, the ratio R(m)/m converges as m → ∞ to a limit L_K satisfying 165/34 ≤ L_K ≤ 79/16; moreover, L_K ≥ 1626/335 if K has characteristic other than two, and L_K ≤ 54/11 if K has at least three elements.

The upper bounds come from coefficient certificates for the widths m = 13, …, 18 and m = 25 and, for m = 99, from a formalized construction theorem; placing column blocks side by side covers all other widths m ≥ 3. These results are stated as nine theorems (exact ranks, bounds and the limit), all proved in Lean 4 with Mathlib; the verification record is given in the entry. The research and the formalization were carried out by AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the Lean proofs.

## I.1. Setting

For a field K, R_K(m) is the tensor rank of ⟨3, 2, m⟩: the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t for a 3 × 2 matrix A and a 2 × m matrix B, with K-linear forms α_t, β_t and fixed 3 × m matrices C_t. Each product multiplies one K-linear form in A by one K-linear form in B; linear operations are not counted, and no products of two entries of the same matrix are allowed. Border rank, symmetric rank and non-bilinear multiplication counts are not used. The registered statements concern ⟨3, 2, m⟩; comparisons with ⟨2, 3, m⟩ and other orderings use the standard invariance of tensor rank under permuting the format, which is not registered here.

H_K denotes the hypothesis that K has an element other than 0 and 1, i.e. |K| ≥ 3. It holds for GF(3) and for fields of characteristic two other than GF(2), such as GF(4). The condition 2 ≠ 0 in K is used separately; it implies H_K but not conversely. In Lean the rank is `MatMulRank.tensorRank K 3 2 m`, defined as the infimum of the lengths of bilinear algorithms over `[Field K]`. The set of lengths is never empty (the schoolbook algorithm), and statement 5 forces positive rank for m ≥ 1, so neither upper nor lower bounds hold vacuously. Beyond the type-class assumption `[Field K]`, every restriction on K in the nine registered statements is an explicit hypothesis (`∃ a : K, a ≠ 0 ∧ a ≠ 1` or `(2 : K) ≠ 0`).

## I.2. The nine registered statements

1. `MatMulRank.rank_16`: for every field, R_K(16) = 79.
2. `MatMulRank.ranks_13_to_15`: under H_K, R_K(13) = 64, R_K(14) = 69 and R_K(15) = 74 (one conjunction).
3. `MatMulRank.upper_floor16`: for every field and every m ≥ 3, R_K(m) ≤ 5m − ⌊m/16⌋. In particular R_K(m) < 5m for m ≥ 16, also over GF(2).
4. `MatMulRank.upper_floor25`: under H_K and for every m ≥ 3, R_K(m) ≤ 5m − ⌊2m/25⌋ (in Lean `(2 * m) / 25`). In particular R_K(m) < 5m for m ≥ 13.
5. `MatMulRank.lower_all`: for every field and every natural number m, 165m ≤ 34·R_K(m) (trivial at m = 0).
6. `MatMulRank.lower_ne_two`: if 2 ≠ 0 in K, for every natural number m, 1626m ≤ 335·R_K(m).
7. `MatMulRank.rank_25_bounds`: under H_K, 122 ≤ R_K(25) ≤ 123. The lower endpoint holds over every field (statement 5); H_K is needed for the upper endpoint. The statement leaves the choice between 122 and 123 open.
8. `MatMulRank.rank_99_bounds`: under H_K, 481 ≤ R_K(99) ≤ 486; the upper bound saves nine products relative to 5 · 99 = 495. The lower endpoint holds over every field. The exact rank is not determined here.
9. `MatMulRank.limit_bounds`: for every field there is a real L with R_K(m)/m → L as m → ∞ (stated with `Filter.Tendsto … atTop (𝓝 L)`), 165/34 ≤ L ≤ 79/16; moreover 1626/335 ≤ L if 2 ≠ 0 in K, and L ≤ 54/11 under H_K. L may depend on K, and the conditional parts say nothing when their hypotheses fail. The bound L ≤ 54/11 does not give R_K(m) ≤ 54m/11 for individual m.

Over every field, statements 3 and 5 alone give 122 ≤ R_K(25) ≤ 124 and 481 ≤ R_K(99) ≤ 489.

## I.3. Methods

This section describes the imported library on which the Solution rests. Only the nine statements above are registered and compared; the lemmas named here are kernel-checked as part of the build but are not themselves registered.

**Small widths.** According to the project's research notes, the algorithms at widths 13 to 18 and 25 were found from projective incidence configurations: couplings of cores on the Pappus configuration for widths 14 to 16, a denser configuration for width 13, coupled cores on the Fano plane for algorithms with coefficients in GF(2) at widths 16 to 18, and a network of Pappus cores for width 25. The formal proof does not depend on this account: the algorithms enter as coefficient certificates. Lean verifies each certificate by exact kernel-checked finite computations on pairs of matrix units (`decide +kernel`), using integer-scaled, polynomial or finite-field representations as appropriate, and soundness and specialization lemmas transfer the certificates to the target fields under the required characteristic and nonvanishing conditions. The algorithms for widths 13 to 15 need an element a ≠ 0, 1 of K; certificates over ℚ, over 𝔽₂(t) and over small prime fields together cover every field satisfying this hypothesis.

**Width 99.** The upper bound comes from the imported theorem `MatMulRank.Kernsatz.tensorRank_3_2_99_le`. Its proof establishes sufficient linear-algebraic conditions under which a core (a family of rank-one terms on a configuration) completes to a bilinear algorithm, and verifies them for a specified class of paired systems on a net with nine points and nine lines. The paired system used here has 18 triangle atoms with 27 redirection pairs and yields a core with 108 terms. For every field satisfying H_K, a realization of the net exists, taken from a parameter family depending on K. No table of algorithm coefficients enters at width 99; the realization uses explicit coordinates. The construction theorem does not characterize all bilinear algorithms.

**All widths.** Column subadditivity, R_K(a + b) ≤ R_K(a) + R_K(b) (`MatMulRank.Pappus.rank_subadditive`), combines the saving blocks with the Hopcroft–Kerr bound R_K(m) ≤ 5m. Since that bound needs width at least 3, the remainders 1 and 2 modulo 16 are covered by the saving blocks of widths 17 and 18, and the bound of statement 4 uses the blocks of widths 13 to 15 and 25 together with sums such as 26 = 13 + 13 and 27 = 13 + 14. That bound is formalized for every field and all m ≥ 3 from integer certificates at widths 3, 4 and 5; the width-3 list is a restriction of the width-6 Hopcroft–Kerr algorithm. Under H_K, the width-99 block gives the coefficient 54/11 < 123/25, the coefficient the floor bound of statement 4 yields alone.

**Lower bounds.** The exact ranks at widths 14 to 16 combine these algorithms with 5·R_K(m) ≥ 24m + 7 for m ≥ 12, i.e. Yang's bound plus one, proved in this repository's earlier entry; at width 13 statement 5 already suffices. Statements 5 and 6 hold for arbitrary bilinear algorithms, not only for the constructions above. They build on the normalization and lemmas of Yang's proof (arXiv:2609.14393) as formalized in the earlier entry, and add further inequalities derived from the Brent equations. Statement 6 comes from the imported theorem `YangBounds.lower_bound_slope_1626_335`, which uses 2 ≠ 0. Statement 5 follows in characteristic two from a weighted combination of three moving-frame inequalities and two dimension identities, and in other characteristics from statement 6. The Solution transfers both inequalities to `MatMulRank.tensorRank` through the bridge theorem `tensorRank_eq_yangBounds`. Statements 5 and 6 improve on 24m + 7 ≤ 5·R_K(m) only for m ≥ 27. The endpoint 481 in statement 8 is new; the endpoint 122 in statement 7 also follows from the earlier bound.

**Limit.** R_K(m)/m converges by subadditivity (Fekete's lemma). The upper bounds on the limit, 79/16 and 54/11 = 486/99, come from widths 16 and 99; the lower bounds on the limit come from statements 5 and 6.

## I.4. Relation to previous work

For ⟨p, 2, n⟩, Hopcroft and Kerr gave bilinear algorithms with ⌈(3pn + max(p, n))/2⌉ products, which is 5m for ⟨3, 2, m⟩ with m ≥ 3. In the following sources, as consulted in December 2026, we found 5m at every width of this family they cover: Sedoglavic's catalogue for (2, 3, m), 3 ≤ m ≤ 32; Perminov's rank table for 3 ≤ m ≤ 16 and his meta flip graph search over formats with dimensions up to 16 (arXiv:2606.02480); the flip graph results of Kauers and Moosbauer (arXiv:2212.01175) and of Arai, Ichikawa and Hukushima (arXiv:2312.16960) for 3 ≤ m ≤ 5; AlphaTensor for 3 ≤ m ≤ 5; and AlphaEvolve (arXiv:2506.13131) for 3 ≤ m ≤ 10. These are upper bounds, not claims of optimality, and the tables are finite; beyond them we know of no construction for this format other than Hopcroft and Kerr's. Our bounds are below the listed ones at widths 13 to 32 under H_K and at widths 16 to 32 over every field, for example 64 instead of 65 at width 13, 79 instead of 80 at width 16 and 123 instead of 125 at width 25; beyond the catalogues they improve the Hopcroft–Kerr bound, for example 486 instead of 495 at width 99 under H_K. At widths 3 to 12 they give 5m. [TO FILL: date and result of the final literature watch.] We would be glad to learn of earlier work.

Product counts for approximate decompositions or for commutative, non-bilinear algorithms do not by themselves give exact bilinear algorithms of the same length. Dumitriu et al. (arXiv:2610.13905) study approximate matrix multiplication; Rosowski (arXiv:1904.07683) gives 4m + 2 multiplications for this format in a commutative, non-bilinear model.

On the lower-bound side, Yang (arXiv:2609.14393) proves R_K(m) ≥ ⌈(24m + 2)/5⌉ for m ≥ 3, and Tsyganov, Parkina, Samsonov and Rakhuba (arXiv:2609.22054) also prove lower bounds with leading coefficient 24/5. This repository's earlier Palomar entry (PALOMAR-2026-12-10-000009) proves 5·R_K(m) ≥ 24m + 7 for m ≥ 12 and 13·R_K(m) ≥ 63m. The new coefficients are 63/13 ≈ 4.8462 < 165/34 ≈ 4.8529 < 1626/335 ≈ 4.8537, against the upper bounds 54/11 ≈ 4.9091 and 79/16 = 4.9375 on the limit. Eriksson's working paper (AIRR, v1, 10 December 2026, not peer reviewed) studies an earlier version of this repository's moving-frame system. It gives the coefficient 223/46 in characteristic other than two, 606/125 under an additional hypothesis, and barriers that apply to that system only; its constructive upper bound is the classical 5m. Statements 5 and 6 exceed these coefficients by using inequalities outside that system, and no result of that paper is used here.

## I.5. Formalization and verification

- **Lean.** The Challenge file `lean/MatMulRank/ChallengePappus.lean` imports only Mathlib and defines `BilinearAlgorithm` and `tensorRank` itself, followed by the nine statements. The Solution file `lean/MatMulRank/SolutionPappus.lean` imports the same definitions from `MatMulRank.Definitions` and proves the nine statements. It uses 42 files ported unchanged from the project's exploratory packages (listed in the provenance table) and earlier dependencies of the repository, including `MatMulRank.Solution` of an earlier entry for the bridge theorem. The results below are recorded in the repository's GitHub Actions runs; the source files alone do not establish them. [TO FILL: commit id of the final run on the submission commit; run numbers and results for build, axiom report of the nine theorems, second run with `lean4checker`, Comparator with the Lean kernel and NanoDa, comparison of the ported files with their sources, the definition-block check, the import guard, and the probe.] The probe specializes the nine theorems to ZMod 2, ZMod 3, ZMod 5 and RatFunc (ZMod 2), and applies each one where its hypotheses hold: all nine over ZMod 3 and ZMod 5, all except statement 6 over RatFunc (ZMod 2), a field of characteristic two satisfying H_K, and statements 1, 3, 5 and the unconditional part of 9 over ZMod 2. The import guard checks that `MatMulRank.SolutionPappus` is not imported together with any statement file, or with any solution file other than `MatMulRank.Solution`.
- **Statement check.** Two separate AI review sessions compared each Challenge statement with its intended mathematical meaning and confirmed all nine: a fresh Claude Code session with only the Challenge file, the definitions and the verification rules (`pruefvermerke/s16-aussagenabgleich-pruefer.md`), and GPT 6.2 Sol (OpenAI) with only the Challenge file and the definitions (`pruefvermerke/openrouter/s16-aussagenabgleich-sol.md`). This review covers only the match between statements and intended meaning; the proofs rest on the Lean kernel. The Claude Code reviewer is the same model as some authoring sessions, though in a fresh session without their history.
- **Certificates.** Lean verifies the coefficient lists used by the small-width constructions. Separately, an exact-arithmetic Python program checked the 18 JSON source certificates listed in the provenance table and the integer Hopcroft–Kerr certificates for widths 3 to 6. The program was written by a fresh Claude Code session (Claude Opus 5.5, the model of several authoring sessions) without access to the generators or earlier checkers; it identifies each file by SHA-256, checks all Brent equations over the stated ring and found no failure (`pruefer/zweitpruefung-s16/bericht.md`, `erkundung/stufe16/hk-zertifikate/`). This check concerns the JSON sources and is independent of the Lean proof; agreement between the JSON files and the coefficient lists in the Lean files was not checked separately.
- **Red team.** [TO FILL: red-team readings by Gemini 4 Neon, Claude Fable and GPT Astra and the answers to them.]

## I.6. AI provenance and human involvement

The following attributions are reported from the project's research log and provenance table, not verified by the formal proof. Uncertain file-level assignments are marked in the table.

- **Mathematics.** Claude Fable (Anthropic) supplied the mathematical templates for the core-to-algorithm construction and the paired-system net theorem. The formalized net realization also uses coordinates from a ChatGPT report. ChatGPT (OpenAI) produced the coefficient certificates for width 13, the binary certificates for widths 16 and 18 and the three certificates for width 25. GPT Astra (OpenAI) derived the two Brent-equation inequalities behind statement 6 and the linear combination behind the characteristic-two case of statement 5. Further mathematical, literature and review contributions are documented in the research log.
- **Lean and certificates.** Codex (OpenAI) produced the other coefficient certificates at widths 14 to 17 and wrote most of the certificate and bound files in Lean, including the file behind statement 6. Claude Code (Claude Opus 5.5) wrote the Lean files of the construction theorem, `SlopePairSpacePlus`, `Slope165` and this entry's Challenge and Solution files.
- **Text.** A Claude Opus 5.5 companion session drafted this text. ChatGPT cross-read it, and three further AI models read it as a red team (see I.5).
- **Human role.** Justus Jeserigk (ORCID 0000-0002-4796-075X) coordinated the project and merged changes; he is listed as author and maintainer for responsibility for the repository and the submission. No human wrote or reviewed the mathematical arguments or the Lean proofs. Independent examination is welcome.

## I.7. Open questions

Over GF(2), statement 5 gives R_K(m) = 5m for 3 ≤ m ≤ 6, and earlier entries of this repository prove R_K(7) = 35 and R_K(8) = 40 over every field. It is open whether a saving occurs for some 9 ≤ m ≤ 15 over GF(2) or for some 9 ≤ m ≤ 12 under H_K, and whether the limit over GF(2) is below 79/16. For fields satisfying H_K, the bounds proved here do not determine the exact ranks at widths 25 and 99 or the exact limit.

## I.8. References

- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20(1), 30–36 (1971), doi:10.1137/0120004; read in the form of Cornell University Technical Report 69-44, Theorem 1.
- J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6, arXiv:2609.14393 (v3, 2026), preprint.
- A. Tsyganov, U. Parkina, S. Samsonov and M. Rakhuba, A lower bound for ⟨3,2,m⟩ matrix multiplication, arXiv:2609.22054 (2026), preprint.
- M. Kauers and J. Moosbauer, Flip graphs for matrix multiplication, arXiv:2212.01175 (2022).
- Y. Arai, Y. Ichikawa and K. Hukushima, Adaptive flip graph algorithm for matrix multiplication, arXiv:2312.16960 (2023).
- A. Fawzi et al., Discovering faster matrix multiplication algorithms with reinforcement learning, Nature 610, 47–53 (2022).
- A. Novikov et al., AlphaEvolve: a coding agent for scientific and algorithmic discovery, arXiv:2506.13131 (2025).
- A. Perminov, Meta flip graph meets serendipitous product, arXiv:2606.02480 (2026); FastMatrixMultiplication, docs/ranks.md, https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md (accessed December 2026).
- A. Sedoglavic, Collection of fast matrix multiplication algorithms, https://fmm.univ-lille.fr/ (accessed December 2026).
- I. Dumitriu et al., Fast and stable arbitrary precision approximate matrix multiplication, arXiv:2610.13905 (2026), preprint.
- A. Rosowski, Fast commutative matrix algorithm, arXiv:1904.07683 (2019).
- L. Eriksson, Primal-dual moving-frame barriers, parity jumps, and constructive upper bounds for the tensor rank of ⟨3, 2, m⟩, AIRR working paper v1 (10 December 2026), not peer reviewed, https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/.
- Earlier entries from this repository: PALOMAR-2026-12-10-000009 (24m + 7 ≤ 5·R_K(m) for m ≥ 12, 63m ≤ 13·R_K(m)), https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009; and the entries on R_K(7) = 35 and R_K(8) = 40 listed in the metadata.

---

# II. Notes for the transfer into formalization.yaml (nicht öffentlich)

**hergeleitet (Prosa)** — Für die Lean-Sitzung, die den Text überträgt:

- `project.description`: Kurzfassung aus I (Abstract, Methoden, Herkunft). Die neun Sätze stehen schon in der YAML aus S16-01; sie mit I.2 abgleichen.
- Sätze aus der YAML aus S16-01 bitte nachsehen:
  - „those of (7) and (8) from (5)“: Bei (7) trägt auch die frühere Schranke mit „+1“. Lieber „from (5)“ für beide lassen, wie oben.
  - „The upper bound 5m … is formalised here for the widths needed“: gegen die Lösungsdatei prüfen.
- `sources[0].contributors`: Rollen wie in I.6, je Modell eine Zeile.
- `review.notes`: Ergebnisse aus I.5, sobald die Platzhalter gefüllt sind.

**offen** — Vor dem Einreichen nachsehen:

- Titel und Autorennamen der beiden arXiv-Arbeiten von 2609;
- die Fundstelle des früheren Eintrags;
- den Stand der Kataloge von Sedoglavic und Perminov.

Die Angaben zu Sedoglavic und Dumitriu et al. sind aus v3 übernommen und in dieser Fassung nicht neu nachgelesen.
