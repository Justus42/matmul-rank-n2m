Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 455 (Astra: m = 10 Fall 1, Rohsteigungen)

Gegenstand: `erkundung/astra-lage-8/m10-fall1.md` und `bericht.md` (Codex, GPT 6.2 Astra, Reasoning high, Prompt vom Chat). SHA-256 der Herleitung: `3668a7d9550bd25039192518fce37d8eb6f73adc4b81b3e8bd7ad5c05958d224`, wie im Bericht. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden. Die Herleitung zeigt eine neue notwendige Bedingung für m = 10 Fall 1 (kubische Relation, r = 49): Σ_θ ⌊N_θ/3⌋ ≥ 20 − t über die Gruppen gleicher Rohsteigung auf den 38 Y-Stellen. Daraus folgt ein Teilausschluss: Bei t = 8 entfallen Verteilungen mit mindestens 15 verschiedenen Rohsteigungen, bei t = 9 solche mit mindestens 17. Der Fall bleibt offen. Ob die Rohsteigungen zahlreich sein müssen, ist nicht hergeleitet.

## Nachgerechnet

- Die Begründung, warum der Quotientenhebel bei d = 0 nicht greift: Wegen K″ = K′ ⊕ F^Ω projiziert F^Ω auf null, und es fehlt eine nichtverschwindende Ω-Klasse.
- Träger: Für ξ ∈ E_θ = ker X(θ) verschwindet Q(θ)ξ auf Y außerhalb von Y_θ. Auf Y gilt (sA_i + vB_i) = P_i·D, also verschwinden die drei Graphlifts auf Y und damit überall. Auf Ω ist sA + vB nirgends null, also ist Q(θ)ξ auf Y_θ getragen. Injektiv ist ξ ↦ Q(θ)ξ, weil die rechte Eingabe (−vξ, sξ) mit passender linker Matrix ein Produkt ungleich null hat.
- Ordnung des ggT der Maximalminoren von X bei θ ist genau k_θ:
  - Untere Schranke: k_θ konstante Kernspalten sind teilbar.
  - Obere Schranke: Nach Division haben die Spalten auf Y_θ die Werte D′_yQ_y(θ)ξ mit D′_y ≠ 0. Sie sind unabhängig, und die übrigen Spalten verschwinden auf Y_θ.
  - Der Grad des ggT ist mindestens 20 − t, wegen der Plücker-Dualität zwischen dem Spaltenraum von X und dem Zeilenraum von R. Also Σk_θ ≥ 20 − t.
- Gleichheit: Die Räume (−v,s) ⊗ E_θ liegen im (20 − t)-dimensionalen Kern der Einschränkung auf Ω und haben disjunkte Y-Träger.
- N_θ ≥ 3k_θ: Die Produkte zu Eingaben aus E_θ spannen F³ ⊗ E_θ auf und laufen nur über die N_θ Stellen der Gruppe.
- k_θ = 0 bei kollinearen Faserpunkten: Eine linke Matrix x ⊗ (a, b) mit −va + sb = 1 annulliert alle Gruppenformen, hätte aber das Produkt x ⊗ ξ.
- Die Zählung: Überschuss 38 − 3(20 − t) = 2 bzw. 5. Höchstens 20 − t Gruppen haben k > 0. Also gibt es höchstens 14 bzw. 16 Rohsteigungen.

## Nur gelesen, nicht nachgerechnet

- Die Eingänge aus C13, C16, C17 und C22: K″ = K′ ⊕ F^Ω mit der Graphstruktur, t ∈ {8, 9}, die 38 Y-Stellen und die Matrix X sowie das Büschel R mit generischem Rang t und Kern gleich dem Spaltenbild von X ((17.8)–(17.9), (22.11)–(22.12)). Dazu die Aussage, dass ein roher Graphlift durch seinen Y-Wert bestimmt ist.

## Anmerkung

Die neue Größe ist die Verteilung der Rohsteigungen [A₀,y : B₀,y] auf Y. Für einen Abschluss bräuchte man eine untere Schranke für die Zahl der Rohsteigungen oder eine Kopplung der Gruppengrößen mit κ₀. Laut Text bestimmt C23 die Gruppengrößen nicht, und das lokale Beispiel aus C23 §1.5 nutzt nur zwei Rohsteigungen.

## Formales

Zwei neue Dateien im Ordner `erkundung/astra-lage-8/`, beide mit Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Laut Bericht wurde in einem auf die Positivliste beschränkten Checkout gelesen.
