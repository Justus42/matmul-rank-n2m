<!-- Außerhalb der Stufen, ungeprüft, kein Status. -->

# Release folder for matmulcatalog

This folder is the only place in this repository that
[solven-eu/matmulcatalog](https://github.com/solven-eu/matmulcatalog) may fetch schemes from.
Once the repository is wired, matmulcatalog's sync imports every file that matches the path
pattern below or is listed in `matmulcatalog-index.json`, automatically and also later. A file
that has been fetched stays in the catalog and cannot be taken back.

## Rule

- Only schemes that are **checked in this repository** and **submitted to or registered on
  Palomar** go into `schemes/` and into the index. Nothing else.
- At present that is the 20 schemes of B-043: ⟨2,3,m⟩, m = 13 … 32, rank 5m − ⌊2m/25⌋, from the
  Lean development registered as PALOMAR-2026-12-16-000056 v1.
- Never change or delete a file here once it is on `main`: matmulcatalog pins commits and
  hashes. A new version goes in under a new name.
- Adding a scheme: put the file in `schemes/`, add its format to the release list in
  `pruefe-freigabe.py`, run `python3 pruefe-freigabe.py --schreibe-index`, then
  `python3 pruefe-freigabe.py`. It must end with `all OK`.

## Path pattern

The pattern to give matmulcatalog, matched against the whole repository-relative path:

```
erkundung/katalog-export/freigabe-mmc/schemes/(\d+)x(\d+)x(\d+)_m(\d+)_(ZT|Z|Q)\.json
```

In the notation of the issue template:
`erkundung/katalog-export/freigabe-mmc/schemes/{n}x{m}x{p}_m{rank}_{class}.json`.

`pruefe-freigabe.py` checks over every file of the repository that nothing outside
`schemes/` matches this pattern. Copies of the same files elsewhere in the repository, such as
`erkundung/katalog-export/meldung-b043/schemes/`, have a different prefix and do not match.

## Contents

| Path | Content |
|---|---|
| `schemes/2x3x{m}_m{rank}_Q.json` | one scheme per file, dense-rows layout, C column-major, coefficients as JSON integers or strings `"a/b"`; byte-identical to `../meldung-b043/schemes/` |
| `matmulcatalog-index.json` | index file, spec `matmulcatalog-index/1`, licence Apache-2.0 (the repository's `LICENSE`), SHA-256 of each file |
| `pruefe-freigabe.py` | checks the pattern over the whole repository, each scheme exactly over ℚ as matmulcatalog reads it, and the index |

The schemes were found by AI systems. The research and the formalization were carried out by
AI systems, coordinated by Justus Jeserigk; no human wrote or reviewed the mathematical
arguments or the Lean proofs.
