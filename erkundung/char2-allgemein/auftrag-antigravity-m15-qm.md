Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): m = 15, ein Register für die Qm-Zeilen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-m15-qm`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Dein Lagebild `erkundung/char2-allgemein/antigravity-m15-lagebild.md` (nicht gegengelesen) zeigt den Engpass bei m = 15: Die neuen Werkzeuge aus 14.3 sind übertragbar, aber es fehlt jedes Schlüsselregister, auf dem sie laufen könnten. Das betrifft S*, Slotcode, Farbpreis, Zweifarbenlemmas, B″ und Lemma R.

Die größte offene Gruppe sind die 18 **Qm-Zeilen**: 16 bei 15.10 und 2 bei 15.9, alle mit k_H = 15, ℓ₀ ≥ 1 und D ≥ 2, Quelle `chatgpt-m15-theta.md` §6.

Vorbild für den Aufbau eines Registers ist Opus' Maskenregister für das nichtbinäre H6 in `opus-14-3-h6-nichtbinaer.md` §3: Labeltypen, Labelmasken, Schlüssel, Koeffiziententypen, die Ränge h und k, dazu die Breiten. Für H5 ist das Vorbild Dots `chatgpt-14-3-h5.md` §5–6.

## Ziel

Ein Ziel: **Baue ein Schlüsselregister für die Qm-Zeilen und wende darauf an, was trägt.**
- Prüfe zuerst je Zeile, welche Voraussetzungen der Werkzeuge gelten: W = X, P1, P2, Punktdirektheit, Satz D mit β − m an Stelle von 10.
- Wende dann die monotonen Tests an, etwa KMC, UC1 und die Normalenpreise.
- Danach die nicht monotonen Tests, wo die Voraussetzungen erfüllt sind: Sättigung S*, Slotcode, Farbpreis.

Ergebnis je Zeile: ausgeschlossen, verkleinert oder offen mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Beginnt die Rechnung zu groß zu werden, nimm zuerst die Zeilen mit dem kleinsten ε.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es bei einer Zeile nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-m15-qm.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Register in `erkundung/char2-allgemein/antigravity-m15-qm/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
