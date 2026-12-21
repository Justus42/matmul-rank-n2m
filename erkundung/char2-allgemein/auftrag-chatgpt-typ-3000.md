Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): der straffe Profiltyp (v, g, d, e) = (3, 0, 0, 0) bei m = 14 und 15

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP. Ersetzt `auftrag-chatgpt-typ-4010.md`, weil Fable bereits an m = 13 (13.3) arbeitet.

## Lage

Nach deiner Schranke 2g ≤ d + e (`erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md`, Gegenlesung beauftragt) bleiben bei m = 14 und 15 je fünf Profiltypen mit g = 0. Beim straffen Typ (3, 0, 0, 0), also **14.1** und **15.1**, ist die Schranke scharf: dim SP₁ = 3m, die Frobenius-Quadrate spannen ganz SP₁, und alle formalen Grad-zwei-Relationen auf J sind von den linearen erzeugt. Bei m = 10 bis 12 fiel der entsprechende A-Typ über Fables straffen Weg (`erkundung/a10-a12/fable-beweisarchitektur.md`, Relationen unter den Rang-zwei-Stellen, jetzt in Lean für m = 10); bei m = 13 fiel 13.1 schon am Filter K39. Nach deinem m15-Bericht §4 erschöpft der Abstieg bis A₁₃ (`opus-moonshot-a13-f2.md`) A₁₅ nicht.

## Ziel

Den Typ (3, 0, 0, 0) bei m = 14 und 15 ausschließen. Prüfe zuerst, ob die Gleichheit dim SP₁ = 3m zusammen mit der straffen Ω-Struktur (|Ω| = m + 1 im straffen Fall, Rahmenbrücke) und Fables Relationsargument direkt greift. Gelingt es nur für eine Breite, liefere diese.

**Abbruchregel:** höchstens zwei Stunden. Nicht an anderen Profiltypen und nicht an m = 13 arbeiten. Gelingt der Ausschluss nicht, nenne den kleinsten Datensatz, der übrig bleibt.

## Lieferung

Ein Bericht `chatgpt-typ-3000.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit Ausgabe als ZIP, mit `run.sh`. Keine Statuswörter außer „vermutet“.
