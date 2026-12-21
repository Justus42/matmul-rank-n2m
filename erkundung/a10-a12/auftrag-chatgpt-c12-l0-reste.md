Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): C₁₂ über F₂, ein Rest mit ℓ₀ > 0

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Von den acht C₁₂-Resten (Tabelle in `erkundung/a10-a12/opus-moonshot-c12.md`) sind Nr. 3 (Astra, `codex-astra-c12-rest3.md`, gegengelesen von Helium) und nach deinem Bericht `chatgpt-c12-singulaere-projektion.md` auch Nr. 4 sowie Nr. 5 und 6 bis auf das annullierbare U zu. Dein Bericht ist abgelegt, `run.sh` nachgelaufen, Ausgaben gleich; die Gegenlesung läuft parallel bei Helium.

Offen sind die vier Reste mit ℓ₀ > 0: Nr. 1, 2 ((k_H, L) = (12, 23), u = 0 bzw. 1), Nr. 7 ((11, 20), u = 1) und Nr. 8 ((11, 21), u = 1, f ∉ HP₂). Nach deinem §4 ist dort dim K_uw = 3 (Nr. 7 außer im Rang-2-Fall von R), der binäre 9-Koordinaten-Teil greifbar, aber der Fehlerkanal des vierten H-Generators nicht eliminiert. Astras Test passt dort nicht, weil die Y-Pfade kein direktes Produkt dreier Farbräume sind.

## Frage

Lässt sich in **einem** dieser vier Reste der Fehlerkanal des vierten H-Generators eliminieren und der Rest ausschließen? Wähle den Rest, der dir am aussichtsreichsten scheint, und begründe die Wahl in zwei Sätzen.

Ein exakter endlicher Test wie bei Astra ist erlaubt, wenn du die Reduktion auf ihn sauber herleitest. Benutze nur Eingänge, die du ausdrücklich mit Fundstelle nennst.

**Abbruchregel:** ein Ansatz an einem Rest. Gelingt kein Ausschluss, beschreibe genau, welche Aussage fehlt, und höre auf. Nicht in Nr. 5 und 6 (annullierbares U) ausweichen.

## Lieferung

Ein Bericht `chatgpt-c12-l0-reste.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Programme mit Ausgabe als ZIP. Keine Statuswörter außer „vermutet“.
