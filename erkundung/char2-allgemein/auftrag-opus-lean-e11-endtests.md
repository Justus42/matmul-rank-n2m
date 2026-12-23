Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean mit Dots kurzen Endtests abschließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`erkundung/char2-allgemein/opus-lean-e11-rang-eins.md` (#1995) hat Astra §5 Absätze 1–4 in Lean gebracht (`sec5`, `sec5_xy`, `exists_normal_form` in `paket-e11-rang-drei/E11RangEins.lean`). Offen sind §5.1 und §6.

Dot hat für beide Endtests kurze Wege geliefert: `erkundung/char2-allgemein/chatgpt-e11-endtests-kurz.md`, mit Prüfer im Ordner daneben. Der Begleitchat hat ihn nachlaufen lassen; die Ausgabe ist gleich. Gegengelesen ist Dots Bericht nicht.
- **§5.1:** Projektion auf drei rechte Koordinaten j, b, c, dann 27 Saatfälle mit je zwei 12-Bit-Zeugen v, w. Das ersetzt 117 Paare und 48 Pfadebenen.
- **§6:** Lemma über primitive binäre Normalenpolynome vom Grad ≤ 2. Das ersetzt die Flachlisten 651 und 1834.

## Ziel

Ein Ziel: `R_F₂(⟨3,2,11⟩) ≥ 55` ohne die Annahme `NoProfile11` in Lean, über `NoProfile11 (ZMod 2) profileE11` und `M11Rest.eleven_rank_of_noE11`. Nimm Dots Wege, nicht Astras Listen. Die Reihenfolge aus deinem Abschnitt „Nächster Schritt“ in #1995 gilt:
1. Astra §5.1 Absatz 2: feste binäre B₁, B₂ und T₁ = Pj + fB₁, T₂ = Pj + gB₂.
2. Dots §2: Projektion (1), Beitragsfälle aus §2.2, die 27 Zertifikate per `decide` (kein `native_decide`), Rang ≤ 2 gegen die drei unabhängigen Zielvektoren.
3. Dots §3 für u ≤ 1. Die Multiplizitätsrechnung aus Astra §6 und die Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md` bleiben nötig.
4. Der Endsatz.

Neue Module kommen in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/` mit Eintrag in `paket-e11-rang-drei-module.txt`. Das Paket steht schon in der Matrix des Workflows; den Workflow änderst du nicht. `lean/` auf `main` bleibt unverändert.

**Gegenlesung nebenbei:** Weil du Dots Herleitungen in Lean nachbaust, liest du sie dabei gegen. Halte fest, wo Dots Text nicht trägt, eine Lücke hat oder anders gehen musste.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau. Hängt ein Schritt an einem Fehler in Dots Text, brich dort ab und beschreibe ihn.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-endtests.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste und dein Urteil zu Dots §2 und §3 (trägt / trägt mit Korrektur / trägt nicht).
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-endtests`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
