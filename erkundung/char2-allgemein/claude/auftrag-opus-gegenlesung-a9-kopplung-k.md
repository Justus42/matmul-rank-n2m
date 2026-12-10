Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-kopplung-k.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-kopplung-k.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT schließt bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3, Tripel (6,3,1)) in den Außenformen K₂ (3+2), K₃ (2+1+0) und K₄−e mit Blatt an A beide eigenen Paare aus, {v,w} und {u,s}, je für die acht Zweier-Signaturen D₈. Das Werkzeug ist die Kopplung über dasselbe k. BM1–BM3, TK3, TK5′, TC1–TC4, RS1–RS7 und SE gelten als Eingang.

## Kontrollpunkte

1. **KK1:**
   - Kontraktion mit X^[2] und n_H(X) ≠ 0.
   - Der Fall mit drei aktiven H: Liegen beide Λ-Rahmenpaare in U?
   - Das Quintiklemma: Die Paarzeilen sind Quintikauswertungen an fünf verschiedenen Punkten. Genügt die Unisolvenz für die abhängigen Koeffizientennormalen?
2. **KK2:**
   - Die Restriktionsschranken für den ganzen R_Δ.
   - Der lokale Koeffiziententest: Rang ≥ 3 an A bei nicht lauter gleichen Zielen, Kern 0 an B bei nichtkonstanten Zielen. Daraus folgt k_X ≠ 0.
3. **KK3 und KK8:**
   - dim(X_E ∩ V∞) ≤ 2 und damit [a_H] ∉ E.
   - K₂(σ) ist bei eigenen σ auf höchstens zwei Blockpunkten getragen, also null.
   - In KK8: β_H ∈ r_A ∩ r_B. Wird BM1 dort richtig benutzt (A hat mindestens zwei, B mindestens eine gemeinsame Kante)?
4. **KK4–KK6:**
   - Restklasse κ und Nullspalten g_H = 0 (RS3).
   - Die Bildinklusion KK5 gegen GT §2.
   - Die Kontraktion bei v und w in KK6.
5. **KK7:**
   - Decken die Belegungsfälle alle Fälle aus BM2 und aus D₈ ab? Insbesondere (3,6) mit einer Einzelausnahme am eigenen Punkt, dessen Parameter in ihrem Außenpaar liegt.
   - Bleiben die Fälle „kein Doppel“ mit einem bzw. zwei nichtnulligen d ohne das allgemeine d = 0 aus KR4?

Rechenblock nur, falls sinnvoll, mit Gegenprobe. Möglich sind KK1 auf Zufallsdaten über GF(2^k) oder eine Abdeckung von KK7 mit der Aufzählung aus `opus-gegenlesung-a9-bc1-drei-formen.md` Anhang A.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-bc1-drei-formen.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-bc1-drei-formen.md` (§2, §4, Anhang A)
- `erkundung/char2-allgemein/claude/chatgpt-a9-k2-restmuster.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (§2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (RS1–RS7)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (Notation, Abschnitt zu β_H)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur.
- Code und Rohausgabe im Anhang.
