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

Die Abschnitte I und II sind der öffentliche Text. Findet die Literaturwache ein früheres Verfahren unter 5m, fallen der zweite Satz des Abstracts und der Satz „To our knowledge …“ in I.4 weg, und es gilt Abbruchregel 3. Alles in eckigen Klammern mit „TO FILL“ wird nach dem Schlusslauf und der Literaturwache ersetzt.

**offen** — Die Red-Team-Runden nach Protokoll Abschnitt 3, Stufe 16, lesen diesen Text zusammen mit Aussagen-Datei, Lösungsdatei und `formalization.yaml`. Den Text in `lean/palomarPappus/formalization.yaml` überträgt eine Lean-Sitzung der Stufe, nicht der Begleitchat.

---

# I. Registry entry

## Title

Bilinear algorithms below 5m products and tensor-rank bounds for 3 × 2 by 2 × m matrix multiplication

## Abstract

Since Hopcroft and Kerr (1971), the best known bilinear algorithms for multiplying a 3 × 2 matrix by a 2 × m matrix have used 5m products. We give, to our knowledge, the first exact bilinear algorithms for this format with fewer than 5m products, and with them the first exact ranks below 5m. Over every field, the rank at width 16 is exactly 79, and for every m ≥ 3 the rank is at most 5m − ⌊m/16⌋. Over fields with at least three elements, the ranks at widths 13, 14 and 15 are exactly 64, 69 and 74, the rank is at most 5m − ⌊2m/25⌋ for m ≥ 3, and it lies in [122, 123] at width 25 and in [481, 486] at width 99. Over every field the rank is at least 165m/34, and at least 1626m/335 in characteristic other than two. The normalized rank R(m)/m converges; its limit lies between 165/34 and 79/16 over every field, is at least 1626/335 in characteristic other than two, and is at most 54/11 over fields with at least three elements. The upper bounds come from explicit bilinear algorithms built on configurations of Pappus type, partly as coefficient certificates and partly through a general construction theorem; the lower bounds extend earlier moving-frame arguments for this format. All nine statements are proved in Lean 4 with Mathlib. The mathematical research and the formal development were carried out by AI systems; the project was coordinated by Justus Jeserigk, and no human mathematician reviewed the proofs.

## I.1. Setting

For a field K, R_K(m) is the tensor rank of ⟨3, 2, m⟩: the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t for a 3 × 2 matrix A and a 2 × m matrix B, with K-linear forms α_t, β_t and fixed 3 × m matrices C_t. Linear operations are not counted. This is exact bilinear rank: not border rank, not symmetric rank and not commutative or non-bilinear multiplication counts.

H_K denotes the hypothesis that K has an element other than 0 and 1, i.e. |K| ≥ 3. It holds for GF(3) and for fields of characteristic two other than GF(2), such as GF(4). The condition 2 ≠ 0 in K is used separately; it implies H_K but not conversely. In Lean the rank is `MatMulRank.tensorRank K 3 2 m` over `[Field K]`. Every condition on K is an explicit hypothesis (`∃ a : K, a ≠ 0 ∧ a ≠ 1` or `(2 : K) ≠ 0`), never a type-class instance.

## I.2. The nine registered statements

1. `MatMulRank.rank_16`: for every field, R_K(16) = 79.
2. `MatMulRank.ranks_13_to_15`: under H_K, R_K(13) = 64, R_K(14) = 69 and R_K(15) = 74 (one conjunction).
3. `MatMulRank.upper_floor16`: for every field and every m ≥ 3, R_K(m) ≤ 5m − ⌊m/16⌋. In particular R_K(m) < 5m for m ≥ 16, also over GF(2).
4. `MatMulRank.upper_floor25`: under H_K and for every m ≥ 3, R_K(m) ≤ 5m − ⌊2m/25⌋ (in Lean `(2 * m) / 25`). In particular R_K(m) < 5m for m ≥ 13.
5. `MatMulRank.lower_all`: for every field and every m, 165m ≤ 34·R_K(m).
6. `MatMulRank.lower_ne_two`: if 2 ≠ 0 in K, for every m, 1626m ≤ 335·R_K(m).
7. `MatMulRank.rank_25_bounds`: under H_K, 122 ≤ R_K(25) ≤ 123. Neither endpoint is claimed to be the rank.
8. `MatMulRank.rank_99_bounds`: under H_K, 481 ≤ R_K(99) ≤ 486, nine products fewer than 5 · 99. Neither endpoint is claimed to be the rank.
9. `MatMulRank.limit_bounds`: for every field there is a real L with R_K(m)/m → L as m → ∞ (stated with `Filter.Tendsto … atTop (𝓝 L)`), 165/34 ≤ L ≤ 79/16; moreover 1626/335 ≤ L if 2 ≠ 0 in K, and L ≤ 54/11 under H_K. The limit is over the width m for a fixed field.

