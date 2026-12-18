Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung M3d mit M3c

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Du bist Leser, nicht Autor. Du bekommst kein erwünschtes Ergebnis. Urteile je Punkt getrennt: „trägt“, „trägt mit Reparatur (welche)“, „Lücke (wo)“.

## Gegenstände

1. **M3d** `erkundung/moonshots/chatgpt-m3d-restfaelle.md`, ganz:
   - §1 Randdaten: Gelten sie für alle u und |I| am Rand Δ = 1 bei m = 15, insbesondere die konstante Nullrichtung N für alle Blockterme und (Bü) |I| ≥ 14 + 2u?
   - §2: der Quotient Q̂ = (X* ⊗ Y*)/(D_voll + W) mit W = N^⊥ ⊗ U*, dim ≥ 16; die Inklusion Q̂ ⊗ Kp im projizierten Zeilenspann; das Verschwinden der Blockzeilen; „jede Klasse liefert höchstens s_γ − 3“; „jeder übrige Term höchstens eins“.
   - §3: |I| ≤ 19 und der Widerspruch mit (Bü) für alle u.
2. **M3c §2** `erkundung/moonshots/chatgpt-m3c-kopplung.md`: Ist der Spezialfall |I| = 23 mit M3d verträglich, und gibt es einen Schritt, den M3d stillschweigend von dort übernimmt?

Grundlage nach Bedarf: `erkundung/moonshots/opus-m3-rand-333.md` §§1–2, `chatgpt-333-brent-ausserhalb-huelle.md` mit deiner Gegenlesung `opus-gegenlesung-buendel-hulle.md`, `erkundung/format-npm/chatgpt-333-unter-16.md`, `chatgpt-333-schwelle-16.md`, `fable-critical-pairs.md` §§5–6.

## Form

Eine Datei `erkundung/moonshots/opus-gegenlesung-m3d.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Oben eine Tabelle (Punkt, Urteil, Begründung in einem Satz). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen. Ein kurzer Rechenblock zur Kontrolle der Zählungen ist erlaubt.
