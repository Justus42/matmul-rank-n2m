Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: gesättigte Spektralklasse mit Korang vier bei A₉

Ergebnis als neue Datei `chatgpt-a9-korang-vier.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-profile.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Von den 83 Spektralprofilen, die bei A₉ nach dem Eigenwertbudget übrig bleiben, enthalten 31 eine gesättigte Klasse (4,12) (`chatgpt-a9-profile.md` §3 und Anhang; Zählung in der Lesenotiz nachgerechnet).
- Opus hat `chatgpt-a9-profile.md` gegengelesen, alle Kontrollpunkte tragen (`opus-gegenlesung-a9-profile.md`). Zusatz dort: Wegen dim D = 1 erzwingt eine Klasse (4,12) e_β = 1, also K₂(β,1) = 0, K_β ⊆ E_β, Ψ_L(β,1) = 0 für alle Ω-Geraden L und ρ ≤ 2. Zwei solche Klassen erzwingen ρ = 1.
- Für ρ = 2 sind ausgeschlossen: keine gemeinsame Nullstelle (§4.1) und K kollinear (§4.2) in `chatgpt-a9-uomega7-defektgerade.md`. Übrig ist dort genau der Fall mit einer gemeinsamen Nullstelle und K nichtkollinear, |K| ≥ 5. Für ρ = 1 gibt es Teilausschlüsse (§5); §6 nennt (C21) und die Nullstelle aus (C14) als nächste Hebel.
- (T8)/(T9) in `chatgpt-a9-typ3.md` §2.1: m_β ≥ |K| an jeder gemeinsamen Nullstelle.

## Ein Ziel

**Zeige, dass es keine gesättigte Klasse (4,12) gibt, oder benenne genau, was dafür fehlt.** Die Klasse liefert die gemeinsame Nullstelle selbst: β ist Wurzel von K₂(x,1), die zwölf Produktformen P_s ⊗ ℓ_s bilden eine Basis von F³ ⊗ H_β mit dim H_β = 4, und Ψ_L(β,1) = 0 für alle zehn L. Zwei Teilfragen:

1. **ρ = 2.** Die einzige gemeinsame Nullstelle ist β, K liegt im Träger der Klasse, |K| ≥ 5, nichtkollinear. Führen K_β ⊆ E_β, Ψ_L(β,1) = 0 für alle L, (C21) und die kubische Unisolvenz der zehn Normalen zu einem Widerspruch? Nutze (P1)/(P2) für die Basis aus zwölf Produktformen und (A2): dim(Π_β ∩ U′) = m_β − δ_β − e_β = 12 − 4 − 1 = 7 = dim U′, also U′ ⊆ Π_β.
2. **ρ = 1.** Zwei gemeinsame Nullstellen, eine davon β. Dieselbe Frage; zusätzlich gilt Tk = (β+γ)k und Nk = βγk, wenn auch die zweite Wurzel γ eine Klasse mit e_γ = 1 ist.

**Abbruchregel:** Schließt Teilfrage 1 nicht, bearbeite Teilfrage 2. Schließt auch sie nicht, liefere den Zwischenstand mit dem genau fehlenden Satz und höre auf. Keine Klassen mit Korang 2 oder 3, keine anderen Profile, kein neuer Angriff auf ρ = 3.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §3 bis §6
- `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` §2.1
- bei Bedarf `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0 und `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §4, §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
