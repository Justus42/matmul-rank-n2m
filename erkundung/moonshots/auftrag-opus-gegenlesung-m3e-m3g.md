Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): gebündelte Gegenlesung M3e, M3f, M3g

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Du bist Leser, nicht Autor. Du bekommst kein erwünschtes Ergebnis. Urteile je Punkt getrennt: „trägt“, „trägt mit Reparatur (welche)“, „Lücke (wo)“.

Die drei Berichte (Dot) engen den Rand Δ = 0 bei ⟨3,3,15⟩ schrittweise ein; jeder baut auf dem vorigen auf. Bevor weiter darauf gebaut wird, soll die Kette gelesen sein.

## Gegenstände

1. **M3e** `erkundung/moonshots/chatgpt-m3e-delta-null.md`:
   - §1 Randdaten (t = B_* = 5, j = 21, l = 17, 21 Klassen vom Gewicht eins, kein Ausnahmeblock; der (MM)-Schluss gegen Gewicht ≥ 2);
   - §2 Rang ≤ 5 schon im ungekürzten Quotienten, direkte Summe der beiden Schnittbilder, Verschwinden aller Rang-eins-Zeilen;
   - §3 M = 29 aus dem festen Kern Θ(Q), mindestens 14 Terme mit Linksrang drei, die Aussage zu Rang-zwei-Termen und gewöhnlichen Geraden, dim S_v ∈ {14, 15};
   - §4 Unabhängigkeit der 29 Abbildungen.
2. **M3f** `erkundung/moonshots/chatgpt-m3f-gesaettigt.md`: §1 (reine Terme, h ≤ 2), §2 (gemeinsame Ebene und Gerade aller Rang-zwei-Terme, Fälle d = 14 und d = 15), §3 (höchstens ein Rang-zwei-Term).
3. **M3g** `erkundung/moonshots/chatgpt-m3g-rang-drei.md`: §2 (Rang-drei-Restbasis, b = e = 5, D ∩ (X* ⊗ T) = 0), §3 (Bündelabbildung F_γ, Grad 15 der Determinante, Teilbarkeit durch die Geraden v(L_i^{-1}ℓ_γ) = 0 mit Vielfachheit).

Grundlage nach Bedarf: `erkundung/format-npm/chatgpt-333-unter-16.md` §§1–2, `chatgpt-333-schwelle-16.md`, `chatgpt-mehrschnitt-delta-eins.md` ((MM)), `chatgpt-stapleton-plus-eins.md` (S1 (5)), `erkundung/moonshots/chatgpt-m3d-restfaelle.md` mit `opus-gegenlesung-m3d.md`.

## Form

Eine Datei `erkundung/moonshots/opus-gegenlesung-m3e-m3g.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Oben eine Tabelle (Punkt, Urteil, Begründung in einem Satz). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen. Ein kurzer Rechenblock zur Kontrolle von Zählungen ist erlaubt.
