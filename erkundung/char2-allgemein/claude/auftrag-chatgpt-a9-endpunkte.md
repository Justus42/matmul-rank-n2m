Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: gemeinsame Endpunktkompensation in (5,4,1)

Ergebnis als neue Datei `chatgpt-a9-endpunkte.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-ein-e-kopplung.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — EA3 ist von Gemini gegengelesen und trägt. Dein EK1–EK3 wird parallel gegengelesen. Offen ist dein fehlender Satz aus EK4, zuerst in der kleinsten Lage: ein äußerer Zweierblock X mit drei Zentrumskanten und gleichen Zielen, sieben Einerblöcke in K, alle fünf Λ gut, H ohne äußere Blockpunkte.

## Ein Ziel

**Zeige in dieser Lage, dass die gemeinsamen Gleichungen A_c(P;x)k_P = c_L F_{L,P}(x) z_{L,P} an allen Außenblöcken, mit demselben d_c, denselben c_{H_j} und denselben c_L an beiden Enden jeder Kante, keinen zweidimensionalen R_Δ zulassen.** Ebenso genügt eine erzwungene reine Relation mit einem Träger, den RS6 oder KK1 verbietet.

1. **Einzelkanten.** Was erzwingt die Gleichheit von c_L an beiden Enden P, Q einer Einer-Einer-Kante für A_c(P;x) und A_c(Q;x), also für d_c und die Defektkoeffizienten? Das sind Polynomgleichungen mit festen Nennern.
2. **Zentrum.** Nur wenn Teilfrage 1 Bedingungen liefert: Zusammen mit den drei Blättern und der Vektorgleichung am X, ist dim R_Δ ≤ 1?

**Abbruchregel:** Liefert Teilfrage 1 keine Bedingung, die über eine einzelne Kante hinausgeht, nenne den genauen Grund und höre auf. Keine weiteren Lagen, keine Rechnung, keine Profilarbeit. d_c nicht pro Endpunkt neu wählen; RE8 nicht auf die Summe übertragen (RS7).

**Leitlinie:** Halte fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-ein-e-kopplung.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-eine-ausnahme.md` (EA1–EA3)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (§1.1)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (RS1–RS7)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`, `claudecode-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Marken **hergeleitet (Prosa)**, **übernommen (Quelle)**, **offen**. Nicht „bewiesen“, „gelöst“, „beweisen“.
- Tabelle am Anfang: Schritt, Schluss ja/nein, gebrauchte Bedingung.
- Charakteristik 2 markieren. Höchstens etwa 3 Seiten.
