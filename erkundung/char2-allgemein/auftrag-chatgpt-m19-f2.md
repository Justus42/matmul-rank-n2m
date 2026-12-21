Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binäres ⟨3,2,19⟩, die zwei Profile der Länge 93

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Dein Bericht `erkundung/char2-allgemein/chatgpt-m18-f2-fortsetzung.md` (mit Prüfer unter `chatgpt-m18-f2-fortsetzung/`) ist abgelegt; der Begleitchat hat `pruefer.py` nachgelaufen, die Ausgabe ist gleich. Nicht gegengelesen sind dabei §1 (der 89er bei m = 18), §2 (die Randklassen) und §3 (die Steigung 327/67 mit dem zusätzlichen Prosa-Eingang). Die Gegenlesung kommt gebündelt, wenn dieser Auftrag zurück ist.

Bei m = 19 und Länge 93 (k = 2) bleiben nach deinen Filtern genau zwei Tupel (g, d, e, h*, n):
- **(0, 0, 0, 3, 6):** straff, d = 0, HP₂ = S mit Dimension 36.
- **(0, 1, 0, 0, 7):** d = 1, dim S = 36 < 42 = 6n; sechs Dimensionen müssen aus Fehlerkanälen kommen. §3 schließt hier nichts aus (erst k ≥ 9).

Binäre Obergrenze bei m = 19: 94 (B-043, `upper_floor16`). Fallen beide Tupel, ist R_{F₂}(⟨3,2,19⟩) = 94.

## Frage

Fällt die Länge 93 bei m = 19 über F₂? Reihenfolge nach deiner eigenen Empfehlung:
1. Das straffe Tupel (0, 0, 0, 3, 6): Lies die Gleichheitslage HP₂ = S. Was erzwingt sie an J, H und den Stellen, und widerspricht das Lemma F, dem Kubik-Lemma oder der Brent-Decodierung?
2. Nur wenn Schritt 1 gelingt: das Tupel (0, 1, 0, 0, 7). Woher können die sechs fehlenden Dimensionen kommen, und reichen die vorhandenen Budgets der Fehlerkanäle dafür?

Benutze für m = 19 nur Eingänge, die du in §1 schon benutzt hast, plus solche, die du neu und ausdrücklich nennst. Stützt sich ein Schritt auf §3 oder dessen Prosa-Eingang, sag es an der Stelle.

**Abbruchregel:** in Schritt 1 ein Ansatz. Gelingt dort kein Ausschluss, beschreibe genau, welche Aussage fehlt, und höre auf. Keine Suche nach Zerlegungen, keine Randfamilie m = 8k + 3 über m = 19 hinaus.

## Lieferung

Ein Bericht `chatgpt-m19-f2.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Programme, falls du rechnest, mit Ausgabe als ZIP. Keine Statuswörter außer „vermutet“.
