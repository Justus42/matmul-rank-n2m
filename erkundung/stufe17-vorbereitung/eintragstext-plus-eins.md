Außerhalb der Stufen, ungeprüft, kein Status.

# Eintragstext für Palomar: plus eins für ganze Familien (Fassung 2)

Begleitchat, 16.12.2026, 23:45. Erste Fassung, Vorlage ist der Pappus-Eintrag (`erkundung/stufe16/eintragstext-pappus.md`). Teil I ist der englische Eintrag, Teil II enthält Hinweise für die Bearbeitung.

Bevor der Text fertig ist, sind noch nötig:
- die endgültigen Satznamen aus der Aufräumrunde;
- die Literaturwache der Stufe 17;
- die Ergänzung von „Methods“ aus den Paketberichten;
- die Red-Team-Runden.

Stellen in eckigen Klammern [OFFEN: …] sind noch zu füllen oder zu prüfen. Die Neuheitsabgrenzung in I.4 beruht auf der Vorarbeit ohne Status (Teil II) und auf einer kurzen Websuche des Begleitchats vom 16.12.2026.

---

# I. Registry entry

## Title

Lower bounds one above the known general bounds for the tensor rank of rectangular matrix multiplication, over every field

## Abstract

For a field K, write R_K(⟨n,p,m⟩) for the tensor rank of the multiplication of an n × p matrix by a p × m matrix over K, that is, the least number of products in a bilinear algorithm. We prove five statements in Lean 4 with Mathlib. Four of them hold over every field, without any condition on the characteristic.

First, R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 for all 4 ≤ n ≤ m. This is one more than the general bound of Yang (2026). Second, R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for all 4 ≤ n ≤ m and p ≥ 3. This is one more than the bound claimed by Stapleton (2026), and in particular it re-establishes that claim with a machine-checked proof. Third, R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 5, one more than Stapleton's claimed 6m + 1. Combined with known bounds for m ≤ 4 (Section I.4), some of them not yet refereed and none part of our formalization, this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1.

The constant in the first statement cannot be improved in general. R_K(⟨4,2,4⟩) = 26 over every field (registered earlier, PALOMAR-2026-11-26-000064), and our fifth statement gives R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0. Both values meet the bound (n+2)m + n − 2 exactly.

In parts of these ranges, stronger bounds are known (Section I.4). The statements are new as general bounds over every field, not as values for every individual format.

The research and the formalization were carried out by AI systems, coordinated by Justus Jeserigk. No human wrote or reviewed the mathematical arguments or the Lean proofs.

## I.1. Setting

For a field K, R_K(⟨n,p,m⟩) is the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t. Here A is an n × p matrix, B is a p × m matrix, α_t and β_t are K-linear forms, and the C_t are fixed n × m matrices. Each product multiplies one linear form in A by one linear form in B. Linear operations are not counted. Border rank, symmetric rank and non-bilinear algorithms are not used.

In Lean the rank is `MatMulRank.tensorRank K n p m`, the infimum of the lengths of bilinear algorithms over `[Field K]`. The definition block is identical to the one of the earlier entries of this repository. Beyond `[Field K]`, the only restriction on K is the explicit hypothesis `(2 : K) ≠ 0` in statement 5.

Tensor rank is invariant under permuting the three dimensions of the format. The registered statements use the orientation given. Comparisons with other orientations use this standard invariance, which is not registered here.

## I.2. The registered statements

The five theorems are stated in `lean/MatMulRank/ChallengePlusOne.lean` and proved in `lean/MatMulRank/SolutionPlusOne.lean`.

