Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): m = 19 in Lean, die straffe Lage und der Satz 94

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

Dein Paket `erkundung/char2-allgemein/lean/paket-m19/` (#1997) hat die Schritte 1, 2 und 4. Es fehlt `no_tight_m19` (Bericht `opus-lean-m19.md` §6) mit den Bausteinen:
1. Dimensionsanschluss;
2. β-Erweiterung von `BinaryFrame`;
3. binärer Abstieg;
4. Punktkerne;
5. augmentierte Zeilen mit `image_rank_six`.

Nach deiner Schätzung sind 3 und 5 je mindestens so groß wie das ganze bisherige Paket.

## Ziel

Ein Ziel: `94 ≤ tensorRank (ZMod 2) 3 2 19` in Lean, ohne `sorry`.

**Erster Rechenblock: Verschlankung prüfen, bevor du baust.** Untersuche kurz und schriftlich:
- **(a)** Schließt eine reine Dimensionszeile das straffe Profil (k, g, d, e, h*, n) = (2, 0, 0, 0, 3, 6) schon aus? Dort gilt Gleichheit in der Null-Defekt-Schranke, also HP₂ = S und dim K₂(H) = 0. Infrage kommen etwa HP₃ ⊆ S·P₁ oder eine Zeile aus h*, vgl. Teil 2, Punkt 2 deiner Gegenlesung #1998. Gelingt das, entfallen die Bausteine 2 bis 5.
- **(b)** Lässt sich die β-Erweiterung umgehen, weil der Endsatz nur über `ZMod 2` gebraucht wird?
- **(c)** Braucht `image_rank_six` den vollen Abstieg, oder genügen schwächere Eingänge (nur die Punktkerne in der Form `LocalImage`)?

Nimm den kürzesten Weg, der trägt. Beschreibe im Bericht, was die Prüfung ergab, auch wenn (a)–(c) nichts bringen.

Neue Module kommen in `paket-m19/` mit Eintrag in `paket-m19-module.txt`. Das Paket steht schon in der Matrix des Workflows; den Workflow änderst du nicht. `lean/` auf `main` und `paket-lemma-f` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Bausteine ohne `sorry`, in der Reihenfolge 1, 2, 4, 3, 5, und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-m19-straff.md`:
- **Teil 1:** Ergebnis der Verschlankungsprüfung, Ergebnis je Baustein (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen) und die Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-m19-straff`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
