Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Erzwingt eine Ersparnis von eins über F₂ m ≥ 16? Zweiter Anlauf mit den neuen Werkzeugen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` und `versuche/`.

## Frage

Ein Verfahren für ⟨3,2,m⟩ über F₂ habe die Länge 5m − 1. Folgt dann m ≥ 16?

Daraus folgt R₂(⟨3,2,m⟩) = 5m für alle m ≤ 15 in einem Satz. Er würde die Fallanalysen bei 12 bis 15 ersetzen, vor allem ihre Formalisierung in Lean. Nach `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` ist das der teuerste Teil des F₂-Eintrags.

## Was seit deinem ersten Anlauf dazugekommen ist

Dein erster Anlauf ist `erkundung/moonshots/claude/fable-sechzehner-satz.md`. Dort wurde der Satz nicht erreicht; Satz G gilt bis m = 13.

Inzwischen gibt es:
- **Straffe Seite für m ≤ 15, gegengelesen** (Opus-Berichte in `erkundung/moonshots/claude/`):
  - `opus-sechzehner-schlupf.md` (S1–S4: bei k = 1 und m ≤ 15 gilt g = 0, dann straff oder θ ≥ 1);
  - `opus-sechzehner-keimpaare.md` (Satz G bis 15);
  - `opus-sechzehner-defekt.md` und `erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md` (Defektprofile).
- **Klasse θ ≥ 1** (ebenfalls in `erkundung/moonshots/claude/`):
  - `opus-sechzehner-theta-karte.md` (T1–T3, Restprofile je m);
  - `opus-vh-ersparnis-eins.md`: (V-h) ist auf λ = 0 und τ = 0 sowie eine Defektbedingung zurückgeführt.
- **Neue Werkzeuge, die nicht an einem m hängen.** Alle in `erkundung/char2-allgemein/`, die Fundstellen stehen in `erkundung/stand.yml`.
  - Dots **Sätze A und B** (`chatgpt-14-3-acht.md`, gegengelesen in `opus-gegenlesung-dot-143.md`): Normalendirektheit der Farb-Punkt-Hüllen und ein Punktpreis. Sie sind in der Dimension a parametrisiert.
  - Dots **Ein-Normalen-Lemma** (`chatgpt-m15-k0-zwei.md` §2): Die Primitivität der Quadrik Q verbietet Bewegungen mit nur einer Normalengeraden.
  - Fables **Lemma P und Satz Z** (`fable-m15-q-merkmal.md`).
  - Die Kopplung über U_r mit gemeinsamem μ (`opus-14-8-kopplung.md`).
- **Fallweise Stände bei 13, 14 und 15** (Profile 13.3, 14.3, 14.8, 15.9, 15.10; siehe `stand.yml`). Sie zeigen, welche Hindernisse wiederkehren.

## Rahmen

Den Lösungsweg wählst du selbst.
- **Eingänge:** die R₂-Werte bei 10 bis 15 und die Fallanalysen dahinter nicht. Erlaubt sind B-040, B-043, A₉ (B-045), deine Identitäten, Lemma F, DIM, der Kopplungspreis 44/9, s = 0, ρ_H = 0 über F₂ und die oben genannten Werkzeuge. Hängt dein Schluss an einem nicht gegengelesenen Werkzeug, kennzeichne das.
- **Teilergebnisse zählen.** Etwa: die ganze Klasse θ ≥ 1 für m ≤ 15 auf einmal, oder ein Beweis von λ = 0 oder τ = 0.
- **Unwahrscheinliche Wege** sind ausdrücklich erwünscht. Schreib einen Weg erst ab, wenn er wirklich nicht trägt, und begründe es.
- **Lean:** Nenne am Ende kurz, welche Teile deines Arguments in Lean einfach wären und welche schwer.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/fable-sechzehner-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Rechnest du etwas, kommt ein gleichnamiger Ordner mit POSIX-`run.sh` dazu: Rückgabecode 0, auch mit PYTHONSAFEPATH, mit Gegenproben.
- Gescheiterte Wege legst du in `versuche/` ab.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `fable-sechzehner-eins` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
