Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-a9-uomega7-defektgerade.md`

**übernommen (Quelle)** — ChatGPT liest bei A₉ in Charakteristik 2 Astras Rangtest (A), (B) und den Inzidenzausschluss nach (§1, §2) und rechnet den nächsten Zweig u_Ω = 7 mit D = Fk an. Die neue Hilfsgröße ist ρ = dim⟨k, Tk, Nk⟩ ∈ {1, 2, 3}.
- Werkzeuge: die lokale Defektabrechnung (C13) mit der Tabelle in §3, die gemeinsame Vektorquadrik (C14), die Trägerschranke (C16) und für kollineares K die Kostenschranke (C19).
- In Prosa ausgeschlossen:
  - ρ = 1 mit genau einer defekten Geraden; im scharfen Kapazitätsfall b = 8, f = 4 braucht das zusätzlich die Operatorinformation (§5.1).
  - ρ = 1, wenn alle defekten Geraden Ausnahmegeraden sind.
  - ρ = 2 ohne reguläre defekte Gerade, insbesondere ohne gemeinsame Nullstelle von (C14).
  - ρ = 2 mit kollinearem K.
  - ρ = 3 mit kollinearem K.
- Offen bleiben nach der Quelle:
  - ρ = 1 mit t ≥ 2 und mindestens einer regulären defekten Geraden;
  - ρ = 2 mit nicht kollinearem K und gemeinsamer Nullstelle;
  - ρ = 3 mit nicht kollinearem K.
  Für den letzten Fall lässt die bloße lokale Zählung formal d_L = 0 zu (§6). Die Schranke u_Ω ≤ 6 wird nicht behauptet.
- Die Quelle hat nach eigener Angabe nur `openrouter/astra-a-familie.md` und `chatgpt-a-familie-9-11.md` gelesen, kein Skript ausgeführt und keine Gegenlesung der Antigravity-Datei gekannt.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet, nur die ganzzahligen Kapazitätsabschätzungen:
- §4.2, t = 2 ohne nichtdefekte Ausnahmegerade: Die Summen sind 10 + 13 = 23, 13 + 10 = 23 und 14 + 7 = 21, alle kleiner als 24. Außerhalb liegen 7, 6 bzw. 5 Dimensionen mit mindestens vier K-Punkten, also höchstens 3, 2 bzw. 1 Zweierblock.
- §5.2, t = 2: Die Summen sind 21, 21 und 19, alle kleiner als 24. Außerhalb liegen 5, 4 bzw. 3 Dimensionen mit mindestens drei K-Punkten, also höchstens 2, 1 bzw. 0 Zweierblöcke.
- §5.1, scharfer Fall: 17 + b + f = 29 erzwingt b = 8 und f = 4, weil f = 5 (Kapazität 27) und f ≤ 3 (Kapazität höchstens 28) ausfallen.
- §4.1, t = 2: Innerhalb ist die Kapazität d, außerhalb 2(17 − d), zusammen 34 − d ≤ 23 < 24.

**offen** — Nicht nachgerechnet:
- die lokale Abrechnung (C13) einschließlich der Tabelle in §3;
- die Nullstellenaussagen zu (C14);
- die Trägerschranke (C16) und (C17)–(C19);
- das Operatorargument in §5.1 (skalare Operatoren auf Zweierblöcken mit drei Eigenlinien, gleiche Paare (τ, η) auf K).

Diese Schritte tragen die Ausschlüsse; die Kapazitätsrechnungen allein tragen sie nicht. Auf Wunsch von Justus soll eine frische Claude-Code-Sitzung gegenlesen (Auftrag `auftrag-gegenlesung-b10-a9-claude.md`). Das ist zulässig, weil der Autor (ChatGPT) zu OpenAI gehört.
