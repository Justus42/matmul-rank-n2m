Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean fortsetzen bis zum Satz 55

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

`opus-lean-e11-anschluss.md` (#2007) hat die rechten Formen binär gemacht, die Reduktion `eleven_rank_of_noE11AB` gebaut und Astra §5.1 bis `second_par` geführt. Der Abschnitt „Nächster Schritt“ dort nennt die Reihenfolge: 2c, 2d, Dot §2.1, u ≤ 1, Endsatz.

Neu verfügbar aus #2008 (`paket-m19/BinaryDescentRank.lean`): `finrank_ker_map`, `ker_map_eq_span` und `exists_basis_ker_map`, also Rang und Basis eines binären linearen Systems über jeder Körpererweiterung. Binde das Modul wie bisher über die Bauliste ein, ohne Kopie.

## Ziel

Ein Ziel: `R_F₂(⟨3,2,11⟩) ≥ 55` ohne `NoProfile11`, über `NoProfile11AB (ZMod 2) profileE11` und `eleven_rank_of_noE11AB`. Folge deiner Reihenfolge aus #2007. Wenn der Zweig u ≤ 1 (Astra §6: Annullator F, K = Z^⊥, Paarung mit Z, Multiplizität, Schlussrechnung) zu groß wird, schließe zuerst u = 2 vollständig ab. Liefere das als eigenen Satz.

Den Workflow änderst du nicht. `lean/` auf `main` und `paket-lemma-f` bleiben unverändert.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht der Endsatz dann nicht, liefere die gebauten Teile ohne `sorry` und benenne den nächsten Schritt genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-schluss.md`:
- **Teil 1:** Ergebnis je Schritt (steht / steht nicht), Belegarten (hergeleitet, nachgerechnet, übernommen), Achsenliste.
- **Teil 2 „Was sich ergibt“:** höchstens drei vermutete Punkte.

Dazu die Lean-Module und ein Eintrag unter `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-schluss`. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
