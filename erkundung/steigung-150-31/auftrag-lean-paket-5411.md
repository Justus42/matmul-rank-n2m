Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 54/11 mit Endlichkeitskorrektur

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; die Abgabe steht unten. Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.

## Ziel

**hergeleitet (Prosa)** — Über jedem Körper K mit einem Element außer 0 und 1 gilt für alle m ≥ 3:

    11 · R(m) ≤ 54m + 21,   gleichwertig R(m) ≤ ⌈54m/11⌉ + 1,

mit R(m) = `MatMulRank.tensorRank K 3 2 m`.

Beweisskizze: Schreibe m = 99q + s mit s ∈ {0, 3, 4, …, 98, 100, 101}. Ist der übliche Rest 1 oder 2, nimm einen 99er-Block weniger. Für die Blöcke gilt:

- Breite 99: höchstens 486;
- Breite s ≥ 3: höchstens 5s − ⌊2s/25⌋.

Mit Subadditivität folgt 11·R(m) ≤ 54·99q + 11·(5s − ⌊2s/25⌋). Bleibt s − 11⌊2s/25⌋ ≤ 21 auf der Restmenge zu zeigen. Das Maximum 21 wird bei s = 98 erreicht. Der Begleitchat hat das für 3 ≤ m < 3000 mit einem Programm nachgerechnet (vermutet für den Lean-Beweis, nicht geprüft).

## Leseliste

- `CLAUDE.md`
- `erkundung/steigung-150-31/lean/paket-kernsatz/KernsatzEnd.lean` (Satz `tensorRank_3_2_99_le`, Z. 177)
- `erkundung/steigung-150-31/lean/paket-pappus/PappusAsymptotic.lean` (`upper_bound_floor25`, Z. 16; `rank_subadditive`, Z. 58)
- ihre Importe, soweit nötig
- `erkundung/steigung-150-31/lean/paket-a9-module.txt` und `.github/workflows/erkundung-pakete.yml` (wie Pakete gebaut werden)

## Lieferung

1. Neue Datei `erkundung/steigung-150-31/lean/paket-5411/Upper5411.lean` mit `module`-Kopf, höchstens 10.000 Zeilen, nur Standardaxiome, kein `native_decide`. Sie enthält:
   - `upper_54_11 (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ) (hm : 3 ≤ m) : 11 * tensorRank K 3 2 m ≤ 54 * m + 21`;
   - `upper_54_11_ceil` mit derselben Hypothese: `tensorRank K 3 2 m ≤ (54 * m + 10) / 11 + 1`.
2. Ein eigener Block für das Paket in `paket-a9-module.txt`.
3. Der Bericht `erkundung/steigung-150-31/lean/paket-5411/bericht-5411.md` mit erster Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“. Er enthält die Satzköpfe, den Lauf in Actions und den Axiom-Bericht.

## Grenzen

- Nichts unter `lean/` und nichts auf dem Zweig `stufe16` ändern. Keine vorhandene Datei unter `erkundung/` ändern außer der Modulliste.
- Zweig aus `main`, Pull Request an `main`. Titel und Commit-Betreff gleich, ohne Ziffern und Urteil, etwa „Lean-Paket zur Steigung des Pappus-Netzes mit Endlichkeitskorrektur“.
- Gibt es in der Modulliste einen Konflikt: `main` in den Zweig mergen, beide Blöcke behalten, kein Force-Push.
- Wird der Lauf nicht grün, liefere den Zwischenstand mit Fehlerbild.
