Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung von Satz F für ⟨3,3,m⟩ über endlichen Körpern

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/chatgpt-dimension-drei-gesamtbericht.md`, Teil III.3 (Satz F):

R_{𝔽_q}(⟨3,3,m⟩) ≥ ⌈(6 + 3/(8L_q − 11))·m⌉ mit L_q = q + 1 + (q³ − 1)(q³ − q)/(q − 1), über 𝔽₂ also Steigung 2097/349.

Prüfe besonders:

1. (SN) am generischen Punkt über 𝔽_q(z₁, z₂) für alle Richtungen x über diesem Körper, also die Injektivität von T_x auf B;
2. dim D₁ ≥ s − g mit g = 2h − l, ohne Annahme an die Charakteristik (Eingang: Fable §2.2, gegengelesen in `erkundung/opus-gegenlesung-innere-dimension-drei.md`, Punkt 6);
3. das Produktlemma (F3), besonders die letzten zwei Multiplikationen ohne Verlust und die Schlussarithmetik 3m ≤ (8L_* − 11)e mit (F2) und g ≤ 4e;
4. die annullierenden Richtungen: dass jede Produktkoordinate von einer der L_q Richtungen annulliert wird, und die exakte Zahl L_q in (F4);
5. die Voraussetzung, dass die Zerlegung über 𝔽_q gegeben ist.

Die Teile II, III.1, III.2 und III.4 sind nicht Gegenstand.

## Eingänge

Die Bilanz aus `erkundung/fable-innere-dimension-drei.md` §§2.1–2.4, soweit von Opus gegengelesen (`erkundung/opus-gegenlesung-innere-dimension-drei.md`). Zum Vergleich der Bauart: die Produktschranke für ⟨n,2,m⟩ über 𝔽_q in `erkundung/n2n/chatgpt-produktvariante.md`.

## Form

Datei `erkundung/opus-gegenlesung-dimension-drei-satz-f.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil (trägt / trägt mit Reparatur / trägt nicht) und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten (etwa eine kleine Zählung von L₂ über 𝔽₂). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
