Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): C₁₂ Nr. 7, das Modell IIa-3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

In C₁₂ über F₂ sind nach deinen Berichten Nr. 1 und Nr. 2 ausgeschlossen (Gegenlesung von Nr. 1 läuft). Für Nr. 7 Rang 3 gilt nach Opus (`opus-gegenlesung-c12-nr7-nr8.md`, `opus-c12-nr7-a1.md`, beide nicht gegengelesen): Die Lücke A1 schließt; III und IIb fallen; IIa-1 und IIa-2 fallen am Projektionstest. Offen ist ein neues Modell **IIa-3**: r₄ = Y₀ + Y₁ + Y₂, p = (E′, 0, 0), s = (0, Y₁, Y₂), mit r₄(P₀) = 1. Es besteht den κ-Test und die Projektionstests, die Opus ohne Lift formulieren konnte.

Außerdem meldet Opus (`opus-c12-nr7-a1.md` §4) einen Nebenbefund: Unter r₄ = E′ (IIb) gibt es drei Bahnen; bei einer ist rk(p|_{E′}) = 0, während `antigravity-c12-nr7-unterfaelle.md` §1.1 rk(p|_{E′}) = 2 annimmt.

## Ziel

IIa-3 ausschließen oder genau sagen, welche Daten einen Zeugen tragen. Prüfe dabei auch die dritte IIb-Bahn aus Opus' Nebenbefund. Wähle den Weg selbst; Opus nennt als naheliegend einen gemeinsamen Lift mit r₄(P₀) = 1 und nur notwendigen Filtern (κ-Test, Projektionstest (L, j₀) mit m = s). Deine Werkzeuge aus Nr. 1 und Nr. 2 (beide rohe Fehler, Gradfilter, Rangbudget) sind ausdrücklich erlaubt.

**Abbruchregel:** höchstens zwei Stunden. Nicht an anderen C₁₂-Resten arbeiten. Gelingt der Ausschluss nicht, nenne den kleinsten Datensatz, der übrig bleibt.

## Lieferung

Ein Bericht `chatgpt-c12-nr7-iia3.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit Ausgabe als ZIP, mit `run.sh`. Keine Statuswörter außer „vermutet“.
