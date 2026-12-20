# V-C12-resttest-direkt: Astras Resttest für C₁₂ als direkte Rechnung

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-opus-c12-resttest.md`):** Ausschluss des Profils C₁₂ (4,0,1,0,1,4,0) über F₂ bei m = 12, Länge 59, mit dem Resttest aus `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §7. Außerhalb der Stufen.
- **Idee:** Je Stelle eine binäre 3×2-Linksmatrix und zwei binäre rechte Zeilen wählen und Produktrang 59 sowie Pfadrang 23 verlangen, also aufzählen oder als SAT-Problem lösen.
- **Woran es scheiterte (hergeleitet und nachgerechnet, `erkundung/a10-a12/opus-c12-resttest/`):**
  - Der Test ist richtig. Er ist aber das volle Brent-Problem für ⟨3,2,12⟩ mit 59 Produkten über F₂. Vom Profil enthält er nur die Zahl |Ω| ∈ {13, …, 17} der Rang-zwei-Stellen.
  - Die Größen k_H, L, n, d_Ω und q_Ω sind global und leben über F₂(z). Erst ein vollständiger Kandidat lässt sich danach filtern. Eine Teilbelegung lässt sich damit nicht beschneiden.
  - Schon die linken Multimengen allein bilden unter GL₃(F₂) × GL₂(F₂) 2^91,3 Bahnen (Burnside, exakt). Zu jeder linken Liste bleiben rechts 1416 Bit, nach GL₁₂(F₂) und Vertauschungen noch mindestens 2^1008 Belegungen.
  - Als SAT-Problem hat das System 3894 Unbekannte und 5184 kubische Gleichungen. Die Kalibrierung mit CaDiCaL (`sat.log`) zeigt: Schon bei m = 2 braucht das Finden eines Verfahrens der Länge 11 rund 25 s. Die Fälle m = 2, r = 10 und m = 3, r = 14 widerlegt der Löser nicht in 1500 s, obwohl dort keine Lösung existiert (übernommen, README). Mit festgehaltenen linken Faktoren von Hopcroft–Kerr gelingt m = 3 in 1,1 s (lösbar) bzw. 13,5 s (ohne einen Term, unlösbar). Bei m = 4 entscheidet der Löser in 600 s keinen der beiden Fälle (`links.log`).
- **Was man daraus lernt:** Ohne einen weiteren Strukturschritt, der die rechten Zeilen auf Y festlegt (Muster: Astras §4 für E₁₁ bei u = 2), ist der Test nicht endlich in vertretbarer Zeit. Binär ohne Ausgaben prüfbar ist u = 23 − rk Π_Y (S = ker Γ ist der Spaltenraum der Pfadmatrix). Diese Bedingung schneidet aber nicht genug.
- **Runde und Datum:** opus-c12-resttest, 20.12.2026.
