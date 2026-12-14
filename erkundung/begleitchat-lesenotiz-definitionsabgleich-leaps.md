Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Definitionsabgleich mit Leaps in Bounds (ChatGPT, 14.12.2026)

Gelesen: `erkundung/chatgpt-definitionsabgleich-leaps.md`.

**übernommen (ChatGPT):** `tensorRank ℂ n l m` und Leaps' `HasDecomposition l n m r` erfassen dieselben Zerlegungslängen; die Vertauschung der ersten beiden Dimensionen ist längentreu. Vorgeschlagen ist ein Brückensatz `LowerBound l n m a ↔ a ≤ tensorRank ℂ n l m` und daraus `LowerBound 2 3 m ((165m+33)/34)` für m ≥ 3 sowie `LowerBound 2 3 16 79`.

**hergeleitet (Prosa):** Die Indexbelegung in 1.3 (dritter Faktor w_t(k′,i′) = C_t(i′,k′)) und die Aufrundung (165m+33)/34 sind nachgesehen und stimmen.

**offen:** Der Brückensatz ist nicht in Lean gebaut; gemeinsame Toolchain und Mathlib-Stand mit Leaps sind ungeklärt. Das wäre eine eigene Claude-Code-Sitzung, erst wenn Justus eine Meldung bei Leaps plant.
