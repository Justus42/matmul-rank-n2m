Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): m = 19 in Lean fortsetzen bis zum Satz 94

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-m19-abstieg.md` (#2008) hat `binary_descent_m19` und den allgemeinen Rangsatz `BinaryDescentRank.lean` gebaut. Offen sind das τ-System, der binäre Teil der Punktkerne und die augmentierten Zeilen. §4 dort nennt die Schritte 1 bis 3 genau.

## Ziel

Ein Ziel: `no_tight_m19` und damit `94 ≤ tensorRank (ZMod 2) 3 2 19` in Lean, ohne `sorry`. Folge deinen Schritten 1 bis 3 aus #2008.

Neue Module kommen in `paket-m19/` mit Eintrag in `paket-m19-module.txt`. Den Workflow änderst du nicht. `lean/` auf `main` und `paket-lemma-f` bleiben unverändert. Ändere `BinaryDescentRank.lean` nur, wenn es nicht anders geht, denn `paket-e11-rang-drei` baut es mit.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-m19-zeilen.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-m19-zeilen`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
