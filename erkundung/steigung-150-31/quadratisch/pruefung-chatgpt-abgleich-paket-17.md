Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPTs Abgleich von Lean-Paket 17 gegen die Prosa

Gegenstand: `chatgpt-abgleich-paket-17.md` (ChatGPT, Auftrag `../auftrag-chatgpt-abgleich-paket-17.md`), vom Begleitchat abgelegt. Lean-Paket: `../lean/paket-17/`.

**übernommen (Quelle)** — ChatGPT urteilt:
- **Stimmt überein:** Hauptaussage (Kontrollpunkt 1), Voraussetzungen und Rangbrücke (2), Bericht (5, soweit lesbar).
- **Stimmt mit Abweichung:** Definitionen (3) und Satz für Satz (4).
- Die Abweichungen sind Darstellungs- oder Prüfweite-Fragen, keine Widersprüche:
  - κ ist als Bilddimension definiert, mit der additiven Schranke κ + 2t ≤ B + dim EE.
  - Q19 ist nur in der äußeren Ungleichung ausgesagt.
  - Die Paarinverse ist linear fortgesetzt.
  - Die importierten Defekt-Definitionen aus früheren Paketen waren nicht in der Leseliste und sind nur über Verwendung und Bericht 14 abgeglichen.

**hergeleitet (Prosa)** — Nachgerechnet vom Chat, von Hand:
- **Elimination zu (C8):** Aus s ≤ t + 3κ + 4ν, 3κ ≤ 3(B + D_EE − 2t) und t ≥ s − B folgt 6s ≤ 8B + 3D_EE + 4ν. Mit D_EE ≤ 2R und B + R ≤ 2g + 4d − ν folgt 6s ≤ 16g + 32d − 4ν − 2R, also 3s ≤ 8g + 16d − 2ν − R.
- **(C1):** Mit DIM2 (5s = 3m − 8x + 10g + 15d + 15e + 5h*) und DIM1 (2d = x − v − g − 2e − h*) ergibt sich 18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x.
- **Schluss:** Mit x = 5r − 24m folgt 2010m ≤ 415r, also 402m ≤ 83r.
- Alle Koeffizienten stimmen mit ChatGPTs Rechnung und mit den Lean-Satzköpfen überein.

**offen** — Nicht neu abgedeckt durch diesen Abgleich:
- die Definitionskörper der importierten Größen (ψ, T, EE, gute Richtung, ν, s, v, g, d, e, h*);
- `tensorRank_eq_yangBounds` und die Rangbrücken-Bausteine;
- jeder Build.

ChatGPT legt das selbst offen. Ein Abgleich dieser Definitionen gegen die Prosa gehört zu den Paketen, in denen sie eingeführt wurden. Für eine Stufe 13 wäre das ein eigener Prüfschritt.
