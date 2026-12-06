Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Antigravitys Gegenlesung des linearen Schnitts (N1) und der Steigung 1647/340

Gegenstand: `antigravity-gegenlesung-ecke.md` (Antigravity, Gemini 4 Neon, Reasoning hoch, PR #582). Gelesen wird `chatgpt-ecke-deltaA-vier.md` §4 und §5.

**übernommen (Quelle)** — Antigravity urteilt bei allen fünf Kontrollpunkten **trägt**. Das gilt ohne Annahme an die Charakteristik.

- **K2, Paarraum 𝒟_S und gemischte Koszul-Identität:** mit allen Vorzeichen nachgerechnet.
- **Hebekosten (13):** tragen.
- **Lift und Rangkosten:** (N0) und (N1) tragen.
- **Viererschicht und Zertifikat (23):** tragen.

Zu den drei Eingängen, die die vorige Lesenotiz offengelassen hatte:

1. **S-Wertigkeit der ersten Fehler:** Sie folgt aus der Ableitungsidentität im bewegten Rahmen. Antigravity hat sie zusätzlich an konkreten bewegten Zerlegungen über GF(2⁸) und GF(101) geprüft, auch mit g > 0.
2. **Zweite Richtung:** Die zweite Richtung muss nicht gut sein, linear unabhängig genügt. In (13) wird der Y-Rang nur auf dem festen Raum H gebraucht. Dort liegt jede Richtung unter dem Rang der guten Richtung.
3. **a″_S ≥ R:** trägt, siehe (7).

Zwei Beobachtungen ohne Einfluss auf die Gültigkeit:
- (15) braucht die globale S-Wertigkeit von m(h_f) nicht einmal.
- Es gilt sogar D_S = u + d_Ω + q.

**hergeleitet (Prosa)** — Nachlauf durch den Chat. Antigravitys beide Skripte liefen hier zeichengleich:
- die Gegenprüfung mit dem Zertifikat (23);
- die Prüfung an bewegten Brent-Zerlegungen.

Mit der eigenen Handlesung der Schritte (10) bis (19) in `pruefung-chatgpt-ecke-deltaA-vier.md` ist (N1) jetzt zweifach gegengelesen, von Claude und von Gemini.

**offen** — Hinweis für den Lean-Bau: `GoodDirection` verlangt in Lean nur Dominanz gegenüber den Koordinatenrichtungen. Für (13) genügt das, wenn die zweite Richtung eine Koordinatenrichtung ist, die von der guten Richtung l unabhängig ist. Dann liefert die dritte Bedingung von `GoodDirection` direkt rk(u_{dir i}|_Y auf H) ≤ rk(u_l|_Y auf H) ≤ ν. Ein Koordinatenwechsel ist nicht nötig.
