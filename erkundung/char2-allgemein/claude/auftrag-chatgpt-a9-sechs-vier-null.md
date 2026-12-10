Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Einstieg in (6,4,0) ohne Ausnahmegerade

Ergebnis als neue Datei `chatgpt-a9-sechs-vier-null.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-k3-drei-blaetter.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Bei A₉ (Charakteristik 2, ρ = 3) sind für r ≤ 6 im Quotiententyp h = 1 genau (6,3,1) und (6,4,0) möglich (RS). (6,3,1) ist in allen sechs Außenformen ausgeschlossen, konditional; DB wird gerade gegengelesen. Der wiederkehrende Mechanismus dort:
1. Dasselbe k erzwingt über die Defekte einen gemeinsamen Wert γ_H mit K₂(γ_H) ∈ X_E (KK3, ES1, DB5).
2. Dieser Wert sperrt Koordinaten in einem einzigen Relationsraum R (u-Sperre, ES2).
3. KK1 verbietet den kleinen Restträger.

In (6,4,0) gibt es keine Ausnahmegerade. Schritt 1 braucht E, und KK1 deckt nur Relationen mit höchstens drei aktiven Defekten. Für (7,3,0), ebenfalls ohne E, lieferte dagegen der Übertrag auf die defekten Geraden eine E-freie gemeinsame Auswertung (`chatgpt-a9-sieben-zwei-defekte.md`: W_H, U_H ≅ J, SD7 mit K₂(α_i) ∈ F^× w_{L_i}).

## Ein Ziel

**Finde für (6,4,0) einen Ersatz für Schritt 1 ohne E: eine gemeinsame Auswertung von K₂, die außerhalb eines kleinen Trägers verschwindet.**

1. **Struktur.** Was geben RS, der Λ-Satz und der Übertrag auf die vier defekten Geraden (wie SD3, SD4) in (6,4,0)? Insbesondere: Werte p_H, J = D⁺ ∩ W, gemeinsame Parameter wie in SD7.
2. **Kopplung.** Nur wenn Teilfrage 1 eine gemeinsame Auswertung liefert: Lassen sich damit u-Sperre (ES2), Achsen- und Restriktionsschlüsse (DB4, DB6, KK2) und KK1 ansetzen? Wie werden Relationen mit vier aktiven Defekten behandelt?

**Abbruchregel:** Liefert Teilfrage 1 keine gemeinsame Auswertung, gib den Zwischenstand und den genauen fehlenden Satz an und beginne Teilfrage 2 nicht. Zerfällt Teilfrage 1 in mehr als eine Handvoll Inzidenztypen, liste sie und höre dort auf. Keine Fallarbeit Typ für Typ, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte bei jedem tragenden Schritt fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren. Markiere, was aus (6,3,1) oder (7,3,0) wörtlich übernommen wird und was neu ist.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (Satz und Voraussetzungen)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-sd6.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (§1.1, §1.2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-einer-signaturen.md` (ES1, ES2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-k3-drei-blaetter.md` (§2)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Schritt, Ersatz ohne E ja/nein, gebrauchte Bedingung, neu oder übernommen.
- Stellen markieren, die Charakteristik 2 benutzen.
- Höchstens etwa 5 Seiten.