## I.3. Methods

**Upper bounds.** The algorithms come from projective incidence configurations: couplings of cores on the Pappus configuration give savings over 5m at widths 14, 15 and 16, a denser configuration gives width 13, and coupled cores on the Fano plane give algorithms with coefficients in GF(2) at widths 16, 17 and 18, valid in characteristic two including GF(2). For widths 13 to 18 and 25 the algorithms are written out as lists of products (over ℚ, over the rational functions 𝔽₂(t), and over GF(2), GF(3) and GF(4)). Lean checks each identity with `decide +kernel` on all pairs of matrix units and transfers it to K. Width 99 uses a general construction theorem, proved in Lean: cores on a net of Pappus configurations that satisfy stated linear conditions complete to bilinear algorithms. One realization of the net with 108 points gives 486 products over every field with H_K (theorem `tensorRank_3_2_99_le`); no coefficient table for width 99 enters the proof. The construction theorem gives sufficient conditions only; it does not describe all algorithms. Larger widths follow by placing column blocks side by side (R_K(a + b) ≤ R_K(a) + R_K(b)), with Hopcroft and Kerr's 5m for small blocks.

**Lower bounds.** The exact ranks at widths 13 to 16 combine these algorithms with the bound 5·R_K(m) ≥ 24m + 7 for m ≥ 12 from this repository's earlier entry (Yang's bound plus one). Statements 5 and 6 hold for arbitrary bilinear algorithms, not only for the constructions above. They extend the moving-frame inequalities of earlier work on this format by further inequalities derived from the Brent equations. Statement 5 rests on a linear combination of three of these inequalities. The lower endpoints 122 and 481 in statements 7 and 8 follow from statement 5 by rounding up.

