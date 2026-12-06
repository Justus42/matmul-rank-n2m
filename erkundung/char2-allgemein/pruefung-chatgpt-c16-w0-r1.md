Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum letzten Zweig von C16 (w = 0, R = 1, Charakteristik 2)

Gegenstand: `chatgpt-c16-w0-r1.md` (ChatGPT, Auftrag `auftrag-chatgpt-c16-w0-r1.md`). Vom Begleitchat abgelegt.

**übernommen (Quelle)** — Der Zweig fällt laut ChatGPT elementar. Es braucht kein Normalformlemma, keinen ggT und keinen algebraischen Abschluss. Der Weg hat vier Schritte:
1. Der Syzygienraum von W hat Dimension 2. Das Büschel M_t = t₁A + t₂B hat Rang ≥ 2, und es gilt im A + im B = W.
2. Ein identisch singuläres Büschel hat eine gemeinsame Kerngerade, sonst entstünde ein Vektor 0 ≠ h ∈ I.
3. Daraus folgt eine Ebene P, auf der jedes M_t injektiv ist und deren zwei Bildebenen W_p, W_q verschieden sind.
4. Zwei Komponentenbilder der Tripel (A12) haben je Dimension 3 und schneiden sich in höchstens einer Dimension. Sie liegen in E mit dim E = 4. Widerspruch: 5 ≤ 4.

Dazu liefert ChatGPT einen Lean-Fahrplan mit 13 Sätzen.

**hergeleitet (Prosa)** — Nachrechnung durch den Chat:
- **Skript:** Das GF(2)-Skript im Anhang lief hier mit zeichengleicher Ausgabe: vier Beispiele, 4096 Zufallspaare.
- **Von Hand nachgerechnet:**
  - die Determinantenzerlegung (7) und daraus v = λu;
  - die umgeschriebenen Syzygien (8);
  - γh = u für den Vektor (9) und die beiden Kürzungen (10) mit K35a auf J, also 0 ≠ h ∈ I;
  - die Koeffizientenrechnung (21): D₀(t), D₁(t) liegen beide in W_p ∩ W_q, und wegen der Injektivität auf P folgt t = 0;
  - die Frobenius-Rücktransformation (19) in Charakteristik 2.

  Ich habe keinen Fehler gefunden.

**offen** — Eine unabhängige Gegenlesung liegt nicht vor. Weil der Weg kurz ist und direkt in Lean umgesetzt werden soll, übernimmt der Lean-Bau diese Kontrolle: Ein falscher Schritt würde dort nicht kompilieren. Danach braucht es nur den Abgleich der Aussagen des Hauptsatzes.
