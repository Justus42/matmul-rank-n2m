Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): der Restfall von A₁₃ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als **eine .md-Datei** (Bericht), Programme als Anhang oder im Bericht.

## Lage

Opus hat Astras Abstieg auf m = 13 verlängert (`erkundung/a10-a12/opus-moonshot-a13-f2.md`, Grundlage `erkundung/a10-a12/codex-astra-a11-a12-f2.md` §§3–5). A₁₃ über F₂ fällt damit bis auf **einen Restfall** (Opus §1.6, §1.7, §5 Punkt 1):

- (m, k) = (13, 14), Farbränge r = (10, 7, 8), Überschuss e = (1, 0, 0) in der Zehnerfarbe c₀, Relationskern b = 1, l = 0.
- Bekannt (Opus §1.6): w = (8, 7, 8); in c₀ ist der Raum K der Relationen der Endpunkttensoren zweidimensional. Die eine Relation trifft c₀ an genau drei Punkten, jeweils mit eindimensionalem lokalem Kern. In der Farbe mit r = w = 7 gilt k = 3w − r mit Gleichheit: Die Stellen jeder Gruppe (P, c) bilden eine Basis von (A/P) ⊗ D_P. S ≤ 16.
- Der auf b = 1 übertragene Rahmentest schließt nichts aus (`versuche/V-A13-b1-rahmentest.md`, 208 Treffer).

Mögliche Werkzeuge (vermutet, nicht verpflichtend):
- die Gestalt von K in c₀, Astra §3 („Defekt 2 ⇒ e_c ≤ 1“);
- die Isomorphie in der Siebenerfarbe;
- Fables Hilfssätze in `erkundung/a10-a12/fable-beweisarchitektur.md` §§4–5 (Lemma H, Lemma P, die Bedingungen (G), (L), (S)). Satz 2 dort setzt e_c = 0 voraus; ob eine Abwandlung bei e = (1, 0, 0) trägt, ist offen.

Warum es zählt: Fällt der Restfall, fallen A₁₃ über F₂ und beide gesättigten Profile k = 39 des binären ⟨3,2,13⟩ (Opus §4).

## Frage

Gibt es Daten bei (13, 14) mit r = (10, 7, 8), e = (1, 0, 0), b = 1? Schließe den Fall aus oder beschreibe die kleinste verbleibende Konfiguration genau.

**Abbruchregel:** höchstens zwei Ansätze. Gibt keiner einen Widerspruch, schreibe auf, was jeder erzwingt und wo er hängt, und höre auf.

## Lieferung

Ein Bericht `chatgpt-a13-restfall.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen mit Programm und Ausgabe, so dass man sie nachlaufen lassen kann. Keine Statuswörter außer „vermutet“.
