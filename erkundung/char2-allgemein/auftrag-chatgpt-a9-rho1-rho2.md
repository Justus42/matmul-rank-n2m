Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei u_Ω = 7, die Zweige ρ = 1 und ρ = 2

Fortsetzung von `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`. Ergebnis als neue Datei; Justus legt sie ab.

## Lies

- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (deine eigene Vorarbeit)
- `erkundung/char2-allgemein/gegenlesung-b10-a9-claude.md`, §2 und §3.3 (Gegenlesung von Claude Code)
- `erkundung/char2-allgemein/openrouter/astra-a-familie.md` und `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (§0, §1.3, §2, §3), soweit nötig

## Teil 0: Korrekturen aus der Gegenlesung

Nimm in einem kurzen Abschnitt Stellung und arbeite die Korrekturen ein:
1. §3.1, ρ = 1: Der Parameter (1 : 0) ist nie eine Nullstelle von (C14); „einschließlich eines möglichen Fernpunkts“ streichen oder präzisieren. Ergänze die Folgerung Tk = τk mit τ ≠ 0.
2. §3.2: Das Argument „Q kein Y-Blockpunkt“ gilt nur bei ρ = 2. Prüfe, ob (C19) oder ein späterer Schritt es bei ρ = 1 benutzt.
3. §5.1: „Enthielte K vier“ heißt „mindestens vier“. Bei (C16) die beiden Unterfälle von vier Punkten ausschreiben (keine drei kollinear; genau drei kollinear).
4. Nebenbefund der Gegenlesung: Vier Zweierblöcke an kollinearen Punkten spannen in Charakteristik 2 nur sieben Dimensionen (dort nur über GF(8) gerechnet). Gib dazu eine Prosa-Begründung oder einen Einwand.
5. In `openrouter/astra-a-familie.md` fehlt beim Ausschluss dreier kollinearer, vierfach markierter Punkte ein Satz. Die drei Büschel decken 1 + 3·3 = 10 Geraden ab, also verschwindet die reduzible Kubik (P₁·X)(P₂·X)(P₃·X) auf allen zehn Normalen. Formuliere den Schritt vollständig.

## Teil 1: ρ = 1, t ≥ 2, mindestens eine reguläre defekte Gerade

Die beiden gemeinsamen Parameterwerte aus (C14) sind auf jeder regulären defekten Geraden ihre zwei Markierungen. Schließe den Zweig aus oder nenne genau, woran es hängt. Benutze dabei (C21), die Rangbedingung (26), τ ≠ 0 und, falls tragfähig, den Nebenbefund aus Teil 0.

## Teil 2: ρ = 2, K nicht kollinear, gemeinsame Nullstelle

Es gilt |K| ≥ 5, und jede reguläre defekte Gerade hat genau eine Markierung, zum selben gemeinsamen Parameterwert. Schließe den Zweig aus oder nenne genau, woran es hängt. Prüfe besonders den Hebel aus deinem §6: die simultane Scherung zum gemeinsamen Parameter.

Der Fall ρ = 3 ist nicht Teil dieses Auftrags; Astra bearbeitet ihn getrennt.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Ganzzahlige Kapazitäts- und Kostenrechnungen als ausführbares Python-Skript mit Rohausgabe, jede Annahme ausdrücklich aufgezählt.
- Am Ende eine Bilanztabelle wie in deiner Vorarbeit.
