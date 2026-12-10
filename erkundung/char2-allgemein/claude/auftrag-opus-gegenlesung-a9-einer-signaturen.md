Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-einer-signaturen.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-einer-signaturen.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT schließt bei A₉ (Charakteristik 2, ρ = 3, Tripel (6,3,1)) in K₂ (3+2), K₃ (2+1+0) und K₄−e mit Blatt an A die Einer-Signaturen aus, also genau einen eigenen E-Parameter β. KK1–KK8 (`chatgpt-a9-kopplung-k.md`) und BM1–BM3 sind von dir gegengelesen und gelten als Eingang, ebenso TC4, TK5′, RS und SE.

## Kontrollpunkte

1. **ES1:**
   - γ_H ≠ β bei einem eigenen Punkt (TC4: M_P(β) = 0 außer an P_β).
   - Die Zählung zu β = u: Haben beide Zentren nichtkonstante Ziele, sonst ein zweiter häufiger Wert?
2. **ES2:** Die u-Kernsperre für k selbst. Gilt sie auch an einem gemischten Grad-2-Block, und sind die EI-Wurzeln dort wirklich von u verschieden?
3. **ES3, ES4:**
   - Bei β = w die Schranke a ≤ 1 und der Rang am A-Stern.
   - Bei β = v die Kontraktion von π₀K₂(v) mit A^[2]: Sind alle Außenanteile außer B und P_v annihiliert oder null, auch an Blöcken von K ohne Λ-Markierung?
   - Der Annihilatorschluss k_B ∥ AB.
4. **ES5:** Die Fallteilung κ_P ≠ 0 bzw. κ_Q ≠ 0, die Nullspalten g_H = 0 und die Rückhebung K₂(v) ∈ Fw_L.
5. **ES6:**
   - Der Lagefilter (a,b,c,f) = (2,1,1,0).
   - Die Rückhebung in ⟨w_{L_A}, w_{L_B}⟩.
   - Beide Komplemente von L_B.
6. **Reichweite:** KK §0 setzt nichts über die Skalarität von C und D voraus. Ist damit nichtskalares C in K₃ (2+1+0) für KK und ES schon mit erfasst? Nur ja/nein mit Begründung, keine neue Herleitung.

Rechenblock nur, falls sinnvoll, mit Gegenprobe; etwa eine Abdeckung der Einer-Fälle mit `kk7.py` und `bmcheck.py` aus deinen früheren Anhängen. Nenne in Anhang A, welche Dateien ein Skript zusätzlich braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-einer-signaturen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-kopplung-k.md` (Tabelle, Anhang A)
- `erkundung/char2-allgemein/claude/chatgpt-a9-bc1-drei-formen.md` (BM3 und Zeugen)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-bc1-drei-formen.md` (§3, Anhang A)
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (TC4 und folgender Absatz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (§2)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur.
- Code und Rohausgabe im Anhang.