**Limit.** R_K(m)/m converges by subadditivity (Fekete's lemma). The upper limits 79/16 and 54/11 = 486/99 come from repeating the blocks of widths 16 and 99, and the lower limits from statements 5 and 6.

## I.4. Relation to previous work

Hopcroft and Kerr (1971) gave bilinear algorithms with 5m products for this format, and 5m is the value listed for these widths in the catalogues we checked: Sedoglavic's catalogue for (2, 3, m) up to m = 32 and Perminov's rank table for 3 ≤ m ≤ 16. These are upper bounds, not claims of optimality. The algorithms here improve on them, for example 64 instead of 65 at width 13, 79 instead of 80 at width 16, 123 instead of 125 at width 25 and 486 instead of 495 at width 99, under the stated conditions on K. To our knowledge, these are the first exact bilinear algorithms for ⟨3, 2, m⟩ or a permutation of it with fewer than 5m products for any m ≥ 3: our literature checks, including a search on the submission date, found none [TO FILL: date and scope of the literature watch]. We would be glad to learn of earlier work.

Results in other models are not comparable. Dumitriu et al. (arXiv:2610.13905) treat approximate multiplication; their counts for related formats are border-rank counts. Rosowski (arXiv:1904.07683) gives 4m + 2 multiplications in the commutative model with non-bilinear products.

The lower-bound context is Yang (arXiv:2609.14393) and Tsyganov, Parkina, Samsonov and Rakhuba (arXiv:2609.22054), with coefficient 24/5. This repository's earlier Palomar entry (https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009) contains the bound with "+1" for m ≥ 12 and the coefficient 63/13. Statements 5 and 6 improve on 63/13. Eriksson's working paper (AIRR, v1, 10 December 2026, not peer reviewed) analyses an earlier revision of this repository's moving-frame system and gives characteristic-dependent lower-bound certificates and barriers for that system. Its upper bound is 5m. The upper constructions here do not derive from it, and the coefficients here differ from the ones given there.

## I.5. Formalization and verification

- **Lean.** The Challenge file `lean/MatMulRank/ChallengePappus.lean` imports only Mathlib and contains the rank definition and the nine statements. The Solution file `lean/MatMulRank/SolutionPappus.lean` proves them. It draws on 42 files ported unchanged from the project's exploratory packages, each compared with its source in CI. The proofs use only `propext`, `Classical.choice` and `Quot.sound`, with no `sorry` and no `native_decide`. [TO FILL: commit id of the final run, run numbers for build, axiom report, second run with `lean4checker`, Comparator with the Lean kernel and NanoDa, source comparison, probe over ZMod 2, ZMod 3, ZMod 5 and GF(4).]
- **Statement check.** Two independent readers compared each Lean statement with its intended mathematical meaning and confirmed all nine: a fresh Claude Code session with only the Challenge file and the definitions, and GPT 6.2 Sol (OpenAI) with the same two files.
- **Certificates.** Each certificate used in the proofs is checked twice: by Lean (`decide +kernel`) and by an independent Python program with exact arithmetic over the stated ring. A separate session wrote that program without access to the generators or to the earlier checkers. It identifies each data file by SHA-256 and checks all Brent equations; it found no failure.
- **Red team.** [TO FILL: red-team readings by Gemini 4 Neon, Claude Fable and GPT Astra and the answers to them.]

## I.6. AI provenance and human involvement

- **Mathematics.** Claude Fable (Anthropic) developed the geometric core construction and the construction theorem, i.e. the core-to-algorithm method and the net theorem. ChatGPT (OpenAI) contributed constructions, the certificates for widths 13, 16 (binary), 18 and 25, theoretical derivations for the lower bounds and literature comparisons. GPT Astra (OpenAI) derived Brent-equation inequalities used for the lower bounds and the linear combination behind 165/34, and reviewed the submission plan.
- **Lean and certificates.** Codex (OpenAI) produced the certificates for widths 14 to 17 and wrote most of the certificate and bound files in Lean. Claude Code (Claude Opus 5.5) wrote the Lean files of the construction theorem, one lower-bound file, the file for 165/34 and the Challenge and Solution files of this entry.
- **Review and coordination.** Gemini (Google) contributed literature research, Antigravity (Gemini) independent cross-readings and exploratory computations. A Claude Opus 5.5 companion session re-checked computations, kept the research log and wrote this text.
- **Human role.** Justus Jeserigk (ORCID 0000-0002-4796-075X) coordinated the project, assigned tasks, approved paid model requests and merged changes. No human mathematician took part in the research or the formalization or reviewed the proofs. Independent examination is welcome.

The attribution follows the repository log and pull requests; a file-level table is in the repository (`erkundung/stufe16/herkunftstabelle-pappus.md`).

## I.7. Open questions

Over GF(2), it is open whether savings over 5m start below width 16 and whether the limit is below 79/16. Under H_K the exact ranks at widths 25 and 99, and the gap between the lower and upper limiting coefficients, remain open.

## I.8. References

- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20(1), 30–36 (1971), doi:10.1137/0120004.
- J. Yang, New lower bounds on tensor rank of matrix multiplication with GPT-6, arXiv:2609.14393 (2026).
- A. Tsyganov, U. Parkina, S. Samsonov and M. Rakhuba, A lower bound for ⟨3,2,m⟩ matrix multiplication, arXiv:2609.22054 (2026).
- I. Dumitriu et al., Fast and stable arbitrary precision approximate matrix multiplication, arXiv:2610.13905 (2026).
- A. Rosowski, Fast commutative matrix algorithm, arXiv:1904.07683 (2019).
- L. Eriksson, Primal-dual moving-frame barriers, parity jumps, and constructive upper bounds for the tensor rank of ⟨3, 2, m⟩, AIRR working paper v1 (10 December 2026), https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/.
- A. Sedoglavic, Collection of fast matrix multiplication algorithms, https://fmm.univ-lille.fr/.
- A. Perminov, FastMatrixMultiplication, docs/ranks.md, https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md.
- Earlier entry from this repository: https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009.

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
