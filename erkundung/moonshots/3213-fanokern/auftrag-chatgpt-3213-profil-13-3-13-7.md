Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binärer Dreizehner, ein Profil mit Moduldefekt eins

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Bei m = 13 über F₂ (Länge 64) bleiben nach den Restlisten (`erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`) und dem Ausschluss von 13.5 (`chatgpt-3213-modulprofil-13-5-ausschluss.md`, gegengelesen von Opus in `opus-gegenlesung-binaerer-abstieg.md`) nur die Profile **13.3** mit (ℓ, h, k) = (12, 9, 40) und **13.7** mit (11, 8, 41), beide mit Moduldefekt eins (`chatgpt-3213-modulprofil-13-5.md`, Abgleich mit 28/36). Opus' Gegenlesung zeigt: Der binäre Abstieg aus 13.5 erreicht sie in dieser Form nicht, weil dort HP₂ ≠ S. Deine lokalen Werkzeuge am Fano-Zweig 28/36 (Doppelraum, Defektpreis, Überlappung) haben die Ausgabeprofile von 137 auf 111 gebracht, danach keinen weiteren Ausschluss.

Bei m = 12 hast du mit dem Gradfilter aus beiden rohen Fehlern, dem erweiterten Moment, dem Rangbudget der binären H-Kanäle und der Relation zwischen den Normalenspalten alle C₁₂-Reste geschlossen (gegengelesen von Opus und Fable).

## Ziel

**Eines** der beiden Profile 13.3 oder 13.7 ganz ausschließen; welches, wählst du. Prüfe zuerst, ob die Werkzeuge aus C₁₂ den Moduldefekt eins direkt treffen. Weitere lokale Werkzeuge ohne Profilausschluss sind nicht das Ziel.

**Abbruchregel:** höchstens zwei Stunden, ein Profil. Gelingt der Ausschluss nicht, nenne den kleinsten Datensatz, der übrig bleibt, und woran es hängt.

## Lieferung

Ein Bericht `chatgpt-3213-profil-13-3-13-7.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit Ausgabe als ZIP, mit `run.sh`. Keine Statuswörter außer „vermutet“.
