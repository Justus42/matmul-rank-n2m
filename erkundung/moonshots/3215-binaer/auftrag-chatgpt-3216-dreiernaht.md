Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): die lineare Dreiernaht im Spann der binären 79er

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Dein Bericht `erkundung/moonshots/3215-binaer/chatgpt-3216-79er-naehte.md` (Prüfer unter `naht-pruefer/`, vom Begleitchat nachgelaufen): Für die fünf binären 79er von ⟨3,2,16⟩ (Eingaben `pruefer/s0.json`, `s2`–`s5.json`) ist mit d_P(S) = dim(P ∩ (V ⊗ S)) der Schnitt auf E/S eine Zerlegung mit 79 − d_P(S) Produkten. Einzelnähte erreichen höchstens 4, Koordinatendreiernähte höchstens 14. Allgemeine lineare Dreiernähte hast du nur im markierten Teilbereich aufgezählt (ein bestes Koordinatenpaar plus eine Richtung; größter Wert 14).

Warum es zählt: Eine Dreiernaht mit d_P(S) = 15 gäbe einen binären 64er für ⟨3,2,13⟩. Über größeren Körpern ist der Rang 64, binär sind 65 bekannt. Dein Bericht `../3213-fanokern/chatgpt-3213-69-gegen-65.md` hat auf anderem Weg keinen 64er gefunden.

## Frage

Gibt es in einem der fünf Spannräume P einen dreidimensionalen Teilraum S ≤ E mit d_P(S) ≥ 15? Ziel ist entweder ein solches S (dann der 64er mit vollständigem Brent-Test) oder ein exakter Ausschluss für alle dreidimensionalen S in allen fünf Eingaben.

Hinweise, keine Vorgaben: Es gibt 2¹⁶-weise viele Richtungen, die dreidimensionalen Teilräume von F₂¹⁶ sind zu viele für rohes Aufzählen, aber d_P ist monoton. Ein Teilraum mit d_P(S) ≥ 15 enthält Ebenen mit hohem d_P; eine Schranke der Art d_P(S) ≤ d_P(Ebene) + (Zuwachs einer Richtung) kann die Suche auf wenige Ebenen einschränken. Nutze die Symmetrien der Eingaben, wo sie exakt sind.

Abbruchregel: höchstens zwei Ansätze. Gelingt weder ein Fund noch ein vollständiger Ausschluss, gib an, welcher Teil des Raums der Dreiernähte erledigt ist, und höre auf.

## Lieferung

Ein Bericht `chatgpt-3216-dreiernaht.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Jede Zerlegung mit vollständigem Brent-Test. Bei einem Ausschluss: Programme, die ihn vollständig und exakt prüfen (ohne Zufallsfilter oder mit nachgeprüften Resten). Keine Statuswörter außer „vermutet“.
