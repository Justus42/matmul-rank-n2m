Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): m = 19 in Lean, `BinTight` erweitern und Rang ≤ 20

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-m19-zeilen.md` (#2013) hat den bedingten Endsatz `rank_m19_of_binary` gebaut: Gibt es keine binären Daten mit `BinTight`, so gilt 94. Du vermutest dort, dass `BinTight` in der jetzigen Fassung zu schwach ist. Die Schritte A (Y-Daten, binäre K_P, `loc`) und B (Rang ≤ 20 mit `image_rank_six`) stehen in §4 des Berichts.

## Ziel

Ein Ziel: `BinTight` so erweitern, dass `binTight_of` weiter gilt, und `∀ X, ¬ BinTight X` beweisen. Damit folgt `94 ≤ tensorRank (ZMod 2) 3 2 19`. Folge deinen Schritten A und B. Prüfe dabei früh deine Vermutung aus Teil 2, Punkt 2: Folgen `loc` und `parity` direkt aus `syzMat_bin_iff` an den Y-Punkten?

Neue Module kommen in `paket-m19/` mit Eintrag in `paket-m19-module.txt`. Den Workflow änderst du nicht. `lean/` auf `main`, `paket-lemma-f` und `BinaryDescentRank.lean` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-m19-bintight.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-m19-bintight`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
