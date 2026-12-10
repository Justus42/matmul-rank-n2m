Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: einheitlicher Löschsatz für (5,4,1)

Ergebnis als neue Datei `chatgpt-a9-loeschsatz.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-541-rest.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — EH1–EH4 sind von Gemini gegengelesen und tragen. Deine Klassenliste SR1–SR4 zerfällt in Unterfälle (Zielteilungen, k_X = 0, Richtungslücken). Das soll vermieden werden.

Hinweis des Begleitchats: Nicht nur Z und TZ, sondern C(h_H(x)) = λ n_E(xa+b)(xa+b) ⊗ ν ist für **jedes** x ein reiner Tensor mit demselben letzten Faktor ν; das gilt auch für NZ. Auf skalaren Blöcken (Einerblöcke, Zentrum vom Grad ≥ 3) wirkt M(x) als Skalar.

## Ein Ziel

**Formuliere und begründe einen Löschsatz, der EH1–EH4 auf beliebige Zielverteilungen am Zentrum X verallgemeinert.**

1. **Löschung.** Gibt es eine Kombination aus Z, TZ und NZ (oder Auswertungen M(x)Z), die alle Blattanteile eines Grad-≥3-Zentrums löscht, den X-Anteil nicht, und Kantenebenen erhält? Was folgt dann wie in EH2–EH3?
2. **Reichweite.** Nur wenn Teilfrage 1 trägt: Welche der zehn Klassen aus SR1 fallen damit, unabhängig von Zielen? Was bleibt (k_X = 0, Richtungslücken)?

**Abbruchregel:** Trägt Teilfrage 1 nicht, nenne genau, warum keine Kombination reicht. Keine Klassenarbeit über eine Zeile je Klasse hinaus, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte die gemeinsame Bedingung je Schritt fest.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-541-rest.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-eine-h-minimal.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-endpunkte.md` (EP2)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **hergeleitet (Prosa)**, **übernommen (Quelle)**, **offen**. Nicht „bewiesen“, „gelöst“, „beweisen“. Tabelle am Anfang. Charakteristik 2 markieren. Höchstens etwa 3 Seiten.
