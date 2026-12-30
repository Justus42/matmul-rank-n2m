Außerhalb der Stufen, ungeprüft, kein Status.

# V-VH148: 14.8 bei a_Ω = 3 – die drei Preis-eins-Bahnen mit linearen Mitteln schließen

- **Ziel:** Bei 14.8 (k = 1, g = 0, d = 2, e = 0, h* = 0, n = 5, m = 14) im Fall j = 1 mit Kerngerade, Rang-eins-Typ Grad eins, die drei Bahnen mit Outputpreis eins ausschließen (das sind Dots 15 Preis-1-Formen). Bei a_Ω = 3 ist der erlaubte Outputüberschuss e = a_Ω − 2 = 1, also bestehen sie den Preistest OQ knapp.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-vh-14-8.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-vh-14-8.md` und der gleichnamige Ordner (Abschnitte GM, OM, FB von `pruefe.py`).
- **Ansatz 1: freie konstante Blöcke.** Die Formen leben auf r ≤ 3 konstanten Blöcken; bei n₀ = 4 gibt es weitere konstante Transporter. Idee: Mit allen vier konstanten Blöcken in voller Breite steigt der Preis.
  - **Woran es scheiterte:** Eingangstest und Preis bleiben für alle 36 Überlebenden des Grad-eins-Typs unverändert, auch für die drei Preis-eins-Bahnen. Die freien Blöcke sind ein direktes Produkt und tragen nichts bei (Dot §4.3 sagt das voraus).
- **Ansatz 2: die fehlende Outputrichtung bestimmen.** Idee: Der Preis eins verlangt genau eine zusätzliche Ω-Outputrichtung c außerhalb von L₀ = [A]_× T. Vielleicht ist c unverträglich (etwa nicht von der Form [A]_× G oder mit Rang, den kein Ω-Produkt liefert).
  - **Woran es scheiterte:** Modulo L₀ gibt es in jeder der drei Bahnen genau eine Richtung c mit Preis(L₀ + c) = 0. Als 3 × k-Matrix hat sie Rang 1, 1 und 2. Das ist mit einer einzelnen Ω-Stelle verträglich. Kein Widerspruch.
- **Ansatz 3: Ω zählen.** Idee: Die Y-freien linken Paare tragen je einen Block erlaubter Ω-Produkte; die Zahl der nötigen Ω-Stellen übersteigt vielleicht |Ω| ≤ m + 1 + u + a ≤ 21 (S1, T1 aus `opus-vh-ersparnis-eins.md`).
  - **Woran es scheiterte:** Die Blockdimensionen summieren sich zu 122 bzw. 108, ihr Spann hat aber nur Dimension 19. Der Rang von τ modulo P_Y ist 18 ≤ 21. Die Zählung lässt Platz.
- **Was man daraus lernt:**
  - Die drei Bahnen bestehen jeden linearen Test, der nur den lokalen Quotienten sieht (Eingangsfixpunkt, OQ, freie Blöcke, Ω-Zählung). Sie sind das kleine Gegenmodell der Hängestelle H1 im Bericht.
  - Ein Ausschluss braucht nichtlineare Information: die tatsächliche Paarung der Ω-Stellen mit ihren linken Paaren und den Brent-Abgleich außerhalb des Quotienten, oder ein Argument, das die Ausnahmerichtung c mit einer bestimmten Stelle verbindet.
- **Runde und Datum:** außerhalb der Stufen, 30.12.2026.
