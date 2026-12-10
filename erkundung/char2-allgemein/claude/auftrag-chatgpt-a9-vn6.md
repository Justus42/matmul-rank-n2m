Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: doppelpunktfreier Rest mit eindimensionalem J in (6,4,0)

Ergebnis als neue Datei `chatgpt-a9-vn6.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-sechs-vier-null.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Dein VN1–VN5 (`chatgpt-a9-sechs-vier-null.md`) wird parallel von Opus gegengelesen. Offen ist nur VN6: j = 1, ε_H = 0, p_H = 6 auf allen vier H, dieselbe Markierungsmenge D = Λ∖S auf allen H, |D| ≤ 5, S ≠ ∅. Die einfachste Unterklasse ist D = ∅ mit vier leeren H.

## Ein Ziel

**Schließe VN6: Zeige entweder, dass in diesem Rest ein Doppelpaar oder eine andere kleine gemeinsame K₂-Auswertung erzwungen wird (dann greift VN4), oder dass vier eindimensionale Quartikkerne nicht dieselbe Gerade J ⊆ D⁺ darstellen und zugleich die vollen Defektpfade mit demselben k erfüllen.**

1. **D = ∅.** Vier leere H, J mit vollem Sechserträger. Reicht die Übereinstimmung der vier Quartikkerne in den festen, übertragenen w-Koordinaten zusammen mit A_n h_H = s_H K₂, RS4 und der kubischen Unisolvenz?
2. **D ≠ ∅.** Nur wenn Teilfrage 1 schließt: Überträgt sich der Schluss, wenn die H gemeinsame Markierungen tragen? Nutze die Liftkopplung aus VN6, also c_L an c_H an Punkten auf H, aber nicht auf H′.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand. Gib das kleinste explizite Bedingungssystem für D = ∅ an (Unbekannte, Gleichungen, Normierungen), so dass Claude Code es später über kleinen Körpern rechnen kann, und beginne Teilfrage 2 nicht. Keine Fallarbeit Typ für Typ, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte bei jedem tragenden Schritt fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren, und was aus SD oder VN wörtlich übernommen wird.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (§1.1–§1.4, SD7)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (RS1–RS7)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (§1.1)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Teilfall, Schluss ja/nein, gebrauchte Bedingung, neu oder übernommen.
- Stellen markieren, die Charakteristik 2 benutzen.
- Höchstens etwa 4 Seiten.
