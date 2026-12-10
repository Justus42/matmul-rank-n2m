Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-vn6.md`

ChatGPT zum Auftrag `auftrag-chatgpt-a9-vn6.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `ded16cb1e9acc9f6`), Lesestand `62f04de`. Gelesen ganz. Keine Rechnung.

## Ergebnis

**übernommen (Quelle)** — Abbruch nach Teilfrage 1: Der Fall D = ∅ schließt nicht, D ≠ ∅ ist nicht begonnen.
1. **VQ1:** eine geschlossene Formel für den inversen Transfer, A_{n_H}^{−1} w_L = Q_L(n_H)² ⊗ ν_L / G_L(n_H) mit G_L(n) = ∏ n(P_{Li}). Freie Skalare je H und L gibt es danach nicht mehr.
2. **VQ2:** Der Quartikkern hat Koordinaten proportional zu 1/D_L(n_H). Die gemeinsame Kerngerade ist gleichwertig zu c_L D_L(n_H) = t_H G_L(n_H) für alle L und H. Daraus folgt ein geometrischer Vorfilter: Die Markierungstripel lassen sich als kubische Interpolation gewinnen, statt sie zu suchen.
3. **VQ3:** ein explizites notwendiges System für Claude Code in zwei Ebenen. Zuerst der geometrische Vorfilter, dann Blöcke, gemeinsame Defektpfade, Operatoren, Paarraum und RE1.
4. **Fehlender Satz:** VQ2 lässt keine Fortsetzung mit j_* ∈ D⁺, ker B = Fk und dem Paarraum zu. Ebenso würde ein erzwungener Doppelschnitt oder eine kleine K₂-Auswertung genügen.

## Einordnung

**hergeleitet (Prosa)** —
- Ein Fortschritt in der Form, kein Ausschluss. VQ1 und VQ2 machen aus vier freien Kernen eine einzige Identität mit festen Skalaren. Damit wird D = ∅ zu einem endlichen System.
- VQ1 und VQ2 lassen sich auf Zufallsdaten nachrechnen; das sollte vor jeder Suche geschehen.
- Vorsicht bei Rechnungen über kleinen Körpern: Ein leerer Vorfilter über GF(2^k) schließt nichts aus, und eine Lösung des Vorfilters ist noch kein Gegenmodell. Eine Rechnung kann hier nur Hinweise oder Gegenbeispiele zu Teilschritten liefern. Gröbner auf dem vollen System ist nach `claudecode-a9-groebner.md` voraussichtlich zu groß.
- Die Frage ist, ob D = ∅ überhaupt erreichbar ist oder ob schon die Geometrie (VQ2 mit kubischer Unisolvenz) es verbietet. ChatGPT findet dafür kein Argument. Der nächste Schritt ist darum Gegenlesung von VQ1 und VQ2 mit Nachrechnung und eine Schätzung, ob der Vorfilter rechenbar ist.

**offen** — VN6 (D = ∅ und D ≠ ∅); Gegenlesung von VQ1–VQ3 durch Opus (Auftrag `auftrag-opus-gegenlesung-a9-vn6.md`).
