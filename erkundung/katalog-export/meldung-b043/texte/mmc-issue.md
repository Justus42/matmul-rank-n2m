<!-- Außerhalb der Stufen, ungeprüft, kein Status. Meldetext für solven-eu/matmulcatalog (Issue, Weg „One-off schemes“ aus CONTRIBUTING.md); nicht abgeschickt. Alles unterhalb der Linie ist der Text des Issues. -->

Title: ⟨2,3,m⟩ below 5m for m = 13 to 32: 20 rational schemes (rank 5m − ⌊2m/25⌋)

---

We'd like to contribute 20 schemes for ⟨2,3,m⟩, m = 13, …, 32, with rank 5m − ⌊2m/25⌋:

| m | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rank | 64 | 69 | 74 | 79 | 84 | 89 | 94 | 99 | 104 | 109 | 114 | 119 | 123 | 128 | 133 | 138 | 143 | 148 | 153 | 158 |
| catalog now | 65 | 70 | 75 | 80 | 85 | 90 | 95 | 100 | 105 | 110 | 115 | 120 | 125 | 130 | 135 | 140 | 145 | 150 | 155 | 160 |

("catalog now" is the best rank for these formats in `docs/catalog.json` at commit `799a660`.)

**Files.** One scheme per file, dense-rows layout, C column-major (k·n + i), coefficients as
JSON integers or strings `"a/b"`, plus an index file (`matmulcatalog-index/1`) with SHA-256 of
each file:
https://github.com/Justus42/matmul-rank-n2m/tree/main/erkundung/katalog-export/meldung-b043/schemes
(`2x3x{m}_m{rank}_Q.json`, `matmulcatalog-index.json`). The repository is under Apache-2.0.

- Field: ℚ. Coefficients in ℤ[1/2] for m = 13–24, 26, 27 and in ℤ[1/6] for m = 25 and 28–32;
  so the schemes should also reduce mod 3 where no 1/3 occurs, which your gate will decide.
- Construction: for m = 13, 14, 15, 16 and 25 one block each; every other width is a direct sum
  along the columns of B of these blocks and of Hopcroft–Kerr blocks of widths 3, 4, 5 (the
  `construction` field of each file and of the index names the blocks).
- Checked: we evaluated each file exactly with rational arithmetic as your reader takes it
  (A and B row-major, C column-major); all identities hold (as a control, the m = 13 file read
  with C row-major fails). We did not run your Java gate.

**Source and proof.** The blocks are coefficient certificates of the Lean development in
https://github.com/Justus42/matmul-rank-n2m, commit `0599b77ac64d9c50a2ed6e82860221038c405ffc`
(`lean/YangBounds/PappusData13.lean`, `PappusData14.lean`, `PappusDyadic.lean`,
`PappusData25Q.lean`; Hopcroft–Kerr in `PappusHopcroftKerr.lean`), stated as ⟨3,2,m⟩ there and
transposed to ⟨2,3,m⟩ here. Lean 4 with Mathlib checks them by kernel computation and proves
R(⟨3,2,m⟩) ≤ 5m − ⌊2m/25⌋ for every m ≥ 3 over fields with an element other than 0 and 1,
R(⟨3,2,16⟩) = 79 over every field, and R = 64, 69, 74 for m = 13, 14, 15 over fields with at
least three elements. These theorems are registered on Palomar as PALOMAR-2026-12-16-000056 v1:
https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1

**How it was found.** The decompositions were found by AI systems and checked in Lean. In the
words of the Palomar entry: the research and the formalization were carried out by AI systems,
coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the
Lean proofs. ChatGPT, Codex and GPT Astra (OpenAI) produced the coefficient certificates. No
human mathematician was involved.

Over GF(2) alone the repository also has decompositions of ⟨3,2,m⟩ with 79, 84 and 89 terms for
m = 16, 17, 18 (coefficients in GF(2), no lift to ℚ). Since your gate proves identities over ℚ,
they are not attached; we can send them if you want them under F2.

Cite as: Justus Jeserigk (coordinator; research and formalization by AI systems),
matmul-rank-n2m, PALOMAR-2026-12-16-000056 v1, 2026.
