Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 bei θ ≥ 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Lage

Bei Profil 14.3 von ⟨3,2,14⟩ über F₂ ist θ = 1 ganz ausgeschlossen und gegengelesen.

Für die binären θ ≥ 2-Masken von H4 außen und H5 liegt ein Ausschluss vor: Dot, `erkundung/char2-allgemein/chatgpt-14-3-theta-zwei-binaer.md`, über Satz L, den gemeinsamen K-Schnitt und B′. Er ist noch nicht gegengelesen. Der nichtbinäre Teil von H4 außen geht an Dot.

Noch von niemandem bearbeitet ist **H6 bei θ ≥ 2**. Grundlage ist `chatgpt-14-3-h6.md` §7 (Dot, gegengelesen nur für θ = 1):
- π′ = 2: (0,1,1) bei θ = 2; (1,1,1) bei θ = 2, 3; (2,1,1) bei θ = 2, 3, 4.
- Neun Labeltypen, mit notwendigen Budgettafeln (`arith.py`).
- Lokale Keilmodelle ohne gemeinsamen binären Normalenpunkt (`keil_obstruction.py`).
- Hängestelle: die Kopplung der gemeinsamen ℰ mit nicht gemeinsamen Normalen. Auch im ausgerichteten Zweig reicht Σκ ≤ 5, 6, 7 nicht für Direktheit.

Was es inzwischen gibt:
- **Fable** (`erkundung/moonshots/claude/fable-theta-zwei.md`): Satz M sagt, dass ein Ausschluss die Länge benutzen muss. Dazu kommen Gradform, Normalensatz und Keilpunkt.
- **Opus** (`erkundung/moonshots/claude/opus-theta-zwei-laenge.md`): Satz P als Gleichung, Labelisomorphismus.
- **Dot**: Satz L (gemeinsame Labelrelationen) leert die binären Register von H4 und H5. Die Gegenlesung von H6 θ = 1 (`opus-gegenlesung-dot-h6-theta-eins.md`, Teil 2) schlägt vor, die Rohkopplung über Skalarzyklen (Sätze F–H aus `chatgpt-14-3-h6-sechzehn.md`) auf θ ≥ 2 zu übertragen, soweit Binarität erzwungen werden kann.

## Ziel

Ein Ziel: **Entscheide H6 bei θ ≥ 2.** Teile zuerst in einen binären und einen nichtbinären Teil, wie Dot es bei H4 und H5 getan hat. Für den binären Teil liegt es nahe, Satz L und die Skalarzyklen zu übertragen. Für den nichtbinären Teil muss nach Satz M die Länge eingehen. Ergebnis je Tupel und Labeltyp: ausgeschlossen oder ein Restregister mit genauer Stelle. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt bei einem Teil benennst du die Hängestelle, legst den Ansatz unter `versuche/` ab und gehst zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird, `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-h6-theta-zwei` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
