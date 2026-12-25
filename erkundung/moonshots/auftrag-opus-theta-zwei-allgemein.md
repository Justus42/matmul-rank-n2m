Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): ein allgemeines Werkzeug für θ ≥ 2 bei 14.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Lage

Bei Profil 14.3 von ⟨3,2,14⟩ über F₂ ist θ = 1 weitgehend erledigt; offen bleiben dort nur die straffen 16-Ω-Lagen von H6, und die gehen an Dot. Die übrigen offenen Zweige haben fast alle θ ≥ 2:
- **H4 außen (θ = 2):** `erkundung/char2-allgemein/chatgpt-14-3-h4.md`, mit den Präzisierungen in `opus-gegenlesung-dot-h4.md`;
- **H5 bei θ = 2, 3:** `chatgpt-14-3-h5.md` §§5–6, binäre und nichtbinäre Register;
- **H6 bei θ ≥ 2:** `chatgpt-14-3-h6.md` §7, neun Labeltypen.

Allen gemeinsam ist die Hängestelle, die Dot in h6 §7 benennt: Bei θ ≥ 2 fehlt eine gemeinsame binäre Normalengerade. Satz K (`erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`, gegengelesen in `antigravity-gegenlesung-satz-k-d.md`) greift deshalb nicht. Dot hat lokale Keilmodelle ohne gemeinsamen Normalenpunkt gefunden; das sind keine ℰ- oder Brent-Modelle. Gebraucht wird die Kopplung der **gemeinsamen** ℰ mit nicht gemeinsamen Normalen.

Kandidaten, alle vermutet:
- **Satz K für mehrere Ebenen:** labelkorrigierte Kontraktion je Ebene, mit 3h ≤ 14 für jede beteiligte binäre Form. Kartierung H1/H7 in `erkundung/moonshots/claude/opus-kartierung-allgemein.md` §6.
- **Satz E bei θ = 2:** `opus-gegenlesung-dot-h5-theta-eins.md`, Teil 2, Punkt 3. Liefert das zweite Label einer Doppelfarbe die fehlende Kerndimension?
- **„Ein voller Vergleich kostet β_c − w_c ≥ 1“:** dieselbe Datei, Punkt 2.
- **Normalenränge unter gegenseitiger Sättigung nur 0, 3, 6:** dieselbe Datei, Punkt 1.

## Ziel

Ein Ziel: **Finde und beweise ein Werkzeug, das mehrere θ ≥ 2-Zweige zugleich trifft.** Formuliere es möglichst frei von m und von den Profilzahlen; Justus' Leitlinie ist, bei ähnlichem Lean-Aufwand das Allgemeinere zu bevorzugen. Wende es danach auf H4 außen, H5 bei θ = 2, 3 und H6 bei θ ≥ 2 an und sage je Zweig: ausgeschlossen, verkleinert (mit Restregister) oder nicht getroffen.

Hochrisiko-Routen sind ausdrücklich erlaubt. Ein sauber begründetes „trägt nicht, weil …“ ist ebenfalls ein Ergebnis.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt benennst du die genaue Hängestelle und legst den gescheiterten Ansatz unter `versuche/` ab.

## Lieferung

- `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird, `erkundung/moonshots/claude/opus-theta-zwei-allgemein/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-theta-zwei-allgemein` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
