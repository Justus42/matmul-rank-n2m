Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): binäres ⟨3,2,17⟩ in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-m17`.

## Lage

Dein Paket `erkundung/char2-allgemein/lean/paket-lemma-f/` (Bericht `opus-lean-lemma-f.md`) enthält Lemma F, die Rahmenbrücke `binary_moving_frame`, `six_n_le_S` und `binary_eighteen_rank_zmod_two` (89 ≤ tensorRank (ZMod 2) 3 2 18); der Actions-Lauf ist grün.

Für m = 17 behauptet Dot R_{F₂}(⟨3,2,17⟩) = 84 (`chatgpt-m17-f2-abschluss.md`), gegengelesen von Fable (`fable-gegenlesung-m17-abschluss.md`: Kubik-Lemma ohne Lücke, Opus' Profilfilter unnötig) und Helium (`antigravity-gegenlesung-m17-eingaenge.md`: Rahmen-Eingänge ohne Lücke). Der neue Eingang ist das **Kubik-Lemma** 3s − w ≤ u_S ≤ g + 2d für binäre linke Faktoren über die Fano-Kubiken F_ij = X_iX_j(X_i + X_j). Die obere Hälfte steht schon im Hauptbaum (`first_budget`, `lean/YangBounds/SlopeBrentImage.lean`, siehe `opus-kubik-fq.md`). Zusätzlich gibt Fables Punktepaar-Lemma über F₂ 2(2n − m) + q_Y ≤ g + 2d (`fable-dimensionsformel-h.md` §8, nicht gegengelesen).

## Ziel

1. **Kubik-Lemma in Lean**, ohne `sorry`, im bewegten Rahmen für binäre Verfahren (aufbauend auf `paket-lemma-f`): mindestens die schwache Form 2s ≤ g + 2d, wenn möglich 3s − w ≤ g + 2d − q_Y.
2. **Wenn 1 steht:** der Ausschluss der Länge 83 für binäres ⟨3,2,17⟩ und `84 ≤ tensorRank (ZMod 2) 3 2 17`, mit derselben Struktur wie `binary_eighteen_length`. Wähle den kürzesten Weg durch die Profilarithmetik (Fable: an Länge 83 bleibt nur das A-Profil); nenne jeden Lean-Satz, auf den er sich stützt.
3. **Abgleich-Notiz** zu beiden Paketen: Für jeden Endsatz in einem Satz, was er in gewöhnlicher Sprache sagt, und welche Definitionen (`tensorRank`, `BinaryCoeffs`, `BilinearAlgorithm`) dabei genau gemeint sind. Das ersetzt keinen formalen Aussagen-Abgleich.

Freie Hand beim Weg. Ändere nichts unter `lean/` und nichts in `paket-lemma-f/`.

**Abbruchregel:** Schließt Ziel 1 nach höchstens sechs Rechenblöcken nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau. Lege den Ansatz in `versuche/` ab.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-kubik/` mit Modulliste `erkundung/char2-allgemein/lean/paket-kubik-module.txt` (sie darf die Dateien aus `paket-lemma-f/` mit aufführen). In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-m17.md`: Sätze im Wortlaut, Achsenliste, Build-Ergebnis, Zuordnung zu den Prosaschritten, die Abgleich-Notiz. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
