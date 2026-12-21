Außerhalb der Stufen, ungeprüft, kein Status.

# Eintragstext für Palomar: R(⟨3,2,9⟩) = 45 über jedem Körper (Fassung 1, Rohfassung)

Begleitchat, 21.12.2026, 03:15. Vorlage ist der Eintragstext der Stufe 17 (`erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`). Teil I ist der englische Eintrag, Teil II enthält Hinweise für die Bearbeitung.

Stellen in eckigen Klammern [OFFEN: …] füllt der Schlusslauf S18-06 aus den genannten Quellen. Alles andere ändert er nicht inhaltlich; hält er eine Aussage für falsch, begründet er das im Bericht.

---

# I. Registry entry

## Title

The tensor rank of 3×2 by 2×9 matrix multiplication is 45 over every field

## Abstract

For a field K, let R_K(⟨n,p,m⟩) denote the tensor rank of multiplying an n × p matrix by a p × m matrix over K, that is, the least number of products in a bilinear algorithm. We prove in Lean 4 with Mathlib that R_K(⟨3,2,9⟩) = 45 for every field K, with no condition on the characteristic.

The upper bound 45 is the classical construction of Hopcroft and Kerr (1971). The contribution is the lower bound 45. The strongest lower bound we found in the literature for this format is 44, from Yang's general bound R(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉ (arXiv:2609.14393); equality at m = 9 was expected under the Hopcroft–Kerr conjecture but, to our knowledge, not proved. This rests on a literature check of 20 December 2026 with the limitations stated in Section I.4.

The research and the formalization for this entry were carried out by AI systems; the work was coordinated by Justus Jeserigk. According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.

## I.1. Setting

For a field K, R_K(⟨n,p,m⟩) is the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t. Here A is an n × p matrix, B is a p × m matrix, α_t and β_t are K-linear forms, and the C_t are fixed n × m matrices. Linear operations are not counted. Border rank, symmetric rank and non-bilinear algorithms are not used.

In Lean the rank is `MatMulRank.tensorRank K n p m`, the infimum of the lengths of bilinear algorithms over `[Field K]`. The definition block is identical to the one of the earlier entries of this repository (checked in every CI build). There is no restriction on K beyond `[Field K]`.

Tensor rank is invariant under permuting the three dimensions of the format, so the result also gives R_K(⟨2,3,9⟩) = R_K(⟨9,2,3⟩) = 45 and the other orientations. These standard facts are not part of the registered statement.

## I.2. The registered statement

The theorem is stated in `lean/MatMulRank/ChallengeRankNine.lean` and proved in `lean/MatMulRank/SolutionRankNine.lean`.

- `MatMulRank.rank_three_two_nine_eq_45_all`: for every field K, R_K(⟨3,2,9⟩) = 45.

A one-line overview with a link to the proof and the lemmas that carry it is in `lean/palomarRankNine/OVERVIEW.md`.

## I.3. Methods

Only the statement above is registered and compared. This section summarizes the project's account of the imported proofs; Lean checks the proofs, not this summary. The lemmas named in `lean/palomarRankNine/OVERVIEW.md` are kernel-checked in the build but not registered. The lower bound starts from a decomposition of length 44 and derives a contradiction; no finite-field enumeration is used.

- **Upper bound.** Hopcroft and Kerr's construction: a decomposition of ⟨3,2,6⟩ with 30 products and of ⟨3,2,3⟩ with 15 products, placed on disjoint column blocks. All coefficients lie in {−1, 0, 1}. The identity over ℤ is checked by kernel computation (`decide +kernel`) and by a separate program (Section I.5).
- **Lower bound, 2 ≠ 0.** [OFFEN: Kurzbeschreibung aus `erkundung/steigung-150-31/lean/paket-7/` (Bericht zu `SmallRanksNine.lean`, Satz `rank_3_2_9`) und den dort genannten Quellen; im Stil von I.3 der Stufe 17, ohne Lean-Namen außer denen der Übersicht.]
- **Lower bound, characteristic 2.** [OFFEN: Kurzbeschreibung aus `paket-11/bericht-11.md` (`rank_3_2_9_of_noCaseA`, `NoCaseA`) und den Berichten `paket-a9-a/bericht-a9-a.md` bis `paket-a9-o/bericht-a9-o.md` (`noCaseA_charTwo`); als Überblick `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`.]
- **Combination.** `YangBounds.rank_3_2_9_all` distinguishes (2 : K) = 0 from (2 : K) ≠ 0 inside the proof; together with the upper bound this gives the registered equality.

