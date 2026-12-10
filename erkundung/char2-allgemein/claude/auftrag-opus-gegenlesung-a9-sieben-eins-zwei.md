Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-sieben-eins-zwei.md`

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, kein Rechenblock nötig. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-eins-zwei.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

ChatGPT schließt bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) den Fall mit sieben Λ-Geraden, einer defekten und zwei Ausnahmegeraden durch eine Kostenrechnung aus (SZ5 bis SZ7) und folgert allgemein r ≤ 5 bei zwei Ausnahmegeraden (SZ8).

## Kontrollpunkte

1. **SZ5:** Kosten zweier nichtdefekter Ausnahmegeraden bei ρ = 3 (DQ §3, „kostet acht“), Schnittblock j₀ ≤ 2, Außenbudget 1 + j₀.
2. **SZ6:** Markierungskapazität außerhalb: Einerblock ≤ 1, Zweierblock ≤ 4 (kubische Unisolvenz, Frobenius-Injektivität).
3. **SZ7:** Jede Λ-Gerade hat drei verschiedene Markierungspunkte und davon höchstens einen auf jeder Ausnahmegeraden, auch beim gemeinsamen Punkt E₁ ∩ E₂.
4. **SZ8 und die Tabelle in §2:** r ≤ 1, 4, 5 je nach j₀; welche Tripel (r, t, e) bei ρ = 3 bleiben.
5. Nur kurz: Ist SZ4 (mindestens fünf aktive Λ-Geraden je Ausnahme-Einheitsrelation) schlüssig? Kein Urteil nötig, wenn ein Schritt eine längere Prüfung verlangt; dann den Schritt nennen.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-eins-zwei.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2, §3, §5
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-lambda-rho3.md` (Übersicht, §6)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 4 Seiten.
