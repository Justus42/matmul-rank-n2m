Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binäre exakte Ränge für m = 12 bis 15 mit dem Kubik-Lemma

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme und Ausgaben als ZIP.

## Lage

Das Kubik-Lemma 3s − w ≤ u_S ≤ g + 2d für binäre linke Faktoren (`erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`) ist gegengelesen: das Lemma von Fable (`fable-gegenlesung-m17-abschluss.md`), die Rahmen-Eingänge von Helium (`antigravity-gegenlesung-m17-eingaenge.md`), beide ohne Lücke. Daraus folgen R_{F₂}(⟨3,2,17⟩) = 84 und deine Steigung 39/8 (`chatgpt-steigung-39-8.md`).

Fable hat in §7 notiert, was nach DIM, Kubik-Lemma und 3n ≤ m (bei d = 0) an den kritischen Längen noch übrig bleibt: bei m = 12, 13, 14 noch 5, 7, 10 Profile, bei m = 15 und Länge 74 noch 17 von 305. **Achtung (Helium):** Fables scharfe Form `min(3s, 2s + 3)` ist bei s = 3, w = 1 um eins zu scharf; richtig ist dort 3s − w = 8. Benutze die schwache Form 2s ≤ g + 2d oder die berichtigte scharfe.

Bekannt über jedem Körper bzw. über F₂ (übernommen, `erkundung/stand.yml`): Untergrenzen aus B-040 (5R ≥ 24m + 7 für m ≥ 12), über Körpern mit mindestens drei Elementen R = 64, 69, 74 bei m = 13, 14, 15 (B-043); binäre Obergrenzen 60, 65, 70, 75 (Hopcroft–Kerr). Über F₂ ist m = 13 nach den Arbeiten unter `erkundung/a10-a12/` und `erkundung/moonshots/3213-fanokern/` nur teilweise ausgeschlossen (A₁₃).

## Frage

Welche binären exakten Ränge bei m = 12, 13, 14, 15 folgen jetzt am nächsten? Zwei Schritte:
1. Für jedes m die Profile, die an der kritischen Länge (59, 64, 69, 74) nach DIM, Kubik-Lemma (berichtigt) und 3n ≤ m übrig bleiben, mit Abgleich gegen die im Repo schon ausgeschlossenen Profile (A-Profile, B₁₀, B₁₁, C₁₁ usw.; nenne die Fundstellen). Ergebnis: je m eine Restliste.
2. Beim m mit dem kürzesten Rest: Versuche, den Rest auszuschließen, mit den vorhandenen Rahmenwerkzeugen. Gelingt es, ist das R_{F₂}(⟨3,2,m⟩) = 5m.

Abbruchregel: in Schritt 2 ein Ansatz. Gelingt kein Ausschluss, beschreibe den Rest genau und höre auf.

## Lieferung

Ein Bericht `chatgpt-f2-kubik-m12-15.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Ein Programm für die Restlisten. Keine Statuswörter außer „vermutet“.
