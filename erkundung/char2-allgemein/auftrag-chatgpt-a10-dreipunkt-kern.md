Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: kombinatorischer Kern des A₁₀-Piloten und die Dreipunkt-Familie

Ergebnis als neue Datei `chatgpt-a10-dreipunkt-kern.md`; Justus legt sie ab.

## Lage

**übernommen (Quelle)** — Dein regulärer Dreipunkt-Pilot für A₁₀ bei 2 ≠ 0 ist leer (`chatgpt-a10-pilot.md`). Fable hat das gegengelesen (`claude/fable-gegenlesung-a10-pilot.md`): Alles trägt. Zwei Befunde von Fable sind wichtig:

- **§6.4:** Die Leere braucht weder G7 noch die Schranke von fünf h-Paarungen noch m ≤ 13. Sie braucht nur die lokalen Steigungsgleichheiten und die **Klassenregel**: Jede Stelle liegt in höchstens einer h-Paarung (aus G1b und G2).
- **§7:**
  - sieben neue Hilfsaussagen Z1 bis Z7, nicht gegengelesen;
  - neun Kartentypen;
  - grob 10⁵ bis 10⁶ Zahlentypen, Chart für Chart also nicht machbar;
  - Hoffnung auf ein einheitliches Argument für die ganze Dreipunkt-Familie.

## Aufgaben

1. **Gegenlesung Z1 bis Z7** (Fable §7.2). Je ein Urteil: trägt, trägt mit Korrektur oder trägt nicht.
2. **Kombinatorischer Kern.** Formuliere einen rein kombinatorischen Satz ohne Brent-Rahmen, aus dem die Leere des Piloten folgt.
   - Seine Daten: Punkte mit Blockdimension 1 oder 2, elf Dreiermengen, Steigungsslots, die lokalen Fälle (Skalarblock oder zwei Gruppen), die Klassenregel.
   - Nenne genau, welche geometrischen Eingänge ihn speisen, also G1 bis G6, Z1 bis Z7 und das Dreipunkt-Lemma, und in welchen Charts aus Fable §7.3 jeder davon gilt.
3. **Rechnertest über die Dreipunkt-Familie:** reguläre Punkte, Dreipunktträger, n = 10 bis 14, keine Geraden durch P_*, alle Blockpartitionen.
   - Doppelte Geraden gehören in die Enumeration, mit den Regeln U_L = ker κ(P) und Z6, wie Fable §7.3(b) vorschlägt.
   - Bleibt irgendwo ein Blatt? Wenn ja, gib es vollständig an.
   - Skript mit Rohausgabe. Höchstens 30 Minuten je Lauf. Ein Abbruch durch Zeitlimit ist kein Ausschluss.
4. **Beweisversuch:** ein Prosa-Argument, das den Kern für jede Partition zeigt, ohne Enumeration. Urteil: erreicht, teilweise erreicht oder nicht erreicht. Bei „nicht erreicht“ die genaue Stelle, an der es hängt.
5. **Ausblick, ohne Rechnung:** Was ändert sich mit Rohgeraden durch P_* (Fable §7.4, erster Nachbar)? Bleibt der Kern gültig, und welche Regel fällt weg?

## Lies

- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md` (ganz, mit Anhängen)
- `erkundung/char2-allgemein/chatgpt-a10-pilot.md` (deine Arbeit)
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` §2 und §3
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skripte mit Rohausgabe im Anhang.
- Am Ende ein Absatz, der den Kernsatz in eigenständiger Form wiedergibt, ohne Bezug auf die Projektnotation. Ein anderes Modell soll ihn ohne die übrigen Dateien verstehen und angreifen können.
