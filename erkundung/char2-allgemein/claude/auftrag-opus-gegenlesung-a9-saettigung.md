Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-saettigung.md`

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Kurze symbolische Kontrollen mit Code sind erlaubt, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` (kurz SÄ): A₉, u_Ω = 7, Charakteristik 2. Der Text leitet eine lokale Normalform gesättigter Spektralklassen mit δ = 1 her. Daraus schließt er für das Profil 10 × (1,3) + 1 × (1,4) den skalaren Υ-Fall aus, für Rang X₀ = 2 und = 1. Prüfe, ob die Herleitung trägt.

## Kontrollpunkte

1. **(S1) bis (S3):** Folgen aus (G4) die Unabhängigkeit der drei Punkte, c_s ≠ 0 und Γ_i = c_i⁻¹ D_i ⊗ χ? Ist (S3) richtig?
2. **Typen I bis III (S4) bis (S6):**
   - Ist die Fallunterscheidung vollständig?
   - Stimmen die Matrizen und die Determinante (S6)?
   - Folgt Nichtkommutativität für Typ III?
3. **(S7) bis (S9):** Dreiecksprojektion, Partnerrelation (S8) und die Vektorkubik C_χ(n_L).
4. **(S10) bis (S12):** Kubiktest, Rang-eins-Fall (mindestens fünf aktive Geraden) und der Determinantentest det(n, nA, l) ≡ 0 ⇔ A = αI + v l.
5. **(S13) bis (S15):** Partnerbedingung und ihre Verschärfung außerhalb Q.
6. **Zählung (S16) bis (S18):**
   - Ist die Partnerkapazität richtig, insbesondere höchstens vier Plätze an der Viererklasse und an Q?
   - Folgen b ≥ 5 bzw. b ≥ 6 und mindestens zwei Typ-III-Zweierblöcke?
   - Ist Υ_P|G_P dort nichtskalar?
7. **(S19), (S20) und §4 (Rang X₀ = 1).**

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md` §1.4 bis §1.6 und §6
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §1 bis §5
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`, soweit für C2 bis C16 nötig

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil (trägt / trägt mit Korrektur / Lücke), Korrektur oder fehlender Satz.
- Code mit Aufruf `python3 -I -B` und Rohausgabe im Anhang.