## I.4. Relation to previous work

A literature check of 20 December 2026 (recorded in the repository in `lit/WACHE.md`) found no prior result that proves R_K(⟨3,2,9⟩) ≥ 45, over every field or over any particular field. The check has limits: Bläser's papers and Hopcroft–Kerr 1971 were read only as publisher abstracts (the 1969 technical report of Hopcroft and Kerr in the original scan); formulas from Nazarov were taken at second hand. It cannot exclude results outside the sources it examined.

- **Upper bound.** Hopcroft and Kerr (SIAM J. Appl. Math. 20, 1971) give R(⟨p,2,n⟩) ≤ ⌈(3pn + max(p,n))/2⌉, which is 45 at (p,n) = (3,9); they conjecture optimality. The Lille catalogue lists a decomposition of ⟨2,3,9⟩ with 45 products without a claim of minimality.
- **Lower bounds.** Yang (arXiv:2609.14393v3, Theorem 1) proves R(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉ over every field for m ≥ 3, which is 44 at m = 9. Bläser's rectangular bound (Comput. Complexity 8, 1999) gives at most 38 for this format in any orientation. Shitov's R(⟨2,2,m⟩) = ⌈7m/2⌉ with one substitution step gives 41. Over F₂, Ivanov (PALOMAR-2026-12-19-000146) gives 43. We found no bound of 45 in any source examined.
- **Our earlier entries.** Lower bounds for ⟨3,2,m⟩ registered earlier from this repository (slopes and families, PALOMAR-2026-12-16-000056 and earlier) give at most 44 at m = 9. [OFFEN: mit `lit/WACHE.md` und `pruefvermerke/README.md` abgleichen, ob das für alle eigenen Einträge gilt.]

## I.5. Formalization and verification

Toolchain: Lean 4 [OFFEN: Version], Mathlib [OFFEN: Commit], wie in `lean/palomarPlusOne/formalization.yaml`, sofern unverändert. The results below are recorded in the repository's GitHub Actions runs and checking reports; the statement and proof files alone do not establish them.

- **Port.** The proof uses 31 Lean files (13 469 lines) ported unchanged from the project's exploration packages, together with modules of earlier entries. Every ported file is compared with its source by SHA-256 in CI. In the 31 ported files, no `sorry`, no `native_decide` and no `axiom` declaration occur outside comments. The statement file has its `sorry` by design; outside the statement files, CI finds no `sorry` in the project.
- **Axioms.** `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound`.
- **Comparator.** The Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa. A control run with `Classical.choice` removed from the permitted axioms is rejected, as intended.
- **Independent replay.** `leanchecker` replays all [OFFEN: Zahl aus dem Schlusslauf] modules of the Lean project, with `--fresh` on the solution module.
- **Characteristic probe.** The statement is instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`; the probe also derives that a bilinear algorithm of length 45 exists and none of length 44 exists over each of these fields.
- **Final run.** [OFFEN: Commit, Läufe und Bericht aus S18-06.]
- **Statement check.** Two AI readers compared the Lean statement with its intended meaning, independently and without the project history: a fresh Claude Code session in a reviewer role (Claude Opus 5.5) and GPT 6.2 Sol (OpenAI). Both confirmed it. This check covers the statement, not the proof, which rests on the Lean kernel.
- **Second checking program.** For the decomposition with 45 products behind the upper bound, a Python program with integer arithmetic, written by a fresh Claude Code session (Claude Opus 5.5) without access to generators or earlier checkers, checked all 2 916 Brent equations for ⟨3,2,9⟩ over ℤ on two separately written computations, and confirmed that the Lean tables describe the same products as the project's data file. The 30-product part had already been accepted by two independent checking programs earlier in the project.
- **Red-team readings.** [OFFEN: nach der Red-Team-Runde.]

## I.6. AI provenance and human involvement

The mathematical arguments and all Lean proofs of this entry were produced by AI systems. [OFFEN: Modelle je Teil des Beweises aus den Paketberichten, wie I.6 der Stufe 17: untere Schranke bei 2 ≠ 0; Charakteristik 2 (Rahmen, Fallanalyse, `NoCaseA`); Lean-Bauplan; Lean-Beweise.] A Claude companion session (Claude Opus 5.5, in the Claude app) drafted this text and coordinated the stage-18 tasks. Statement checks were done by a fresh Claude Code session and by GPT 6.2 Sol (Section I.5). Justus Jeserigk (a physician, not a mathematician) coordinated the work and made the decisions about scope and submission. According to the project's records, no human wrote or checked the mathematical arguments of this entry or its Lean proofs; this does not concern the external results and libraries cited here.

## I.7. Open questions

- For which m does R_K(⟨3,2,m⟩) equal the Hopcroft–Kerr value 5m over every field? It does for 3 ≤ m ≤ 9 (m = 7, 8 and 9 from this repository) and fails for m = 16, where the rank is 79 (PALOMAR-2026-12-16-000056). The cases 10 ≤ m ≤ 15 are open. [OFFEN: Belege für m = 7 und 8 und die Angabe zu m = 16 mit `pruefvermerke/README.md` abgleichen.]

## I.8. References

- J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6, arXiv:2609.14393 (v3, 12 Oct 2026).
- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20 (1971), 30–36; technical report TR 69-44, Cornell University (1969).
- M. Bläser, Lower bounds for the multiplicative complexity of matrix multiplication, Comput. Complexity 8 (1999).
- Y. Shitov, Determining the tensor rank of 2×2×m matrix multiplication, preprint, 30 Aug 2026, doi:10.13140/RG.2.2.29432.61441.
- A. Ivanov, Distinguishing fields by matrix multiplication rank, github.com/AIV5/mmfield, PALOMAR-2026-12-19-000146.
- Lille catalogue of fast matrix multiplication algorithms, fmm.univ-lille.fr, entry 2×3×9.
- J. Jeserigk (AI-assisted), earlier entries of this repository: [OFFEN: Titel und IDs aus `pruefvermerke/README.md`, mindestens PALOMAR-2026-12-16-000056 und PALOMAR-2026-12-19-000180].

---

# II. Hinweise für die Bearbeitung (nicht öffentlich)

- **Quellen für I.4:** `erkundung/stufe18/s18-02-literaturwache.md` (Pull Request 1753). Der Schlusslauf überträgt sie nach `lit/WACHE.md`; danach verweist der Text auf `lit/WACHE.md`.
- **I.7:** Die Frage zu m = 10 bis 12 über F₂ ist bewusst weggelassen; die F₂-Ergebnisse kommen in einen eigenen späteren Eintrag (Entscheidung von Justus, 20.12.2026). Der Satz zu m = 16 stützt sich auf B-043 (Pappus-Eintrag); vor der Einreichung prüfen, ob 79 dort über jedem Körper steht.
- **Neuheit:** keine pauschale Neuheitsaussage (Protokoll 0.22, Stufe 18, „Literaturwache“). Der Abstract sagt „to our knowledge, not proved“ mit Verweis auf I.4.
- **Länge:** `project.description` höchstens 10 000 Zeichen; nach dem Füllen nachzählen.
- **Nicht im Text:** F₂-Ergebnisse für m ≥ 10, das Kubik-Lemma, ⟨3,2,17⟩ über F₂.