1. `MatMulRank.yang_plus_one_all`: for every field and all 4 ≤ n ≤ m, (n+2)m + n − 2 ≤ R_K(⟨n,2,m⟩).
2. `MatMulRank.stapleton_plus_one_all`: for every field, all 4 ≤ n ≤ m and p ≥ 3, (n+p)m + n − 1 ≤ R_K(⟨n,p,m⟩).
3. `MatMulRank.plus_one_bundle`: for every field, all 4 ≤ n ≤ m and p ≥ 2, (n+p)m + n − 2 + [p ≥ 3] ≤ R_K(⟨n,p,m⟩), where [p ≥ 3] is 1 if p ≥ 3 and 0 otherwise. This is statements 1 and 2 in one formula.
4. `MatMulRank.three_three_plus_one_ge_five`: for every field and every m ≥ 5, 6m + 2 ≤ R_K(⟨3,3,m⟩).
5. `MatMulRank.rank_four_two_five_eq_32`: if 2 ≠ 0 in K, R_K(⟨4,2,5⟩) = 32.

Natural-number subtraction does not truncate in statements 1 to 3, because n ≥ 4. A one-line overview per theorem, with its range, a link to its proof and the lemma that carries it, is in `lean/palomarPlusOne/OVERVIEW.md`.

## I.3. Methods

Only the five statements above are registered and compared. The lemmas named here are kernel-checked in the build but not registered. All three lower bounds work with a fixed decomposition of the assumed length and derive a contradiction; no finite-field enumeration is used.

- **Statement 1.** The proof follows Yang's normal form for ⟨n,2,m⟩ (arXiv:2609.14393): after a generic change of bases, the decomposition defines a pair of subspaces of K^r whose dimensions are governed by Yang's inequalities. To exclude length (n+2)m + n − 3, we add a finer accounting: a "star rank" over the first input row, a common kernel of the remaining rows, and a chain of three subspaces. The proof splits into three cases:
  - n ≥ 5, including the square case n = m;
  - n = 4 and m ≥ 6;
  - the base cases ⟨4,2,4⟩ = 26 (our earlier entry PALOMAR-2026-11-26-000064) and ⟨4,2,5⟩ ≥ 32.
- **Statement 2.** The same frame, extended to inner dimension p, gives three estimates:
  - a multiplication budget for products of subspaces;
  - a bound in the dual space;
  - an inclusion obtained from all p − 1 inner slices at once.
  
  Together they re-derive Stapleton's main inequality without dividing by a coordinate. One more product is gained from two further estimates: a residual budget on a Segre slice and a barrier that rules out two common kernels. Apart from a few small cases, which use the same estimates with a pencil normal form, the final case analysis is arithmetic.
- **Statement 4.** The proof works at a generic point of the decomposition and studies a chain of subspaces built from the decomposition, with a closure operation that raises the degree by one. A dimension count over this chain excludes most numerical profiles. The remaining profiles are excluded by two lemmas: one produces a subspace defined over K, and the other bounds the rank of the projected rows. For m = 5 and m = 6 two further steps are needed:
  - an analysis of equality in the closure, which leaves a last layer of dimension at most one;
  - a common polynomial representation of the projected rows, which bounds a quotient by m + 2.
- **Statement 5.** The upper bound uses the decomposition of ⟨2,4,5⟩ with 32 products found by AlphaEvolve (Novikov et al., arXiv:2506.13131; data from github.com/google-deepmind/alphaevolve_results, Apache-2.0 / CC-BY-4.0). Its coefficients lie in ℤ[1/2]. In Lean it is transposed to ⟨4,2,5⟩, scaled to integer tables with a common factor 1/8, and checked by kernel computation (`decide +kernel`) as an identity over ℤ. An independent exact program checks the original data and the Lean tables and confirms that both describe the same 32 products. The lower bound 32 is statement 1 at n = 4, m = 5.

## I.4. Relation to previous work

A literature check of 17 December 2026 (recorded in the repository in `lit/WACHE.md`) found no prior result that proves statement 1, 2 or 4 on its whole range over every field. The closest prior results we found that cover the whole range are each one weaker.

