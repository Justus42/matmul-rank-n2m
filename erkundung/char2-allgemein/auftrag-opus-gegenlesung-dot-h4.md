Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots H4-Innenfall bei 14.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-dot-h4`. Lies `CLAUDE.md`.

## Lage

Dots Bericht `erkundung/char2-allgemein/chatgpt-14-3-h4.md` behauptet für H4 (θ = 2, π′ = 4, (0,1,1)) folgende Ausschlüsse:
- **§2 und §3, h = 4, alle aktiven Ω in L:**
  - i = 8, x_out = 14: Satz C ohne (C2) gibt κ_out ≤ 8.
  - i = 8, x_out = 15: höchstens zwei fehlerhafte Gruppen, κ_out ≤ 10.
  - Kollisionsinjektion; innere Schlüssel höchstens 8 bzw. 6; damit 17 ≤ 16, ein Widerspruch.
- **§4, h = 5 und 6, alle aktiven Ω in L:** Der labelkorrigierte Kreuzblock verschwindet auf den inneren aktiven Produkten, also A ⊗ M_f = U und 3h ≤ 14.
- **§6:** Bei β = w gilt κ₀ ≤ 11. Grund: Relationen der inaktiven rechten Paare haben Gewicht mindestens sieben (Geradenargument, Färbung), dazu die Griesmer-Schranke.

Nicht Gegenstand ist der Außenrest in §§5, 7 und 8 (Register notwendiger Masken).

Dein eigener Teil 2 in `opus-gegenlesung-dot-ueberschuss.md` (V1) hat für den Fall h = 4, i = 8 einen ähnlichen Weg vermutet. Der Prüfer lief beim Begleitchat gleich.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe jeden der Punkte §2 bis §4 und §6: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich mit Gegenbeispiel). Besonders:
1. §2.1: der Schluss „alle vier gruppierten Rechten gleich, also null“ und W_{c,R} ∩ K = 0 bei i = 8.
2. §2.2: Ist der Summationskern eindimensional? Liegt v in drei paarweisen Summen?
3. §3:
   - Ist die Kollisionsinjektion wohldefiniert und injektiv, besonders das Argument mit σ = 0?
   - Gibt es keine inaktiven inneren Ω?
   - Stimmen die Zählungen 2·2 + 4 = 8 und 6?
4. §4:
   - Stimmen (4.1) und (4.2)?
   - Folgt A ⊗ M_f = U wirklich aus dem vollen Ausgabekern?
   - Stimmt der Schluss für h = 5 und 6 auch ohne binäre ℰ?
5. §6:
   - das Geradenargument mit (K4);
   - der Schluss „kein Punkt auf genau einer Geraden“;
   - die Färbungsschranke;
   - die Griesmer-Form bei Dimension κ₀ − 9;
   - die übernommene Grenze κ₀ ≤ 14 (K5).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, keine ausgeführten Beweise. Insbesondere: Welcher Hebel greift beim Außenrest (§§7–8), und tragen §4 und §6 auch bei H5 und H6?

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-gegenlesung-dot-h4.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-gegenlesung-dot-h4` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
