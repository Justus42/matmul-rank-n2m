Außerhalb der Stufen, ungeprüft, kein Status.

> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 13.12.2026, 18:19
> - Batch: Auftrag claude:msgbatch_01M4GJtHKpT2SZofvLa3c9A2, abgegeben 13.12.2026, 18:14, fertig 13.12.2026, 18:16
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 888 · Ausgabe 9.561 (davon Denken 7.174)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,19 US-$ (Eingabe 888 × 4 $/M, Ausgabe inkl. Denken 9.561 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

## (1) Revised abstract

Hopcroft and Kerr (1971) gave bilinear algorithms that multiply a 3 × 2 matrix by a 2 × m matrix using 5m products, for every m ≥ 3. The catalogues and searches we surveyed list no smaller count for this format. We prove that fewer than 5m products suffice for every m ≥ 16 over every field, and for every m ≥ 13 over every field with at least three elements. We are not aware of any earlier exact bilinear algorithm for this format with fewer than 5m products.

Write R(m) for the rank of this format, that is, the least number of products in such an algorithm over the field in question. Together with lower bounds, our upper bounds determine the rank exactly in four cases: R(16) = 79 over every field, and R(13) = 64, R(14) = 69 and R(15) = 74 over every field with at least three elements.

For every m ≥ 3 and every field, R(m) ≤ 5m − ⌊m/16⌋. Over fields with at least three elements, R(m) ≤ 5m − ⌊2m/25⌋. Over the same fields, 122 ≤ R(25) ≤ 123 and 481 ≤ R(99) ≤ 486; the lower bounds 122 and 481 hold over every field. In the other direction, R(m) ≥ 165m/34 over every field, and R(m) ≥ 1626m/335 in characteristic other than two. For each field K, the ratio R(m)/m converges as m → ∞ to a limit L_K satisfying 165/34 ≤ L_K ≤ 79/16; moreover, L_K ≥ 1626/335 in characteristic other than two, and L_K ≤ 54/11 if K has at least three elements.

The upper bounds come from coefficient certificates for the widths m = 13, …, 18 and m = 25 and, for m = 99, from a formalized construction theorem; placing column blocks side by side covers all larger widths. All nine statements are proved in Lean 4 with Mathlib; the verification record is given below. The research and the formalization were carried out by AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the Lean proofs.

## (2) Changes

1. **Split the first sentence in two.** It joined a historical fact and a literature statement with "and"; the wording of the literature statement is untouched.
2. **"with 5m products" → "using 5m products, for every m ≥ 3".** "With" could be read as attaching to the matrix rather than the algorithm.
3. **Added a one-sentence definition of R(m).** The symbol was used without definition, which fails an abstract-only reader. This is my only insertion; please confirm it matches the entry's definition.
4. **"this determines the exact ranks" → "our upper bounds determine the rank exactly in four cases".** "This" had no clear antecedent after the intervening sentence, and "exact" was used in a second sense two lines after "exact bilinear algorithm".
5. **Moved the rank sentences into their own paragraph, with a comma and "and" in the list.** This makes the scope of "over every field" versus "at least three elements" unmistakable.
6. **"Over every field and for m ≥ 3, R(m) ≤ …" → "For every m ≥ 3 and every field, R(m) ≤ …".** This is the usual quantifier order.
7. **Split the three-claim sentence about 5m − ⌊2m/25⌋, R(25) and R(99).** I used "Over the same fields" rather than "in particular" on purpose: the formula gives 488 at m = 99, so 486 is a separate result.
8. **"the lower endpoints" → "the lower bounds 122 and 481".** This is the more idiomatic term and names the bounds.
9. **"The rank is at least 165m/34" → "In the other direction, R(m) ≥ 165m/34".** This keeps the notation consistent and signals the switch from upper to lower bounds.
10. **"converges to a limit L_K with" → "the ratio R(m)/m converges as m → ∞ to a limit L_K satisfying".** The limit variable is now stated, and "satisfying" is more idiomatic than "with".
11. **"over fields with at least three elements" → "if K has at least three elements" (last bound on L_K).** K is already fixed in that sentence.
12. **"at widths 13 to 18 and 25" → "for the widths m = 13, …, 18 and m = 25"; "at width 99" → "for m = 99".** This ties "width" to m and stops "13 to 18 and 25" being misparsed.
13. **Novelty and provenance sentences left verbatim.** Rewording either risks changing the strength of the claim or the disclosure.

## (3) Sentences that are mathematically ambiguous

- **"Together with lower bounds, this determines the exact ranks R(16) = 79 over every field and R(13) = 64, R(14) = 69, R(15) = 74 over fields with at least three elements."** It does not say which lower bounds. The ones stated in the abstract give ⌈165·13/34⌉ = 64, but only 68, 73 and 78 for m = 14, 15, 16, and 1626m/335 gives the same values. So the lower bounds 69, 74 and 79 must come from elsewhere. The author should name the source, or a reader who checks will think the claim does not follow.

- **"Over fields with at least three elements, R(m) ≤ 5m − ⌊2m/25⌋, 122 ≤ R(25) ≤ 123 and 481 ≤ R(99) ≤ 486; the lower endpoints hold over every field."** No range of m is given for the first bound, and it is unclear whether "m ≥ 3" carries over from the previous sentence. The original also invites the misreading that 486 is an instance of the formula (see change 7).

- **"The rank is at least 165m/34 over every field and at least 1626m/335 in characteristic other than two."** No range of m is stated (all m ≥ 1, or m ≥ 3?).

- **"For each field K, R(m)/m converges to a limit L_K …"** This shows that R(m) depends on the field, but the notation hides that throughout. If the entry writes R_K(m), the abstract should too.

- **"The upper bounds come from coefficient certificates at widths 13 to 18 and 25 …"** It does not say which certificates are valid over which fields. The abstract implies 16 works over every field and 13 to 15 need at least three elements, but says nothing about 17 and 18. "Coefficient certificate" is also not a standard term and may need a gloss.

- **"placing column blocks side by side covers all larger widths."** Larger than what? Widths 19 to 24 are larger than 18 but smaller than 25 and 99. "All remaining widths" may be what is meant; I left it because the choice changes the claim.

- **"All nine statements are proved in Lean 4 with Mathlib; the verification record is given below."** The abstract does not list nine statements, and I could not get a count of nine from it without guessing. "Below" also points to nothing for an abstract-only reader.
