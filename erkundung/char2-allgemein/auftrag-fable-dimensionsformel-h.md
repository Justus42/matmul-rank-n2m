Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): eine Dimensionsformel auf der H-Stufe

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `fable-dimensionsformel-h`.

## Lage

Für die unterste Stufe des bewegten Rahmens gibt es eine exakte Dimensionsformel aus den Brent-Gleichungen, dim S = r − 3m − g; aus ihr kommen DIM1 und DIM2 (`erkundung/char2-allgemein/chatgpt-steigung-39-8.md`, §1). Für die nächste Stufe, H und HP₁, gibt es so etwas bisher nicht. Opus hat in `erkundung/char2-allgemein/opus-kubik-fq.md` (§§3, 6, mit Programmen) genau das als Hängestelle benannt:

- In Lean liegt nur die Ungleichung dim HP₁ + 3s ≤ 3n + w (`finrank_HP1_le`, `lean/YangBounds/SlopeFifteen.lean`). Daraus folgt die schwache Brücke w ≥ s − 2v.
- Über F₃ sitzt das Moore-Lemma 3w − w′ ≤ u_S ≤ g + 2d − q_Y eine Stufe tiefer als über F₂. Mit w ≥ s − λv gibt λ = 2 die Steigung 3303/680, λ = 1 schon 345/71, λ = 0 genau 39/8 (`lp_steigung.py`).
- Eine Schranke mit λ = 0 hieße im Kern dim HP₁ ≥ n + 2v. Das gilt bisher nur bei g = d = 0. Über ψ gibt es eine Prosa-Schranke (N2, 277/57).
- Die obere Hälfte der Kette steht über `first_budget` (u_S + q_Y ≤ g + 2d, `lean/YangBounds/SlopeBrentImage.lean`) schon im Hauptbaum, ohne Annahme an die Charakteristik.

Zum Vergleich: über jedem Körper ist die Steigung 1626/335 (`slope_1626_moving`, `lean/YangBounds/Slope558.lean`); über F₂ 39/8 (`chatgpt-steigung-39-8.md`), dazu ungegengelesen 327/67 (`chatgpt-m18-f2-fortsetzung.md`, §3).

## Frage

Gibt es eine untere Schranke für dim HP₁ (gleichwertig eine obere für ρ_H) in den Profilgrößen, im Idealfall eine Identität der H-Stufe wie dim S = r − 3m − g, möglichst ohne Annahme an den Körper?

Wenn ja: Was folgt daraus
1. über jedem Körper, für die Steigung 1626/335 und ihre LP-Kette;
2. über F₃, mit Opus' Moore-Lemma (welches λ, welche Steigung, ein exakter ternärer Rang?);
3. über F₂, zusätzlich zum Kubik-Lemma?

Erwartbar bringt eine solche Identität neue Defektgrößen mit, wie g, d und e auf der J-Stufe. Dann ist die Frage, ob sie sich durch die alten beschränken lassen.

Freie Hand beim Weg. Gegenprobe: Prüfe jede neue Schranke an echten Verfahren des Repos (etwa unter `erkundung/katalog-export/bausteine/`, `verfahren/` oder Opus' Gegenprobe in `opus-kubik-fq/`) und sag, ob sie dort scharf oder leer ist.

**Abbruchregel:** Findest du keine Schranke, die λ < 2 gibt, beschreibe genau, woran es scheitert (welche Größe sich nicht beschränken lässt, mit einem Beispiel aus einem echten Verfahren, falls vorhanden), lege den Ansatz in `versuche/` ab und höre auf.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/fable-dimensionsformel-h.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit Ausgaben in `erkundung/char2-allgemein/fable-dimensionsformel-h/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
