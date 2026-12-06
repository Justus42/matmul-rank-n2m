Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung des kombinatorischen Kerns von A₁₀ (Z7, Lemma D, Z6)

Modell: Claude Opus 5.5 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a10-kern.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` (ChatGPT). Der rein kombinatorische Kern K(n) der regulären Dreipunkt-Familie ist für n = 11 bis 14 nicht leer. Die Last trägt jetzt der neue Relationsfilter Z7, dazu Lemma D für Doppelgeraden.

## Kontrollpunkte

Urteil je Punkt: trägt, trägt mit Korrektur oder trägt nicht. Bei einer Korrektur bitte die korrigierte Fassung angeben.

1. **Z7 (§1.7):**
   - Folgt aus U (7) und U (9) ein gemeinsamer Relationsraum der Dimension mindestens zwei?
   - Gilt pr_P v_ω = τ_{ω,P}·pr_P z_ω mit τ ≠ 0, einschließlich der Normierung?
   - Ist die Projektion auf gemeinsame Eigengruppen zulässig?
2. **Z7-Peeling:**
   - Ist der Abbau eine notwendige Bedingung? Das betrifft die Unabhängigkeit der Richtungen bei höchstens d_g Klassen und das Wegfallen von Einzelstellen.
   - Bleibt er gültig, wenn die h-Klassen nicht festgelegt sind?
   - Was genau folgt daraus für die vier Blätter in §4?
3. **Lemma D (§3.1)** samt seiner Eingänge G1b, G3/Z2 und Z6. Gilt auch die Schranke c ≥ 14 − n?
4. **Z6 (§1.6):** der Θ-Rangschritt am gemeinsamen Punkt Q im Fall proportionaler Faktoren M_i und die Folgerung „höchstens drei weitere Stellen“.
5. **Zusatz zu (g) (§2.2):** dim K₀ ≤ 1 im regulären Dreipunktbereich.
6. **Modelltreue von K(n) (§2.1):** Ist jede Regel K1 bis K4 eine notwendige Folge der genannten Eingänge? Eine zu starke Regel würde die Leere für n = 10 und die Doppelgeraden-Ausschlüsse entwerten.
7. **Eigene Nachprüfung der vier Blätter (§4):** mit einem eigenen kurzen Skript gegen K1 bis K3, m_β ≤ 13 und das Peeling, nicht mit ChatGPTs `verify.py`. Rohausgabe in den Anhang.

## Lies

- `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` (ganz)
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md` §6 und §7
- `erkundung/char2-allgemein/chatgpt-a10-pilot.md` §1 und §3
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` §2 und §3
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skript mit Rohausgabe im Anhang. Höchstens 30 Minuten je Rechenblock.
- Am Ende eine Tabelle: Kontrollpunkt, Urteil, betroffene Folgerungen.
