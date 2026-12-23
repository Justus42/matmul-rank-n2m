Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binäre Beweisarchitektur mit den drei gemeinsamen Werkzeugen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Du hast vorgeschlagen, die F₂-Beweise vor jeder weiteren Lean-Formalisierung auf drei gemeinsame Bausteine umzubauen:
1. den Frobenius-Relationspreis mit Syzygienfreiheit (`chatgpt-f2-kopplungspreis-44-9.md`, gegengelesen #1977);
2. den gemeinsamen binären Abstieg (13.5 §2, gegengelesen in `moonshots/3213-fanokern/opus-gegenlesung-binaerer-abstieg.md`);
3. Bildräume statt Faktorlisten (`chatgpt-m19-f2-kopplungspreis-abschluss.md` §3, nicht gegengelesen).

Die heutigen Beweise stehen in `erkundung/lage-n2m.md` §3 mit ihren Fundstellen:
- m = 10 ist in Lean;
- 11, 12 und 13 sind Prosa mit Programmen;
- 14 ist offen, mit dem Rest 14.3 (θ ≥ 1), R1a–c und R2 von 14.7, sowie 14.8;
- 19 hast du heute vorgelegt.

Parallel laufen in Lean der Kopplungspreis und der E₁₁-Rest. Justus will die F₂-Ergebnisse möglichst in einem Lean-Eintrag einreichen.

## Ziel

Ein Ziel: eine **Karte der kürzesten Beweiswege** für R_F₂(⟨3,2,m⟩) = 5m bei m = 10 bis 15 sowie 94 bei m = 19, gebaut nur aus den drei Werkzeugen. Gesucht ist je m:
- welche Profile (k, g, d, e, h*, n) nach (K), (K+) und dem Null-Defekt-Satz überhaupt bleiben;
- welche davon der Abstieg oder ein Bildraumtest schließt, als bestehender oder als neu zu schreibender Test;
- welche Reste nur der alte Weg schließt, etwa E₁₁ oder die C₁₂-Kette;
- welche der alten Fallunterscheidungen damit überflüssig werden.

Am Ende eine kurze Liste gemeinsamer Lemmata, nach Lean-Aufwand geordnet. Neue Beweise führst du nur aus, wo sie kurz sind. Sonst benennst du sie als Lücke.

**Abbruchregel:** Liefere nach drei Durchgängen über die Breiten ab, auch wenn einzelne m offen bleiben. Kein Angriff auf eine Steigung über 44/9, den macht Fable.

## Lieferung

- Einen Bericht `chatgpt-f2-architektur.md` als Datei, mit Tafel je m am Anfang (Restprofile, Werkzeug, alter oder neuer Weg, Belegart). Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
