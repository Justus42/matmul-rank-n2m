Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: δ = 2-Familie (ChatGPT) und Kettenschluss für m = 8 und 9, 14.12.2026

Zu `erkundung/n2n/chatgpt-n4-delta-zwei.md` (Lesestand `c7b415b`, Auftrag `auftrag-chatgpt-delta-zwei.md`).

## Anspruch

**übernommen (ChatGPT, ungeprüft).**

- Teilfrage 1: Die Büschelschranke q ≤ 2ρ − δ des Begleitchats trägt; mit (1) und (S) folgt δ ≤ 2.
- Teilfrage 2: δ = 2 ist bei Länge 6m + 1 für jedes m ≥ 6 unmöglich, ohne Annahme an dim D. Werkzeuge: eine exakte Defektbilanz 2ρ − δ − q = ε₂ + ε₃ + dim(T₂ ∩ T₃) + dim(R₂ ∩ R₃), die bei δ = 2 ker C_i = T_i, T₂ ∩ T₃ = 0 und R₂ ∩ R₃ = 0 erzwingt, und der gemischte Büschelkoeffizient für f₂ + f₃: C₂B₃ + C₃B₂ = 0 (MPmix).

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).**

- Defektbilanz: δ = b₂ + b₃ − dim(T₂ ∩ T₃) und q = c₂ + c₃ − dim(R₂ ∩ R₃); Summe der vier nichtnegativen Defekte ist 2ρ − δ − q = 0.
- ε_i = 0 und T_i ⊆ ker C_i geben T_i = ker C_i.
- (MPmix): Für g = f₂ + f₃ hat f₁ + λg höchstens Rang ρ (Richtung x₁ + λ(x₂ + x₃)); die Blockzerlegung ist linear, also C_g = C₂ + C₃, B_g = B₂ + B₃; aus C_gB_g = 0 und C_iB_i = 0 bleibt C₂B₃ + C₃B₂ = 0. Die Summanden liegen in R₂ bzw. R₃, also sind beide null.
- Dann T₃ ⊆ ker C₂ = T₂ und T₂ ⊆ T₃, mit T₂ ∩ T₃ = 0 also T₂ = T₃ = 0, Widerspruch zu δ = 2.

Keine Lücke gefunden. Der Beweis braucht weder (C) noch (QS) noch einen Kern; er gilt für jedes m. **Damit gilt δ ≤ 1 bei Länge 6m + 1.**

**hergeleitet (Prosa).** (MPmix) gilt für jedes Profil, nicht nur bei δ = 2: C₂B₃ + C₃B₂ = 0 ist eine allgemeine Relation.

## Kettenschluss für m = 8 und m = 9

**hergeleitet (Prosa des Begleitchats, nicht gegengelesen).** Zutaten, alle von ChatGPT bewiesen und vom Begleitchat nachgerechnet: (K5) dim D ≥ 2 ⇒ dim D ≤ m − 5; Gleichheitsfamilie und Gleichheitsfall δ ≥ 1 (dim D ≠ m − 5 für m ≥ 7); Fast-Gleichheit (dim D ≠ m − 6 für m ≥ 8); δ ≤ 1 (dieser Bericht). Dazu zwei Zählfakten: dim D ≥ dim N − 2δ = m − ρ − 2δ, bei δ = 0 dim D = m − ρ; aus (1) und (S) folgt 3ρ + 2δ ≤ l + 6 ≤ m + 7.

Für m ≥ 8 bleibt nur dim D ≤ 1 oder 2 ≤ dim D ≤ m − 7.

- **m = 8:** 3ρ + 2δ ≤ 15. Bei δ = 0 ist dim D = 8 − ρ ≥ 3 (ρ ≤ 5), also dim D ∈ {3, 4, 5} — alle ≥ m − 5 = 3 und damit ausgeschlossen. Bei δ = 1 ist ρ ≤ 4 und dim D ≥ 8 − ρ − 2 ≥ 2, also dim D ≥ 2 mit dim D ≤ 1 = m − 7: unmöglich.
- **m = 9:** 3ρ + 2δ ≤ 16. Bei δ = 0 ist ρ ≤ 5 und dim D = 9 − ρ ≥ 4 ≥ m − 5. Bei δ = 1 ist ρ ≤ 4 und dim D ≥ 9 − 4 − 2 = 3 > m − 7 = 2: unmöglich.

**Folgerung (Prosa, Kette aus sechs Schritten, nicht als Ganzes gegengelesen):** R_K(⟨4,2,8⟩) ≥ 50 und R_K(⟨4,2,9⟩) ≥ 56 für jeden Körper K, also Yang + 1 bei m = 8 und 9.

**hergeleitet (Rechnung des Begleitchats).** Die Zählung mit allen Zahlenprofilen (ρ, l, h, δ) bestätigt das: Bei m = 8 und m = 9 bleibt kein Profil, auch ohne die Übertragung von H-Kern und (Qshort) auf andere Kerngrößen.

## Stand

**hergeleitet (Rechnung des Begleitchats).** Restliche Zahlenprofile bei Länge 6m + 1:

| m | Rest |
|---|---|
| 6 | (3,5,8,1), (3,6,9,1), (3,7,9,1), (3,7,10,1), jeweils dim D = 1 |
| 7 | (4,8,11,1) mit dim D = 1 |
| 8, 9 | keiner |
| 10 | (5,11,14,1) mit dim D = 3 (dim U = 7) |
| 11 bis 14 | 2, 4, 7, 9 Profile, alle δ = 1 |

## Einschätzung

**hergeleitet (Prosa).** Der sechste tragende Schritt, und der erste mit einer Rangfolgerung über ⟨4,2,5⟩ hinaus. Bevor diese Folgerung irgendwo steht, braucht es: die Gegenlesung von Fast-Gleichheit und Büschelschranke (Auftrag liegt vor), eine Gegenlesung dieses Berichts und des Kettenschlusses, eine Literaturwache zu ⟨4,2,8⟩ und ⟨4,2,9⟩ (oder Permutationen) und eine Zusammenschau der ganzen Kette in einer Datei. Die Lücke bei m = 6, 7 (kleine Kerne, δ = 1) ist klein: fünf Zahlenprofile, alle mit dim D = 1.
