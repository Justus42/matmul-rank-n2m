Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die nichtkommutierenden Zweierblöcke bei A₉, u_Ω = 7

Ergebnis als neue Datei `chatgpt-a9-typ3.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-saettigung.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — `chatgpt-a9-saettigung.md`, von Opus gegengelesen (`opus-gegenlesung-a9-saettigung.md`, alle sieben Punkte tragen):
- Für das Profil 10 × (1,3) + 1 × (1,4) ist der skalare Υ-Fall für Rang X₀ = 2 und = 1 ausgeschlossen.
- Übrig bleiben mindestens zwei Typ-III-Zweierblöcke außerhalb Q, mit [T_P, N_P] ≠ 0, vier verschiedenen lokalen Spektralwerten und nichtskalarem Υ_P|G_P (S18).
- §5 nennt als fehlenden Schritt eine Schranke, die die Zahl der Typ-III-Blöcke auf höchstens eins drückt, oder eine Unverträglichkeit von nichtskalarem Υ mit (S14).

## Ein Ziel

Zeige, dass es höchstens einen Typ-III-Block außerhalb Q gibt, oder benenne genau, was dafür fehlt. Zwei Teilfragen:

1. **Globales Υ gegen zwei Typ-III-Blöcke:** Υ: W → F³ ist linear in P (Satz B, S0) und erfüllt Υ_{a_L} ν_L = g₁(b_L) ν_L an allen zehn Ω-Stellen. Was erzwingen diese Ω-Eigenvektorbedingungen zusammen mit g₁ T_P + g₂ N_P = Υ_P|G_P an zwei Typ-III-Punkten P, P′, die beide in der Normalform (S5) stehen? Nutze die kubische Unisolvenz der zehn Normalen wie in (S10) bis (S12).
2. **Defektkopplung (S14):** Liefern die gemeinsamen Blockkomponenten von k, Tk, Nk und dieselben s_L über alle Dreiecke einen Widerspruch, sobald zwei Typ-III-Blöcke vorliegen?

**Abbruchregel:** Schließt Teilfrage 1 nicht, bearbeite Teilfrage 2. Schließt auch sie nicht, liefere den Zwischenstand mit dem genau fehlenden Satz und höre auf. Keine anderen Spektralprofile.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md` (Korrekturen)
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §2, §3
- bei Bedarf `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Höchstens etwa 10 Seiten. Charakteristik-2-Stellen markieren.
