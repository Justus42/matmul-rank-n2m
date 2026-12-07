Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: gesättigte Spektralklassen bei A₉, u_Ω = 7, Charakteristik 2

Ergebnis als neue Datei `chatgpt-a9-saettigung.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-gegenlesung-fable-a9.md`, sonst neu. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — `chatgpt-gegenlesung-fable-a9.md` §1.4 bis §1.6 und §6:
- Σ_β δ_β = 11 (G2) und m_β ≥ 3δ_β (G5), also Σ_β (m_β − 3δ_β) = 1 (G6).
- Damit sind alle Spektralklassen bis auf eine gesättigt (m_β = 3δ_β). An gesättigten Klassen ist der Ausgabespan genau F³ ⊗ H_β.
- (G7) verknüpft die Rahmenrelation mit den Klassen, (G8) gilt im Sonderfall Υ_P = ℓ(P)I.
- Zahlenmäßig verträglich ist zum Beispiel das Profil: elf Klassen mit δ = 1, davon zehn mit 3 Stellen und eine mit 4.
- Ob gesättigte Klassen mit Satz B (Υ, F6), der Kubik (F12) und den kubisch unisolventen Ω-Rahmen verträglich sind, ist offen.

## Ein Ziel

Entscheide, ob eine gesättigte Klasse mit δ_β = 1 (drei Stellen, Ausgabespan F³ ⊗ H_β der Dimension 3) mit Satz A, Satz B und (G7)/(G8) verträglich ist. Zwei Teilfragen:

1. **Lokale Normalform einer gesättigten δ = 1-Klasse:** Was erzwingen m_β = 3, die Basis F³ ⊗ H_β, (G7) und Satz B für die drei Stellen? Gesucht ist entweder ein Widerspruch oder eine explizite Normalform (Lage der drei Punkte P_s, Gestalt von T_P, N_P, Υ dort).
2. **Anwendung auf das Profil 10 × (δ = 1, m = 3) + 1 × (δ = 1, m = 4):** Schließe es aus, oder beschreibe genau, was übrig bleibt. Behandle Rang X₀ = 2 zuerst, Rang eins nur, wenn Zeit bleibt.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand mit dem genau fehlenden Schritt und höre auf. Keine anderen Profile, keine Rechnungen außer kurzen Kontrollen mit Code und Rohausgabe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md` (ganz)
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §1 bis §5
- bei Bedarf `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Höchstens etwa 12 Seiten. Charakteristik-2-Stellen markieren.