- **⟨n,2,m⟩.** Yang (arXiv:2609.14393v3) proves (n+2)m + n − 3 for m ≥ n ≥ 4 over arbitrary fields. Statement 1 adds one. Apart from our own earlier exact value R(⟨4,2,4⟩) = 26, we found no bound that equals or exceeds statement 1 on any part of its range, over any field. Statement 1 is attained at (n,m) = (4,4) over every field (PALOMAR-2026-11-26-000064) and at (4,5) whenever 2 ≠ 0 (statement 5), so the additive constant is optimal there.
- **⟨n,p,m⟩, p ≥ 3.** Stapleton (Zenodo 24732045, 2026, Theorem B) proves (n+p)m + n − 2 on the same range. Statement 2 adds one. The bound is asymmetric in (n,p,m) and strongest after permuting a format to 3 ≤ p ≤ n ≤ m with n ≥ 4. For p > m, Bläser's rectangular bound lk + kr + l − k + r − 3 (Comput. Complexity 8, 1999) is stronger on the literal triple. Sources differ on whether Bläser states this bound over every field or over algebraically closed fields. Since R_K ≥ R_K̄ for the algebraic closure K̄ of K, a lower bound proved over every algebraically closed field holds over every field. Statement 2 is not new on its whole range. Bounds that equal or exceed it are known:
  - over every field: Peng and Wu (manuscript of 9 December 2026, github.com/zxcipo753/all-field-matmul-lower-bounds, Theorem 1.1) at ⟨4,3,4⟩ (32 > 31) and ⟨4,4,4⟩ (37 > 35);
  - over every field: Bläser's 5/2 n² − 3n (FOCS 1999) for square formats from n = 8 on;
  - in characteristic 0: Landsberg (SIAM J. Comput. 2014) for ⟨m,n,n⟩ with 8 ≤ m ≤ n;
  - over GF(2): Wu and Peng (Zenodo 24836644) with R(⟨3,4,4⟩) ≥ 32 and R(⟨4,4,4⟩) ≥ 39, and a lower bound of 43 at ⟨4,4,5⟩, equal to statement 2.
- **⟨3,3,m⟩.** Over every field, the previously known general bounds for ⟨3,3,m⟩ are Bläser's 2mn + 2n − m − 2 for ⟨n,m,n⟩ (J. Complexity 19, 2003), which gives 5m + 4 for ⟨3,m,3⟩, and Stapleton's 6m + 1 (Theorem A). We found no bound that equals or exceeds statement 4 for any m ≥ 5, over any field, including GF(2). For m ≤ 4, known bounds (including manuscripts and repositories that have not been refereed) give at least 6m + 2 over every field; they are not part of our formalization:
  - m = 1: 9 (the rank of matrix–vector multiplication);
  - m = 2: R(⟨3,3,2⟩) ≥ 14 (Bläser 1999, rectangular bound);
  - m = 3: ⟨3,3,3⟩ ≥ 21 (Ivanov 2026, github.com/AIV5/mmrank21);
  - m = 4: ⟨3,3,4⟩ ≥ 26 (Peng and Wu, Theorem 1.1).
  
  Together with statement 4 this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1; for m ≤ 4 this rests on the external results above. Over GF(2) stronger values are known for small m: R(⟨3,3,3⟩) = 23 (Tomar, arXiv:2610.11823) and R(⟨3,3,4⟩) ≥ 28 (Sun, github.com/Lotus-in-Igne/rank334-f2, 3 December 2026).
- **⟨4,2,5⟩.** The rank 32 over fields with 2 ≠ 0 combines AlphaEvolve's decomposition with statement 1. In characteristic 2 the rank is 32 or 33; we know of no decomposition with 32 products there, and the upper bound 33 goes back to Hopcroft and Kerr (1971).

## I.5. Formalization and verification

