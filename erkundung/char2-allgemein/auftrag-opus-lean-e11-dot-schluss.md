Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean, `NoE11U1` und Satz 55

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-e11-u-eins.md` (#2017) hat den Endsatz auf `NoE11U1` zurückgeführt (`eleven_rank_of_noU1`). Die Fallunterscheidung nach k_H steht. Für u = 1 stehen u ≥ 1, ℓ = q_Ω = 1, die erste Fehlersyzygie und `first_syzygy_line`. Dein „Nächster Schritt (genau)“ dort nennt die vier verbleibenden Schritte aus Dots letztem Datensatz (`erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §§3–5):
1. Lokalisierung an P₀;
2. Normalform und Eindeutigkeit;
3. drei binäre Rechtsformen;
4. ⟨2,2,3⟩-Projektion mit 216 Tripeln.

## Ziel

Ein Ziel: `NoE11U1` und damit `R_F₂(⟨3,2,11⟩) ≥ 55` in Lean, ohne `sorry`. Folge deinen Schritten 1 bis 4. Die endliche Prüfung in Schritt 4 geht mit `decide` wie `E11EndtestDrei.check3_parts`, nicht mit `native_decide`.

Den Workflow änderst du nicht. `lean/` auf `main` und `paket-lemma-f` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau. Findest du in Dots Prosa eine Lücke, halte dort an und beschreibe sie.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-dot-schluss.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste. Wenn der Endsatz steht: seine genaue Lean-Aussage und eine Liste aller Annahmen, die er noch trägt.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte, darunter: Was wäre nötig, um die Module in den Hauptbaum `lean/` zu portieren?

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-dot-schluss`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
