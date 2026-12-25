Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): m = 15, u = 4, die letzten sechs Modelle

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-m15-u-vier-rest`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Bei ⟨3,2,15⟩ über F₂, Modell 15.10 (4,2,2), Qp, u = 4, dim K₀ = 1, hat Dot 222 von 228 Modellen ausgeschlossen: `erkundung/char2-allgemein/chatgpt-m15-u-vier.md`, Programme und Register in `chatgpt-m15-u-vier/`. Gegengelesen hast du ihn selbst, in `antigravity-gegenlesung-reste.md`, Teil C: trägt, mit Präzisierungen.

Offen sind sechs Modelle einer Symmetrieklasse (T = (32,1024,32768), B* = 27, σ = 0). Dots begrenzter Rohlift (`lift27cut.cpp`, §5.3) endet an der Knotengrenze ohne Ergebnis. Hängestelle: die gleichzeitige Wahl von P, dem einen gemeinsamen Zusatzkanal und den davon abhängigen tatsächlichen Ω-Vertretern.

Zwei Vorschläge liegen vor, beide vermutet:
- Dot (§5.3): Bei festem P beschreibt eine Signatur von höchstens neun Bits den bewegten Typ, drei Basissignaturbits und sechs Kodimensionsbits. Der Rang-vier-Test wählt den Zusatzkanal dann in dieser Signatur statt im 216-Bit-Rohraum.
- Du selbst (Gegenlesung, Teil 2, Punkt 2): Mit dieser Signatur die beiden Register `ref/p27-remaining.txt` (368 293 reine P25-Masken) und die Signaturunterräume, die `src/p26forms.py` erzeugt (laut deiner Gegenlesung 471 768) direkt kreuzen, bevor ein neuer Rohlift läuft.

## Ziel

Ein Ziel: **Entscheide die sechs Modelle.** Leite die Neun-Bit-Signatur her, prüfe sie gegen Dots Rohlift an Stichproben und kreuze damit die beiden Register vollständig. Ergebnis: ausgeschlossen, oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Andere Modelle von m = 15 sind nicht Gegenstand.

Eingänge: (IH₁₅) und die Eingänge von Dots Bericht. R₂(15) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und lege den Ansatz unter `versuche/` ab.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-m15-u-vier-rest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme in `erkundung/char2-allgemein/antigravity-m15-u-vier-rest/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
