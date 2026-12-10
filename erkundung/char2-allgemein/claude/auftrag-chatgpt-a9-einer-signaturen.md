Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Kopplung über k bei einem einzigen eigenen E-Parameter

Ergebnis als neue Datei `chatgpt-a9-einer-signaturen.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-kopplung-k.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Dein KK1–KK8 (`chatgpt-a9-kopplung-k.md`) schließt in K₂ (3+2), K₃ (2+1+0) und K₄−e mit Blatt an A beide eigenen Paare aus. Opus liest es parallel gegen. BM1–BM3 sind von Opus gegengelesen und tragen (`opus-gegenlesung-a9-bc1-drei-formen.md`). In den drei Formen bleiben die Einer-Signaturen mit genau einem eigenen E-Parameter β ∈ {u,v,w}, m(β) ≥ 4 nach TC4:
- K₂ und K₃: (4) nur mit β = v, beide Ausnahmen als Doppelbelegung am eigenen Zweierblock P_v; dazu (5) und (6).
- K₄−e mit Blatt an A: (5) und (6).

Die lokalen Zeugen stehen in `chatgpt-a9-bc1-drei-formen.md` (Abschnitt zu BM3): w mit m = 5, 6; v mit m = 5, 6; u mit m = 5.

## Ein Ziel

**Entscheide, ob die Kopplung über dasselbe k auch die Einer-Signaturen in allen drei Formen ausschließt.** Die Voraussetzungen sollen wie bei KK nur an der eigenen Markierung und an den Zentren A, B hängen, nicht an der Form.

1. **(5) und (6).** Gelten KK3 (β_H ist nicht eigen) und KK8 (beide Zentren mit nichtkonstanten Zielen ⇒ β_H ∈ r_A ∩ r_B = {u}) wörtlich, wenn es nur einen eigenen Punkt gibt? Dann fiele β = u sofort. Für β ∈ {v,w}: Reichen u-Sperre, Restklasse κ (KK4) und KK1/KK2? Kontrolliere auch den Sonderfall aus TC4, einen eigenen Zweierblock ohne Λ-Richtung bei m(β) = 6. Was passiert, wenn ein Zentrum konstante Ziele hat?
2. **(4) mit β = v in K₂ und K₃.** Nur wenn Teilfrage 1 schließt: Überträgt sich der Schluss auf die Doppelbelegung am P_v?

**Abbruchregel:** Wenn Teilfrage 1 nicht einheitlich schließt, liefere den Zwischenstand. Nenne den genauen Satz, an dem es hängt, und sage, welche Fälle ein Teilschluss schon deckt. Keine Fallarbeit Zeuge für Zeuge, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte bei jedem tragenden Schritt fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren, und ob der Schritt die Ausnahmegerade E braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-bc1-drei-formen.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-bc1-drei-formen.md` (Übersicht, §3)
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (TC4 und folgender Absatz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (§2)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-a9-kopplung-k.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Form, Signatur und β, Schluss ja/nein, gebrauchte Bedingung, braucht E ja/nein.
- Stellen markieren, die Charakteristik 2 benutzen.
- Höchstens etwa 4 Seiten.
