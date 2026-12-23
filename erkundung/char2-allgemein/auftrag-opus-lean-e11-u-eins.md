Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean, Zweig u ≤ 1, Fallunterscheidung nach k_H und Satz 55

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-e11-schluss.md` (#2012) hat den Fall u = 2 abgeschlossen (`u_two_false`, `u_ne_two_AB`, `noE11AB_u_two`). Für den Endsatz fehlen nach deinem „Nächster Schritt“ der Zweig u ≤ 1 und die Fallunterscheidung nach k_H für `BinaryFrameAB` (`hbin` in `E11Kubik`, `SyzU` für k_H = 10).

**Zu deiner Frage, ob die Prosa u ≤ 1 schließt:** Die offene Realisierungsfrage aus Astra §7 ist in `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` (Dot) beantwortet. Opus hat das in #1720 (Kette m = 11) und #1733 gegengelesen. Die Lücke E.6 und die Nachträge E.7, E.8 von Astra (#1724) trägt ebenfalls #1733. Die Einträge `e11-f2-ausschluss` in `erkundung/stand.yml` nennen die Fundstellen. Dot hat dabei binäre rechte Formen benutzt; die gibt `BinaryFrameAB` jetzt her. Dots kurzer §6-Test steht als `sec3_core`/`sec3_aug` in Lean (#2004).

## Ziel

Ein Ziel: `R_F₂(⟨3,2,11⟩) ≥ 55` ohne `NoProfile11`, über `NoProfile11AB (ZMod 2) profileE11` und `eleven_rank_of_noE11AB`.
1. Zweig u ≤ 1: erste Fehlertripel und ℒ mit d_Ω = q_Ω = 1, Annullator F, K = Z^⊥, Paarung mit Z, dann `sec3_aug`/`sec3_core`, Multiplizität und die Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md`.
2. Fallunterscheidung nach k_H: `hbin` durch die Rahmenkoordinaten ersetzen (dein Teil 2, Punkt 3), k_H = 10 über `SyzU`.
3. Endsatz.

Prüfe zuerst kurz, ob du für Schritt 1 den Annullator-Weg von Astra §6 überhaupt brauchst oder ob Dots letzter Datensatz direkter anschließt. Nimm den kürzeren Weg.

Den Workflow änderst du nicht. `lean/` auf `main` und `paket-lemma-f` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau. Findest du in der Prosa eine Lücke, halte dort an und beschreibe sie.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-u-eins.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-u-eins`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
