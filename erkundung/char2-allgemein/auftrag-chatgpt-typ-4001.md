Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): der Profiltyp (v, g, d, e) = (4, 0, 0, 1) bei m = 14 und 15

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Deine Schranke 2g ≤ d + e ist von Opus gegengelesen: trägt, keine Lücke (`erkundung/char2-allgemein/opus-gegenlesung-frobenius-koszul.md`). Mit `chatgpt-typ-3000.md` fällt 14.1; bei 15.1 bleibt dein Einrelationentyp. Fable arbeitet an 13.3, also am Typ (4, 0, 1, 0), mit Übertrag auf 14.3 und 15.3. Bei m = 14 bleiben damit außerdem 14.2, 14.7, 14.8, bei m = 15 außerdem 15.2, 15.9, 15.10.

Beim Typ (4, 0, 0, 1), also **14.2** und **15.2**, ist dim SP₁ = 3m + 1 wie bei (4, 0, 1, 0), aber der Überschuss kommt aus e statt aus d. Bei m = 13 fiel der entsprechende Typ 13.2 am Filter K39 (`chatgpt-f2-kubik-m12-15.md`).

## Ziel

Den Typ (4, 0, 0, 1) bei m = 14 und 15 ausschließen. Prüfe zuerst, ob der K39-Schluss von 13.2 sich mit deinen neuen Werkzeugen (Schnittstabilität, S1 aus Lemma S, Relationsdimension) auf m = 14 und 15 heben lässt. Gelingt es nur für eine Breite, liefere diese.

**Abbruchregel:** höchstens zwei Stunden. Nicht an anderen Profiltypen und nicht an m = 13 arbeiten. Gelingt der Ausschluss nicht, nenne den kleinsten Datensatz, der übrig bleibt.

## Lieferung

Ein Bericht `chatgpt-typ-4001.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit Ausgabe als ZIP, mit `run.sh`. Keine Statuswörter außer „vermutet“.
