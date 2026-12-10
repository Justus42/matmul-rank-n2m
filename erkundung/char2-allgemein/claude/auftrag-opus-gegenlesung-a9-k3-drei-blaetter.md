Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-k3-drei-blaetter.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-k3-drei-blaetter.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT schließt bei A₉ (Charakteristik 2, ρ = 3, Tripel (6,3,1)) die letzte Außenform aus: K₃ mit drei Blättern, drei skalare Zentren A, B, C vom Grad drei. KK1–KK8 und ES1–ES6 sind von dir gegengelesen und gelten als Eingang, ebenso TK1, TK3, TK5′, TC4, RS und SE.

## Kontrollpunkte

1. **DB1:**
   - Gibt es nur Dreieck und Stern als Wurzellage?
   - Die Häufigkeitsformel im Stern und die Kandidatenliste im Dreieck.
   - Stimmt, dass TC1 und TC2 hier nicht anwendbar sind?
2. **DB2:**
   - Dreieck: Ist das eigene Paar das Wurzelpaar eines Zentrums?
   - Stern: Die Verallgemeinerung von BM1 auf drei Zentren vom Grad drei (|R_E ∩ r_X| = 1 für alle X) und daraus R_E = {u,s}.
   - Die drei verschiedenen E-Punkte in beiden Lagen.
3. **DB3:**
   - Gilt TC4 bei drei skalaren Zentren ohne Grad-4-Knoten?
   - Die Ausschlüsse von u und neuen Werten.
   - Die Ableitung der Parametertabelle; bleibt wirklich nur (5) mit β = a?
4. **DB4:**
   - Der Grad-3-Ersatz für KK2: positiver Rang jeder Sternrestriktion über KK1.
   - Der lokale Test für k_X ≠ 0 mit zwei verschiedenen inneren Zielen.
5. **DB5, DB6:**
   - γ_H ∈ r_A ∩ r_B ∩ r_C = {u} und γ_H ≠ a.
   - Die u-Sperre auf L_B, L_C für alle c ∈ R, auch mit c_E ≠ 0.
   - Die Achsenwahl an B und C.
   - Der Schluss über dim R = 3 und Injektivität bzw. über den A-Stern.

Rechenblock nur, falls sinnvoll, mit Gegenprobe. Möglich ist eine Aufzählung aller Wurzel- und Parameterlagen von K₃ mit drei Blättern unter TK1, TK3, TK5′, TC4 als Kontrolle von DB1 bis DB3, eventuell auf `bmcheck.py` aufgebaut. Nenne in Anhang A, welche Dateien ein Skript zusätzlich braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-k3-drei-blaetter.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-einer-signaturen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` (TK1, TK3)
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (TC1–TC4)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (Notation, SE1)
- `erkundung/char2-allgemein/claude/claudecode-a9-se9-system.md` (§4)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-bc1-drei-formen.md` (Anhang A, nur bei Bedarf für den Rechenblock)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur.
- Code und Rohausgabe im Anhang.
