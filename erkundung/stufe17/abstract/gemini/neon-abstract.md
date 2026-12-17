> **Gemini-Antwort**
>
> - Modell: gemini-4-neon
> - Datum: 17.12.2026, 20:52
> - Batch: Auftrag gemini:batches/wfdqsv46ozyvsx0da3b86thoxsmqeq34ttam, abgegeben 17.12.2026, 20:47, fertig 17.12.2026, 20:50
> - Tokens: Eingabe 6.819 · Antwort 1.883 · Denken 7.914 · gesamt 16.616
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 22.11.2026): ~0,08 US-$ (Eingabe 6.819 × 1,5 $/M, Ausgabe inkl. Denken 9.797 × 7,5 $/M; Preisstand 21.11.2026)
> - Denkstufe: medium (thinking_level)
> - Speicherung bei Google: Projekteinstellung
> - finishReason: STOP
> - Eingelesen: eintragstext-oeffentlich.md (20.732 Zeichen)

---

### (1) Revised title

Lower bounds exceeding by one the general bounds of Yang and Stapleton for the tensor rank of rectangular matrix multiplication over every field, and R(⟨4,2,5⟩) = 32 when 2 ≠ 0

---

### (2) Revised abstract

For a field K, write R_K(⟨n,p,m⟩) for the tensor rank of multiplying an n × p matrix by a p × m matrix over K—that is, the least number of products in a bilinear algorithm. We prove five statements in Lean 4 with Mathlib: three lower bounds over every field (statements 1, 2 and 4), one statement combining statements 1 and 2 into a single formula (statement 3), and one exact value over every field in which 2 ≠ 0 (statement 5).

Statement 1: R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 for all 4 ≤ n ≤ m. This is one more than the general bound of Yang (2026). Statement 2: R_K(⟨n,p,m⟩) ≥ (n+p)m + n − 1 for all 4 ≤ n ≤ m and p ≥ 3. This is one more than the bound (n+p)m + n − 2 stated by Stapleton (2026, Theorem B), and on this range it provides a machine-checked proof of Stapleton's bound. Statement 4: R_K(⟨3,3,m⟩) ≥ 6m + 2 for every m ≥ 5, one more than the bound 6m + 1 stated by Stapleton (Theorem A). Combined with known bounds for 1 ≤ m ≤ 4 (Section I.4), some not yet refereed and none part of our formalization, this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1.

Statement 5: R_K(⟨4,2,5⟩) = 32 over every field in which 2 ≠ 0. The lower bound is statement 1 at (n,m) = (4,5); the upper bound comes from a decomposition found by AlphaEvolve. Together with R_K(⟨4,2,4⟩) = 26 over every field (registered earlier, PALOMAR-2026-11-26-000064), this shows that the bound of statement 1 is attained at (4,4) over every field, and at (4,5) whenever 2 ≠ 0, so its additive constant cannot be increased uniformly on 4 ≤ n ≤ m.

To our knowledge, following a literature check on 17 December 2026 subject to the limitations stated in Section I.4, statements 1, 2 and 4 are new as general bounds over every field across their full ranges. Statement 2 is not new at every individual format: in parts of its range, equal or stronger bounds are known (Section I.4).

The research and formalization of this entry were carried out by AI systems, coordinated by Justus Jeserigk. According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.

---

### (3) List of changes

1. **Title:** `Lower bounds one above the general bounds` → `Lower bounds exceeding by one the general bounds` — more idiomatic in mathematical English.
2. **Paragraph 1:** `the multiplication of an n × p matrix by a p × m matrix` → `multiplying an n × p matrix by a p × m matrix` — avoids stacked "of" phrases for better flow.
3. **Paragraph 1:** `over K, that is,` → `over K—that is,` — sets off the clarifying appositive cleanly after the earlier comma.
4. **Paragraph 1:** `one statement that combines statements 1 and 2 in a single formula` → `one statement combining statements 1 and 2 into a single formula` — tighter phrasing and more idiomatic preposition ("combine ... into").
5. **Paragraph 2:** `it re-proves Stapleton's bound with a machine-checked proof` → `it provides a machine-checked proof of Stapleton's bound` — removes the redundant "re-proves ... with a ... proof" and aligns better with "stated by Stapleton".
6. **Paragraph 2:** `some of them not yet refereed and none part of our formalization` → `some not yet refereed and none part of our formalization` — cleaner parallel structure.
7. **Paragraph 3:** `Its lower bound ...; its upper bound` → `The lower bound ...; the upper bound` — a bound belongs to the rank/equality rather than to "Statement 5".
8. **Paragraph 3:** `With R_K(⟨4,2,4⟩) = 26 ..., statement 1 is attained at (4,4), and at (4,5) whenever 2 ≠ 0` → `Together with R_K(⟨4,2,4⟩) = 26 ..., this shows that the bound of statement 1 is attained at (4,4) over every field, and at (4,5) whenever 2 ≠ 0` — clarifies the logical connection, uses the more idiomatic "bound ... is attained", and keeps the scope of "whenever 2 ≠ 0" unambiguous.
9. **Paragraph 3:** `cannot be raised uniformly` → `cannot be increased uniformly` — more idiomatic for a constant in mathematical prose.
10. **Paragraph 4:** `after a literature check of 17 December 2026 with the limits stated in Section I.4` → `following a literature check on 17 December 2026 subject to the limitations stated in Section I.4` — more idiomatic date phrasing and avoids the mathematical ambiguity of "limits".
11. **Paragraph 4:** `on their whole ranges` → `across their full ranges` — more natural English idiom.
12. **Paragraph 5:** `The research and the formalization` → `The research and formalization` — smoother phrasing.

---

### (4) Flagged items (ambiguous or possibly overstated)

- **"re-proves Stapleton's bound" (original Paragraph 2):** In the original text, calling it "the bound ... *stated* by Stapleton" is carefully cautious, whereas "re-proves" presupposes that Stapleton already proved it. (The revised wording softens this, though a reader of only the abstract may still wonder why "stated" is used for Stapleton while "the general bound of Yang (2026)" is used for Yang.)
- **"Combined with known bounds for 1 ≤ m ≤ 4 ..., some not yet refereed ..., this gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1" (Paragraph 2):** Calling unrefereed results "known bounds" and concluding "this gives ..." could read as slightly overstated to a strict referee, even with the caveat right next to it, since the conclusion for 1 ≤ m ≤ 4 is conditional on unrefereed work.
- **"attained at (4,4) ..., and at (4,5) whenever 2 ≠ 0, so its additive constant cannot be increased uniformly on 4 ≤ n ≤ m" (Paragraph 3):** Attainment at (4,4) alone already prevents increasing the additive constant uniformly on 4 ≤ n ≤ m; mentioning (4,5) before "so" makes it sound as if both formats are needed for that conclusion (whereas (4,5) actually shows something stronger, e.g., that the constant cannot be raised even if one excludes the square case n = m = 4).
- **"in parts of its range, equal or stronger bounds are known" (Paragraph 4):** For a mathematician reading only the abstract, "in parts of its range" may sound like a few isolated small formats, whereas in fact p is unbounded above in Statement 2 (`4 ≤ n ≤ m and p ≥ 3`) and for the entire region `p > n` permuting Stapleton's bound already equals or exceeds Statement 2.
- **"We prove" / "our formalization" / "To our knowledge" (Paragraphs 1, 2, 4) vs. AI authorship (Paragraph 5):** Standard academic phrasing, though a reader of only the abstract only learns in the final paragraph who "we" refers to.
