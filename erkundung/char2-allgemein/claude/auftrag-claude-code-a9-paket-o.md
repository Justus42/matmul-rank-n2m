Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: A₉, Paket O (NoCaseA in Charakteristik 2 und R(⟨3,2,9⟩) = 45 über jedem Körper)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; die Abgabe steht unten. Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.

## Ziel

**übernommen (Quelle)** — Nach Zeile „Rangschluss (1–31)“ und Zeile „O“ von `codex-astra-a9-lean-bauplan.md`:

1. `noCaseA_charTwo (k : Type u) [Field k] [CharP k 2] : YangBounds.NoCaseA k`. Er setzt `caseA_contradiction` aus Paket N (`paket-a9-n/TorusBoundN.lean`) mit den Quantoren und Charakteristik-Instanzen zusammen. Laut Bericht N bleiben dafür nur die Quantoren und die Instanz `[CharP k 2]` zu setzen.
2. Die Untergrenze `45 ≤ YangBounds.tensorRank K 3 2 9` über jedem Körper:
   - für (2 : K) = 0 über `rank_3_2_9_of_noCaseA` (Paket 11, `NineShortAnyChar.lean`) mit `noCaseA_charTwo (RatFunc K)`; die Instanz `CharP (RatFunc K) 2` bereitstellen;
   - für (2 : K) ≠ 0 über `rank_3_2_9` (Paket 7, `SmallRanksNine.lean`).
3. `MatMulRank.rank_three_two_nine_eq_all (K : Type u) [Field K] : MatMulRank.tensorRank K 3 2 9 = 45`. Die Obergrenze kommt aus `rank_three_two_nine_le_45` (Paket 8, `Upper3x2x9.lean`), die Brücke ist `tensorRank_eq_yangBounds` aus `lean/MatMulRank/Solution.lean`. Der Satzname bleibt neben `Solution329`, dessen Kopf `hTwo` verlangt.

## Leseliste

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`, Zeilen „Rangschluss“ und „O“
- `erkundung/steigung-150-31/lean/paket-a9-n/bericht-a9-n.md` und die Satzköpfe in `TorusBoundN.lean`
- die Satzköpfe der genannten Sätze in `paket-11/NineShortAnyChar.lean`, `paket-7/SmallRanksNine.lean`, `paket-8/Upper3x2x9.lean`, `paket-8/Solution329.lean`, `lean/MatMulRank/Solution.lean`
- `erkundung/steigung-150-31/lean/paket-a9-module.txt` und `.github/workflows/erkundung-pakete.yml`

## Lieferung

1. Neue Datei `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean`. Bedingungen:
   - `module`-Kopf, höchstens 10.000 Zeilen;
   - nur Standardaxiome, kein `native_decide`, kein `sorry`;
   - `#print axioms` für die drei Sätze.
2. Ein eigener Block `# Paket O` in `paket-a9-module.txt`, hinter dem Block von Paket N.
3. `erkundung/steigung-150-31/lean/paket-a9-o/bericht-a9-o.md` mit erster Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“. Er enthält die Satzköpfe, den Lauf in Actions und den Axiom-Bericht.

## Grenzen

- Nichts unter `lean/` und nichts auf dem Zweig `stufe16` ändern. Keine vorhandene Datei unter `erkundung/` ändern außer der Modulliste.
- Zweig aus `main`, Pull Request an `main`. Titel und Commit-Betreff gleich, ohne Ziffern und Urteil, etwa „Lean-Paket zum Rangschluss der Breite neun über jedem Körper“.
- Gibt es in der Modulliste einen Konflikt: `main` in den Zweig mergen, beide Blöcke behalten, kein Force-Push.
- Wird der Lauf nicht grün, liefere den Zwischenstand mit Fehlerbild.
- **Merge erst nach der Einreichung von Stufe 16** (Justus). Der Pull Request kann vorher offen stehen.
