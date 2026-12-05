Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Kernungleichung ohne 2 ≠ 0 bei d ≥ 1

Repo: https://github.com/Justus42/matmul-rank-n2m (Zweig `main`). Nenne den gelesenen SHA. Lies nur:

- `erkundung/char2-allgemein/bestandsaufnahme.md` (vor allem §1, §3 und §6 mit den Lean-Köpfen)
- `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean`
- `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean`
- `erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean`
- `erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean` und `bericht-11.md`
- `erkundung/astra-lage-10/openrouter/astra-char2-k52.md`

## Ziel

In Charakteristik 2 fallen zwei Stellen weg: die Division durch 2 in T-18 (W1) und die Diagonale der quadratischen Kernschranke (W2). Die Bestandsaufnahme zeigt: Eine einzige Ungleichung für d ≥ 1 würde ⟨3,2,20⟩, „eins über Yang“ für alle m ≥ 17 und die Steigung 606/125 (mit additiver Konstante) in jeder Charakteristik retten:

  5s ≤ 12g + 24d + h* + K   mit K ≤ 3   (Kopf `quadratic_kernel_inequality_two_free` in §6).

## Fragen, in dieser Reihenfolge

1. **Verlust bei W2.** Wie viele Dimensionen verliert `quadratic_kernel_bound` in Charakteristik 2 genau (Stellen W2a und W2b, §1.2 der Bestandsaufnahme)? Ist der Verlust konstant (unabhängig von m, r, d), und wenn ja, wie groß?
2. **Ersatz für W1 bei d ≥ 1.** Liefert die zweite Hasse-Ableitung (T-17′: w(ker u) ⊆ S ∩ U) zusammen mit einer Schranke für dim(S ∩ U) bei d ≥ 1 eine Fassung von T-18 mit konstantem Zusatz? Falls nicht: Hilft eine dritte Hasse-Ableitung oder der Frobenius-Minor aus `SlopeGrowthTwo`?
3. **Zusammensetzen.** Folgt daraus die Ungleichung mit einem K ≤ 3? Falls nur ein größeres K oder eine Schranke der Form s ≤ A·x + B erreichbar ist, nenne sie; die Bestandsaufnahme (§6, Rückfallebene) sagt, was daraus folgt.
4. **Gegenprobe.** Wenn die Ungleichung in Charakteristik 2 falsch sein könnte: Gib ein konkretes Verfahren oder eine Datenlage über GF(2^k) an, die sie verletzt, so dass ein Rechner sie prüfen kann.

## Form

- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jeder Absatz trägt eine Marke: „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- Zitiere Lean-Stellen mit Datei und Zeile. Kleine Kontrollrechnungen mit Python sind erlaubt; nenne Skript und Ausgabe.
- Ende mit einer Tabelle: Frage, Ergebnis, offene Stelle.
- Ehrlich bleiben: Trägt der Weg nicht, nenne die genaue Stelle.
