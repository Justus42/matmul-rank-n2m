Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): m = 19 in Lean, binärer Abstieg und augmentierte Zeilen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-m19-straff.md` (#2003) hat die Bausteine 1 und 2 sowie den generischen Teil von Baustein 4 gebaut. Neu ist `point_kernels_tight`, also H = ⊕_P H_P⁰. Es fehlen der binäre Abstieg (Baustein 3), der binäre Teil der Punktkerne und die augmentierten Zeilen (Baustein 5). Den nächsten Schritt hast du in §4 des Berichts genau benannt.

## Ziel

Ein Ziel: `no_tight_m19` und damit `94 ≤ tensorRank (ZMod 2) 3 2 19` in Lean, ohne `sorry`. Folge deinem Plan aus §4 von #2003.

Prüfe dabei früh deine beiden Hinweise aus Teil 2:
- Gilt K_P ⊗ F = H_P⁰? Dann fallen Wand und Wandeindeutigkeit in Baustein 5 weg.
- Lässt sich der Abstieg als Rang-Invarianz unter Körpererweiterung für lineare Systeme mit F₂-Koeffizienten schreiben? Wenn ja, bau diesen Satz allgemein. Er wird auch anderswo gebraucht, etwa für den E₁₁-Anschluss (`opus-lean-e11-anschluss`).

Neue Module kommen in `paket-m19/` mit Eintrag in `paket-m19-module.txt`. Den Workflow änderst du nicht. `lean/` auf `main` und `paket-lemma-f` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-m19-abstieg.md`:
- **Teil 1:** Ergebnis je Baustein (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-m19-abstieg`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
