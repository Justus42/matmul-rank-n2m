Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): den H-Quadrikpreis verallgemeinern, um β zu senken

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Fable hat über F₂ die Steigung 44/9 knapp überschritten: 181·R ≥ 885·m (`erkundung/moonshots/claude/fable-randtyp-steigung.md`, #1992, nicht gegengelesen; die Gegenlesung an Opus ist vergeben). Der Kern ist dort Satz 1, dim K₂(H) ≤ β(g + d) mit β = 24.

Nach Fables §8 gilt an der Ecke g = e = 0, q = d, ρ_H = 2d die Schranke m/k ≥ 9 + 1/(β − 4). β = 6 ist die Grenze dieser Art Argument und gäbe 93/19 ≈ 4,8947. Die Vielfachen der linearen Relationen liefern immer schon 3ρ_H.

Fables Hebel 3 knüpft an dein Werkzeug an: Dein H-Quadrikpreis (G3) in `erkundung/char2-allgemein/chatgpt-f2-architektur.md` §1.2 zeigt für k = 1, g = 0, d + e ≤ 2, dass ρ_H ≤ 1 ist und dass der quadratische Kern bei ρ_H = 1 genau ℛ·P₁ ist. Opus hat das gegengelesen: trägt (#1994).

## Ziel

Ein Ziel: eine allgemeine Schranke der Form

  dim K₂(H) ≤ 3ρ_H + c·(g + d + q − ρ_H)

für jedes k, mit möglichst kleinem c, herleiten. Daraus folgt eine verbesserte Steigung über F₂. Ziel ist β nahe 6. Jede belegte Senkung von β unter 24 ist schon ein Ergebnis.
- Rechne die resultierende Steigung mit der Arithmetik aus Fables `schranke.py` aus.
- Gelingt nur ein Teil, etwa nur für q = 0 oder nur bei d = 1, liefere diesen Teil mit genauem Geltungsbereich.

**Abbruchregel:** Wenn nach drei Ansätzen keine Senkung von β steht, brich ab. Benenne dann genau, an welchem Glied es hängt.

## Lieferung

- Einen Bericht `chatgpt-quadrikpreis-allgemein.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
