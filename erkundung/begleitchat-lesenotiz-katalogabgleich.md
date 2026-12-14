Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zum Katalogabgleich (ChatGPT, 14.12.2026)

Gelesen: `erkundung/chatgpt-katalogabgleich-ergebnisse.md` (Auftrag `erkundung/auftrag-chatgpt-katalogabgleich-ergebnisse.md`).

**hergeleitet (Prosa):** Alle Zahlen der Tabelle für m = 3 bis 30 sind nachgerechnet: Untergrenzen als Aufrundung von 165m/34 (B-043) und ab m = 12 von (24m+7)/5 (B-040), Obergrenzen als 5m − ⌊m/16⌋ (jeder Körper) und 5m − ⌊2m/25⌋ (Körper mit einem Element außer 0 und 1), für m = 7 und 8 die Gleichheiten aus B-035 und B-038. Keine Abweichung. Die Werte für m = 25 (122 bis 123) und m = 99 (481 bis 486) stehen ausdrücklich in `ChallengePappus.lean` (`rank_25_bounds`, `rank_99_bounds`).

**hergeleitet (Prosa):** `limit_bounds` in `ChallengePappus.lean` enthält L ≤ 54/11 für Körper mit einem Element außer 0 und 1. Diese Schranke gehört also zu B-043. Die Übergabe (Nachtrag 13:30 Uhr) nannte sie fälschlich ungeprüft; berichtigt im Nachtrag 13:45 Uhr.

**übernommen (ChatGPT, nicht selbst abgerufen):** Lille zeigt für ⟨2,3,m⟩, m = 3 bis 30, jeweils 5m. Leaps führt ⟨2,4,4⟩ mit unserer Palomar-ID, hat aber keine Einträge für ⟨2,3,m⟩ ab m = 7. Untergrenzen bei Leaps brauchen Lean, abgeglichen mit deren `MatMulRank.lean` (über ℂ); Obergrenzen gehen als Zeugen-YAML mit expliziten Koeffizienten. Bei Lille ist kein festes Einreichformat ersichtlich.

**offen:** Für die Obergrenzen gibt es im Repo keine exportierte Koeffiziententabelle, die eine Katalogseite direkt übernehmen könnte. Der Abgleich unserer Definition mit `MatMulRank.lean` von Leaps steht aus. Ob Lille Verfahren über ℤ[1/2] oder F₂(t) gleich behandelt, ist offen.
