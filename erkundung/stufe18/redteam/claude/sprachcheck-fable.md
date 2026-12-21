Außerhalb der Stufen, ungeprüft, kein Status.

> **Claude-Antwort** (Sprach-Check von Titel und Abstract, Eintragstext Fassung 3, Stand nach Pull Request 1839; Freigabe Justus 21.12.2026, 11:52; Text der Anfrage im LOG-Eintrag)
>
> - Modell: claude-fable-5-2
> - Batch: Auftrag claude:msgbatch_019YK5RNZpeUCvW2ZLzGVwNU, abgegeben 21.12.2026, 11:52, fertig 21.12.2026, 11:53
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 802 · Ausgabe 5.692 (davon Denken 4.104)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,12 US-$ (Eingabe 802 × 4 $/M, Ausgabe inkl. Denken 5.692 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn (vollständig)

## 1. Suggestions (most important first)

1. **"This rests on a literature check of 20 December 2026 with the limitations stated in Section I.4."**
   - Problem: "This" has no clear antecedent, and because it follows the m ≥ 16 sentence it can be read as saying that the failure of the conjecture rests on the literature check.
   - Reading chosen: it refers to the two "we found" statements (the best prior bound of 44 and the absence of an earlier proof).
   - Replacement: "Our two statements above about what we found in the literature rest on a literature check carried out on 20 December 2026, subject to the limitations stated in Section I.4."

2. **"an algorithm with 45 products built in this repository after the construction of Hopcroft and Kerr (1971)"**
   - Problem: "after" can be read as temporal or as "in the manner of", and "built" could attach to "products" rather than "algorithm".
   - Reading chosen: the algorithm was built here, modeled on their construction.
   - Replacement: "an algorithm with 45 products that was built in this repository, modeled on the construction of Hopcroft and Kerr (1971)"

3. **"the least number of products in a bilinear algorithm"**
   - Problem: the phrase does not say what the algorithm computes.
   - Replacement: "the least number of products in a bilinear algorithm for this multiplication"

4. **"R(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉"** (query, no change made)
   - Problem: the abstract defines R_K with a field subscript, but Yang's bound is written without one, so the reader cannot tell which field(s) it covers.
   - Replacement: none, since adding a subscript would be a mathematical change; the author should confirm the notation or state the field.

5. **"which predicts 45 at m = 9; we found no earlier proof of this value"**
   - Problem: "45" stands bare, and "this value" then has only a loose antecedent.
   - Replacement: "which predicts the value 45 at m = 9; we found no earlier proof of this value"

6. **"For every m ≥ 16 the conjecture fails (Section I.7)."**
   - Problem: the fronted condition makes an abrupt transition from the preceding sentence about m = 9.
   - Replacement: "The conjecture fails for every m ≥ 16 (Section I.7)."

7. **"a Lean 4 proof, with Mathlib, that … , with no condition on the characteristic"**
   - Problem: two parenthetical "with" phrases in one sentence read awkwardly, and the first is vague.
   - Replacement: "a Lean 4 proof, using Mathlib, that … , with no condition on the characteristic"

Categories needing no change:
- **Title:** no change needed. Optionally, the house style could align "3×2" (unspaced) with "n × p" (spaced) in the abstract.
- **Grammar:** no outright errors.
- **Spelling:** consistent (US spelling throughout).
- **Third paragraph:** no change needed.

## 2. Revised title and abstract

**TITLE**

The tensor rank of 3×2 by 2×9 matrix multiplication is 45 over every field

**ABSTRACT**

For a field K, let R_K(⟨n,p,m⟩) denote the tensor rank of multiplying an n × p matrix by a p × m matrix over K, that is, the least number of products in a bilinear algorithm for this multiplication. This entry registers a Lean 4 proof, using Mathlib, that R_K(⟨3,2,9⟩) = 45 for every field K, with no condition on the characteristic.

The upper bound 45 comes from an algorithm with 45 products that was built in this repository, modeled on the construction of Hopcroft and Kerr (1971); its integer tables were computed here, not copied from their paper. The contribution is the lower bound 45. The strongest lower bound we found in the literature for this format is 44, from Yang's general bound R(⟨3,2,m⟩) ≥ ⌈(24m + 2)/5⌉ (arXiv:2609.14393). Hopcroft and Kerr conjectured that their construction is optimal, which predicts the value 45 at m = 9; we found no earlier proof of this value. The conjecture fails for every m ≥ 16 (Section I.7). Our two statements above about what we found in the literature rest on a literature check carried out on 20 December 2026, subject to the limitations stated in Section I.4.

The research and the formalization for this entry were carried out by AI systems; the work was coordinated by Justus Jeserigk. According to the project's records, no human wrote or reviewed the mathematical arguments of this entry or its Lean proofs.