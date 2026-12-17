Außerhalb der Stufen, ungeprüft, kein Status.

# Eintragstext für Palomar: plus eins für ganze Familien (Fassung 1)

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

First, R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 for all 4 ≤ n ≤ m. This is one more than the general bound of Yang (2026). Second, R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for all 4 ≤ n ≤ m and p ≥ 3. This is one more than the bound claimed by Stapleton (2026), and in particular it re-establishes that claim with a machine-checked proof. Third, R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 5, one more than Stapleton's claimed 6m + 1. Combined with published bounds for m ≤ 4 (Section I.4), which are not part of our formalization, this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1.

The constant in the first statement cannot be improved in general. R_K(⟨4,2,4⟩) = 26 over every field (registered earlier, PALOMAR-2026-11-26-000064), and our fifth statement gives R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0. Both values meet the bound (n+2)m + n − 2 exactly.

In parts of these ranges, stronger bounds are known (Section I.4). The statements are new as general bounds over every field, not as values for every individual format.

The research and the formalization were carried out by AI systems, coordinated by Justus Jeserigk. No human wrote or reviewed the mathematical arguments or the Lean proofs.

## I.1. Setting

For a field K, R_K(⟨n,p,m⟩) is the least number r of products in a bilinear algorithm A·B = Σ_{t<r} α_t(A) β_t(B) C_t. Here A is an n × p matrix, B is a p × m matrix, α_t and β_t are K-linear forms, and the C_t are fixed n × m matrices. Each product multiplies one linear form in A by one linear form in B. Linear operations are not counted. Border rank, symmetric rank and non-bilinear algorithms are not used.

In Lean the rank is `MatMulRank.tensorRank K n p m`, the infimum of the lengths of bilinear algorithms over `[Field K]`. The definition block is identical to the one of the earlier entries of this repository. Beyond `[Field K]`, the only restriction on K is the explicit hypothesis `(2 : K) ≠ 0` in statement 5.

Tensor rank is invariant under permuting the three dimensions of the format. The registered statements use the orientation given. Comparisons with other orientations use this standard invariance, which is not registered here.

## I.2. The registered statements

[OFFEN: Namen nach der Aufräumrunde]

1. `MatMulRank.yang_plus_one_all`: for every field and all 4 ≤ n ≤ m, (n+2)m + n − 2 ≤ R_K(⟨n,2,m⟩).
2. `MatMulRank.stapleton_plus_one_all`: for every field, all 4 ≤ n ≤ m and p ≥ 3, (n+p)m + n − 1 ≤ R_K(⟨n,p,m⟩).
3. `MatMulRank.plus_one_bundle`: for every field, all 4 ≤ n ≤ m and p ≥ 2, (n+p)m + n − 2 + [p ≥ 3] ≤ R_K(⟨n,p,m⟩), where [p ≥ 3] is 1 or 0. This is statements 1 and 2 in one formula.
4. `MatMulRank.three_three_plus_one_ge_five`: for every field and every m ≥ 5, 6m + 2 ≤ R_K(⟨3,3,m⟩).
5. `MatMulRank.rank_four_two_five_eq_32`: if 2 ≠ 0 in K, R_K(⟨4,2,5⟩) = 32.

Natural-number subtraction does not truncate in statements 1 to 3, because n ≥ 4.

## I.3. Methods

Only the five statements above are registered and compared. The lemmas named here are kernel-checked in the build but not registered. [OFFEN: aus den Paketberichten ergänzen, je ein Absatz:]

- **Statement 1.** [OFFEN: Rechteck-, Quadrat- und n = 4-Pakete; B-034 und ⟨4,2,5⟩ ≥ 32 als Bausteine.]
- **Statement 2.** [OFFEN: Normalform, Dualinklusion, Restbudget auf einem Segre-Schnitt, Zweikernbarriere; Bündelung mit Statement 1.]
- **Statement 4.** The proof passes to a generic point over K(z₁, z₂) and studies a chain of subspaces built from the decomposition. Three components complete the argument:
  - a dimension count for this chain;
  - two lemmas, one giving a subspace defined over K and one bounding the rank of projected rows;
  - for m = 5 and 6, an equality analysis of the chain and a common polynomial representation of the projected rows. [OFFEN: an die Lean-Namen anpassen.]
- **Statement 5.** The upper bound uses a decomposition of length 32 found by AlphaEvolve (Novikov et al., 2025), published under Apache-2.0 and CC-BY-4.0. The coefficients lie in ℤ[1/2]. Its correctness is checked in Lean by kernel computation, and the lower bound comes from statement 1 at n = 4, m = 5. [OFFEN: Koeffizientenbereich und Prüfweg aus dem Paketbericht bestätigen.]

## I.4. Relation to previous work

