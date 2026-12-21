Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: Gegenlesung der Dreierpakete und des Normalenpreises in 13.3

**Auftragsnummer:** `gegenlesung-13-3-pi-drei-kern`. **An:** Claude Code, Opus 5.5, Effort high. **Ziel:** `main`.

Alle Pfade unter `erkundung/moonshots/3213-fanokern/`.

## Gegenstand

Dots Bericht `chatgpt-13-3-pi-drei.md`, und zwar der Kern, auf dem die weiteren Fälle π′ = 3 und 4 aufbauen:

- §2: Dreierpakete, Injektivität jeder festen Nullfarbe, die Formeln dim D_Pakete = 2t − Σ dim L_c + dim L und θ = t − dim L, paarweise triviale L_c, kein Basisvektor in L; der Ausschluss von π′ = 3 mit q_Ω = 0 und von π′ = 4 mit (1, 0, 1).
- §3: der Ausschluss von π′ = 5. Besonders §3.2 (binäre Auswertung bei θ = 1, σ = 0) und §3.3 (Normalenpreis 3 dim N ≤ 2 dim U, dim U_c ≥ 11 bei Kollision mit α ≠ 0, höchstens eine Kollision über ker ℰ, Summe 28 > 26).
- §4 und §4.1: die Übertragung auf π′ = 4 (siebte aktive Y) und π′ = 3 ((1, 0, 1) fällt; im Zweig (0, 0, 1) Q = R ≠ P).

Nicht Gegenstand: §5 und §6 (markierte Neuner, dichte Schnitte, Restliste). Die Programme dort darfst du laufen lassen, sie aber nicht beurteilen.

Übernommen sind die Eingänge, die Dot in §1 als übernommen kennzeichnet, insbesondere die Paarzahl (gegengelesen in `gegenlesung-paarzahl.md`) und Lemma S. Prüfe nur ihren Anschluss. Prüfe auch, ob Dots Dreierpakete dasselbe sind wie die Dreierblöcke in `gegenlesung-paarzahl.md` §4 und ob seine Zahlen zu p = 24 − q_Ω − c passen.

## Teil 1: Urteil (zuerst und vollständig)

Urteil zu jedem Schritt der genannten Abschnitte: trägt, trägt mit Präzisierung, Lücke oder falsch, mit Begründung. Stichproben mit eigenem Code sind erwünscht, etwa an den bekannten binären Zerlegungen unter `verfahren/` und an künstlichen Modellen. Am Ende ein Gesamturteil: Fällt π′ = 5 unter den übernommenen Eingängen, und tragen die Einschränkungen für π′ = 3 und 4?

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

## Regeln

- Lies zuerst `CLAUDE.md`. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` brauchst du nicht.
- Höchstens sechs Rechenblöcke zu je höchstens 30 Minuten.
- Lieferung: `gegenlesung-13-3-pi-drei-kern.md` und eigene Programme unter `gegenlesung-13-3-pi-drei-kern/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“.
- Eigener Zweig, Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter. Am Ende: Verbrauch (Agenten, Dauer, keine Fremdmodell-Anfragen).
