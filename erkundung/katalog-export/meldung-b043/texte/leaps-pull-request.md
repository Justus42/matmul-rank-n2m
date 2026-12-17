<!-- Außerhalb der Stufen, ungeprüft, kein Status. Meldetext für Leaps in Bounds; nicht abgeschickt. Alles unterhalb der Linie ist der Text des Pull Requests. -->

Title: Upper bounds for matmul-rank-2-3-m, m = 13 to 32 (and extend the family to p ≤ 32)

---

This pull request adds 20 witness certificates for ⟨2,3,m⟩, m = 13, …, 32, with
R(⟨2,3,m⟩) ≤ 5m − ⌊2m/25⌋ (64, 69, 74, 79, 84, …, 153, 158), and extends the 2 × 3 row of the
matmul-rank family in `constants/families.yml` from p ≤ 6 to p ≤ 32, because without that
extension `check_certificates.py` rejects certificates for these constants. The range is your
call: 32 matches Sedoglavic's catalogue, which lists 5m for all these formats (65, 70, …, 160).
If you prefer a smaller range, the certificates outside it can simply be dropped.

**What the certificates are.** All coefficients are rational: in ℤ[1/2] for m = 13–24, 26, 27
and in ℤ[1/6] for m = 25 and 28–32. Each file is a decomposition of ⟨3,2,m⟩ from the Lean
development of the repository Justus42/matmul-rank-n2m, commit
`0599b77ac64d9c50a2ed6e82860221038c405ffc`, mapped to ⟨2,3,m⟩ by (u, v, w) ↦ (uᵀ, w, vᵀ).
For m = 13, 14, 15, 16 and 25 the terms are a single coefficient certificate that Lean checks by
kernel computation; the other widths are direct sums of these blocks and of Hopcroft–Kerr
blocks for widths 3, 4, 5, as in the Lean proof of `MatMulRank.upper_floor25`. The `notes` of
each file name the Lean file and identifier.

**Formal status.** The Lean theorems (`MatMulRank.ranks_13_to_15`, `MatMulRank.rank_16`,
`MatMulRank.upper_floor25`, `MatMulRank.rank_25_bounds`, stated over an arbitrary field, with
the hypothesis that the field has an element other than 0 and 1 where needed) are registered on
Palomar as PALOMAR-2026-12-16-000056 v1
(https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1), from commit
`0599b77`. The certificates here only make the upper bounds over ℂ checkable by this site's
checker; they don't attest the Lean proofs.

**How it was found.** The decompositions were found by AI systems and checked in Lean 4 with
Mathlib. In the words of the Palomar entry: the research and the formalization were carried out
by AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical
arguments or the Lean proofs. ChatGPT, Codex and GPT Astra (OpenAI) produced the coefficient
certificates. No human mathematician was involved.

**Checked locally** at this repository's commit `8c54c10`:
- `python scripts/verify_certificates.py --dry-run <the 20 IDs>`: 20 of 20 passed;
- `python scripts/check_certificates.py --allow-pending --new <the 20 files>`: well formed,
  each a new upper bound (none recorded before);
- `sh scripts/build.sh check`: passes.

Only upper bounds are submitted. The repository also proves R(⟨3,2,16⟩) = 79 over every field
and R = 64, 69, 74 for m = 13, 14, 15 over fields with at least three elements; a Lean
certificate for the matching lower bounds would need a Challenge in this site's form and is
not part of this pull request.
