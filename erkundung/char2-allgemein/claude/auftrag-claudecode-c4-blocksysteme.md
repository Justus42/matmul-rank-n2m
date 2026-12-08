Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gegenbeispielsuche zu dim C₄ ≥ 7 für zulässige Blocksysteme (A₉, u_Ω = 7)

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle. Höchstens zwei Rechenblöcke zu je 30 Minuten.

Ergebnis: `erkundung/char2-allgemein/claude/claudecode-c4-blocksysteme.md` und das Skript `claudecode-c4-blocksysteme.py` daneben. Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.

## Hintergrund

**übernommen (Quelle)** — Nach `chatgpt-a9-typ3.md` (T23) gilt im Restfall ρ = 3 dim C₄ ≤ 6. Opus (`opus-gegenlesung-a9-typ3.md` §4, §5) zeigt: C₄ hängt nur von der Blockzerlegung ab, also von den Punkten P und den Räumen G_P. Für zufällige Blocksysteme ist dim C₄ = 8. Opus schlägt vor, den fehlenden Satz rein geometrisch zu fassen: Jede Blockzerlegung, die die Rahmenbedingungen erfüllt, hat dim C₄ ≥ 7. Damit wäre das Profil 10 × (1,3) + 1 × (1,4) ganz ausgeschlossen.

## Ziel

Ein Ziel: **Prüfen, ob diese geometrische Fassung falsch ist.** Gesucht ist ein Blocksystem, das alle Bedingungen erfüllt, die nur von der Blockzerlegung abhängen, und trotzdem dim C₄ ≤ 6 hat. Ein solches Gegenbeispiel beendet die geometrische Route billig. Ein Beweis ist nicht verlangt.

1. **Bedingungen sammeln.** Liste alle Bedingungen an die Blockzerlegung allein, also ohne T, N, Υ und Spektralwerte, die aus den Quellen unten folgen. Jede mit Fundstelle. Mindestens:
   - 17 = Σ dim G_P;
   - P₀ = 1;
   - G_P ⊆ (P^[2])^⊥;
   - die Lage der Punkte zu den zehn gesättigten Dreiecken (S1);
   - Zweierblöcke außerhalb der Vereinigung der defekten Geraden (T10);
   - (T13) in der Fassung von Opus.

   Trenne Bedingungen, die nur von der Blockzerlegung abhängen, von solchen, die zusätzlich die Ω-Rahmen (n_L, a_L, b_L) brauchen. Die zweite Sorte darfst du mitnehmen, wenn sie sich ohne T, N und Υ formulieren lässt.
2. **Suche.** Berechne dim C₄ wie im Anhang von `opus-gegenlesung-a9-typ3.md` und suche Systeme mit dim C₄ ≤ 6 unter den Bedingungen aus Schritt 1. Vorrang haben strukturierte Fälle, nicht Zufall:
   - Punkte auf wenigen Geraden;
   - Punkte mit Frobenius-Beziehungen;
   - viele Einerblöcke;
   - G_P in Sonderlage;
   - kleine Körper GF(2^k), k ≤ 4, dort wenn möglich erschöpfend über eine Teilfamilie.

   Für die Gleichung dim C₄ ≤ 6 verschwinden alle 7×7-Minoren der Koeffizientenmatrix. Wo es billig ist, bestimme diesen Ort symbolisch für eine kleine Familie.

**Abbruchregel:** Lassen sich die Bedingungen in Schritt 1 nicht eindeutig aus den Quellen ablesen, liefere die Liste mit den offenen Punkten und rechne nur mit den eindeutigen. Findet Schritt 2 nach den zwei Blöcken kein Gegenbeispiel, liefere die abgesuchten Familien und, falls gefunden, die Gleichungen des Orts dim C₄ ≤ 6. Kein Folgelauf ohne Absprache.

## Lies

Alle Pfade relativ zu `erkundung/char2-allgemein/`.

- `CLAUDE.md`, `versuche/`
- `claude/chatgpt-a9-typ3.md` ganz und `claude/opus-gegenlesung-a9-typ3.md` ganz, mit Skript
- `claude/chatgpt-a9-saettigung.md` §0, §1 und (S1) bis (S20), so weit nötig
- `claude/opus-gegenlesung-a9-saettigung.md`: Urteile und Korrekturen
- `chatgpt-a9-uomega7-defektgerade.md`: C7 bis C21, §3, §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben.

## Lieferung

Bericht auf Deutsch, Absätze mit **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:

- die Bedingungsliste mit Fundstellen;
- die abgesuchten Familien mit Körper und Zahl der Fälle;
- ein Gegenbeispiel ausdrücklich mit allen Daten, oder die Aussage, dass keins gefunden wurde;
- Aufruf, Laufzeit, Rohausgabe, SHA-256 des Skripts.

Das Skript nutzt nur die Standardbibliothek oder SymPy, mit festem Seed. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
