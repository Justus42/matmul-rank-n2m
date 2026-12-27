Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6 nichtbinär, der Rest bei u = 1 und u = 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-u-eins-zwei-rest`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Dein Bericht `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei.md` (nicht gegengelesen) schließt bei u = 1 und u = 2 aus:
- alle gesättigten Lagen ρ′ = 0, κ₀ = 12, sodass bei ρ′ = 0 jetzt κ₀ ≤ 11 gilt;
- (ρ′ = 1, κ₀ = 14), (ρ′ = 2, κ₀ = 15) und ganz ρ′ = 2;
- bei u = 2 alle n = 4 und n = 5 sowie die Labeltypen δ ∈ {022, 202, 220} bei θ = 2.

Den Rest bei u = 0 bearbeitet Opus parallel (`auftrag-opus-14-3-h6-u-null-rest.md`, mit κ₀ ≤ 11 bei u = 0). Überschneide dich nicht mit u = 0. Wenn du zwischendurch einen neuen PR von Opus mit dem Titelanfang `opus-14-3-h6-u-null-rest` siehst, lies ihn und nutze, was passt.

## Ziel

Ein Ziel: **Schließe weitere Lagen bei u = 1 und u = 2 aus.** Gehe dabei deinen Wiedereinstiegen aus §7 nach:
1. die Grenzlage ρ′ = 1, κ₀ = 13 als eigene Stufe auszählen. Fällt sie, sinkt κ₀max bei ρ′ = 1 auf 12. Danach das Restregister erneut filtern, besonders u = 1, θ = 2, n = 2 (936 Masken) und u = 2, θ = 4, n = 3 (358 Masken).
2. die 120 Restmasken bei u = 2, θ = 2, δ ∈ {112, 121, 211}, n = 1, mit dem gemeinsamen Transporterquotienten und J-Menge (`chatgpt-14-3-h4-sym.md` §§2–3, gegengelesen in `opus-gegenlesung-h4-schluss.md`) oder einem auf κ₀ = 11 zugeschnittenen Test.

Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei-rest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme in `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei-rest/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen (längere Läufe nur als Zusatzschalter), eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz. Er schreibt nur in ein temporäres Verzeichnis, nicht in den Ordner selbst.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
