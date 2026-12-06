Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: letzter Zweig von Paket 16 und Hauptsatz für m = 16 über jedem Körper

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`.

## Stand

**übernommen (Quelle)** — In Lean ist von m = 16 in Charakteristik 2 nur noch der Zweig B = 3, w = 0, R = 1 offen (`bericht-16.md`, letzter Abschnitt). ChatGPT hat dafür einen elementaren Weg ohne Normalformlemma und ohne ggT geschrieben: `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`, mit Lean-Fahrplan in §4.

## Ziele, in dieser Reihenfolge

1. **Den Zweig ausschließen** nach §1, §2 und §4 der Prosa. Bevorzugt ist die Variante `c16_w0_no_small_DE` aus §4: 5 ≤ finrank E für jedes E ≤ H, das alle Komponenten von D_H enthält. Daraus `c16_w0_R1_false` mit `c16_w0_R1_DE_eq_DH'` und `mem_DE`.
   - Die Arbeitsnamen der Prosa sind Vorschläge. Passe Aussagen an die vorhandenen Definitionen an, ohne sie abzuschwächen.
   - Achte auf die zwei Hinweise der Prosa:
     - In (18) ist b₀ beliebig. Der vorhandene Satz `syz_pair_triple_mem_DH` setzt a₀ = 1 voraus.
     - Das Inverse der Matrix (T_ij²) entsteht durch eintragsweises Quadrieren.
   - Trägt ein Prosa-Schritt nicht, ist das ein Befund. Beschreibe ihn genau, statt ihn zu umgehen.
2. **Zweigliste schließen.** Zusammen mit `c16_B3_char_two_w_zero` und `c16_B3_char_two_R0_false` folgt: B = 3 fällt in Charakteristik 2. Verbinde das mit den vorhandenen Ausschlüssen B ≠ 3 zum Fall 2 = 0.
3. **Hauptsatz über jedem Körper:** 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩), zusammengesetzt aus `lower_bound_yang_plus_one_sixteen` (2 ≠ 0) und dem neuen Fall 2 = 0.
   - Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0`, nach dem Muster der Pakete 14 und 17.
   - Aussagen-Abgleich der Challenge mit `cmp` gegen den gemeinsamen Definitionsblock.
   - Probe über `ZMod 2` und `ZMod 3`.

## Lies

- `CLAUDE.md`, `versuche/`
- `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md` (ganz)
- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` (vor allem die letzten Abschnitte) und die Lean-Dateien in `paket-16/` nach Bedarf
- `erkundung/steigung-150-31/lean/paket-17/ChallengeSlope40283.lean`, `SolutionSlope40283.lean` und `bericht-17.md` als Muster für Challenge, Solution, `cmp` und Probe

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 15 nicht ändern. In `paket-16/` vorhandene Sätze nicht abschwächen; neue Sätze in einer neuen Datei.
- Build wie Paket 16. `#print axioms` für jeden neuen Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`).
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Ziel committen und pushen.

## Lieferung

- Lean-Dateien in `paket-16/` (Englisch).
- `bericht-16.md` nur ergänzen, auf Deutsch, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Inhalt: Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256, Ergebnis von `cmp`.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
