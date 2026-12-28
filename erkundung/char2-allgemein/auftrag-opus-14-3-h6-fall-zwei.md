Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6, u = 0, ρ′ = 1 – k = 0 in Fall I und Fall II

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-fall-zwei`. Lies `CLAUDE.md` und `versuche/` (besonders `V-OH6RA-h6-r-alpha.md`).

## Lage

Dein Bericht `opus-14-3-h6-r-alpha.md` (nicht gegengelesen, vom Begleitchat nachgelaufen):
- Die Reparatur von `stage_bc13.py` ändert kein Ergebnis.
- (12, 1, 12) fällt, r = 0 ist ganz geschlossen, ebenso jede Zeile mit k = 1 in Fall I.
- Offen bleiben 86 Zeilen:
  - k = 0 in Fall I: 7 Zeilen, darunter (8, 0, 3, I, 12), (9, 0, 3, I, 13), (10, 0, 2, I, 13);
  - Fall II: 79 Zeilen, darunter vier mit bestandenem Satz Q.

Deine Vermutung (§6): Bei k = 0 in Fall I gibt Lemma F (i) dim L_c ≤ 1 bzw. 0. Zusammen mit Hilfssatz 2 und Lemma K (3) könnte das eine kleine Aufzählung der κ₀ Geraden nach der Relationsfarbe allein ergeben. In Fall II ist r_α nicht definiert, und Lemma F (ii) fehlt.

## Ziel

Ein Ziel: **Schließe k = 0 in Fall I**, dann, wenn Zeit bleibt, **Fall II**, zuerst die vier Zeilen mit bestandenem Satz Q. Für Fall II ist ein Ersatz für r_α oder für Lemma F (ii) gesucht. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen, besonders an Lemma K.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-fall-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/opus-14-3-h6-fall-zwei/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten) und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
