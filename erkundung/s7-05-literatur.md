# S7-05: Literatur zu Rangprofilen und Schranken für ⟨n,2,m⟩

> **Hinweis vorab.** Erkundung nach Protokoll 0.9, Abschnitt 3, Stufe 7, Frage 4. Diese Datei setzt keinen Status, enthält kein Prüfurteil und beweist nichts. Nichts hier hat einen Status über „behauptet“. Den Status setzt nur der Orchestrator.

(Zwischenstand, wird fortgeschrieben.)

## Anhang: Suchprotokoll (wörtlich, laufend)

Alle Abrufe am 29.11.2026 aus dieser Umgebung.

- `curl https://arxiv.org/abs/2609.18722`, `…/2609.14393`, `…/2609.22054`: 200
- `curl -L https://arxiv.org/pdf/2609.18722v1`, `…/2609.14393v3`, `…/2609.22054v1`: 200, mit `pdftotext -layout` gelesen
- arXiv-API `http://export.arxiv.org/api/query`, sortiert nach Einreichdatum absteigend:
  - `abs:"rank profile" AND abs:"matrix multiplication"` → 5 Treffer, einschlägig nur 2609.18722
  - `abs:"split flattening"` → 1 Treffer: 2609.18722
  - `ti:"matrix multiplication" AND abs:"lower bound" AND abs:"tensor rank"` → 3 Treffer (2609.06725, 1711.04427, 1601.08229)
  - `abs:"Hopcroft-Kerr"` → 2 Treffer (2609.22054, 2609.14393)
  - `abs:"Hopcroft" AND abs:"Kerr" AND abs:"lower bound"` → 1 Treffer (1209.2184, nicht einschlägig)
  - `abs:"matrix multiplication" AND abs:"lower bound" AND abs:"rank"` → 50 Treffer, Titel gesichtet
  - `abs:"bilinear complexity" AND abs:"lower bound"` → 4 Treffer
  - `abs:"border rank" AND abs:"matrix multiplication" AND abs:"lower bound"` → 18 Treffer
  - `abs:"Koszul flattening"` → 8 Treffer
  - `abs:"2 x 2" AND abs:"matrix multiplication" AND abs:"border rank"` → 2 Treffer (1509.08323, 1305.0779)
  - `abs:"rectangular matrix multiplication" AND abs:"lower bound" AND abs:"rank"` → 0 Treffer
- arXiv-API `id_list=2603.07280,2609.06725,2610.01639,2505.09824,2609.12121,1509.08323,1206.1530,1211.6320,1112.6007,1706.04225,1911.07981,1601.08229,2610.08504`: Abstracts gelesen
- `curl -L https://arxiv.org/pdf/2609.06725v2`, `…/2603.07280v11`: 200
- `curl https://zenodo.org/api/records/21895175` → 302 (Konzept-DOI), `…/21895176` → 200; PDF `exact-f2-rank-of-2x3-by-3x4-matrix-multiplication.pdf` geladen (200), Lizenz laut Metadaten CC-BY-4.0
