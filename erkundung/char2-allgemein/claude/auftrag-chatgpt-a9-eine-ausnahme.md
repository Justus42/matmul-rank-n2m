Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: eine Ausnahmegerade bei r ≤ 5

Ergebnis als neue Datei `chatgpt-a9-eine-ausnahme.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-zwei-ausnahmen.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Dein DA1–DA6 schließt die Gruppe e = 2 aus; Opus liest parallel gegen. Der Hebel war eine Projektion quer zu den gesättigten Ausnahmeräumen. Sie zwingt die wenigen äußeren Dimensionen in Einerblöcke von K, über eine Kubik gegen die kubische Unisolvenz, und ergibt danach feste Kubiken für alle Defektnormalen. Offen sind die Gruppen e = 1 (sechs Tripel: (5,4,1), (4,5,1) und r ≤ 3) und e = 0.

## Ein Ziel

**Prüfe, ob die DA-Technik die Gruppe e = 1 trägt.** Mit einer Ausnahme E ist X_E = W_E von Dimension acht, außerhalb bleiben neun Dimensionen.

1. **Projektion und Außenlage.** Gibt es eine Projektion mit Kern W_E (oder W_E plus wenig), die auf der Außensumme bijektiv oder gut kontrolliert ist? Folgt wie in DA2 aus der kubischen Unisolvenz eine starke Lage der Außenblöcke, etwa „k spannt jeden Außenblock auf“ oder eine Schranke für r?
2. **Feste Kurven für die Defekte.** Nur wenn Teilfrage 1 trägt: Ergeben sich wie in DA4 feste Kurven, auf denen alle H-Normalen liegen müssen, und reicht Bézout oder kubische Unisolvenz für einen Widerspruch, zuerst in (5,4,1)?

**Abbruchregel:** Trägt Teilfrage 1 nicht, nenne genau, welcher Schritt von DA1 oder DA2 ohne zweite Ausnahme bricht, und höre auf. Keine Anwendung von ES2 oder DB6, keine Erweiterung von KK1, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte bei jedem tragenden Schritt fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren, und was aus DA wörtlich übernommen wird.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-ausnahmen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-landkarte-r5.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (Notation, ZA1, ZA2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (§1.1, §1.2)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Tripel bzw. Außenlage, Schluss ja/nein, gebrauchte Bedingung.
- Stellen markieren, die Charakteristik 2 benutzen.
- Höchstens etwa 4 Seiten.
