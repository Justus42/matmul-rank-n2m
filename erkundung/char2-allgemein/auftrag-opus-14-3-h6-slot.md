Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6, u = 0 – Satz Q bei j = 10 und der Fall (12, 1, 12)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-slot`. Lies `CLAUDE.md` und `versuche/` (besonders `V-OH6GL-h6-gleichheit.md`).

## Lage

Dein Bericht `opus-14-3-h6-gleichheit.md` (nicht gegengelesen) bringt Satz Q, den Brent-Test modulo X_in. Bei j = 11 fällt damit jede Slotkonfiguration. Offen bleiben 111 Zeilen (§6). Für die Fälle mit Gleichheit in Lemma S nennst du zwei Stellen:
- **(11, 1, 10):** Satz Q bei j = 10 ist nicht gerechnet. Lemma A verbietet einen Punkt in zwei Slotgruppen. Du vermutest, dass der Test leer ausfällt wie bei j = 11.
- **(12, 1, 12):** Satz Q reicht nicht; 53 von 111 Slotbahnen bestehen. Ein Ausschluss braucht Information aus A⊗X_in: die Punktrelation in B_in, K = K_loc oder den Q_in-Anteil.

Bei j = 12 und 13 besteht Satz Q in 65 von 129 bzw. 3 von 3 Konfigurationen.

## Ziel

Ein Ziel: **Rechne Satz Q bei j = 10 vollständig** und nutze dazu Lemma A und die Bahnzerlegung. Danach, wenn Zeit bleibt: Schließe (12, 1, 12) mit einem Werkzeug, das A⊗X_in mitnimmt, und prüfe, ob es auch die bestehenden j = 12/13-Konfigurationen trifft. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Antigravity liest deinen u = 0-Strang derzeit gegen. Ändert seine Gegenlesung einen Eingang, gilt sie.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-slot.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/opus-14-3-h6-slot/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten) und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
