Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): `module` als erste Zeile in den Lean-Dateien der Erkundung

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md`.

**Anlass:** Der Entwurfs-PR #1205 (Palomar-YAML) zeigt, dass der Workflow `lean-project.yml` im Schritt „Palomar rules for every .lean file of the repository (S16-01)“ scheitert: 13 Dateien unter `erkundung/n2n/lean/` beginnen mit der Kommentarzeile „-- Außerhalb der Stufen, ungeprüft, kein Status.“ statt mit `module`. Betroffen sind `paket-n4/` (N4Barrier, N4Basis, N4Coupling, N4Quadric, N4Quotient) und `paket-rechteck/` (RectChain, RectEnd, RectEquality, RectFamily, RectGeneric, RectKern, RectSolution, RectStatements). Wendet Palomar dieselbe Regel an, scheitert sonst jede künftige Einreichung von `main`.

**Auftrag:** In genau diesen Dateien `module` an den Anfang stellen und die Kommentarzeile direkt dahinter. Sonst nichts ändern. Danach:

1. `python3 .github/scripts/lean_report.py palomar-rules` wie in `lean-project.yml` aufrufen; es darf keine `.lean`-Datei des Repos mehr bemängelt werden.
2. Den Workflow `erkundung-n2n.yml` auf dem Zweig laufen lassen (die Pakete müssen weiter bauen, ohne `sorry`, nur Standardaxiome).

Ergebnis beider Prüfungen mit Lauf-ID in die PR-Beschreibung. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
