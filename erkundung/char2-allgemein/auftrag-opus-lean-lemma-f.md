Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Lemma F in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-lemma-f`.

## Lage

Opus' Gegenlesung `erkundung/char2-allgemein/opus-gegenlesung-m18.md` (Teil 1 A.3, C.1 und Teil 2, Punkt 1) zeigt: Dots binäre Ergebnisse bei m = 17 und m = 18 sowie die Steigungen 39/8 und 327/67 hängen im Kern an Lean-Sätzen des Hauptbaums. Prosa bleiben nur
- **Lemma F** (`erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §1.1, Folgerungen F1–F4 in §§1.2–1.3, κ ≠ 0 in §2.2): Für ein Verfahren mit binären Koeffizienten ist die Auswertung J ⊕ a₁²J ⊕ a₂²J injektiv, also `DH M = ⊥` (und `V0 M = ⊥`, s = 0);
- die **Rahmenbrücke** vom F₂-Verfahren zum bewegten Lean-Rahmen (`Moves alg M`, `FiberProp`).

Die Machbarkeitsnotiz in `opus-binaerer-schritt-m10-12.md` §5 hält Lemma F für ein kleines Paket: `BilinearAlgorithm.correct`, Frobenius auf binären Koeffizienten, det(X^{[2]}) = det(X)².

## Ziel

1. **Lemma F in Lean**, ohne `sorry`, in den Begriffen des Hauptbaums (`Moves`, `DH`, `V0`, `diagEval` aus `lean/YangBounds/SlopeFrame.lean`, `SlopeSixteenCharTwoClose.lean`, `FamDefs.lean`). Die genaue Form der Binaritätsvoraussetzung und des Rahmens wählst du; sie soll zu der Art passen, wie der Hauptbaum den bewegten Rahmen über einem Erweiterungskörper bildet.
2. **Wenn 1 steht:** die Folgerung bei d = 0 als ein Satz, der `quadratic_budget_two`, `HP2_le_S`, `zero_d_brentU`, `zero_d_brentQ` und `zero_brent_quadratic_budgets` mit Lemma F verbindet (6n ≤ dim S), und, falls die Rahmenbrücke im Hauptbaum schon vorhanden ist oder sich kurz schließen lässt, der Ausschluss der Länge 88 für binäres ⟨3,2,18⟩.
3. Beschreibe für die Rahmenbrücke genau, was im Hauptbaum vorhanden ist und was fehlt.

Freie Hand beim Weg. Ändere nichts unter `lean/`.

**Abbruchregel:** Schließt Ziel 1 nach höchstens sechs Rechenblöcken nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau (Lean-Aussage und woran es hängt). Lege den Ansatz in `versuche/` ab.

## Lieferung

- Ein Lean-Paket unter `erkundung/char2-allgemein/lean/paket-lemma-f/` mit Modulliste `erkundung/char2-allgemein/lean/paket-lemma-f-module.txt` nach dem Muster in `.github/workflows/erkundung-n2n.yml`. Damit es in Actions baut, darfst du in dieser Workflow-Datei genau einen Matrixeintrag und die zugehörigen Pfade ergänzen (`listdir` `char2-allgemein/lean`); sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-lemma-f.md`: Aussagen der Sätze im Wortlaut, Achsenliste, Build-Ergebnis, Zuordnung zu den Prosa-Schritten von Lemma F. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
