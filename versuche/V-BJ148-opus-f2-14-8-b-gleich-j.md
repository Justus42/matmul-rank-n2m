Außerhalb der Stufen, ungeprüft, kein Status.

# V-BJ148: 14.8, die Fälle b = j(U) mit dem Register von Dots Reparatur ausschließen

- **Ziel:** (2,2,3) bei h = 7, dim V_sat = 7, r_Y = 1, b = j(U) = 1 und (2,2,4) bei h = 7, dim V_sat = 7, b = j(U) = 2 mit `fullgen`/`full`/`key` aus `erkundung/char2-allgemein/chatgpt-f2-14-8-luecke/` nachrechnen. Danach sollten DV §§6.1–7.3 und DVR §§5.2–7 als Eingänge entfallen (Vermutung aus `opus-gegenlesung-14-8-luecke.md` Teil 2 Punkt 2).
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-f2-14-8-b-gleich-j.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-f2-14-8-b-gleich-j.md` und der gleichnamige Ordner.
- **Ansatz 1: neue Modi 32 (W = L·T + P·k) und 42 (W = P·k₁ + Q·k₂) im unveränderten Register.**
  - Teilerfolg: D₃ fällt in beiden Modi, bei u = 4 auch D₂ mit verschiedenen Außenpunkten.
  - **Woran es scheiterte:** Bei gleichem Außenpunkt (beide Modi) und auf diff22/diff23 in Modus 32 bestehen Tafeln den Zielspann- und den Schlüsseltest: 26 496 + 960 + 2048 in Modus 32, 27 648 in Modus 42.
- **Ansatz 2: trennende Bedingung bestimmen (Gegenprobe `strict-b`).**
  - **Woran es scheiterte:** Das Register trennt nur über die sichtbare b-Untergrenze. Verlangt man b ≤ j(U) − 1, fallen alle Überlebenden genau daran. Bei b = j(U) ist diese Schranke die Fallannahme, also kein Widerspruch.
- **Ansatz 3 (nicht ausgeführt): Punktpreis nach DV §7.3 (8) als Stufe hinter `key`.** Das braucht C_Ω vom Rang 19, die 19er-Retraktion, die Pfadabbildung je Fano-Punkt und die Paarbudgets h_p. Dazu eine eigene Herleitung von (8). Das ist ein neuer Programmtyp, kein Nachrechnen mit dem Register.
- **Was man daraus lernt:**
  - Bei b = j(U) braucht der Ausschluss Information über die wirklichen 23 Graphpaare und die Ausgabe. Der Produktspanntest mit voller reiner Y-Hülle reicht nicht.
  - DV §§6.2, 7.1–7.3 (gleicher Außenpunkt) und DVR §§5.2–7 (D₂) bleiben Eingänge. Entbehrlich werden nur DV §6.1, der Teil „verschiedene Außenpunkte“ von DV §7.2, die D₃-Zeilen von DVR §6.1 und DVR §5.1 als Herleitung von (4).
  - Die Überlebenden sind keine Gegenmodelle: keine Paarauswahl, keine Ausgabematrix, 19 aktive Ω-Zeilentypen statt 23 bzw. 22 Stellen.
- **Runde und Datum:** außerhalb der Stufen, 31.12.2026.
