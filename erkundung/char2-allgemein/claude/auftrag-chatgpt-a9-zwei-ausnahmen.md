Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: zwei Ausnahmegeraden

Ergebnis als neue Datei `chatgpt-a9-zwei-ausnahmen.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-landkarte-r5.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Deine Landkarte empfiehlt (5,3,2) mit der gemeinsamen Auswertung über zwei Ausnahmegeraden als Pilot. Der Begleitchat schiebt einen billigeren Schritt davor:
- Nach ZA1, das unabhängig von r gilt, ist X_{E_i} = W_{E_i} von Dimension acht für i = 1, 2, und pr_{E_i}: V∞ → X_{E_i} ist bijektiv.
- Beide Blockmengen schneiden sich höchstens in einem Block. Damit liegen mindestens 14 der 17 Dimensionen auf E₁ ∪ E₂.
- Jede Λ-Gerade markiert auf jeder E_i einmal.

Das gilt für alle sechs Tripel mit e = 2 zugleich.

## Ein Ziel

**Entscheide, wie weit die Gruppe e = 2 schon an der Außenlage scheitert, und schließe, soweit möglich, über die gemeinsame Auswertung.**

1. **Budget und Außenlage, für alle Tripel mit e = 2.** Was bleibt außerhalb E₁ ∪ E₂ (höchstens drei Dimensionen, Lage von K, Außenmarkierungen der Λ, ob E₁ ∩ E₂ ein tatsächlicher Block ist)? Verträgt sich das mit DQ, ρ = 3 (D⁺ nicht auf einer E), den Defekten, die K und alle Zweierblöcke meiden, und mit RS?
2. **Doppel-E-Auswertung in (5,3,2).** Nur für die Lagen, die Teilfrage 1 übrig lässt. Gibt es endliche γ₁ ≠ γ₂ mit H ∩ E_i = [γ_i a_H + b_H] für alle drei H und 0 ≠ K₂(γ_i) ∈ X_{E_i} ∩ V∞, oder sind Lage und volle RE1 unverträglich? Die zweite Ausnahme darf in RE1 nicht stillschweigend entfallen.

**Abbruchregel:** Schließt Teilfrage 1 die Gruppe nicht, liste die überlebenden Außenlagen mit dem fehlenden Satz. Gelingt in Teilfrage 2 die Auswertung nicht, gib die kleinste überlebende Lage und den fehlenden Zieltest an. Keine Anwendung von ES2 oder DB6, keine Erweiterung von KK1 auf vier H, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte bei jedem tragenden Schritt fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren, und was aus SE, KK oder VN wörtlich übernommen wird.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-landkarte-r5.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (Notation, ZA1, ZA2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (§1.1, §1.2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (VN1, VN4)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Tripel bzw. Außenlage, Schluss ja/nein, gebrauchte Bedingung.
- Stellen markieren, die Charakteristik 2 benutzen.
- Höchstens etwa 4 Seiten.
