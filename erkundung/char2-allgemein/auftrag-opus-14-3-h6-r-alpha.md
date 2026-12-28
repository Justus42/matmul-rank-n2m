Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6, u = 0 – der Fall (12, 1, 12) über r_α, dazu die Reparatur von stage_bc13.py

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-r-alpha`. Lies `CLAUDE.md` und `versuche/` (besonders `V-OH6SL-h6-slot.md`).

## Lage

- Dein Bericht `opus-14-3-h6-slot.md`: Bei j = 10 fällt jede Slotkonfiguration. Bei r = 0 ist nur noch (12, 1, 12) offen. Insgesamt bleiben 102 Zeilen. Deine Hängestelle: Es fehlt ein Werkzeug, das A⊗X_in mitnimmt.
- Antigravitys Gegenlesung `antigravity-gegenlesung-h6-opus.md` (#2183) bestätigt deinen u = 0-Strang, teils mit Präzisierungen. Sie schlägt in Teil 2 Punkt 3 (vermutet) vor, für Fall I mit slackS = 0 die exakte Kernform K = K_loc ⊕ ⟨(r_α, 0)⟩ aus OGL Lemma K zu nutzen. Gelesen würde dann r_α direkt in den Gruppen der Farben 1 und 2, vor dem Quotienten modulo V_r, zusammen mit Lemma T′ und der Projektion auf A⊗X_in.
- Dieselbe Gegenlesung findet eine echte Programmlücke (§(8) b): In `opus-14-3-h6-u-null-gesaettigt-b/src/stage_bc13.py` liefert `K.red` keine Normalform, und Zeile 110 prüft nur den Gesamtrang statt der Punktrelation je Farbe. Der Ausschluss von ρ′ = 1, κ₀ = 13 bei u = 0 steht auch auf dem unabhängigen Lauf aus #2162. Der zweite Beleg aus #2161 ist bei s = 0, m = 10 und s = 1, m = 9, 10, 11 aber ungeprüft.

## Ziel

Zwei Teile, in dieser Reihenfolge:
1. **Reparatur (kurz):** Korrigiere `stage_bc13.py` (volle Reduktion, Punktrelation je Farbe) in einer Kopie in deinem Ordner und rechne die Fälle s = 0, m = 9, 10 und s = 1, m = 9, 10, 11 neu. Melde, ob sich Zahlen oder Ergebnisse ändern. Die alten Dateien unter `opus-14-3-h6-u-null-gesaettigt-b/` bleiben unverändert.
2. **Schließe (12, 1, 12)** mit einem Werkzeug, das A⊗X_in mitnimmt, zuerst über den Vorschlag mit r_α. Prüfe, ob es auch die bestehenden j = 12/13-Konfigurationen trifft.

Aus einer Suchgrenze folgt kein Ausschluss. Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei Teil 2 nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-r-alpha.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/opus-14-3-h6-r-alpha/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten) und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
