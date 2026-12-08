Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-a9-einheitlicher-hebel.md`

Antwort von Fable (`claude-fable-5-2`, Denkstufe high) über die Bridge, Batch `claude:msgbatch_01PYxYZyA1ze5awsuEFeq5vb`, Auftrag `auftrag-fable-a9-einheitlicher-hebel.md`, Stand `4da887e`. Abgelegt von der Bridge mit Kopf, SHA-256 beginnt mit `da0e77f596e172b3`. Eingabe 127.474, Ausgabe 57.620 Tokens (davon Denken 48.998), vollständig (`end_turn`), geschätzt ~1,66 US-$. Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein einheitlicher Ausschluss** gesättigter Klassen mit Korang zwei oder drei, und auf dem Weg einer Abrechnung über alle β, Geraden und Blöcke auch keiner zu erwarten. Drei Gründe:
   - (a) Die Summe ist die Gradidentität 23 = 23 aus (A3); vom Profil geht nur die Zahl der Klassen ein.
   - (b) Die Richtung ist falsch: Große Koränge haben große Eigenräume und nehmen viele Geraden auf. Eine solche Abrechnung kann δ ≥ 2 nicht ausschließen, ohne vorher δ = 1 auszuschließen.
   - (c) Auf defekten Geraden ist sie leer; bei t = 10 wäre jede Lokalisierungszählung ohne Eingang.
2. **Kontrollkonfiguration (§3):** Ein Büschel aus vier Geraden durch einen skalaren Zweierblock erfüllt alle Zählbedingungen einer Klasse (2,6). Kein Modell.
3. **Neue Werkzeuge, ungeprüft:**
   - (FL): Auf einer nichtdefekten regulären Geraden ist Ψ_L(x) = ψ_L(x)·ω_L + ℓ_L(x)·K₂(x) mit festem Fernvektor ω_L und kubischem ψ_L, dessen Nullstellen die drei Markierungsparameter sind.
   - (GA): Die Zahl der Geraden aus Λ, die β markieren, ist mindestens r − q_β, für jedes δ.
   - (DET): Faktorisierung von det Dmat über die Markierungsparameter von sieben Geraden.
4. **Fehlende Kopplung:** die drei Ω-Paarrelationen als Polynomidentität in x, (F12-pol), also für alle Spektralwerte zugleich. Bisher wurden sie nur an einem β benutzt (KD9, ST S9). An einem Fall (FK): Liegt der Träger einer Relation ganz in Λ, so markiert ein gemeinsamer Spektralwert alle Geraden dieses Trägers, und k liegt in deren markierten Punkten.
5. **Zur Kontrollfamilie ST §1.5:** kein Hinweis auf die Brent-Ausgabegleichungen; ihr fehlen Eingabestrukturen.
6. **Vorschlag:** Fallteilung nach (r, t, ρ) und den Trägern der drei Paarrelationen statt nach Profil und δ. Zwei Einzelfragen: Gibt es eine Paarrelation mit Träger in Λ? Wie lautet das Gegenstück zu (FL) auf einer regulären defekten Geraden bei ρ ≤ 2?

## Einordnung

**hergeleitet (Prosa)** —
- **Klarer negativer Befund für den bisherigen Weg.** Die Zählung über Klassen ist ausgereizt; Punkt 1 (a) erklärt, warum sie bei Korang drei nichts mehr brachte. Das spricht dafür, die Fallarbeit nach Profilen nicht fortzusetzen.
- **Nebenbefund mit Gewicht:** Die Tabelle in §2 zeigt für eine Klasse (1,3) die untere Schranke r − 6 und die obere 1. Jedes Profil mit einer Klasse (1,3) hätte dann höchstens sieben nichtdefekte reguläre Geraden, außer im Fano-Fall. Das betrifft auch das Referenzprofil. Fable verfolgt das wegen der Abbruchregel nicht.
- **(F12-pol) ist der richtige Kandidat,** weil er vorhandene Information nutzt, die bisher verschenkt wurde, und weil er die Klassen über x koppelt statt über Zahlen.
- **Gegenlesung durch ein Nicht-Claude-Modell nötig,** bevor darauf aufgebaut wird: (FL), die Unabhängigkeit der ω_L samt Fano-Fall, (GA) für q_β ≥ 6, (DET), (FK). Beauftragt: `auftrag-chatgpt-gegenlesung-fable-a9-hebel.md`.

**offen** — Klassen mit Korang zwei und drei; die beiden Einzelfragen aus Punkt 6.
