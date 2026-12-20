# V-2836-k4-halbschnitt-starrheit: Verallgemeinerter Satz 1C und Schritt A/B bei K <= 4

- Ziel: Ausschluss zumindest eines Teils der 16 offenen Profile mit K <= 4 im festen Fano-Zweig 28/36 von ⟨3,2,13⟩ über F₂ (Auftrag `antigravity-zweig-28-36-k4`, außerhalb der Stufen, ungeprüft, kein Status).
- Idee:
  1. Die in `opus-gegenlesung-zweig-28-36.md` (Teil 2, Punkt 2) genannte Normalgraph-Hürde auf K_i-Eingaben entfällt in allen 48 Profilen (hergeleitet): Für u ∈ K_i liegt die wahre H-Ausgabe in H ⊗ K_i ⊆ G_i, wegen der Direktheit von G = G₀ ⊕ G₁ ⊕ G₂ haben die anderen beiden Gruppen m ≠ i H-Anteil 0, und nach (H2) (ker(π_H|_{W_m}) = N ⊗ Y_m) landen ihre Ausgaben ohne jeden Normalgraph-Anteil in N ⊗ Y_m. Ein Graphbudget-Term tritt auf K_i-Eingaben nicht auf.
  2. Verallgemeinerung von Satz 1C auf Schlupf-0-Farben bei K < t (c = t − K): Für Z_j^0 = {z ∈ Z_j^ker : ℓ_z = 0} gilt codim(b(Z_j^0)) ≤ c; bei K = 4 (c = 1) folgt dim(T_j(L_H, Z_j^ker) mod (N ⊗ W_j^half)) ≤ min(2, 2k_j) (hergeleitet).
  3. Nullprojektions-Schranke (hergeleitet): Für U_j^0 = {u ∈ U : π_{G_j}(H ⊗ u) = 0} gilt dim U_j^0 − (K − k_j) ≤ σ_j, insbesondere 2g_j ≥ (5 − K) + k_j − σ_j.
  4. Kopplung über verallgemeinerte Schritte A und B (mit übernommenem Satz 2) auf alle 16 Profile und 149 offenen kanonischen Ausgabeprofile (r_j, k_j, g_j).
- Woran es scheiterte:
  Selbst unter der unrealistisch starken optimistischen Annahme cap = 0 für jede Schlupf-0-Empfängerfarbe schließt der verallgemeinerte Schritt A/B **0 von 16 Profilen** und die Nullprojektions-Schranke **0 von 149 Ausgabeprofilen** aus (nachgerechnet in `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k4/verify_k4.py`, Abschnitt 2):
  - **K = 4 (9 Profile, Σσ_j = 3):** Nur ID 30 (σ = (0,0,3)) und ID 32 (σ = (0,3,0)) besitzen zwei Schlupf-0-Farben; bei beiden hat die dritte Farbe c₀ gerade k_{c₀} = 0 und r_{c₀} = 5, sodass dim(R_{c₀}/p_{c₀}(U)) = r_{c₀} + k_{c₀} − 5 = 0 (Schritt A erfüllt) und k_{c₀} = 0 ≤ 3 = σ_{c₀} (Schritt B erfüllt). ID 28, 33, 34, 35, 38 haben nur eine Schlupf-0-Farbe (die anderen beiden Schlüpfe decken jeden Spare-Quotienten ab); ID 25 und 39 haben σ = (1,1,1) (keine Schlupf-0-Farbe).
  - **K = 3 (5 Profile, Σσ_j = 5):** Höchstens eine Schlupf-0-Farbe (ID 43, 44); ID 40, 42, 45 haben keine. Die Gesamtschlupfbilanz Σσ_j = 5 dominiert alle Spare-Dimensionen.
  - **K = 2 (2 Profile, Σσ_j = 7):** Keine Schlupf-0-Farbe (σ = (1,3,3) bzw. (2,2,3)), und r_j + k_j − 5 = 0 für alle drei Farben (Schritt A ist leer, Schritt B trivial).
- Was man daraus lernt:
  1. Die Normalgraph-Entkopplung auf K_i-Eingaben und die Nullprojektions-Schranke sind allgemeine Werkzeuge, aber die Halbschnitt-Kopplung allein (Satz 1C + Satz 2) greift bei K ≤ 4 nicht mehr auf Profilebene, weil der Gesamtschlupf Σσ_j = 11 − 2K ≥ 3 zu groß ist und die beiden verbleibenden (0,0,3)-Profile (ID 30, 32) auf der dritten Farbe k_{c₀} = 0 und Spare = 0 haben.
  2. Um K ≤ 4 zu verengen, muss man den vollen vierdimensionalen Raum L_H oder die Zerlegung von G_j selbst nutzen (siehe Ansatz 2 in `V-2836-k4-ausgangsraum-starrheit.md`).
- Runde und Datum: Auftrag `antigravity-zweig-28-36-k4`, 2026-12-20.
