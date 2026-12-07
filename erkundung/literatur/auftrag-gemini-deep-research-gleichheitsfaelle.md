Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Gemini Deep Research: Gleichheitsfälle von Abflachungsschranken

Ein einziger Prompt (Deep Research). Ergebnis als PDF; Justus legt es unter `erkundung/literatur/gemini-gleichheitsfaelle.pdf` ab, der Begleitchat schreibt eine Notiz dazu.

## Prompt

```
Research question (mathematics, algebraic complexity theory). Please write a thorough literature report in German.

Context: We study the tensor rank R(⟨3,2,m⟩) of the matrix multiplication tensor for 3×2 times 2×m matrices, over arbitrary fields including characteristic 2. The upper bound is 5m (Hopcroft–Kerr 1971). Recent lower bounds: Yang 2026 (arXiv:2609.14393) ⌈(24m+2)/5⌉; Tsyganov, Parkina, Samsonov, Rakhuba 2026 (arXiv:2609.22054) > 24m/5. For ⟨2,2,m⟩ the exact rank ⌈7m/2⌉ over every field is attributed to Shitov 2026. Border rank of ⟨3,2,m⟩ is at most 14m/3 + O(1), so arguments seeing only flattenings or border rank cannot reach 5m.

We are interested in decompositions T = Σ_t α_t ⊗ β_t ⊗ γ_t that are tight for a flattening or split-flattening bound, i.e. where Σ_t rank(α_t) equals the dimension bound exactly ("saturation", excess Δ_A = 0). In that case the summand matrices give pairwise orthogonal idempotents. We want structural consequences of such equality cases that could force an exact decomposition to split into blocks, or allow removing k columns of the m-dimensional factor while killing at least c·k summands (a compression/induction step).

Please find and summarize, with exact citations (authors, title, year, arXiv/DOI, theorem numbers):
1. Results on decompositions attaining a flattening, Koszul flattening, or substitution-method lower bound with equality: rigidity, uniqueness, normal forms, direct-sum splitting.
2. Results on "tight" or "sharp" tensor decompositions of matrix multiplication tensors and their symmetry groups (e.g. uniqueness of Strassen's algorithm, de Groote; Burichenko; Landsberg; Chiantini et al.), and whether analogous statements are known for ⟨n,2,m⟩.
3. Direct-sum and additivity results (Strassen's additivity conjecture, Shitov's counterexample, cases where additivity holds, e.g. JaJa–Takche) that apply to matrix multiplication tensors with one small dimension.
4. Inductive or column-elimination lower-bound proofs for families ⟨n,2,m⟩ or ⟨2,2,m⟩ that achieve the exact rate, and why they fail for ⟨3,2,m⟩.
5. Any work since 2024 (including AI-assisted work and GitHub/Lean formalizations) on lower bounds for ⟨3,2,m⟩ or ⟨n,2,m⟩.

Clearly separate what you read in the source from what you infer. Mark any statement you could not verify. Do not invent references.
```
