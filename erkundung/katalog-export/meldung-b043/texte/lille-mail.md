<!-- Außerhalb der Stufen, ungeprüft, kein Status. Meldetext für den Katalog in Lille (Mail an den Betreiber Alexandre Sedoglavic; die Katalogseite nennt keine Mailadresse, nur https://orcid.org/0000-0003-3225-8631); nicht abgeschickt. Alles unterhalb der Linie ist der Text der Mail. -->

Subject: ⟨2,3,m⟩ with 5m − ⌊2m/25⌋ products for m = 13 to 32

---

Dear Alexandre Sedoglavic,

your catalogue lists 5m products for ⟨2,3,m⟩, m = 13, …, 32 (65, 70, …, 160; catalogue
version 38cceb4e, read on 17 December 2026). We have explicit rational schemes with fewer
products for all twenty formats:

| m | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| products | 64 | 69 | 74 | 79 | 84 | 89 | 94 | 99 | 104 | 109 | 114 | 119 | 123 | 128 | 133 | 138 | 143 | 148 | 153 | 158 |

that is 5m − ⌊2m/25⌋, one product fewer than 5m for m = 13, …, 24 and two fewer for m = 25,
…, 32. The coefficients lie in ℤ[1/2] (m = 13–24, 26, 27) or ℤ[1/6] (m = 25, 28–32).

The tensors are in the layout of your `*_tensor.mpl` files, `Tensor:=TriadSet([Triad([U, V, W]),
…])` with A.B = Σ trace(Uᵀ A) trace(Vᵀ B) Wᵀ, each ending with the usual check line:
https://github.com/Justus42/matmul-rank-n2m/tree/main/erkundung/katalog-export/meldung-b043/lille
(`2x3x{m}_tensor.mpl`). The same schemes as JSON are in the neighbouring folder `schemes/`. We
could not run Maple; we checked every file exactly with rational arithmetic in Python, and the
same reader accepts your own files for ⟨2,3,5⟩, ⟨2,3,13⟩ and ⟨2,3,16⟩ (from Perminov's mirror).

Construction: for m = 13, 14, 15, 16 and 25 one block each; every other width is
a direct sum along the columns of B of these blocks and of Hopcroft–Kerr blocks of widths 3, 4
and 5 (for example ⟨2,3,17⟩ = ⟨2,3,13⟩:64 ⊕ ⟨2,3,4⟩:20, ⟨2,3,28⟩ = ⟨2,3,25⟩:123 ⊕
⟨2,3,3⟩:15).

The blocks are coefficient certificates in the Lean development
https://github.com/Justus42/matmul-rank-n2m (commit `0599b77ac64d9c50a2ed6e82860221038c405ffc`),
where Lean 4 with Mathlib checks them by kernel computation and proves, for ⟨3,2,m⟩ over an
arbitrary field, R ≤ 5m − ⌊2m/25⌋ for every m ≥ 3 when the field has an element other than 0
and 1, R ≤ 5m − ⌊m/16⌋ over every field, R(⟨3,2,16⟩) = 79 over every field, and R = 64, 69, 74
for m = 13, 14, 15 over fields with at least three elements. The theorems are registered on
Palomar as PALOMAR-2026-12-16-000056 v1:
https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1

Please note how this work came about. The decompositions were found by AI systems and checked in
Lean. In the words of the Palomar entry: the research and the formalization were carried out by
AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical
arguments or the Lean proofs. ChatGPT, Codex and GPT Astra (OpenAI) produced the coefficient
certificates. No human mathematician was involved.

If a different format suits you better, or you would like the schemes over GF(2) (79, 84 and 89
products for m = 16, 17, 18, coefficients in GF(2) only), I am glad to send them.

With kind regards,
Justus Jeserigk
