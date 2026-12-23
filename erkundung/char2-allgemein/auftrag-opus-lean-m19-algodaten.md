Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): m = 19 in Lean, `binTightY_of` und Satz 94

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-m19-bintight.md` (#2018) hat die binäre Hälfte gebaut: `not_binTightY` und den bedingten Endsatz `rank_m19_of_tightY`. Es fehlt, dass die Daten jedes binären Algorithmus der Länge ≤ 93 `BinTightY` erfüllen. §5 dort nennt die vier Felder (a) Rang 2 auf Ω, (b) `KQ`, (c) `LocGen` (der größte Schritt), (d) `hmix`.

## Ziel

Ein Ziel: `binTightY_m19` (oder `binTightY_of` neben `binTight_of`) und damit `94 ≤ tensorRank (ZMod 2) 3 2 19` in Lean, ohne `sorry`. Folge deinem Plan aus §5, in der Reihenfolge (a), (b), (d), (c).

Neue Module kommen in `paket-m19/` mit Eintrag in `paket-m19-module.txt`. Den Workflow änderst du nicht. `lean/` auf `main`, `paket-lemma-f` und `BinaryDescentRank.lean` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-m19-algodaten.md`:
- **Teil 1:** Ergebnis je Feld (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste. Wenn der Endsatz steht: seine genaue Lean-Aussage und eine Liste aller Annahmen, die er noch trägt.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-m19-algodaten`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
