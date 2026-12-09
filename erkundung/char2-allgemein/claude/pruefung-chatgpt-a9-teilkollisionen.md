Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-teilkollisionen.md`

ChatGPT zum Auftrag `auftrag-chatgpt-a9-teilkollisionen.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `0b0d973eebd8882e`), Lesestand `925380a`. Gelesen ganz. Keine Rechnung; die Formel TC1 von Hand nachgezählt (AB liefert {v,w}, A-Slots p_i ∈ {u,v}, B-Slots q_j ∈ {u,w}): stimmt.

## Ergebnis

**übernommen (Quelle)** —
1. **TC1:** m(u) = 5 − a − b, m(v) = 1 + a + c, m(w) = 1 + b + f für K₂, K₃ (2+1+0) und K₄−e mit Blatt an A; u, v, w zusammen mindestens sieben Vorkommen, also nie kein häufiger Wert. Grob je 14, 14, 12 Häufigkeitssignaturen (Abbruchregel, keine Feinklassifikation).
2. **TC2/TC3, Zeilenraumfilter an vier Zentren:** Bei K₄−e mit Blatt an A nur die Einer-Signaturen 5, 6; bei K₄−e mit Blatt an C erzwingt jede verbleibende Verteilung das Dreieck ABC mit Außenpaaren {v,w}, {u,w}, {u,v} und **genau zwei** häufige Werte (Signaturen (3,4), (3,5), (4,4), (4,5)).
3. **TC4, Einmarkierungsfilter:** Bei nur einem häufigen Wert β hat E genau eine eigene Markierung, und m(β) ≥ 4 (Signatur 3 fällt); bei m(β) = 4 sitzen beide Ausnahmen am selben eigenen Zweierblock und dürfen kein Zentrum teilen (scheitert bei β = u in K₂ und K₃).
4. Restliste je Form; TC2 bis TC4 brauchen Gegenlesung.

## Einordnung

**hergeleitet (Prosa)** —
- K₄−e mit Blatt an C ist die sauberste Form: vier grobe Typen, alle mit zwei eigenen E-Parametern, also direkt im Anschlussbereich des Kontraktionswegs (Anschlussklasse 4 aus `chatgpt-gegenlesung-a9-tk5-strich.md` §2).
- Die übrigen drei Formen verzweigen grob in je 12 bis 14 Signaturen, fein deutlich mehr. Der Baum wächst; jede neue Stufe bringt eigene Lemmata (TC2 bis TC4), die gegengelesen werden müssen.

**offen** — Gegenlesung TC2 bis TC4; Ausführung des Kontraktionswegs in K₄−e mit Blatt an C; Einmarkierungsfälle 4, 5, 6; Zwei-Parameter-Signaturen in K₂, K₃, K₄−e (Blatt an A); K₃ mit drei Blättern; (6,4,0).