- **⟨n,2,m⟩.** Yang (arXiv:2609.14393) proves (n+2)m + n − 3 for m ≥ n ≥ 4 over arbitrary fields. Statement 1 adds one. At (n,m) = (4,4) and (4,5), statement 1 is attained, so the additive constant is optimal there.
- **⟨n,p,m⟩, p ≥ 3.** Stapleton (Zenodo 24732045, 2026) claims (n+p)m + n − 2. Statement 2 adds one, with a machine-checked proof. The bound is asymmetric in (n,p,m) and is strongest after permuting a format to 3 ≤ p ≤ n ≤ m; our novelty claim refers to this orientation. For p > m, Bläser's lk + kr + l − k + r − 3 (1999, Comput. Complexity 8) is stronger on the literal triple. Stronger bounds are also known in parts of the range 3 ≤ p ≤ n ≤ m:
  - over every field: Bläser's 5/2 n² − 3n for square formats from n = 8 on (Bläser 1999, FOCS), and its substitution lifts to some near-cubic formats, beginning at ⟨10,10,11⟩;
  - over ℂ: Landsberg (2014) for ⟨n,n,n⟩ with n ≥ 8, for ⟨m,p,m⟩ with 8 ≤ p ≤ m, and for ⟨n,n,m⟩ with n ≥ 8 and m ≤ 2n − 8;
  - over every field: Peng and Wu (manuscript of 9 December 2026, github.com/zxcipo753/all-field-matmul-lower-bounds), R(⟨3,4,4⟩) ≥ 32 and R(⟨4,4,4⟩) ≥ 37, stronger than statement 2 at ⟨4,3,4⟩ (31) and ⟨4,4,4⟩ (35);
  - over GF(2): Wu and Peng (Zenodo 24836644, 2026), R(⟨3,4,4⟩) ≥ 32 and R(⟨4,4,4⟩) ≥ 39; Tomar (hexagon:2611.00372) gives 31 and 35.
  
  [OFFEN: Grenzen aus der Deep-Research-Karte, ohne Status, durch die Literaturwache der Stufe bestätigen. Die Zahl 365 von 391 (#1394) nur, wenn die Wache sie trägt.]
- **⟨3,3,m⟩.** Over every field, the previously known general bounds for ⟨3,3,m⟩ are Bläser's 2mn + 2n − m − 2 for ⟨n,m,n⟩, m ≥ n ≥ 3 (Bläser 2003), which gives 5m + 4 for ⟨3,m,3⟩, and Stapleton's claimed 6m + 1. For small m the following is known over every field:
  - ⟨3,3,3⟩ ≥ 21 (Ivanov 2026, Lean, github.com/AIV5/mmrank21);
  - ⟨3,3,4⟩ ≥ 26 (Peng and Wu, manuscript of 9 December 2026, Theorem 1.1);
  - m = 1, 2: 9 (trivial) and 15 ≥ 14 (Bläser 1999, rectangular bound; Hopcroft–Kerr scheme for ⟨2,3,3⟩).
  
  Statement 4 continues this for m ≥ 5. Over GF(2) stronger values are known for small m, for example R(⟨3,3,3⟩) = 23 (Tomar, arXiv:2610.11823) and R(⟨3,3,4⟩) ≥ 28 (Sun, github.com/Lotus-in-Igne/rank334-f2, 3 December 2026, Lean theorem `bilinear_rank_ge_28`; previously 27 by Tomar). No bound reaching 32 for ⟨3,3,5⟩ or 38 for ⟨3,3,6⟩ is known over any field.
- **⟨4,2,5⟩.** The rank 32 over fields with 2 ≠ 0 combines AlphaEvolve's decomposition with statement 1. In characteristic 2 the rank is 32 or 33; the upper bound 33 is Hopcroft–Kerr (1971). AlphaEvolve's decomposition has coefficients in ℤ[1/2] and, by a public check (wbeni95/complexity-pairs-dataset), has no 2-integral equivalent form. [OFFEN: diese Angabe prüfen.]

## I.5. Formalization and verification

[OFFEN: nach dem Schlusslauf, Muster Pappus I.5: Lean-Version, Mathlib-Stand, Axiome (`propext`, `Classical.choice`, `Quot.sound`), Comparator mit NanoDa, Probe über ZMod 2, 3, 5, Abhängigkeitsliste.]

## I.6. AI provenance and human involvement

[OFFEN: nach Herkunftstabelle wie in Stufe 16. Beteiligt waren:]
- Claude (Opus 5.5, Fable 5) in Claude Code und in der Claude-App;
- GPT 6.x über ChatGPT und Codex (Astra);
- Gemini 4 Neon über Antigravity.

Koordination: Justus Jeserigk, Arzt, kein Mathematiker. Kein Mensch hat die Argumente oder die Lean-Beweise geschrieben oder geprüft.

## I.7. Open questions

- Is (n+p)m + n − 1 attained for some format with p ≥ 3?
- Is R(⟨3,3,m⟩) = 6m + 2 for some m ≥ 5? Known upper bounds are larger. [OFFEN: Werte nennen.]
- Does statement 4 extend to 6m + 3 for large m?
- R(⟨4,2,5⟩) in characteristic 2.

## I.8. References

[OFFEN: Bibliographie vervollständigen; Kandidaten: Yang 2609.14393; Stapleton Zenodo 24732045; Bläser 1999 (FOCS und Comput. Complexity 8), Bläser 2003 (J. Complexity 19); Landsberg 2014; Peng–Wu, All-field lower bounds for three small matrix multiplication tensors (github.com/zxcipo753/all-field-matmul-lower-bounds); Wu–Peng, Lower bounds of 32 and 39 for binary matrix multiplication (Zenodo 24836644); Ivanov, mmrank21; Tomar 2610.11823; Novikov u. a. 2506.13131 (AlphaEvolve); Hopcroft–Kerr 1971; B-034 (PALOMAR-2026-11-26-000064).]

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
