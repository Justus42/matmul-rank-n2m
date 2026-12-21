Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binäre Untergrenze 39m ≤ 8·R(⟨3,2,m⟩)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Dein Bericht `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md` (Kubik-Lemma 3s − w ≤ u_S ≤ g + 2d für binäre linke Faktoren) ist von Fable gegengelesen: `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md`, keine Lücke. Fable vermutet in §7, Punkt 1: Aus der schwachen Form 2s ≤ g + 2d und DIM2 folgt 3m ≤ 8x, also 8·R_{F₂}(⟨3,2,m⟩) ≥ 39m für alle m. Nachgerechnet ist nur die Arithmetik bis m = 60 (`fable-gegenlesung-m17-abschluss/profil_kubik.py`).

Warum es zählt: Das wäre eine binäre Steigung 39/8 = 4,875, über der Steigung 165/34 über jedem Körper (B-043) und ab m = 22 schärfer als B-040.

## Frage

Schreibe den Beweis von 39m ≤ 8·R_{F₂}(⟨3,2,m⟩) für alle m vollständig auf, als Prosa mit allen Schritten. Insbesondere:
- die genaue Form von DIM1/DIM2 und der Profilgrößen (x, s, w, g, d, e, h*), mit Quelle;
- der allgemeine Schluss von 2s ≤ g + 2d und DIM2 auf 3m ≤ 8x, ohne Fallprüfung bis m = 60;
- was im Fall s = 0 passiert (dort sagt das Lemma nichts), und warum der Schluss dann trotzdem gilt oder wo er eine weitere Zutat braucht;
- jeder benutzte Eingang mit Pfad, gekennzeichnet als übernommen.

Gilt die Aussage nicht allgemein, nenne das kleinste Gegenbeispiel im Profilraum und höre dort auf.

Abbruchregel: ein Ansatz. Keine Verfahrenssuche.

## Lieferung

Ein Bericht `chatgpt-steigung-39-8.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Ein Programm, das die Profilarithmetik unabhängig von Fables Programm prüft. Keine Statuswörter außer „vermutet“.
