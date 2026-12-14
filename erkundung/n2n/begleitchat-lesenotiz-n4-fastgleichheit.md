Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Fast-Gleichheitsfall dim D = m − 6 (ChatGPT), Gegenlesung des Gleichheitsfalls bei δ ≥ 1 (Neon), Büschelschranke für δ, 14.12.2026

Zu `erkundung/n2n/chatgpt-n4-fastgleichheit.md` (Lesestand `393177c`, Auftrag `auftrag-chatgpt-fastgleichheit.md`) und PR #1173 (`erkundung/n2n/antigravity-gegenlesung-gleichheitsfall-delta.md`).

## Gegenlesung des Gleichheitsfalls bei δ ≥ 1

**übernommen (Neon, laut PR #1173).** Alle drei Punkte „trägt“: (S_t), 2q ≤ 3t und das Matrixbüschel (MP), auch in Charakteristik 2; die Fälle (4, 1) und (3, 1).

## Fast-Gleichheitsfall: Anspruch

**übernommen (ChatGPT, ungeprüft).** Für m ≥ 8 ist dim D = m − 6 bei Länge 6m + 1 unmöglich, für jedes δ. Werkzeuge: (G6) (der Rückkehrspann U_* hat in U Kodimension ≤ 1), (SS6) 2(ρ + δ − 3) − 1 ≤ t ≤ ρ, Fallreduktion mit (ND) 6 − ρ ≤ 2δ auf (ρ, δ) = (3, 2), (4, 1), (5, 1), (6, 0). (3, 2) fällt am Rang der C_i (q ≤ 4 < 5); (4, 1) nach einem Basiswechsel x₃ ↦ x₂ + λx₃ wie im Gleichheitsfall; (5, 1) und (6, 0) über H-Kern und (Qshort).

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).** Jeder Schritt nachgerechnet:

- (G6): Σ_y E_y(X) enthält D; Bild in U ist U_*; dim U_* ≥ (s + 5) − s = 5.
- 2q ≤ 3t + 1: Das Bild von U_* in V = U/M hat Kodimension ≤ 1 und ist g₂(D) + g₃(D), weil g₁ = 0.
- Fallreduktion: (ND) und ρ + 2δ ≤ 7 lassen genau die vier Fälle.
- (3, 2): t = 3, q = 5; B₂, B₃ ≠ 0 (die gestapelte Abbildung auf dem dreidimensionalen N/D ist injektiv in einen zweidimensionalen Raum je Komponente); C_iB_i = 0 gibt rk C_i ≤ 2, also q ≤ 4.
- (4, 1): Der Basiswechsel ändert weder δ (F₂(N) + (F₂ + λF₃)(N) = F₂(N) + F₃(N)) noch D, M, U_* oder den Rang h (H ist die Koszul-artige Augmentation, ihr Rang hängt nicht von der Basis von ⟨x₁, x₂, x₃⟩ ab); (MP) gilt für jedes neue Büschel, weil ρ der Maximalrang ist. Danach wie im Gleichheitsfall U_* ⊆ M, 5 ≤ 3.
- (5, 1), (6, 0): h ≥ 16, also m ≥ 12, d ≥ s − 2, Widerspruch m ≥ m + 1.

Keine Lücke gefunden. Zusammen mit (K5) und dem Gleichheitsfall gilt damit für m ≥ 8: **dim D ≥ 2 erzwingt dim D ≤ m − 7.**

## Neu: Büschelschranke für δ (Begleitchat, nicht gegengelesen)

**hergeleitet (Prosa des Begleitchats).** Für jeden gemeinsamen Kern D (ohne Annahme an dim D) gilt mit den Bezeichnungen des Gleichheitsfalls: Aus (MP) folgt Z_i = 0 und C_iB_i = 0. Also liegt B_i(N/D) im Kern von C_i, und rk C_i ≤ ρ − dim B_i(N/D). Wegen Z_i = 0 ist δ = dim(B₂(N/D) + B₃(N/D)) ≤ dim B₂(N/D) + dim B₃(N/D) und q = l − ρ = dim(im C₂ + im C₃). Damit

  q ≤ rk C₂ + rk C₃ ≤ 2ρ − δ, also l ≤ 3ρ − δ.

Aus (1) und (S) folgt andererseits l ≥ 3ρ + 2δ − 6. Zusammen:

  **δ ≤ 2 bei Länge 6m + 1, für jedes m ≥ 4.**

Bei δ = 2 gilt überall Gleichheit: l = 3ρ − 2, h = l + 3 = 3ρ + 1, Gleichheit in (S), im C₂ ∩ im C₃ = 0, B₂(N/D) ∩ B₃(N/D) = 0. Für ⟨4,2,5⟩ ist das nichts Neues (dort δ ≤ 1 aus der Zählung).

## Berichtigung früherer Zählungen

**hergeleitet (Rechnung des Begleitchats).** Die Profilzählungen im Dossier (`dossier-n4-yang-plus-eins.md`, §4), in den Lesenotizen vom 14.12. und im Fable-Auftrag haben δ ≤ 2 angenommen, ohne es zu begründen. Ohne diese Grenze lassen (1) und (S) ab m = 8 auch δ ≥ 3 zu (m = 8: 39 statt 38 Profile; m = 12: 147 statt 131). Mit der Büschelschranke oben ist δ ≤ 2 begründet; die früheren Zahlen sind dann obere Schranken des richtigen Rests. Die Beweise von ChatGPT sind davon nicht berührt, sie zählen nicht.

## Stand

**hergeleitet (Rechnung des Begleitchats).** Zahlenprofile (ρ, l, h, δ) bei Länge 6m + 1 nach allen Ausschlüssen dieses Tages und der Büschelschranke (bei mehreren möglichen Kerngrößen in Klammern dim U = m − dim D):

| m | Rest |
|---|---|
| 6 | (3,5,8,1), (3,6,9,1), (3,7,9,1), (3,7,10,1), alle mit dim D = 1; (3,7,10,2) mit dim D ≤ 1 |
| 7 | (3,7,10,2) mit dim D ≤ 1; (4,8,11,1) mit dim D = 1 |
| 8 | (3,7,10,2) mit dim D = 1 |
| 9 | (3,7,10,2) [7]; (4,10,13,2) [7, 8] |
| 10 | dazu (5,11,14,1) [7] |
| 12 | 7 Profile: dazu (5,12,15,1), (5,13,15,1), (5,13,16,1) [7] und (5,13,16,2) [7 bis 9] |
| 14 | 12 Profile; dazu ρ = 6 und (7,15,18,0) |

**hergeleitet (Prosa).** Zwei Familien tragen den Rest:

1. **δ = 2 mit lauter Gleichheiten:** (3,7,10,2), (4,10,13,2), (5,13,16,2), allgemein (ρ, 3ρ − 2, 3ρ + 1, 2). Sie zieht sich durch alle m ≥ 6 und enthält die kleinen Kerne bei m = 6 bis 8.
2. **dim U = 7** (dim D = m − 7) ab m = 9, vor allem bei δ = 1.

## Einschätzung

**hergeleitet (Prosa).** Der fünfte tragende Schritt. Bei m = 8 bleibt ein einziges Zahlenprofil. Nächster Angriff: die δ = 2-Familie, weil dort jede Ungleichung mit Gleichheit gilt; das ist der Fall, in dem die bisherigen Werkzeuge erfahrungsgemäß einen Widerspruch liefern. Die Büschelschranke selbst ist vom Begleitchat und muss gegengelesen werden, bevor etwas auf ihr aufbaut.
