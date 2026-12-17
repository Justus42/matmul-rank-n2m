> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 17.12.2026, 20:52
> - Batch: Auftrag claude:msgbatch_01S88ryjFfi1xB7ieKER9zjk, abgegeben 17.12.2026, 20:47, fertig 17.12.2026, 20:49
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 9.570 · Ausgabe 12.548 (davon Denken 8.965)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,29 US-$ (Eingabe 9.570 × 4 $/M, Ausgabe inkl. Denken 12.548 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

## (1) Revised title

Lower bounds for the tensor rank of rectangular matrix multiplication over every field, exceeding the general bounds of Yang and Stapleton by one, and R(⟨4,2,5⟩) = 32 when 2 ≠ 0

## (2) Revised abstract

For a field K, let R_K(⟨n,p,m⟩) denote the tensor rank of multiplying an n × p matrix by a p × m matrix over K, that is, the least number of products in a bilinear algorithm for this multiplication. We prove five statements in Lean 4 with Mathlib: three lower bounds that hold over every field (statements 1, 2 and 4), one statement that combines statements 1 and 2 in a single formula (statement 3), and one exact value that holds over every field in which 2 ≠ 0 (statement 5).

Statement 1: R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 whenever 4 ≤ n ≤ m. This exceeds the general bound of Yang (2026) by one. Statement 2: R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 whenever 4 ≤ n ≤ m and p ≥ 3. This exceeds by one the bound (n+p)m + n − 2 stated by Stapleton (2026, Theorem B); on this range, it also re-proves Stapleton's bound, this time with a machine-checked proof. Statement 4: R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 5, which exceeds by one the bound 6m + 1 stated by Stapleton (Theorem A). Combined with known bounds for 1 ≤ m ≤ 4 (Section I.4), some of which have not yet been refereed and none of which is part of our formalization, this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1.

Statement 5: R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0. The lower bound is statement 1 at (n,m) = (4,5); the upper bound comes from a decomposition found by AlphaEvolve. Since R_K(⟨4,2,4⟩) = 26 over every field (registered earlier as PALOMAR-2026-11-26-000064), the bound in statement 1 is attained at (n,m) = (4,4), and it is also attained at (4,5) whenever 2 ≠ 0; hence its additive constant cannot be raised uniformly on the range 4 ≤ n ≤ m.

To our knowledge, statements 1, 2 and 4 are new as general bounds that hold over every field throughout their respective ranges; this assessment rests on a literature check carried out on 17 December 2026 and is subject to the limitations stated in Section I.4. Statement 2 is not new for every individual format: on parts of its range, equal or stronger bounds are known (Section I.4).

The research and the formalization for this entry were carried out by AI systems; the work was coordinated by Justus Jeserigk. According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.

## (3) Changes

**Title**
1. "Lower bounds one above the general bounds of Yang and Stapleton for the tensor rank of …" → "Lower bounds for the tensor rank of … over every field, exceeding the general bounds of Yang and Stapleton by one". The subject now comes first, and "one above" was terse and delayed what the bounds are for.

**Paragraph 1**

2. "write R_K(…) for" → "let R_K(…) denote". This is the more usual register in an abstract.
3. "the tensor rank of the multiplication of an n × p matrix by a p × m matrix" → "the tensor rank of multiplying an n × p matrix by a p × m matrix". It avoids the "of the … of an" chain.
4. "in a bilinear algorithm" → "in a bilinear algorithm for this multiplication". It says what the algorithm computes.
5. "three lower bounds over every field" / "one exact value over every field in which" → "… that hold over every field" / "… that holds over every field in which". The prepositional phrase was attached loosely.

**Paragraph 2**

6. "for all 4 ≤ n ≤ m" (twice) → "whenever 4 ≤ n ≤ m". "For all" should quantify over variables, not over an inequality.
7. "This is one more than the general bound of Yang (2026)." → "This exceeds the general bound of Yang (2026) by one." This is more idiomatic.
8. "This is one more than the bound … stated by Stapleton (2026, Theorem B), and on this range it re-proves Stapleton's bound with a machine-checked proof." → "This exceeds by one the bound … stated by Stapleton (2026, Theorem B); on this range, it also re-proves Stapleton's bound, this time with a machine-checked proof." The original joined two separate points with a comma, and "re-proves … with a … proof" was redundant.
9. ", one more than the bound 6m + 1 stated by" → ", which exceeds by one the bound 6m + 1 stated by". This replaces a dangling apposition and matches the wording of statements 1 and 2.
10. "some of them not yet refereed and none part of our formalization" → "some of which have not yet been refereed and none of which is part of our formalization". The verbless construction was hard to parse.

**Paragraph 3**

11. "Its lower bound is … ; its upper bound comes from" → "The lower bound is … ; the upper bound comes from". A statement of equality does not have "its" bounds.
12. "With R_K(⟨4,2,4⟩) = 26 over every field (registered earlier, PALOMAR-…)" → "Since R_K(⟨4,2,4⟩) = 26 over every field (registered earlier as PALOMAR-…)". "With" left the logical role unclear.
13. "statement 1 is attained at (4,4), and at (4,5) whenever 2 ≠ 0, so" → "the bound in statement 1 is attained at (n,m) = (4,4), and it is also attained at (4,5) whenever 2 ≠ 0; hence". A bound is attained, not a statement, and the pair is now labelled as (n,m).
14. "on 4 ≤ n ≤ m" → "on the range 4 ≤ n ≤ m". "On" needs a noun.

**Paragraph 4**

15. "To our knowledge, after a literature check of 17 December 2026 with the limits stated in Section I.4, statements 1, 2 and 4 are new …" → the claim comes first, followed by "; this assessment rests on a literature check carried out on 17 December 2026 and is subject to the limitations stated in Section I.4". The stacked qualifiers delayed the main clause, and "limitations" is the idiomatic word. The date, caveat and "to our knowledge" are all retained.
16. "new as general bounds over every field on their whole ranges" → "new as general bounds that hold over every field throughout their respective ranges". This untangles two stacked prepositional phrases.
17. "not new at every individual format: in parts of its range" → "not new for every individual format: on parts of its range". These are the idiomatic prepositions.

**Paragraph 5**

18. "The research and the formalization of this entry were carried out by AI systems, coordinated by Justus Jeserigk." → "The research and the formalization for this entry were carried out by AI systems; the work was coordinated by Justus Jeserigk." It was unclear what "coordinated" modified. The second sentence is unchanged.

## (4) Flags (not rewritten)

- **Title, "rectangular".** The range of statement 2 (4 ≤ n ≤ m, p ≥ 3) includes square formats such as ⟨4,4,4⟩.
- **Title, "one above the general bounds of Yang and Stapleton".** This can be read as an improvement on the full ranges of the cited theorems. Per Section I.4, the gain over Stapleton holds only on sub-ranges (4 ≤ n ≤ m for Theorem B, m ≥ 5 for Theorem A). For p > n, Stapleton's own Theorem B in another orientation already equals or exceeds statement 2.
- **"in parts of its range, equal or stronger bounds are known".** Per Section I.4 these parts include every p > n, which is an unbounded portion of the range. "Parts" may read as milder than that.
- **Title notation.** The title has "R" without the subscript K and "when 2 ≠ 0" without saying where. The abstract uses R_K and "over every field in which 2 ≠ 0".
- **"the general bound of Yang (2026)".** The abstract does not state this bound or give a theorem number, whereas both are given for Stapleton. "General" is also not defined.
- **"stated by Stapleton" versus "re-proves Stapleton's bound".** "Stated" is non-committal about whether the bound was proved, while "re-proves" presupposes that it was. The different verbs for Yang ("bound of") and Stapleton ("stated by") look deliberate but may puzzle a reader.
- **"this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1".** This reads like a headline result, but only m ≥ 5 is machine-checked. The caveat is present, but in a subordinate clause. As a cosmetic point, the inequality is written in the opposite direction to the others in the abstract.
- **"cannot be raised uniformly".** "Uniformly" could refer to (n,m) or to fields. The sentence also does not say that the bound is sharp anywhere other than (4,4) and (4,5), and a quick reader might infer more.
- **"new as general bounds … on their whole ranges".** This qualifier carries the whole novelty claim. A reader may take "new" more broadly than intended.
- **"five statements".** Statement 3 is a restatement of statements 1 and 2, and the lower bound of statement 5 is an instance of statement 1. This is disclosed, but the count may suggest five independent results.
- **"a decomposition found by AlphaEvolve".** No citation is given in the abstract. That the decomposition is verified in Lean is only implicit, from "We prove five statements in Lean 4".
- **"We" / "our".** Given the final paragraph, it is not defined who "we" is in "we prove", "our formalization" and "to our knowledge".
- **"reviewed".** The abstract says "wrote or reviewed", while Section I.6 says "wrote or checked".
