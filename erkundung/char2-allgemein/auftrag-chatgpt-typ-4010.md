Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): der Profiltyp (v, g, d, e) = (4, 0, 1, 0) bei m = 13, 14, 15

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Nach deiner Schranke 2g ≤ d + e (`erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md`, Gegenlesung beauftragt) haben alle verbleibenden Profile bei m = 13 bis 15 g = 0. Derselbe Typ (v, g, d, e) = (4, 0, 1, 0) kommt bei jeder Breite vor: **13.3** (bei m = 13 das einzige verbleibende Profil), **14.3** und **15.3**. Dort ist dim SP₁ = 3m + 1: Modulo der linear erzeugten gibt es höchstens eine formale Grad-zwei-Relation auf J, und der unnormierte Frobenius-Restoperator hat generischen Rang eins. Dein Versuch an 13.3 (`erkundung/moonshots/3213-fanokern/chatgpt-3213-profil-13-3-13-7.md`) fand diesen Rang-eins-Rest, aber keinen Ausschluss; offen blieb vor allem der Fall dim B = 25.

## Ziel

Den Typ (4, 0, 1, 0) **einheitlich für m = 13, 14, 15** ausschließen, mit der scharfen Gleichheitslage dim SP₁ = 3m + 1 als Hebel: die eine zusätzliche Grad-zwei-Relation zusammen mit den beiden Fehlerkanälen im gemeinsamen rohen Quotienten. Gelingt es nur für eine Breite, liefere diese.

**Abbruchregel:** höchstens zwei Stunden. Nicht an anderen Profiltypen arbeiten. Gelingt der Ausschluss nicht, nenne den kleinsten Datensatz, der übrig bleibt.

## Lieferung

Ein Bericht `chatgpt-typ-4010.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit Ausgabe als ZIP, mit `run.sh`. Keine Statuswörter außer „vermutet“.