The five statements are stated in `lean/MatMulRank/ChallengePlusOne.lean` (128 lines, imports only Mathlib, defines `BilinearAlgorithm` and `tensorRank` itself) and proved in `lean/MatMulRank/SolutionPlusOne.lean`. Toolchain: Lean 4 `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

- **Port.** The proof uses 62 Lean files ported unchanged from the project's exploration package; every file is compared with its source by SHA-256 in CI. No `sorry`, no `native_decide` and no `axiom` declaration occur outside comments; `decide +kernel` occurs once, in the integer check of the rank-32 decomposition.
- **Axioms.** `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound` for each of the five theorems.
- **Comparator.** The Challenge/Solution pair passes the Comparator with the Lean kernel and with NanoDa; a deliberately altered statement is rejected.
- **Independent replay.** `leanchecker` replays every module of the project, with `--fresh` on the solution module.
- **Characteristic probe.** All five statements are instantiated over `ZMod 2`, `ZMod 3` and `ZMod 5`.
- **Final run.** On commit `db7b16e61a20d8bff30e0326b8e5f6449e40ab77` of branch `stufe17`: Lean build (run 50034335121), Comparator (run 50034335022), second run (run 50034340540) and second run of an earlier entry (run 50034420770), all successful. Details: `lean/prosa/s17_06_schlusslauf.md`.
- **Statement check.** Two readers compared each Lean statement with its intended meaning, independently and without the project history: a fresh Claude Code session in a reviewer role and GPT 6.2 Sol (OpenAI). Both confirmed all five statements.
- **Second checking program.** For the rank-32 decomposition behind statement 5, an independent Python program with exact rational arithmetic, written without access to the Lean tables or earlier checkers, verified all 1600 Brent equations, both for the source data and for the Lean tables.

## I.6. AI provenance and human involvement

The mathematical arguments and all Lean proofs were produced by AI systems: Claude (Opus 5.5 in Claude Code; Fable in the Claude app), GPT models from OpenAI (in Codex, including GPT 6.3 Astra), OpenAI ChatGPT (dot assistant; exact model version not verified) and Gemini 4 Neon (in Antigravity). Statement checks were done by a fresh Claude session and by GPT 6.2 Sol, independently and without the project history. Justus Jeserigk (a physician, not a mathematician) coordinated the work and made the decisions about scope and submission. No human wrote or checked the mathematical arguments or the Lean proofs. By statement:
- Statement 1: proof drafts by OpenAI ChatGPT (dot assistant; exact model version not verified) for n ≥ 5, for n = 4 with m ≥ 6 and for ⟨4,2,5⟩ ≥ 32; one step of the last was repaired by Claude Code (Opus 5.5).
- Statement 2: proof draft by OpenAI ChatGPT (dot assistant).
- Statement 3: combination of statements 1 and 2 in Lean.
- Statement 4: proof draft by Claude Fable for m ≥ 7, cross-read by Gemini 4 Neon; GPT 6.3 Astra (in Codex) for m = 5 and m = 6.
- Statement 5: the decomposition found by AlphaEvolve (see I.3), together with statement 1.

All Lean proofs were written by Claude Code (Opus 5.5).

## I.7. Open questions

- Is (n+p)m + n − 1 attained for some format with p ≥ 3?
- What is R(⟨3,3,m⟩) for m ≥ 5? Statement 4 gives 6m + 2; the known upper bounds are larger.
- Does the method give 6m + 3 for ⟨3,3,m⟩ when m is large?
- What is R(⟨4,2,5⟩) in characteristic 2, 32 or 33?

## I.8. References

- J. Yang, New lower bounds on tensor rank of (n,2,m) matrix multiplication, arXiv:2609.14393 (v3, 12 Oct 2026).
- M. Drake Stapleton, Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds: R_K(⟨3,3,m⟩) ≥ 6m + 1 and R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2 (Paper 68), Zenodo 24732045, 2026.
- M. Bläser, Lower bounds for the multiplicative complexity of matrix multiplication, Comput. Complexity 8 (1999); A 5/2 n² lower bound for the rank of n×n matrix multiplication over arbitrary fields, FOCS 1999; On the complexity of the multiplication of matrices of small formats, J. Complexity 19 (2003).
- J. M. Landsberg, New lower bounds for the rank of matrix multiplication, SIAM J. Comput. 43 (2014).
- Q. Peng and P. Wu, All-field lower bounds for three small matrix multiplication tensors, manuscript, 9 Dec 2026, github.com/zxcipo753/all-field-matmul-lower-bounds.
- P. Wu and Q. Peng, Lower bounds of 32 and 39 for binary matrix multiplication, Zenodo 24836644, 2026.
- A. Ivanov, mmrank21 (Lean proof of R(⟨3,3,3⟩) ≥ 21), github.com/AIV5/mmrank21, 2026.
- T. S. Tomar, arXiv:2610.11823 (2026), and hexagon:2611.00372.
- W. Sun, A lower bound of 28 for binary 3×3 by 3×4 matrix multiplication, github.com/Lotus-in-Igne/rank334-f2, 3 Dec 2026.
- A. Novikov et al., AlphaEvolve: A coding agent for scientific and algorithmic discovery, arXiv:2506.13131 (2025).
- J. E. Hopcroft and L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20 (1971).
- J. Jeserigk (AI-assisted), The tensor rank of 4×2×4 matrix multiplication is 26 over every field, PALOMAR-2026-11-26-000064.

---

# II. Hinweise für die Bearbeitung (nicht öffentlich)

- **Vorarbeit für I.4, ohne Status:**
  - `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md` (dort [PW], [WP], [I], [Sun]);
  - `erkundung/format-npm/chatgpt-literaturwache-445.md`;
  - `erkundung/opus-grenzverschiebung.md` §5.
- **Websuche des Begleitchats vom 16.12.2026:**
  - Ivanov, ⟨3,3,3⟩ ≥ 21 über jedem Körper: Lean-Repo AIV5/mmrank21, laut whataifound.org bei Palomar registriert; zitiert in arXiv:2611.31155.
  - Über GF(2) ist R(⟨3,3,3⟩) = 23 (Tomar, arXiv:2610.11823).
  
  Beides muss die Literaturwache bestätigen.
- **Die Zahl 365 von 391** in I.4 ist ein Ergebnis ohne Status (#1394, nicht gegengelesen). Sie bleibt nur, wenn die Literaturwache sie trägt, sonst entfällt sie.
- **Länge:** `project.description` hat höchstens 10 000 Zeichen. Die Fassung 1 ist kürzer als der Pappus-Text, sollte also passen. Nach dem Füllen nachzählen.
- **Die Formulierung „one above the known general bounds“ im Titel** ist Absicht. Sie behauptet keine Neuheit für jedes einzelne Format.
- **Nicht im Text:** A₉ bis A₁₁, Stapleton + 2, ⟨5,2,5⟩, 6m + 3. Diese Dinge kommen in einen späteren Eintrag oder bleiben in der Erkundung.
- **Übersicht je Satz** (Dot, 16.12.): `lean/palomarPlusOne/OVERVIEW.md` mit je einer Zeile pro Satz: exakte Aussage, Bereich, Lean-Link, entscheidendes Lemma. „Methods“ (I.3) verweist darauf und nennt je Satz dasselbe Lemma. Die Zuordnung alt → neu aus der Aufräumrunde ist die Vorlage.
- **Deep Research, 17.12.** (`erkundung/literatur/gemini-deep-research-plus-eins-2026-12-17.pdf`, ohne Status). Daraus übernommene Korrekturen:
  - ~~Sun und Peng–Wu nicht auffindbar~~: **berichtigt am 17.12., 9:00.** Beide Quellen sind öffentlich, Dot hat sie gefunden, und der Begleitchat hat sie nachgesehen:
    - Peng–Wu: Manuskript vom 9.12., Theorem 1.1, über jedem Körper ⟨3,3,4⟩ ≥ 26, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 37;
    - Sun: Repo vom 3.12., Lean-Satz `bilinear_rank_ge_28`.
  - Für Satz 2 wird die Orientierung 3 ≤ p ≤ n ≤ m genannt.
  - Neu aufgenommen sind die GF(2)-Werte von Wu und Peng.
- **Fassung 2, 17.12., 10:30:**
  - I.3 aus den Paketberichten gefüllt (`erkundung/n2n/lean/paket-buendel/bericht.md`, `erkundung/format-npm/lean/paket-stapleton/bericht.md`, `bericht-333.md`, `pruefer/zweitpruefung-s17/bericht.md`);
  - I.4 nach der Literaturwache S17-05 (`lit/WACHE.md`, Pull Request 1448): Stapletons Theoreme A und B belegt, die GF(2)-Gleichheit bei ⟨4,4,5⟩, Landsberg bei ⟨m,n,n⟩;
  - die Zahl 365 von 391 gestrichen, weil die Wache sie nicht trägt; ebenso die ungeprüfte Angabe zu wbeni95;
  - I.6 auf Englisch, I.8 als Liste.
  
  Gegenlesung durch Gemini 4 Neon über die Bridge (Freigabe Justus, 10:08).
- **Neon-Gegenlesung von I.4, 17.12., 11:15** (Batch, Freigabe Justus; `gemini/neon-gegenlesung-eintragstext-i4.md`): Neon hat alle Zahlen bestätigt. Von seinen neun sprachlichen Befunden sind alle eingearbeitet:
  - **Bläser:** Der Satz zum algebraischen Abschluss war zu weit gefasst. Er gilt nur, wenn die Schranke über jedem algebraisch abgeschlossenen Körper bewiesen ist. Jetzt steht er als Bedingung da.
  - **(4,5):** Gleichheit gilt nur bei 2 ≠ 0.
  - **Band um die Diagonale:** gestrichen, weil im Text nicht belegt.
  - **„published“:** gestrichen, denn Peng–Wu und Ivanov sind nicht begutachtet.
  - **Wu–Peng bei ⟨4,4,5⟩:** ist eine Untergrenze 43, keine Gleichheit des Rangs.
  - **Abschwächungen:** drei Behauptungen über das, was es nicht gibt, sind jetzt vorsichtiger formuliert.
  
  Der frühere Vollauftrag an Neon (Batch, Denkbudget 32.000 Tokens) kam ohne Text zurück (etwa 0,25 US-$). Ein erster direkter Aufruf brach mit HTTP 524 ab; die Kosten dafür sind unbekannt.
- **Abgleich mit S17-06, 17.12., 12:45** (Meldung der Sitzung zu Pull Request 1457):
  - **I.3:** „over K or over a rational function field K(z)“ gestrichen. Die Basisfälle ⟨4,2,4⟩ und ⟨4,2,5⟩ arbeiten in Lean über dem algebraischen Abschluss (Krulls Höhensatz, Nullstellensatz).
  - **I.8:** Stapletons Titel aus `lit/WACHE.md` übernommen. Den Vornamen „D.“ habe ich aus dem Namen der Projektseite auf interplane.io erschlossen; er ist nicht nachgesehen. Die Bläser-Titel bestätigt die Wache über Semantic Scholar.
  - **I.6:** Dot steht jetzt als „OpenAI ChatGPT (dot assistant; exact model version not verified)“ da, im Wortlaut, den Dot selbst vorgeschlagen und Justus weitergegeben hat.
- **Abgleich mit S17-06, 17.12., 17:15** (Bericht `lean/prosa/s17_06_schlusslauf.md` §7, Pull Request 1482):
  - **Autorname:** „M. Drake Stapleton“. So steht er auf der Projektseite interplane.io/drakestapleton/paper68-matmul-universal-lb („Authored by M. Drake Stapleton“). Mein „D.“ aus Fassung 2 war falsch.
  - **I.3, Satz 4:** die Angabe K(z₁, z₂) entfernt, die die Sitzung als ungenau gemeldet hat.
  - **Zuordnung:** Die Entwürfe mit dem Präfix `chatgpt-` stammen alle aus Justus' ChatGPT, also von „OpenAI ChatGPT (dot assistant)“. In der YAML wird das bei der Nacharbeit nach dem Red-Team vereinheitlicht.
- **I.5 und I.6 gefüllt, 17.12., 17:45:** I.5 aus dem Schlusslauf S17-06 (`lean/prosa/s17_06_schlusslauf.md`) und den Berichten S17-01 bis S17-05; I.6 mit der Herkunft je Satz nach der YAML. Alle Entwürfe aus ChatGPT stehen dort als „OpenAI ChatGPT (dot assistant)“.
