Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung des Sieben-Faser-Tests

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/steigung-150-31/quadratisch/opus-gegenlesung-atomtest.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` (kurz AT). Der Bericht leitet für den Fall d = d_Ω = 1, g = d_Y = 0 eine charakteristikfreie notwendige Bedingung her: Ist t_λ > 0, so trägt die Ausnahmegerade mindestens sieben Fasern, auf denen 1, x, x², x³, c_λ, xc_λ, b₀c_λ linear unabhängig sind (AT7). Im FP5-Grad 1 folgen daraus mindestens sechs Ω-Fasern im Ausnahmeblock (AT9). Prüfe, ob das trägt. Ob der Satz t_λ = 0 selbst gilt, ist nicht dein Auftrag.

## Kontrollpunkte

1. **(Br), (AT1a), (AT1b):** Folgen die drei skalierten Inklusionen aus den vier Brent-Familien, auch in Charakteristik 2? Folgt (AT1b) ohne Ableitung?
2. **(AT1c), Formen und (AT2):** Sind T_i, C_i und ψ wohldefiniert? Ist ψ ≠ 0? Folgt φ = ψ∘K unabhängig von der Wahl der Hebung?
3. **(AT3):** Ist die Restfrage ψ(K²H_λ) = 0 genau gleichwertig zu t_λ = 0? Stimmt die Unabhängigkeit von h, Kh, K²h für ein aktives h?
4. **(AT4), (AT5):**
   - Erhält a_μ das ganze K″?
   - Gibt es die Linearform L mit L(K″) = 0, L(b₀c_λh₀) ≠ 0 und Träger auf B und den Y-Fasern derselben Geraden? Prüfe besonders die Fortsetzung vom Bild P(F^Ω) auf F^r/K″.
   - Ist e_θ ein Polynom in a_μ, und erhält es K″?
5. **§3.1 und §3.2:** Sind M₃ und M_xc auf J unabhängig, und wird dafür wirklich κ(h₀) benutzt? Annullieren die vier Zeilen 1, x, x², c das Bild G(J)? Folgt aus u = G(h₀) und xu ∈ G(J) die siebte unabhängige Zeile?
6. **§3.3:** Stimmt im Grad 1 die Schranke von höchstens einer Y-Faser auf der Ausnahmegeraden, und stimmen die Zählungen (AT9) für Grad 0 und Grad 1?
7. **§4:** Ist der Bericht mit Antigravitys vier Charakteristik-2-Profilen verträglich (H_λ ≠ 0, t_λ = 0)? Trägt die Kritik an der Begründung von U_B = 0 in AG §5?
8. **§6:** Führe das Skript aus §6.1 aus und vergleiche mit §6.2.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` §1 bis §2.4
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.1 bis B.4.1
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §1, §5
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md` §3

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (welche Lücke, und ob sie sich schließen lässt).
- Kurz halten: keine Wiederholung der Herleitung, nur Prüfung und Befund.
