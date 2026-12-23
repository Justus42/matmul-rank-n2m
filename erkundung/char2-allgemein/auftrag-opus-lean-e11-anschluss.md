Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean an den Algorithmus anschließen und den Satz 55 bauen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-e11-endtests.md` (#2004) hat beide Endtests als abstrakte Kernsätze gebaut: `sec2_core` und `sec3_core`/`sec3_aug`. Der Anschluss an den Algorithmus fehlt. Als Schranke nennt der Bericht die fehlende Binarität der rechten Formen im Rahmen (`BinaryFrame` hält nur die α-Seite fest).

Genau diese Erweiterung steht seit #2003 im Paket `paket-m19`: `BinaryFrameBeta.lean` mit `BinaryCoeffsBeta`, `BinaryFrameAB`, `binaryFrameAB_scaleAlg_changeBasis` und `frame_gen_binaryAB`.

## Ziel

Ein Ziel: `R_F₂(⟨3,2,11⟩) ≥ 55` ohne die Annahme `NoProfile11` in Lean, über `NoProfile11 (ZMod 2) profileE11` mit `BinaryFrameAB` statt `BinaryFrame` und dann `M11Rest.eleven_rank_of_noE11`.

Reihenfolge:
1. **Prüfen, ob `BinaryFrameAB` reicht.** Liefert der Rahmen rechte Formen, die an den Ω-Stellen binär in denselben inneren Variablen sind wie die linken? Wenn nicht, was fehlt genau? Schreibe das Ergebnis in den Bericht, bevor du weiterbaust.
2. Astra §5.1 Absatz 2: feste binäre B₁, B₂, T₁ = Pj + fB₁, T₂ = Pj + gB₂.
3. Dot §2.1 am Algorithmus: die Projektion (1) und die Zielvektoren (2), dann `sec2_core`.
4. u ≤ 1: Astras Annullator-Eingang aus §6 (X-Rang ≤ 2 bei u = 1, Momentenabhängigkeit), dann `sec3_core`, die Multiplizitätsrechnung und die Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md`. Nach deinem Teil 2, Punkt 2 in #2004 hängt dieser Zweig vermutlich nicht an der β-Seite. Er darf deshalb zuerst kommen.
5. Der Endsatz.

**Wie die Module zusammenkommen:** `BinaryFrameBeta.lean` liegt in `paket-m19`, die E₁₁-Module in `paket-e11-rang-drei`. Kopiere keine Datei. Wähle einen Weg, bei dem jede Datei nur einmal im Repo steht, zum Beispiel einen Eintrag in `paket-e11-rang-drei-module.txt`, der auf das Modul in `paket-m19` zeigt, wenn der Workflow das so baut. Den Workflow änderst du nicht. Geht es ohne Workflow-Änderung nicht, halte an und beschreibe im Bericht, was nötig wäre.

`lean/` auf `main` und `paket-lemma-f` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-anschluss.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-anschluss`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
