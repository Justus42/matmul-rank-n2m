Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Gegenlesung des Pilot-Ausschlusses für A₁₀ und Plan der Überdeckung

Modell: Claude Fable 5.2 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-pilot.md`. ChatGPT zeigt dort, dass dein regulärer Dreipunkt-Pilot-Chart leer ist. Das geschieht über neue geometrische Filter G1 bis G6 und über eine vollständige ganzzahlige Enumeration, ohne Gröbnerbasis.

## Kontrollpunkte

1. **Dreipunkt-Lemma (§1):** ChatGPTs Fassung, mit Vorzeichen und im Fall D = Fk.
2. **G1 (§3.1):**
   - G1a, also dass f_h nicht identisch null ist;
   - G1b, also dass drei Rohgeraden außerhalb von P_* keinen gemeinsamen h-Kern haben.
3. **G2 (§3.2):** Linearität und Wohldefiniertheit des Θ-Lifts an einem Punkt und die Kapazität d_P ≤ e_P ≤ 2d_P.
4. **G3, G4 (§3.3, §3.4):** gleiche Dreipunktträger bei doppelter Rohgerade; höchstens eine doppelte Rohgerade.
5. **G5, G6 (§3.5, §3.6):** die Konikrechnung G5c, der Fall mit gemeinsamem Faktor G5b (Θ-Rang höchstens 3) und die Paarzählung in G6.
6. **Vollständigkeit der Enumeration (§3.7 bis §3.9):**
   - Sind die lokalen Fälle vollständig, also Skalarblock oder genau zwei Gruppen?
   - Werden die Gleichheitszuordnungen vollständig durchlaufen?
   - Sind die Schranken G7 und „höchstens fünf h-Paarungen“ notwendig?
   - Kompiliere und starte die beiden C++-Programme und lege die Rohausgabe bei.
7. **Überdeckung:** Welche Charts außer dem Pilot braucht ein vollständiger Ausschluss von A₁₀ bei 2 ≠ 0? Zu prüfen sind dafür vier Fragen:
   - Lassen sich G1 bis G6 und die Enumeration auf diese Charts übertragen, und wo nicht?
   - Welcher Chart ist der nächstkleinere?
   - Schätze die Zahl der Charts.
   - Gibt es einen Gesichtspunkt, der viele Charts zugleich erledigt?

   Gemeint sind mit den Charts:
   - Träger mit vier oder mehr Punkten;
   - andere Blockpartitionen;
   - die Sonderpunkte κ(P) = 0 und P_*;
   - Rohgeraden durch P_*;
   - s_ω ≠ 0.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-a10-pilot.md` (ganz)
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md` (deine eigene Gegenlesung)
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md`
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4, §8

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur oder trägt nicht. Für 7 eine Liste der Charts mit Einschätzung.
- Eigene Skripte mit Rohausgabe im Anhang. Höchstens drei Rechenblöcke zu je 30 Minuten.
