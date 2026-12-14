Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: kleine Kerne bei ⟨4,2,6⟩ und ⟨4,2,7⟩ (ChatGPT), Gegenlesung δ = 2 (Neon), Stand ⟨4,2,m⟩ für m = 6 bis 9, 14.12.2026

Zu `erkundung/n2n/chatgpt-n4-kleine-kerne.md` (Lesestand `b32be3c`, Auftrag `auftrag-chatgpt-kleine-kerne.md`) und PR #1177 (`erkundung/n2n/antigravity-gegenlesung-delta-zwei.md`).

## Gegenlesung von δ = 2, Kettenschluss m = 8, 9 und Mehrkernschranke

**übernommen (Neon, laut PR #1177).** Alle vier Punkte „trägt“: (MP) für f₂ + f₃ und C₂B₃ + C₃B₂ = 0; Defektbilanz und Widerspruch; der Kettenschluss für m = 8 und 9 (vollständig, Zahlen stimmen); (P_s). Der Auftrag an Neon hatte einen vierten Punkt (P_s) mehr als die abgelegte Auftragsdatei; so von Justus losgeschickt.

## Kleine Kerne: Anspruch

**übernommen (ChatGPT, ungeprüft).** Die fünf Profile mit dim D = 1 bei m = 6 und 7 sind unmöglich. Werkzeuge: (Qmin), dim Σ_i f_i(U_*) ≥ 10 − m für U_* = π(E_y X), aus dem zehndimensionalen Quadrikenraum (QS) und dim J = m; der Block (T) mit (B₂, B₃): N/D → T ⊕ T bijektiv; für m = 6 Rangzählung bzw. Basiswechsel wie in der Fast-Gleichheit; für m = 7 ein neues Stern-Invarianz-Lemma (SI): Bei Gleichheit h = 2ρ + δ + t, ker C₂ = ker C₃ und disjunkten Bildern ist K_C invariant unter A₂ und A₃.

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).** Jeder Schritt nachgerechnet:

- (Qmin): Die vier Produkte mit a(x₀) liegen in J; die übrigen sechs Klassen sind f_iw_j (i ≤ j), und wegen (C) ist ihr Spann Σ_i f_i(U_*). Dimension ≥ 10 − dim J = 10 − m. dim U_* = 3, weil D = F·E x₀ ⊆ EX.
- (3,5,8,1): t = 1, q = 2, beide C_i Rang 1 mit disjunkten Bildern und gleichem Kern; alle w_i in M; f_i(M) ⊆ I, also Σ f_i(U_*) ≤ 3 < 4.
- (3,6,9,1), (3,7,9,1), (3,7,10,1): t = 2; Basiswechsel wie in der Fast-Gleichheit (ändert Σ f_i(U_*) nicht); ker C_i = T, A_i(T) ⊆ T, alle w_i in M = N/D ⊕ T, Bildspann ≤ 1 < 4.
- (4,8,11,1): t = 2, beide C_i Rang 2 mit disjunkten Bildern und gleichem Kern K_C (Dimension 2). (SI): Gleichheit im Stern gibt S_H = im H̃ ∩ ker Π; für p ∈ K_C liegt H̃(0, 0, p) = (0, f₃p, −f₂p) dort, also gibt es v₁, v₂ mit P-Anteilen −A₃p, A₂p, und die erste Komponente modulo I liefert C₃A₂p = C₂A₃p ∈ R₂ ∩ R₃ = 0. Damit f_i(M) ⊆ f₁(K_C), Bildspann ≤ 2 < 3.

Keine Lücke gefunden.

## Kettenschluss für m = 6 und m = 7

**hergeleitet (Prosa des Begleitchats, nicht gegengelesen).** Wie für m = 8, 9, mit δ ≤ 1, 3ρ + 2δ ≤ m + 7, dim D ≥ m − ρ − 2δ und l zwischen 3ρ + 2δ − 6 und min(3ρ − δ, m + 1):

- **m = 6:** Bei δ = 0 ist ρ ≤ 4 und dim D = 6 − ρ ≥ 2 > m − 5 = 1, ausgeschlossen durch (K5). Bei δ = 1 ist ρ = 3 und 1 ≤ dim D ≤ 3; (K5) lässt nur dim D = 1. Dann 5 ≤ l ≤ 7 und h zwischen ⌈(11 + l)/2⌉ und l + 3: genau (3,5,8,1), (3,6,9,1), (3,7,9,1), (3,7,10,1).
- **m = 7:** Bei δ = 0 ist ρ ≤ 4 und dim D ≥ 3 > m − 5. Bei δ = 1, ρ = 3 ist dim D ≥ 2, also dim D = 2 = m − 5, ausgeschlossen (Gleichheitsfall). Bei δ = 1, ρ = 4 ist dim D ∈ {1, 2, 3}, nur dim D = 1 bleibt; dann l = 8, h = 11: genau (4,8,11,1).

Damit sind die fünf Profile genau der Rest, und ChatGPTs Ausschluss schließt m = 6 und 7.

## Abgleich mit bekannten Obergrenzen

**übernommen (Lille, fmm.univ-lille.fr, Abruf 14.12.2026).** Beste bekannte Verfahren: ⟨2×4×6⟩ 39 (Hopcroft–Kerr 1971), ⟨2×4×7⟩ 45 (AlphaEvolve, Novikov et al. 2025), ⟨2×4×8⟩ 51 (AlphaEvolve), ⟨2×4×9⟩ 58 (Summe 26 + 32). Der Koeffizientenring steht auf den Seiten nicht.

**hergeleitet (Prosa).** Die Kette ergibt 38, 44, 50, 56. Keine Untergrenze liegt über einer bekannten Obergrenze; bei m = 6, 7, 8 bleibt jeweils eine Lücke von 1, bei m = 9 von 2. Das ist eine notwendige Konsistenzprobe, keine Bestätigung.

## Stand ⟨4,2,m⟩

| m | Untergrenze | Marke | beste bekannte Obergrenze |
|---|---|---|---|
| 4 | 26 | geprüft (B-034) | 26 |
| 5 | 32 | Prosa, Teile gegengelesen | 32 (2 ≠ 0), 33 (Char. 2) |
| 6 | 38 | Prosa, Kette; letzter Schritt nicht gegengelesen | 39 |
| 7 | 44 | ebenso | 45 |
| 8 | 50 | Prosa, Kette; alle Glieder von Neon gegengelesen | 51 |
| 9 | 56 | ebenso | 58 |

Die Kette für m = 6 bis 9 benutzt die ⟨4,2,5⟩-Fassung nur für Normalform, (S_y), (R), (QS) und die Definitionen (§§2 bis 4), nicht deren Ausschlüsse (§§5 bis 7) und nicht das Ergebnis 32.

## Einschätzung

**hergeleitet (Prosa).** Wenn die Kette trägt, ist Yang + 1 für ⟨4,2,m⟩ bei m = 4 bis 9 lückenlos, und die Untergrenzen liegen jeweils ein oder zwei unter den besten Verfahren. Offen vor jeder Außendarstellung: Gegenlesung dieses Schritts und des Kettenschlusses m = 6, 7; Literaturwache zu ⟨2,4,m⟩, m = 6 bis 9 (Untergrenzen); eine zusammenhängende Beweisfassung in einer Datei; die Entscheidung von Justus über Lean, wie bei ⟨4,2,5⟩ („keine Meldung ohne Lean“). Ab m = 10 bleiben wenige Profile mit δ = 1 (m = 10: eines).
