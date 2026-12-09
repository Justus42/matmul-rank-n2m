Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung von `claudecode-a9-sd6-system.md`

Ergebnis als neue Datei `chatgpt-gegenlesung-a9-sd6.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-sieben-zwei-defekte.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Dein Bericht `chatgpt-a9-sieben-zwei-defekte.md` reduziert bei A₉ (ρ = 3) den Fall mit sieben Λ-Geraden und drei defekten Geraden auf den Typ SD6; Opus hat die Reduktion gegengelesen (`opus-gegenlesung-a9-sieben-zwei-defekte.md`). Claude Code (`claudecode-a9-sd6-system.md` §2.2) schließt SD6 ganz aus, mit einem kurzen Argument an zwei Sonderblöcken und RE8, gestützt durch Gröbner-Basen über GF(2) für Teilsysteme. Die Reduktion stammt von Claude Code allein.

## Ein Ziel

**Prüfe die Reduktion in `claudecode-a9-sd6-system.md` §2.2.** Zwei Teilfragen:

1. **Kontrollpunkte**, je mit Urteil (trägt, trägt mit Korrektur, trägt nicht) und Begründung:
   - die Form von K₂ aus SD6, SD7 und LR10, einschließlich θ₁θ₂ ≠ 0 und Leitkoeffizient eins (Claude Code §5 Punkt 3);
   - (E4) an Markierungen in K (Claude Code §5 Punkt 1);
   - die Existenz einer Markierung P von L₁ mit r_P(α₂) ≠ 0 und dass P ein Zweierblock mit genau einer Markierung ist, k_P nicht auf der Markierungsrichtung;
   - (E5) an einem solchen Block (Claude Code §5 Punkt 2);
   - der Schluss über SD1 für c¹ und RE8 auf P = P′.
2. **Reichweite.** Nur wenn Teilfrage 1 trägt: Ist (7,3,0) bei ρ = 3 damit insgesamt ausgeschlossen? Überträgt sich das Argument auf (7,2,1), mit der Ausnahme-Einheitsrelation an Stelle einer Defekt-Einheitsrelation?

**Abbruchregel:** Trägt ein Kontrollpunkt nicht, nenne den fehlenden Satz und höre nach Teilfrage 1 auf. Keine Rechnung, keine Profilarbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/claudecode-a9-sd6-system.md` (§0 bis §3, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` (Übersicht, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten.
