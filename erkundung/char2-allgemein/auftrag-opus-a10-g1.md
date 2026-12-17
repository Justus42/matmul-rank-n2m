Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): A₁₀ bei L = 17, Regel (G1) im Dreipunktzweig

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Du bist Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 11, 15) und `versuche/` zu A₁₀. Lies vollständig:
- `erkundung/char2-allgemein/opus-a10-querstellen.md` (Satz 3);
- `erkundung/char2-allgemein/opus-a10-i1.md` (Satz 2, Regeln (G1) und (G2));
- `erkundung/char2-allgemein/opus-a10-dreipunkt-q4.md` (Lemma D, Eigenmarken, Satz 1).

Eingänge nach Bedarf, so wie dort genannt. Dazu gehören Astra §7.3 (auf L₀ höchstens vier Punkte mit F₂(P) ∈ F·P^[2]) sowie AF und GO.

**Rahmen:** A₁₀, ⟨3,2,10⟩, Länge 49, Charakteristik 2, L = 17, j = 1, Teilfall T1. Nach Satz 3 ist T1 unter (G1) unmöglich. Das ist Ausgangslage, nicht geprüft.

**Ein Ziel:** Beweise (G1), „an keinem Sonderpunkt von L₀ liegt ein Block“, im Teilfall T1. Oder schließe T1 mit einem Block an einem Sonderpunkt direkt aus. Damit wäre T1 ganz erledigt.

**Abbruchregel:** Geht es nicht auf, hörst du auf. Benenne den ersten nicht ableitbaren Schritt. Gib ein Gegenmodell an, das Inzidenz, Lemma Q, Budget, Marken und Lemma L₀ erfüllt, oder sage, warum du keines findest. Dots übrige Zusatzannahmen (E = L₀, Zusatzpunkte, große Rohgeraden), Träger mit 4 oder 5 Punkten und A₁₁ bearbeitest du nicht.

**Grenzen:** Kein Lean, keine Fremdmodelle, keine Subagenten. Höchstens zwei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/char2-allgemein/opus-a10-g1.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
