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

**übernommen (Quelle)** — Fassung 2 (13.12.2026, nachmittags): eingearbeitet ist die Gegenlesung durch ChatGPT, `erkundung/stufe16/chatgpt-gegenlesung-eintragstext.md`. Übernommen sind A1–A4, B1–B4, M1–M6, L1–L5, V1–V5, P1–P6 und O1–O2. Die Befunde M3 (F108: 18 Dreiecke, 27 Paare, 108 Kernterme; keine 108 Punkte; Realisierung je Körper), M5 (`hopcroft_kerr` für alle m ≥ 3) und M6 (165/34 nur in Charakteristik 2 über die Dreizeilenkombination, sonst über 1626/335) habe ich in `KernsatzEnd.lean`, `PappusHopcroftKerr.lean` und `Slope165.lean` nachgesehen; alle drei stimmen. Yangs Titel und Schranke habe ich auf arXiv nachgesehen. Abweichend von ChatGPTs Vorschlag zu A2 steht der Prioritätssatz weiter im Abstract, als „We are not aware of …“, zusammen mit den Breiten, ab denen die Ersparnis gilt. Alles in eckigen Klammern mit „TO FILL“ wird nach dem Schlusslauf und der Literaturwache ersetzt.

**offen** — Die Red-Team-Runden nach Protokoll Abschnitt 3, Stufe 16, lesen diesen Text zusammen mit Aussagen-Datei, Lösungsdatei und `formalization.yaml`. Den Text in `lean/palomarPappus/formalization.yaml` überträgt eine Lean-Sitzung der Stufe, nicht der Begleitchat.

---

# I. Registry entry

## Title

Bilinear algorithms below 5m products and tensor-rank bounds for 3 × 2 by 2 × m matrix multiplication

## Abstract

For every m ≥ 3, Hopcroft and Kerr's construction (1971) multiplies a 3 × 2 matrix by a 2 × m matrix with 5m products in a bilinear algorithm, and the catalogues and searches we surveyed list no better count. We give exact bilinear algorithms with fewer than 5m products for this format, for every m ≥ 16 over every field and for every m ≥ 13 over fields with at least three elements, and we determine exact ranks below 5m at widths 13 to 16. We are not aware of any earlier exact bilinear algorithm for this format with fewer than 5m products.

Over every field, the rank at width 16 is exactly 79, and for every m ≥ 3 the rank is at most 5m − ⌊m/16⌋. Over fields with at least three elements, the ranks at widths 13, 14 and 15 are exactly 64, 69 and 74, the rank is at most 5m − ⌊2m/25⌋ for m ≥ 3, and it lies in [122, 123] at width 25 and in [481, 486] at width 99. Over every field the rank is at least 165m/34, and at least 1626m/335 in characteristic other than two. The normalized rank R(m)/m converges; its limit lies between 165/34 and 79/16 over every field, is at least 1626/335 in characteristic other than two, and is at most 54/11 over fields with at least three elements.

The upper bounds use coefficient certificates found through projective incidence constructions of Pappus and Fano type, together with a general construction theorem; the lower bounds extend earlier moving-frame arguments for this format. Lean 4 proofs using Mathlib are supplied for all nine statements; the verification record is given below. The mathematical research and the formal development were carried out by AI systems; the project was coordinated by Justus Jeserigk, and according to the project's account no human mathematician took part in the mathematical or formal work.

## I.1. Setting

For a field K, R_K(m) is the tensor rank of ⟨3, 2, m⟩: the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t for a 3 × 2 matrix A and a 2 × m matrix B, with K-linear forms α_t, β_t and fixed 3 × m matrices C_t. Each product multiplies one K-linear form in A by one K-linear form in B; linear operations are not counted. Border rank, symmetric rank and non-bilinear multiplication counts are not used.

H_K denotes the hypothesis that K has an element other than 0 and 1, i.e. |K| ≥ 3. It holds for GF(3) and for fields of characteristic two other than GF(2), such as GF(4). The condition 2 ≠ 0 in K is used separately; it implies H_K but not conversely. In Lean the rank is `MatMulRank.tensorRank K 3 2 m` over `[Field K]`. Beyond the type-class assumption `[Field K]`, every restriction on K in the nine registered statements is an explicit hypothesis (`∃ a : K, a ≠ 0 ∧ a ≠ 1` or `(2 : K) ≠ 0`).

