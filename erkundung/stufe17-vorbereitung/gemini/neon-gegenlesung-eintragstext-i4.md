> **Gemini-Antwort**
>
> - Modell: gemini-4-neon
> - Datum: 17.12.2026, 11:10
> - Batch: Auftrag gemini:batches/v59r4ci25or0x5g6hgilnet22v17lwleerix, abgegeben 17.12.2026, 10:51, fertig 17.12.2026, 10:54
> - Tokens: Eingabe 5.689 · Antwort 1.345 · Denken 9.761 · gesamt 16.795
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 22.11.2026): ~0,09 US-$ (Eingabe 5.689 × 1,5 $/M, Ausgabe inkl. Denken 11.106 × 7,5 $/M; Preisstand 21.11.2026)
> - Denkstufe: high (thinking_level)
> - Speicherung bei Google: Projekteinstellung
> - finishReason: STOP
> - Eingelesen: erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md (15.904 Zeichen)

---

### Findings (I.4)

1. **Phrase:** `"The closest results covering the whole range are each one weaker."`
   - **Problem:** Stated as an unconditional fact, whereas the preceding sentence only supports what the 17 Dec 2026 literature check *found*.
   - **Fix:** Hedge to `"The closest prior results we found covering the whole range are each one weaker."`

2. **Phrase:** `"We found no bound that equals or exceeds statement 1 on any part of its range, over any field."`
   - **Problem:** Contradicted by the next sentence's attainment at `(4,4)` (where `R_K(⟨4,2,4⟩) = 26` already equals statement 1 over every field), and `"over any field"` is broad unless characteristic-specific bounds were systematically checked.
   - **Fix:** Qualify `"apart from the known exact value at (4,4)"` (and specify the scope of the search).

3. **Phrase:** `"At (n,m) = (4,4) and (4,5), statement 1 is attained, so the additive constant is optimal there."`
   - **Problem:** Statement 1 is over *every* field, but attainment at `(4,5)` (`32`) is only proved for `2 ≠ 0` (Statement 5; char 2 is left as 32 or 33 below). Attainment at `(4,4)` also lacks a citation in I.4.
   - **Fix:** Write `"At (4,4) (over every field, [cite]) and at (4,5) (for 2 ≠ 0), statement 1 is attained..."`

4. **Phrase:** `"strongest after permuting a format to 3 ≤ p ≤ n ≤ m."`
   - **Problem:** Statement 2 requires `4 ≤ n ≤ m`, so formats with `p = n = 3` (`⟨3,3,m⟩`) are outside its range.
   - **Fix:** Specify `"3 ≤ p ≤ n ≤ m with 4 ≤ n"` (or `"a format in the range of statement 2"`).

5. **Phrase:** `"A lower bound over the algebraic closure holds over every subfield, so the field over which Bläser states it does not matter here."`
   - **Problem:** Mathematically overbroad. A bound over one algebraically closed field (e.g. `ℂ`) only implies the bound over subfields of the *same characteristic*, not over every field. It is field-independent only if Bläser's proof holds over *every* algebraically closed field (in all characteristics).
   - **Fix:** State explicitly that Bläser's bound holds over every algebraically closed field (of arbitrary characteristic), and therefore over every field.

6. **Phrase:** `"and, by our own substitution computation, in a band around the diagonal from smallest dimension 8 on;"`
   - **Problem:** Unsupported claim: neither the band, nor the formula/proof, nor a repository reference is given.
   - **Fix:** State the explicit band and cite the derivation, or remove the clause.

7. **Phrase:** `"and equality at ⟨4,4,5⟩ (43)."`
   - **Problem:** Ambiguous whether Wu and Peng prove the exact rank `R(⟨4,4,5⟩) = 43` over GF(2) or only a lower bound of `43` equal to statement 2.
   - **Fix:** Clarify as `"and a matching lower bound of 43 at ⟨4,4,5⟩"` (or `"exact rank 43"`, whichever Wu and Peng actually prove).

8. **Phrase:** `"For m ≤ 4, published bounds give 6m + 2 over every field"`
   - **Problem:** (a) Peng & Wu (GitHub manuscript) and Ivanov (GitHub repo) are unpublished, not `"published bounds"`; (b) `"give 6m + 2"` is imprecise because `6m + 2` equals `8, 14, 20, 26` while the cited bounds are `9, 14, 21, 26` (strictly larger at `m = 1, 3`). The next sentence (`"gives 6m + 2 ≤ R_K(⟨3,3,m⟩) for every m ≥ 1"`) inherits reliance on those unrefereed sources.
   - **Fix:** Change to `"prior bounds (including unpublished manuscripts/repositories) give at least 6m + 2 over every field"`, and note that the combined `m ≥ 1` bound depends on those external results.

9. **Phrase:** `"no decomposition with 32 products is known there"`
   - **Problem:** Unhedged negative claim.
   - **Fix:** Hedge to `"we know of no decomposition with 32 products in characteristic 2"`.

---

Numbers: all correct (statement 1 at `(4,4),(4,5)` → `26, 32`; statement 2 at `⟨4,3,4⟩, ⟨4,4,4⟩, ⟨4,4,5⟩` → `31, 35, 43`; Bläser rectangular vs statement 2 for `p > m, n ≥ 4` differs by `(n−1)(p−m)−2 ≥ 1`; Bläser square `5/2 n²−3n` vs `2n²+n−1` gives `101.5 < 104` at `n=7` and `136 > 135` at `n=8`; Bläser `2mn+2n−m−2` at `n=3` → `5m+4`; Bläser rectangular at `⟨3,3,2⟩` → `14`; `6m+2` at `m=1..4` → `8, 14, 20, 26`, all `≤` cited `9, 14, 21, 26`).
