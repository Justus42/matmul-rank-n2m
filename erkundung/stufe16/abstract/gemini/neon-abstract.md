Außerhalb der Stufen, ungeprüft, kein Status.

> **Gemini-Antwort**
>
> - Modell: gemini-4-neon
> - Datum: 13.12.2026, 18:19
> - Batch: Auftrag gemini:batches/ws1e6e6nra3q5t7cnkbbwhj6has08kfhadfc, abgegeben 13.12.2026, 18:13, fertig 13.12.2026, 18:17
> - Tokens: Eingabe 670 · Antwort 1.791 · Denken 7.385 · gesamt 9.846
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 22.11.2026): ~0,07 US-$ (Eingabe 670 × 1,5 $/M, Ausgabe inkl. Denken 9.176 × 7,5 $/M; Preisstand 21.11.2026)
> - Denkstufe: medium (thinking_level)
> - Speicherung bei Google: Projekteinstellung
> - finishReason: STOP

---

### (1) Revised Abstract

Hopcroft and Kerr (1971) gave bilinear algorithms for multiplying a 3 × 2 matrix by a 2 × m matrix using 5m products for every m ≥ 3, and the catalogues and searches we surveyed list no smaller count for this format. We prove that fewer than 5m products suffice for every m ≥ 16 over every field, and for every m ≥ 13 over every field with at least three elements. We are not aware of any earlier exact bilinear algorithm for this format with fewer than 5m products. Writing R(m) for the rank of this multiplication over a given field, this result together with lower bounds determines the exact values R(16) = 79 over every field, and R(13) = 64, R(14) = 69, and R(15) = 74 over fields with at least three elements.

Over every field, R(m) ≤ 5m − ⌊m/16⌋ for all m ≥ 3. Over fields with at least three elements, R(m) ≤ 5m − ⌊2m/25⌋, 122 ≤ R(25) ≤ 123, and 481 ≤ R(99) ≤ 486, with both lower bounds holding over every field. In the opposite direction, R(m) ≥ 165m/34 over every field, and R(m) ≥ 1626m/335 in characteristic other than two. For each field K, the ratio R(m)/m converges as m → ∞ to a limit L_K satisfying 165/34 ≤ L_K ≤ 79/16; moreover, L_K ≥ 1626/335 when K has characteristic other than two, and L_K ≤ 54/11 when K has at least three elements.

The upper bounds are obtained from coefficient certificates at widths m = 13 to 18 and m = 25, together with a formalized construction theorem at width m = 99; placing column blocks side by side covers all larger widths. All nine statements are proved in Lean 4 with Mathlib; the verification record is given below. The research and formalization were carried out by AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the Lean proofs.

---

### (2) List of Changes

- **“algorithms that multiply … with 5m products” → “algorithms for multiplying … using 5m products”**: More idiomatic mathematical English.
- **Added “Writing R(m) for the rank of this multiplication over a given field,”**: Defines the notation R(m) before it is used, for a reader reading only the abstract.
- **“this determines the exact ranks … R(14) = 69, R(15) = 74” → “this result together with lower bounds determines the exact values … R(14) = 69, and R(15) = 74”**: Avoids repeating “rank” after defining R(m), adds a clearer subject, and uses standard list punctuation.
- **“Over every field and for m ≥ 3, R(m) ≤ 5m − ⌊m/16⌋.” → “Over every field, R(m) ≤ 5m − ⌊m/16⌋ for all m ≥ 3.”**: Smoother word order and parallel opening with the next sentence.
- **“122 ≤ R(25) ≤ 123 and 481 ≤ R(99) ≤ 486; the lower endpoints hold over every field.” → “122 ≤ R(25) ≤ 123, and 481 ≤ R(99) ≤ 486, with both lower bounds holding over every field.”**: Adds the serial comma and replaces “lower endpoints” with the more idiomatic “lower bounds” (with “both” clarifying the reference to 122 and 481).
- **“The rank is at least 165m/34 … and at least 1626m/335 …” → “In the opposite direction, R(m) ≥ 165m/34 …, and R(m) ≥ 1626m/335 …”**: Improves transition from upper to lower bounds and keeps symbolic notation consistent with the rest of the paragraph.
- **“R(m)/m converges to a limit L_K with …” → “the ratio R(m)/m converges as m → ∞ to a limit L_K satisfying …”**: Makes the limit variable explicit and uses more idiomatic phrasing.
- **“moreover L_K ≥ … in characteristic other than two, and L_K ≤ … over fields with at least three elements.” → “moreover, L_K ≥ … when K has characteristic other than two, and L_K ≤ … when K has at least three elements.”**: Adds the comma after “moreover” and ties both conditions directly to the already-introduced field K.
- **“come from coefficient certificates at widths 13 to 18 and 25 and, at width 99, from a formalized construction theorem” → “are obtained from coefficient certificates at widths m = 13 to 18 and m = 25, together with a formalized construction theorem at width m = 99”**: Removes the awkward “and 25 and, at width 99,” phrasing and explicitly links “width” to m.
- **“The research and the formalization” → “The research and formalization”**: Removes a slightly redundant article.

---

### (3) Mathematically Ambiguous Sentences

1. **“Together with lower bounds, this determines the exact ranks R(16) = 79 over every field and R(13) = 64, R(14) = 69, R(15) = 74 over fields with at least three elements.”**
   - It is unclear whether “lower bounds” refers to previously known lower bounds or to the lower bounds proved in this entry (stated in the next paragraph). In the original text, R(m) is also used here without having been defined (including its dependence on the base field).

2. **“Over fields with at least three elements, R(m) ≤ 5m − ⌊2m/25⌋, 122 ≤ R(25) ≤ 123 and 481 ≤ R(99) ≤ 486; the lower endpoints hold over every field.”**
   - The range of m for R(m) ≤ 5m − ⌊2m/25⌋ is omitted. Since R(1) = 6 and R(2) = 11, the inequality fails for m = 1, 2 and presumably requires m ≥ 3 (carried over implicitly from the previous sentence).

3. **“The rank is at least 165m/34 over every field and at least 1626m/335 in characteristic other than two.”**
   - The range of m is omitted, leaving it unclear whether these lower bounds are claimed for all m ≥ 1 or only for m ≥ 3.

4. **“The upper bounds come from coefficient certificates at widths 13 to 18 and 25 and, at width 99, from a formalized construction theorem; placing column blocks side by side covers all larger widths.”**
   - “all larger widths” is ambiguous: it is unclear whether “larger” means m > 18, m > 99, or all remaining widths (such as 19 ≤ m ≤ 24 and 26 ≤ m ≤ 98) obtained by combining blocks.

5. **“All nine statements are proved in Lean 4 with Mathlib; the verification record is given below.”**
   - “All nine statements” has no clear referent in the abstract, since the results are not numbered or grouped into nine identifiable items for a reader seeing only the abstract.
