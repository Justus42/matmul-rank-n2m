Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): A₁₀ bei L = 17, Querstellen im Dreipunktzweig (G2)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Du bist Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 11, 15), `versuche/` zu A₁₀ und vollständig `erkundung/char2-allgemein/opus-a10-i1.md` (Satz 2 und §§2–7). Eingänge nach Bedarf, so wie dort genannt.

**Rahmen:** A₁₀, ⟨3,2,10⟩, Länge 49, Charakteristik 2, L = 17, j = 1, Teilfall T1. Satz 2 schließt T1 unter den Regeln (G1) und (G2) aus. Das ist Ausgangslage, nicht geprüft.

**Ein Ziel:** Beweise (G2), „keine inzidente Stelle ist eine Querstelle“, im Teilfall T1. Oder schließe T1 mit einer Querstelle direkt aus.

Ansatzpunkt: Die Querkosten nach Astra (11) sind hoch. Eine Querstelle braucht mindestens sechs Punkte zur Aufhebung, und für ihre Gerade gilt dim ρX_{L′} ≥ 8. Prüfe, ob das zusammen mit dem Budget Σ d_P = 19, Lemma Q und den Marken schon reicht.

**Abbruchregel:** Geht (G2) nicht auf, hörst du auf. Benenne den ersten nicht ableitbaren Schritt und gib ein Gegenmodell an, das Inzidenz, Lemma Q, Budget und Marken erfüllt, oder sage, warum du keines findest. (G1), Träger mit 4 oder 5 Punkten und A₁₁ bearbeitest du nicht.

**Grenzen:** Kein Lean, keine Fremdmodelle, keine Subagenten. Höchstens zwei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/char2-allgemein/opus-a10-querstellen.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
