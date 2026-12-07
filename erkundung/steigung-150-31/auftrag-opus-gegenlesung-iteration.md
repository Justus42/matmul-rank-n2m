Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung des Grad-1-Ausschlusses im Atomtest

Modell: Claude Opus in Claude Code, Aufwand mittel. Am besten in derselben Sitzung wie die erste Gegenlesung (`quadratisch/opus-gegenlesung-atomtest.md`), weil Notation und Quellen dieselben sind. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/steigung-150-31/quadratisch/opus-gegenlesung-iteration.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (kurz IT). Der Bericht schließt im Fall d = d_Ω = 1, g = d_Y = 0 die Normalform FP5-Grad 1 über jedem Körper aus (IT4). Für Grad 0 gibt er notwendige Bedingungen an (IT7, IT14). Prüfe, ob das trägt. Ob t_λ = 0 im Grad 0 gilt, ist nicht dein Auftrag.

## Kontrollpunkte

1. **Zerlegung (IT-T7):** Gilt F^r = C ⊕ B₀J ⊕ B₁J ⊕ B₂J aus den Ausgabeidentitäten (IT-Br)? Ist die Summe direkt, und ist sie der ganze Raum?
2. **Minorenrelation (IT-M) und Symmetrie (IT2):** Folgen sie charakteristikfrei? Bleiben IT1, IT2 und IT-T7 bei konstantem Wechsel der linken Rohzeilen gültig, ohne D, l oder den aktiven Fehler zu ändern?
3. **Duale Regel (IT3):** Folgt aus sA_r + tB_r = 0 auf dem Träger von l mit einem einzigen Skalar λ ∈ F, dass B_r = λE_r, und daraus lE_r = 0? Prüfe die Fälle s = 0, t = 0 und Stellen, an denen beide Zeilen null sind.
4. **Grad 1 (IT4):** Gilt die Normalform auf dem ganzen Träger von l, auch auf den Y-Stellen der Geraden? Ist α_t ≠ 0 auf jeder Ω-Stelle? Folgt der Widerspruch mit dem ursprünglichen B₀ und D?
5. **Grad 0, Rohspann (IT5 bis IT7):** Trägt der Fall unabhängiger u, v mit IT6, und ist die Charakteristik-2-Stelle (eine einzige Faser, FE) richtig behandelt?
6. **Drei einfache Ω-Fasern (IT8 bis IT14):** Konstanz von Q_B (IT8), χ_B(C ∩ F^Ω) = 0 (IT9, vergleiche dazu deine offene Frage aus der ersten Gegenlesung), die Kopplungsabbildungen F_y (IT10 bis IT12) und das Budget IT13/IT14. Nur prüfen, ob die Kette schlüssig ist; Einzelrechnungen nur, wo du einen Fehler vermutest.
7. **Skript §6.1:** Führe es aus und vergleiche mit §6.2.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` §1 bis §3
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.1 bis B.4.1
- deine eigene `erkundung/steigung-150-31/quadratisch/opus-gegenlesung-atomtest.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (welche Lücke, und ob sie sich schließen lässt).
- Kurz halten: keine Wiederholung der Herleitung, nur Prüfung und Befund.