## I.2. The nine registered statements

1. `MatMulRank.rank_16`: for every field, R_K(16) = 79.
2. `MatMulRank.ranks_13_to_15`: under H_K, R_K(13) = 64, R_K(14) = 69 and R_K(15) = 74 (one conjunction).
3. `MatMulRank.upper_floor16`: for every field and every m ≥ 3, R_K(m) ≤ 5m − ⌊m/16⌋. In particular R_K(m) < 5m for m ≥ 16, also over GF(2).
4. `MatMulRank.upper_floor25`: under H_K and for every m ≥ 3, R_K(m) ≤ 5m − ⌊2m/25⌋ (in Lean `(2 * m) / 25`). In particular R_K(m) < 5m for m ≥ 13.
5. `MatMulRank.lower_all`: for every field and every m, 165m ≤ 34·R_K(m).
6. `MatMulRank.lower_ne_two`: if 2 ≠ 0 in K, for every m, 1626m ≤ 335·R_K(m).
7. `MatMulRank.rank_25_bounds`: under H_K, 122 ≤ R_K(25) ≤ 123. The statement leaves the choice between 122 and 123 open.
8. `MatMulRank.rank_99_bounds`: under H_K, 481 ≤ R_K(99) ≤ 486; the upper bound saves nine products relative to 5 · 99 = 495. The exact rank is not determined here.
9. `MatMulRank.limit_bounds`: for every field there is a real L with R_K(m)/m → L as m → ∞ (stated with `Filter.Tendsto … atTop (𝓝 L)`), 165/34 ≤ L ≤ 79/16; moreover 1626/335 ≤ L if 2 ≠ 0 in K, and L ≤ 54/11 under H_K. The limit is over the width m for a fixed field.

## I.3. Methods

**Small widths.** The algorithms at widths 13 to 18 and 25 were found from projective incidence configurations: couplings of cores on the Pappus configuration for widths 14 to 16, a denser configuration for width 13, coupled cores on the Fano plane for binary algorithms at widths 16 to 18, and a network of Pappus cores for width 25. Their geometric discovery is described in the project's research notes. In the formal proof they enter as coefficient certificates, including binary certificates at widths 16 to 18. Lean verifies each certificate by exact kernel-checked finite computations on pairs of matrix units (`decide +kernel`), using integer-scaled, polynomial or finite-field representations as appropriate. Soundness and specialization lemmas transfer the certificates to the target fields under the required characteristic and nonvanishing conditions.

**Width 99.** The formalization proves sufficient linear-algebraic conditions under which a core completes to a bilinear algorithm, and verifies these conditions for a specified class of paired systems on a net with nine points and nine lines. The paired system used here has 18 triangle atoms with 27 redirection pairs and yields a core with 108 terms. For every field satisfying H_K, a realization of the net exists (from a parameter family, chosen depending on K), and the construction theorem then gives a bilinear algorithm for ⟨3, 2, 99⟩ with at most 486 products (`tensorRank_3_2_99_le`). No coefficient table for width 99 enters the proof. The construction theorem does not characterize all bilinear algorithms.

**All widths.** Column subadditivity, R_K(a + b) ≤ R_K(a) + R_K(b), combines the saving blocks with the Hopcroft–Kerr bound R_K(m) ≤ 5m, which is formalized for every field and all m ≥ 3 from integer certificates at widths 3, 4 and 5.

**Lower bounds.** The exact ranks at widths 13 to 16 combine these algorithms with the bound 5·R_K(m) ≥ 24m + 7 for m ≥ 12 from this repository's earlier entry. Statements 5 and 6 hold for arbitrary bilinear algorithms, not only for the constructions above; they extend the moving-frame inequalities of earlier work on this format by further inequalities derived from the Brent equations. In characteristic two, the bound 165/34 follows from a weighted combination of three moving-frame inequalities and two dimension identities; in other characteristics it follows from the stronger bound 1626/335. The lower endpoints 122 and 481 in statements 7 and 8 follow from statement 5 by rounding up.

