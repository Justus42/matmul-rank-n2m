Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung von `claudecode-a9-se9-system.md`

Ergebnis als neue Datei `chatgpt-gegenlesung-a9-se9.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-sechs-drei-eins.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Dein Bericht `chatgpt-a9-sechs-drei-eins.md` engt bei A₉ (ρ = 3) den Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden ein (sechs Außenformen SE1). Claude Code (`claudecode-a9-se9-system.md` §2.2, nach dem Vorbild von `claudecode-a9-sd6-system.md`) schließt die ganze K₄-Außenform aus, ohne Einheitsrelation: lokales Lemma R1 an jedem Knoten, globales Lemma R2 im K₄, Zählung R3 mit RS6. Die Reduktion stammt von Claude Code allein.

## Ein Ziel

**Prüfe die Reduktion in `claudecode-a9-se9-system.md` §2.** Zwei Teilfragen:

1. **Kontrollpunkte**, je mit Urteil (trägt, trägt mit Korrektur, trägt nicht):
   - die Eingänge E1 bis E6, besonders RE1 für jedes c ∈ R auch mit c_E ≠ 0 und mit mehreren aktiven Defektgeraden, und die Übertragung von ZA6 (Skalarität, gemeinsame Wurzel α, verschiedene γ) auf r = 6;
   - R0 (nur die drei Kanten tragen am Knoten bei; Defektterme Vielfache von k_X; E trägt nichts bei);
   - R1 (die vier Systeme N0 bis N3);
   - R2 (Paarung und Dreieck im K₄);
   - R3 (Injektivität R → F^Λ über RS6, dim R = 3).
2. **Reichweite.** Nur wenn Teilfrage 1 trägt: Welche der fünf übrigen Außenformen aus SE1 lassen sich mit einer Abwandlung von R1/R2 ebenfalls ausschließen, und was fehlt bei K₃ mit drei Blättern? Eine kurze Liste genügt.

**Abbruchregel:** Trägt ein Kontrollpunkt nicht, nenne den fehlenden Satz und höre nach Teilfrage 1 auf. Keine Rechnung, keine Profilarbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/claudecode-a9-se9-system.md` (§0 bis §2, §4, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §1.3
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten.
