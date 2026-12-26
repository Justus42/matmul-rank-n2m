Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): ein Satz statt der Aufzählung, die Sättigungsstarre

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-saettigungsstarre`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

In `erkundung/char2-allgemein/chatgpt-14-3-h5-saettigung.md` (Dot) folgt aus dem Sättigungslemma S* (§1), dass bei κ₀ = 11 in allen drei Farben β_c = w_c gilt. Daran hängt der ganze Ausschluss von u = 1 bei H5. Dot zeigt das aber nur durch Aufzählung von 3 505 Inaktivmodellen (§2.3). Die Gegenlesung `opus-gegenlesung-h5-kette.md` bestätigt das (P5) und schlägt in Teil 2, Punkt 2 einen Strukturgrund vor: Ein farbinterner Vektor in span(g_i) ist eine Teilmenge der Inaktiven, deren Gruppensummen in zwei Farben verschwinden. Ein Linienargument im Stil von Satz D für solche „Zweifarbenrelationen“ könnte die Starrheit ohne Suche begründen.

Ein solcher Satz würde eine große Aufzählung durch einen kurzen Beweis ersetzen. Das erleichtert eine spätere Formalisierung in Lean und ist für einen menschlichen Leser verständlicher.

## Ziel

Ein Ziel: **Beweise die Sättigungsstarre (b_c = v_c bei κ₀ = 11) ohne Aufzählung**, oder zeige, warum das ohne zusätzliche Eingänge nicht geht. Formuliere den Satz so allgemein, wie er trägt, etwa für beliebiges β − m an Stelle von 10. Prüfe ihn an Dots 3 505 Modellen (`chatgpt-14-3-h5-saettigung/ref/inactive.jsonl`). Wenn der Weg trägt, versuche dasselbe für den Fall g = 10 in `chatgpt-14-3-h5-ungesaettigt.md` §5 (Teil 2, Punkt 3 der Gegenlesung).

Eingänge: Satz D, K4, Lemma S, (IH₁₄) und die Berichte der H5-Kette. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und lege den Ansatz unter `versuche/` ab.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-saettigungsstarre.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Falls gerechnet wird: Programme in `erkundung/char2-allgemein/antigravity-saettigungsstarre/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
