Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6 nichtbinär, u = 1 und u = 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-u-eins-zwei`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

H4 außen im Profil 14.3 ist nach Dots Berichten leer. Deine Gegenlesung (#2148) und die von Opus (#2149) haben keine Lücke gefunden. **Für 70 bleibt im Profil 14.3 nur noch das nichtbinäre H6.** Den Teil bei u = 0 bearbeitet Opus in einem eigenen Auftrag. Dein Teil ist **u = 1 und u = 2**.

Lies dazu (alle unter `erkundung/char2-allgemein/`, nicht gegengelesen):
- `opus-14-3-h6-nichtbinaer.md`: das Maskenregister für alle Tupel und Labeltypen.
- `opus-14-3-h6-budget.md`: Lemma A, Lemma B, die Budgetzeilen und das Restregister in §6.2. Bei u = 1 fallen dort alle n = 4, bei u = 2 456 Masken mit n = 1 und alle θ = 2, n = 2.
- `opus-14-3-h6-saettigt.md`: der Brent-Test der Breite null mit Labels (Satz 1, §§3–5). Er schließt die gesättigte Lage bei u = 0 aus. Er benutzt keine Koeffizientendaten von ℰ, nur die Inaktivmodelle, die Brent-Bedingung und die Labelgleichungen.

Werkzeuge, die bei H4 und H5 getragen haben: der Farbpreis, der Slotcode, die Sättigungsstarre (`antigravity-saettigungsstarre.md`, gegengelesen) und der gemeinsame Transporterquotient mit J-Menge (`chatgpt-14-3-h4-sym.md` §§2–3).

## Ziel

Ein Ziel: **Schließe das nichtbinäre H6 bei u = 1 und u = 2 aus.** Prüfe zuerst, ob der Test aus `opus-14-3-h6-saettigt.md` auf die gesättigten Lagen bei u = 1 und u = 2 übertragbar ist, und rechne ihn dort. Danach kommen die ungesättigten Lagen. Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme in `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
