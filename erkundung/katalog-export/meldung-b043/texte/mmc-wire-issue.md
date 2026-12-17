<!-- Außerhalb der Stufen, ungeprüft, kein Status. Text für ein Issue an solven-eu/matmulcatalog mit der Vorlage „Wire a scheme repository“; nicht abgeschickt. Ersetzt als Weg das ältere texte/mmc-issue.md (One-off), das überholt ist.

So geht Justus vor (nur Browser):
1. Erst nach dem Merge des Pull Requests, der den Ordner erkundung/katalog-export/freigabe-mmc/ auf main bringt.
2. Commit-Adresse holen: https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/katalog-export/freigabe-mmc/matmulcatalog-index.json öffnen, rechts oben „…“ → „Copy permalink“. Die kopierte Adresse enthält statt „main“ eine 40-stellige Commit-ID. Sie ersetzt unten <INDEX-PERMALINK>.
3. https://github.com/solven-eu/matmulcatalog/issues/new/choose öffnen, bei „Wire a scheme repository“ auf „Get started“ klicken.
4. Die Felder der Vorlage der Reihe nach mit den Blöcken unten füllen (je Feld den Inhalt unter der passenden Überschrift; die Überschriften selbst nicht kopieren). Im Auswahlfeld „File layout“: „dense rows (Perminov)“.
5. „Submit new issue“.
-->

## Title

```
Wire repository: Justus42/matmul-rank-n2m
```

## Repository URL

```
https://github.com/Justus42/matmul-rank-n2m
```

## Index file URL, at a commit (matmulcatalog-index/1)

```
<INDEX-PERMALINK>
```

(Form: `https://github.com/Justus42/matmul-rank-n2m/blob/<40-hex commit>/erkundung/katalog-export/freigabe-mmc/matmulcatalog-index.json`)

## Path pattern of the scheme files

```
erkundung/katalog-export/freigabe-mmc/schemes/{n}x{m}x{p}_m{rank}_{class}.json
```

## File layout

dense rows (Perminov)

## Licence (SPDX id, or "none")

```
Apache-2.0
```

## How to cite you

```
Justus Jeserigk (coordinator; research and formalization by AI systems), matmul-rank-n2m, 2026, https://github.com/Justus42/matmul-rank-n2m. Lean proofs registered on Palomar as PALOMAR-2026-12-16-000056 v1 (https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1), commit 0599b77ac64d9c50a2ed6e82860221038c405ffc. No paper or DOI.
```

## How the schemes are built

```
Please follow only the folder erkundung/katalog-export/freigabe-mmc/ of this repository. The rest of the repository is exploratory work and is not released; it holds other JSON files, including copies of these schemes under other paths. As a regular expression on the full repository path:

  erkundung/katalog-export/freigabe-mmc/schemes/(\d+)x(\d+)x(\d+)_m(\d+)_(ZT|Z|Q)\.json

We checked over every file of the repository that only the 20 files below match it (pruefe-freigabe.py in the same folder). Only schemes that are checked in this repository and submitted to or registered on Palomar go into this folder; its README.md states the rule. Files there are never rewritten; new versions get new names.

Contents now: 20 schemes for <2,3,m>, m = 13 to 32, rank 5m - floor(2m/25) (64, 69, 74, 79, 84, 89, 94, 99, 104, 109, 114, 119, 123, 128, 133, 138, 143, 148, 153, 158). docs/catalog.json at your commit 799a660 lists 5m for these formats (65 ... 160). Class Q: coefficients in Z[1/2] for m = 13-24, 26, 27 and in Z[1/6] for m = 25, 28-32. Dense rows, A and B row-major, C column-major, coefficients as JSON integers or strings "a/b". Non-commutative (bilinear) schemes. The index gives SHA-256 of each file.

Construction: for m = 13, 14, 15, 16 and 25 a single block each, the coefficient certificates of a Lean 4 / Mathlib development (lean/YangBounds/PappusData13.lean, PappusData14.lean, PappusDyadic.lean, PappusData25Q.lean at commit 0599b77), stated there for <3,2,m> and transposed to <2,3,m> by (u, v, w) -> (u^T, w, v^T). Every other width is a direct sum along the columns of B of these blocks and of Hopcroft-Kerr blocks for widths 3, 4, 5 (Hopcroft and Kerr 1971; lean/YangBounds/PappusHopcroftKerr.lean). The `construction` field of the index names the blocks per file. Lean checks the blocks by kernel computation and proves R(<3,2,m>) <= 5m - floor(2m/25) for every m >= 3 over fields with an element other than 0 and 1 (MatMulRank.upper_floor25); the assembled tables for the composite widths are not themselves Lean objects.

How it was found: the decompositions were found by AI systems and checked in Lean. In the words of the Palomar entry: the research and the formalization were carried out by AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical arguments or the Lean proofs. ChatGPT, Codex and GPT Astra (OpenAI) produced the coefficient certificates. No human mathematician was involved.

Checked on our side: each file evaluated exactly over Q as your dense-rows reader takes it (pruefe-freigabe.py; all identities hold, a changed coefficient is detected). We did not run your Java gate (ImportContributedSchemes).

Over GF(2) alone the repository also has decompositions of <3,2,m> with 79, 84 and 89 terms for m = 16, 17, 18, without a lift to Q. They are not in the release folder.
```
