Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean, Fall (11, 21), Rang drei

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien.

## Lage

E₁₁ (11,21) ist der offene Kern des F₂-Strangs. Daran hängen R₂(11) = 55 in Lean und über A₁₂ die 60 (`erkundung/lage-n2m.md` §3). `paket-e11-elf` (Bericht `erkundung/char2-allgemein/opus-lean-e11-elf.md`, #1940) enthält schon:
- die formalen Relationen;
- dim D = 5;
- die symmetrische Matrix N;
- den Ausschluss von Rang zwei;
- die Eingänge für Rang eins und Rang drei.

Prosa: Astra §4 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`).

## Ziel

Den Fall Rang drei aus Astra §4 in Lean schließen, nach „Nächster Schritt (genau benannt)“ im Bericht:
1. **Nichtbinärer Nullpunkt d (§4 Abs. 9).**
   - Zuerst die algebraische Aussage über `MvPolynomial (Fin 3) K` (falls nötig mit (2 : K) = 0): Gilt aᵀ B (a × a^[2]) = 0 als Polynom in a, so ist B skalar.
   - Dann die Kette über `sup_ker_eq` und `Dloc` bis zum Widerspruch zu `finrank_D`.
2. **Binärer Nullpunkt d (§4 Abs. 8).**
   - Erster Satz: Für j ∈ D ist j(t) an jeder Ω-Stelle t durch den linken Wert bestimmt.
   - Dann Schritt 2(b) oder ein Ersatz dafür, und der Widerspruch zur Unabhängigkeit der zwölf Normalenspalten.

Den Zuschnitt wählst du. Astra §5 (Rang eins) nur angehen, wenn Rang drei ganz steht.

Ändere nichts unter `lean/` und in den vorhandenen Paketen. Ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-rang-drei/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`.
- In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen, sonst nichts an Workflows. Justus hat das mit diesem Auftrag freigegeben.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-rang-drei`, ohne Ziffern und Zahlwörter.
