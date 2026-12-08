Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-korang-vier.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein kurzer Rechenblock. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Der Bericht schließt eine gesättigte Spektralklasse (4,12) bei A₉ in Charakteristik 2 aus. Damit entfielen 31 von 83 Spektralprofilen. Die Zählung in (KV1) und (KV10) und die beiden Kapazitäten sind nachgesehen. Zu prüfen ist der neue Lokalisierungsschritt.

## Kontrollpunkte

1. **(KV2) bis (KV5):** Stimmen die Rohpfadidentitäten, die Normierung a_{L,0} = 1, die Kontraktion π_i = π₀A_i und alle Vorzeichen in Charakteristik 2? Gilt (KV5) B(A_i − a_iI)z = c_i Bv_L?
2. **(KV6) und (KV7):** Folgen aus K_β ⊆ E_β und D ⊆ K_β die Aussagen β + b_{L,0} ≠ 0 und ((β + b_0)(A_i − a_iI) + c_iI)h = 0, auch wenn ein c_i null ist? Trägt die Kontrolle über B⁻¹(ι_β(U′)) ⊆ E_β am Ende von §1.2?
3. **(KV8) und (KV9):** Liegt h wirklich in genau einem Y-Block, auch auf einer Ausnahmegeraden? Liegt ν_L im Bild von M_{P_L}(β)?
4. **(KV10) und §2:** Werden alle zehn Ω-Geraden gezählt, defekte und Ausnahmegeraden eingeschlossen? Gilt der Schluss bei ρ = 1 unverändert, ohne die Eindeutigkeit der Nullstelle?
5. **Gegenprobe:** Benutzt das Argument irgendwo stillschweigend etwas, das nur für δ = 1 belegt ist? Ein kurzer Rechenblock mit symbolischen Rohrahmen ist erlaubt.

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md`
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (C12) bis (C21), §3 bis §6
- `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0
- bei Bedarf `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` §2.1 und `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §4, §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
