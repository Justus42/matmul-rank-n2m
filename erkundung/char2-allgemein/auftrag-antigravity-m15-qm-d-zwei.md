Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): m = 15, die sechs Qm-Zeilen mit D = 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-m15-qm-d-zwei`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Dein Bericht `erkundung/char2-allgemein/antigravity-m15-qm.md` (nicht gegengelesen) baut das Register für alle 18 Qm-Zeilen. Er verkleinert die sechs Zeilen 15.10 mit D = 2 (nr 26, 28, 30, 34, 36, 38) im Zweig h = 6, c = 4 stark. Am weitesten ist nr 38 (1,2,0): 5 Tafeln und 12 bzw. 15 Paare, alle mit dem Rang-1-Transporter G₄. Dazu kommt das Register der konstanten Quadrikstifte für h = 5, c = 5. Ganz ausgeschlossen ist noch keine Zeile.

Deine Hängestelle (§6): eine gemeinsame Y-/Ω-Farb- und Einzel-/Dreier-Wahl auf den verbliebenen Tafeln. S*, Slotcode und Farbpreis greifen dort nicht direkt, weil P ≠ P₀ ist.

Bei 14.3 hat in solchen Lagen am Ende die gemeinsame rohe Hebung getragen. Das heißt: alle Treffer statt des ersten, Symmetriebahnen, dann ein Widerspruch der rohen Labelgleichungen oder ein Brent-Oberraum über eine gemeinsame affine Lösungsmenge. Ein Beispiel ist Dot, `chatgpt-14-3-h4-achter.md` §5.2 (nicht gegengelesen).

## Ziel

Ein Ziel: **Entscheide die sechs Qm-Zeilen mit D = 2.** Zuerst nr 38 im Zweig h = 6, c = 4, dann die übrigen Zweige und Zeilen. Ergebnis je Zeile: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es bei einer Zeile nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-m15-qm-d-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme in `erkundung/char2-allgemein/antigravity-m15-qm-d-zwei/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
