Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): das Kubik-Lemma über F_q

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-kubik-fq`.

## Lage

Über F₂ gilt für binäre linke Faktoren das Kubik-Lemma 3s − w ≤ u_S ≤ g + 2d (`erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`, gegengelesen in `fable-gegenlesung-m17-abschluss.md` und, für die Rahmen-Eingänge, in `antigravity-gegenlesung-m17-eingaenge.md`). Mit DIM2 gibt es 8·R_{F₂}(⟨3,2,m⟩) ≥ 39m (`chatgpt-steigung-39-8.md`, zwei Zeilen).

Fable vermutet in §6 und §7, Punkt 3: Über F_q verschwinden die Formen X_i^q X_j − X_i X_j^q vom Grad q + 1 auf den Rang-eins-Stellen und geben auf Ω die Normalen mal (τ^q − τ). Für q = 3 sind das Quartiken; eine Stufe tiefer (I statt W) gäbe 3w − w′ ≤ u_S ≤ g + 2d mit w′ der Dimension des nächsten Innenraums.

Zum Vergleich (übernommen, `erkundung/stufe18/s18-02-literaturwache.md`): Ivanov (PALOMAR-2026-12-19-000146) beweist über endlichen Körpern mit Q Elementen R(⟨p,2,m⟩)/m ≥ p + p^(1/Q), für p = 3 also 4,73 bei Q = 2 und 4,44 bei Q = 3. Über jedem Körper ist die Steigung 165/34 ≈ 4,853 (B-043).

## Frage

Was liefert das Gegenstück des Kubik-Lemmas über F_q, insbesondere über F₃?
1. Gilt die Identität für die Formen vom Grad q + 1 (Moore-Determinante) mit gemeinsamem Stellenfaktor wie bei q = 2, und welche Einbettung (I P₄ ⊂ S bei q = 3, allgemein die Tiefe q − 1) folgt aus den Definitionen von J, H, W, I?
2. Welche Ungleichung zwischen den Profilgrößen ergibt das, und gibt es eine Dimensionsidentität für w (oder den nächsten Innenraum), die sie mit DIM1/DIM2 verbindet? Wenn nicht: welche zusätzliche Identität bräuchte man, und gibt es sie in den Lean-Dateien unter `erkundung/steigung-bauplan/` oder `lean/YangBounds/`?
3. Folgt daraus eine Steigung über F₃ über 165/34, oder ein ternärer exakter Rang, den es über jedem Körper nicht gibt? Wenn nicht, beschreibe genau, woran es hängt.

Freie Hand beim Weg. Gegenprobe wie bei Fable: Prüfe die Ungleichung an echten ternären Verfahren des Repos (etwa unter `erkundung/katalog-export/bausteine/` oder `verfahren/`), soweit vorhanden, und sag, ob sie dort leer ist.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/opus-kubik-fq.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit Ausgaben in `erkundung/char2-allgemein/opus-kubik-fq/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
