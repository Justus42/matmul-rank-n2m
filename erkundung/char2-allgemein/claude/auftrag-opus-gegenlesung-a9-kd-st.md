Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung der Werkzeuge für Korang drei bei A₉

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein kurzer Rechenblock. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-kd-st.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Zwei ChatGPT-Berichte zu Klassen mit Korang drei haben keinen Ausschluss gebracht, aber Werkzeuge, auf denen der nächste Schritt aufbauen soll: `chatgpt-a9-korang-drei.md` (KD) und `chatgpt-a9-schlupftraeger.md` (ST). Diese Gegenlesung klärt, welche davon tragen. (ST4) und (ST5) sind schon nachgerechnet.

## Kontrollpunkte

1. **(KD1), (KD3), (KD4):** Gilt Q_β = im M(β) ∩ V_∞? Gilt A_l h_L ∈ Q_β für jedes l ∈ R_L^⊥, auch am Fernpunkt β + b_{L,0} = 0?
2. **(KD6) und (KD8):** Hat jeder nichtnullige Vektor von Q_β mindestens drei Trägerpunkte, und liegen drei kollinear? Folgt die Zählung der lokalisierten Geraden aus (C21) wie angegeben?
3. **(KD9):** Ist f_β wohldefiniert, und stimmen Kern und Rang in beiden Fällen e_β = 0, 1?
4. **(KD10) und (KD11):** Stimmt dim(ker 𝓛_β / I_β) = ε_β? Trägt der Ausschluss dreier nichtkollinearer voller Bildblöcke über die Frobenius-Identität und (P1)?
5. **(KD14):** Gilt H_β ∩ H_γ = 0 für verschiedene Werte, mit dem Argument über n ∧ χ^{n^[2]} und die kubische Unisolvenz in Charakteristik 2?
6. **(ST3), (ST7), (ST8):** Gilt g = F_J² ⊗ w? Ist jeder tatsächliche Zielpunkt einer defekten Geraden ein Einerblock außerhalb K, im Zweig N ein affiner Einerblock auf J?

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md` und `erkundung/char2-allgemein/claude/chatgpt-a9-schlupftraeger.md` (ganz, §2 und Anhang A von ST nur bei Bedarf)
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` §1 bis §4 und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md`
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §0 bis §6

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
