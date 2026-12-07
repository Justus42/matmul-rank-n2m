Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung des Z7-Ausschlusses der Dreipunkt-Familie von A₁₀

Modell: Claude Opus 5.5 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a10-z7.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-z7-kern.md` (ChatGPT). Die Arbeit behauptet, dass die reguläre Dreipunkt-Familie von A₁₀ ohne Rohgeraden durch P_* in beiden Defekthaushalten leer ist. Dafür stützt sie sich auf vier Bausteine:
- eine kombinatorische Fassung von Z7, also eine lokale Rangtabelle mit der Komplementregel (C) und den Trägerschranken T1 bis T5;
- eine Enumeration einer aktiven Obermenge;
- eine Skalar-zuerst-Enumeration der alten Doppelgeradenfälle für n = 13;
- eine Quotientenzählung für K₀ ≠ 0.

## Kontrollpunkte

Urteil je Punkt: trägt, trägt mit Korrektur oder trägt nicht. Gib bei einer Korrektur die korrigierte Fassung an.

1. **§1.1 bis §1.2:**
   - die Wahl eines zweidimensionalen W₂ und die gemeinsame f-Partition;
   - die lokale Tabelle für 1 bis 4 aktive Stellen;
   - die Komplementregel (C), auch mit nicht verschwindenden Faktoren c;
   - das Verhältnis zu deiner Korrektur des Peelings (`claude/opus-gegenlesung-a10-kern.md` §2).
2. **§1.3:** T1 (mindestens sechs Stellen im Träger, auch mit einer Doppelgruppe), T2 (|C| ≤ M − 6) und T3 (M ≥ 9), insbesondere die Zählung bei M = 8.
3. **§1.4:**
   - T4;
   - das Rangbudget T5 (19 ≤ 2H + p + 3(11 − M)), besonders der Beitrag inaktiver Stellen und der Fall, dass ein Paarort in einer Skalargruppe liegt;
   - die Behandlung einer aktiven Doppelgruppe;
   - die Begründung, dass freiwillige h-Gleichheiten mit inaktiven Stellen vergessen werden dürfen.
4. **§2 und Anhang A:** die Vollständigkeit der Mustererzeugung (`rec`, `pick`), die Symmetriereduktion `canon`, `req` und `opt` (alle erforderlichen und freiwilligen Paarungen) und `dirs` (Rang eins und Rang zwei nach (C)). Lies den Code Zeile für Zeile.
5. **§3 und Anhang B:** die Skalar-zuerst-Enumeration `double2.cpp`, besonders die freie Slotnummerierung in `ones` und `twopoint`.
6. **§4:**
   - Q1 (n ≥ 2L + f ≥ 15 bei dim K₀ = 1);
   - Q2;
   - der Ausschluss von n = 15;
   - die Eingänge Koszulrang neun, kubische Faktorisierung und Θ-Lift auf fester Rohgerade.
7. **Eigener Nachlauf:** beide Programme unverändert. Dazu ein eigenes kleines Prüfprogramm für mindestens einen Teil der Aussage. Vorschlag: T5 und die lokale Tabelle an zufälligen kleinen Konfigurationen, oder eine unabhängige Aufzählung für H = 5 und 6.

## Lies

- `erkundung/char2-allgemein/chatgpt-a10-z7-kern.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a10-kern.md` (deine erste Gegenlesung)
- `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` §1, §2, §3.1
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` §2 und §3
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skripte mit Rohausgabe im Anhang. Höchstens 30 Minuten je Rechenblock.
- Am Ende eine Tabelle: Kontrollpunkt, Urteil, betroffene Folgerungen.