**Limit.** R_K(m)/m converges by subadditivity (Fekete's lemma). The upper limits 79/16 and 54/11 = 486/99 follow from the bounds at widths 16 and 99, and the lower limits from statements 5 and 6.

## I.4. Relation to previous work

For ⟨p, 2, n⟩, Hopcroft and Kerr (1971) gave bilinear algorithms with ⌈(3pn + max(p, n))/2⌉ products, which is 5m for ⟨3, 2, m⟩ with m ≥ 3. The sources we surveyed list exactly 5m wherever they cover this family: Sedoglavic's catalogue for (2, 3, m), 3 ≤ m ≤ 32; Perminov's rank table for 3 ≤ m ≤ 16 and his meta flip graph search over formats with dimensions up to 16 (arXiv:2606.02480); the flip graph results of Kauers and Moosbauer (arXiv:2212.01175) and of Arai, Ichikawa and Hukushima (arXiv:2312.16960); AlphaTensor; and AlphaEvolve (arXiv:2506.13131) for 3 ≤ m ≤ 10. Our algorithms improve the listed bounds at the overlapping widths, for example 64 instead of 65 at width 13 and 79 instead of 80 at width 16, and improve the Hopcroft–Kerr bound at larger widths, including 123 instead of 125 at width 25 and 486 instead of 495 at width 99, under the stated conditions on K. In our literature search on [TO FILL: date of the final literature watch] we found no earlier published exact bilinear algorithm for ⟨3, 2, m⟩, or any permutation of its dimensions, with fewer than 5m products for any m ≥ 3. We would be glad to learn of earlier work.

Results in other models do not bound the exact bilinear rank considered here. Dumitriu et al. (arXiv:2610.13905) study approximate matrix multiplication; the lengths of their approximate decompositions do not establish exact bilinear ranks. Rosowski (arXiv:1904.07683) gives 4m + 2 multiplications for this format in a commutative, non-bilinear model.

On the lower-bound side, Yang (arXiv:2609.14393) proves R_K(m) ≥ ⌈(24m + 2)/5⌉ for m ≥ 3, and Tsyganov, Parkina, Samsonov and Rakhuba (arXiv:2609.22054) also prove lower bounds with leading coefficient 24/5. This repository's earlier Palomar entry (PALOMAR-2026-12-10-000009) contains the bound with “+1” for m ≥ 12 and the coefficient 63/13. The two new leading coefficients improve on 63/13, with 1626/335 restricted to characteristic other than two. Eriksson's working paper (AIRR, v1, 10 December 2026, not peer reviewed) studies an earlier version of this repository's moving-frame system, with characteristic-dependent certificates and conditional optimality barriers for that system; its constructive upper bound is the classical 5m. The present leading lower-bound coefficients are larger, and the upper bounds use the separate construction and certificate methods described above.

## I.5. Formalization and verification

- **Lean.** The Challenge file `lean/MatMulRank/ChallengePappus.lean` imports only Mathlib and contains the rank definition and the nine statements. The Solution file `lean/MatMulRank/SolutionPappus.lean` proves them, using 42 files ported unchanged from the project's exploratory packages (listed in the provenance table) and earlier dependencies of the repository. [TO FILL: commit id of the final run; run numbers and results for build, axiom report of the nine theorems, second run with `lean4checker`, Comparator with the Lean kernel and NanoDa, comparison of the ported files with their sources, probe over ZMod 2, ZMod 3, ZMod 5 and RatFunc (ZMod 2), the last being a field of characteristic two satisfying H_K.]
- **Statement check.** Two separate AI review sessions compared each Challenge statement with its intended mathematical meaning and confirmed all nine: a fresh Claude Code session with only the Challenge file, the definitions and the verification rules (`pruefvermerke/s16-aussagenabgleich-pruefer.md`), and GPT 6.2 Sol (OpenAI) with only the Challenge file and the definitions (`pruefvermerke/openrouter/s16-aussagenabgleich-sol.md`).
- **Certificates.** Lean verifies the coefficient lists used by the small-width constructions. The 18 JSON source certificates listed in the provenance table and the four integer Hopcroft–Kerr certificates for widths 3 to 6 were also checked by a separate exact-arithmetic Python program, written without access to the generators or earlier checkers; it identifies each file by SHA-256, checks all Brent equations over the stated ring and found no failure (`pruefer/zweitpruefung-s16/bericht.md`, `erkundung/stufe16/hk-zertifikate/`). The width-99 bound uses the formalized construction theorem instead of a certificate.
- **Red team.** [TO FILL: red-team readings by Gemini 4 Neon, Claude Fable and GPT Astra and the answers to them.]

## I.6. AI provenance and human involvement

- **Mathematics.** Claude Fable (Anthropic) supplied the mathematical templates for the core-to-algorithm construction and the paired-system net theorem (theorems A, B and F of the construction theorem). The formalized net realization also uses coordinates from a ChatGPT report. ChatGPT (OpenAI) produced the coefficient certificates for width 13, the binary certificates for widths 16 and 18 and the three certificates for width 25. GPT Astra (OpenAI) supplied the derivation of Brent rows (7) and (11) used for the lower bounds and the linear combination behind the characteristic-two case of 165/34. Further mathematical, literature and review contributions are documented in the research log.
- **Lean and certificates.** Codex (OpenAI) produced the other coefficient certificates at widths 14 to 17 and wrote most of the certificate and bound files in Lean. Claude Code (Claude Opus 5.5) wrote the Lean files of the construction theorem, `SlopePairSpacePlus`, `Slope165` and this entry's Challenge and Solution files.
- **Text.** A Claude Opus 5.5 companion session drafted this text; ChatGPT cross-read it.
- **Human role.** Justus Jeserigk (ORCID 0000-0002-4796-075X) coordinated the project and merged changes. According to the project's account, no human mathematician took part in the mathematical or formal work or reviewed the proofs. Independent examination is welcome.

File-level attributions, with the few uncertain ones marked, are in the provenance table (`erkundung/stufe16/herkunftstabelle-pappus.md`); mathematical discovery and review contributions are documented in the research log.

## I.7. Open questions

Over GF(2), this entry establishes a saving at width 16 but does not settle whether a saving occurs for some 3 ≤ m < 16 or whether the limiting coefficient is strictly below 79/16. For fields satisfying H_K, the bounds proved here do not determine the exact ranks at widths 25 and 99 or the exact limiting coefficient.

## I.8. References

- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20(1), 30–36 (1971), doi:10.1137/0120004.
- J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6, arXiv:2609.14393 (v3, 2026).
- A. Tsyganov, U. Parkina, S. Samsonov and M. Rakhuba, A lower bound for ⟨3,2,m⟩ matrix multiplication, arXiv:2609.22054 (2026).
- M. Kauers and J. Moosbauer, Flip graphs for matrix multiplication, arXiv:2212.01175 (2022).
- Y. Arai, Y. Ichikawa and K. Hukushima, Adaptive flip graph algorithm for matrix multiplication, arXiv:2312.16960 (2023).
- A. Fawzi et al., Discovering faster matrix multiplication algorithms with reinforcement learning, Nature 610, 47–53 (2022).
- A. Novikov et al., AlphaEvolve: a coding agent for scientific and algorithmic discovery, arXiv:2506.13131 (2025).
- A. Perminov, Meta flip graph meets serendipitous product, arXiv:2606.02480 (2026); FastMatrixMultiplication, docs/ranks.md, https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md.
- A. Sedoglavic, Collection of fast matrix multiplication algorithms, https://fmm.univ-lille.fr/.
- I. Dumitriu et al., Fast and stable arbitrary precision approximate matrix multiplication, arXiv:2610.13905 (2026).
- A. Rosowski, Fast commutative matrix algorithm, arXiv:1904.07683 (2019).
- L. Eriksson, Primal-dual moving-frame barriers, parity jumps, and constructive upper bounds for the tensor rank of ⟨3, 2, m⟩, AIRR working paper v1 (10 December 2026), https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/.
- Earlier entry from this repository: PALOMAR-2026-12-10-000009, https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009.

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
