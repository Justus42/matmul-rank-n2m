Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: 13.3 bei π′ = 3, Zweig (0, 0, 1), über den reinen 60er-Quotienten

**Auftragsnummer:** `opus-13-3-pi-drei-quotient`. **An:** Claude Code, Opus 5.5, Effort high. **Ziel:** `main`.

Alle Pfade unter `erkundung/moonshots/3213-fanokern/`.

## Lage

Im Profil 13.3 (Zweig g = 0, θ ≥ 1) fallen π′ = 1, 2 und 5 (gegengelesen). Bei π′ = 3 bleiben nach Dots `chatgpt-13-3-pi-drei.md` §4.1 und §6 die Nebentupel (u, d_Ω, q_Ω) = (0, 0, 1), (0, 1, 1), (1, 1, 1) mit κ₀ ≤ 9 (111 numerische Zeilen in `chatgpt-13-3-pi-drei/refs/rest.jsonl`). Im Zweig (0, 0, 1) gilt nach §4.1 Q = R ≠ P, eine Kollision liegt über der binären Kerngeraden von ℰ, und es entsteht ein reiner binärer 60er-Quotient mit denselben vier faktorisierten H-Abbildungen. Die Kerngegenlesung `gegenlesung-13-3-pi-drei-kern.md` bestätigt das (§7 dort).

Opus' Teil 2 Punkt 3 dort (vermutet): Mit m̄ = 12 und k̄_H = 12 ist ℰ̄: X̄ → A ⊗ M bijektiv, X̄ trägt also eine Produktstruktur A ⊗ F₂⁴, und alle reinen Rechten am Punkt P liegen im vierdimensionalen ℰ̄⁻¹(P ⊗ M). Lemma S (f₄ = 7) über diesen sieben Vierer-Räumen könnte mit β̄ = 24 zu eng sein.

## Ziel

**Den Zweig π′ = 3, (u, d_Ω, q_Ω) = (0, 0, 1) ausschließen**, auf diesem Weg oder einem besseren. Gelingt es, sag in einem Satz, ob das Argument auf (0, 1, 1) oder (1, 1, 1) übertragbar ist, ohne es dort auszuführen.

Nicht Gegenstand: π′ = 4 (daran arbeitet Dot) und m = 14, 15.

**Abbruchregel:** höchstens acht Rechenblöcke zu je höchstens 30 Minuten. Gelingt der Ausschluss nicht, benenne genau, was fehlt, und lege den Ansatz unter `versuche/` ab. Findest du einen binären 64er oder einen reinen binären 60er mit den geforderten Eigenschaften, liefere ihn als Faktorliste.

## Regeln

- Lies zuerst `CLAUDE.md` und `versuche/` (besonders `V-M13-…`). `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` brauchst du nicht.
- Lieferung: `opus-13-3-pi-drei-quotient.md` und Programme unter `opus-13-3-pi-drei-quotient/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“.
- Eigener Zweig, Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter. Am Ende: Verbrauch (Agenten, Dauer, keine Fremdmodell-Anfragen).
