<!-- Außerhalb der Stufen, ungeprüft, kein Status. Text für eine GitHub Discussion bei Leaps in Bounds (daniel-munro/leaps-in-bounds); nicht abgeschickt.
Wo: https://github.com/daniel-munro/leaps-in-bounds/discussions → „New discussion“.
Kategorie: „Ideas“ wählen. Gibt es sie nicht, „General“. Nicht „Q&A“, nicht „Announcements“ (dort dürfen meist nur Maintainer schreiben). Die Kategorien des Repos ließen sich aus der Sitzung nicht lesen (siehe bericht.md, Abschnitt „Abschickfertig“).
Titel ist die Zeile nach „Title:“. Alles unterhalb der Linie ist der Text. -->

Title: Extend matmul-rank ⟨2,3,p⟩ to p ≤ 32? 20 witness certificates ready

---

Would you accept extending the 2 × 3 row of the `matmul-rank` family from p ≤ 6 to p ≤ 32?

We have 20 witness certificates for R(⟨2,3,m⟩) ≤ 5m − ⌊2m/25⌋, m = 13, …, 32 (64, 69, 74, 79,
84, …, 153, 158). Sedoglavic's catalogue and solven-eu/matmulcatalog list 5m for these formats
(65, 70, …, 160). All coefficients are rational (in ℤ[1/2] or ℤ[1/6]), in your `format: matmul`.
At your commit `8c54c10` they pass `verify_certificates.py --dry-run` (20 of 20),
`check_certificates.py --allow-pending --new` and `sh scripts/build.sh check`, once
`parameter_values` has `[2, 3, [3, 32]]` instead of `[2, 3, [3, 6]]`. Without that change CI
rejects them as outside the family.

The decompositions come from a Lean 4 / Mathlib development that proves
R(⟨3,2,m⟩) ≤ 5m − ⌊2m/25⌋ for every m ≥ 3 over fields with an element other than 0 and 1, from
coefficient certificates for m = 13, 14, 15, 16, 25 checked by kernel computation and direct
sums with Hopcroft–Kerr blocks. It is registered on Palomar as PALOMAR-2026-12-16-000056 v1
(https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1). Repository:
https://github.com/Justus42/matmul-rank-n2m, commit `0599b77ac64d9c50a2ed6e82860221038c405ffc`.

**How it was found.** The decompositions were found by AI systems and checked in Lean. In the
words of the Palomar entry: the research and the formalization were carried out by AI systems,
coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the
Lean proofs. ChatGPT, Codex and GPT Astra (OpenAI) produced the coefficient certificates. Each
certificate's `notes` say this too.

Two questions before I open the pull request:
1. Is p ≤ 32 fine, or do you prefer a smaller range? Certificates outside it would simply be
   left out.
2. The grid has `display_columns: [2, 3, 4, 5, 6]`, so p = 13 … 32 would not appear as columns,
   and p = 7 … 12 would have no bound (I found no literature entries for them here). Should the
   pull request change the display as well, or leave that to you?

Only upper bounds would be submitted.
