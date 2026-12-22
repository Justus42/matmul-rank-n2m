Außerhalb der Stufen, ungeprüft, kein Status.

# V-O133: Vollsuche über alle Ω-Mengen in den Klassen (5, 5, 11), w = 10, 11

- **Ziel:** Fables Klassen 1 und 2 bei π′ = 4 leeren (Auftrag `opus-13-3-klassen-eins-zwei`, Schritt S1 aus `fable-13-3-rest.md`). Bericht: `erkundung/moonshots/3213-fanokern/opus-13-3-klassen-eins-zwei.md`.
- **Idee:** Je Lage der vierzehn Hüllenvektoren (19 325 Lagen bis auf Symmetrie) alle 16-Mengen von Ω aufzählen, die in beiden Fünferfarben eine Basis der Klassen geben. Dann der Rangtest gegen die Elferfarbe, als Kerntest über die Relationen unter den ℓ₂ ⊗ ρ₂ (Bericht §2, §5.2).
- **Woran es scheiterte (nachgerechnet):** An der Menge. Schon die allgemeinste Lage hat in Python nach acht Minuten nicht geendet, in C++ nach zehn Minuten nicht. Bei d = dim(Ŵ₀ ∩ Ŵ₁) = 2 bestehen zehntausende Ω-Mengen den Dimensionstest des Kerns (mindestens 3, auch mindestens 4). Der Test ist monoton in der Ω-Menge und schneidet deshalb in der Tiefensuche nichts ab. Der Parallellauf mit allen notwendigen Bedingungen schaffte in zwölf Minuten 26 Lagen.
- **Was man daraus lernt:** (1) Der Fall d = 1 braucht keine Rechnung: Er fällt durch eine Zählung (Bericht Satz B). (2) Bei d = 2 hängt der Filter dim(α(F₂¹⁶) ∩ A ⊗ U_H) ≥ 4 nur von den lokalen Bildern α(𝒪_P) einer Farbe ab. Man sollte zuerst diese Profile je Farbe aufzählen und filtern und erst dann paaren, statt vollständige Ω-Mengen zu erzeugen. (3) In der Stichprobe wird der Relationsraum von „Quadraten“ aufgespannt, und die Labelbedingung N4 scheitert an den Paketpunkten. Das ist ein Kandidat für einen Beweis ohne Rechnung.
- **Runde und Datum:** opus-13-3-klassen-eins-zwei, 22.12.2026.
