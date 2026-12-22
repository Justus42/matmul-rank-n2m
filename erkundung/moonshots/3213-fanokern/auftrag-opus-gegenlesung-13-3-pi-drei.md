Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots π′ = 3 und von Astra §6

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Gegenstand

Für das Profil 13.3 bei π′ = 3 liegen drei Ausschlüsse vor. Die Fassung von D3 bis §4.1 ist schon gegengelesen (`gegenlesung-13-3-pi-drei-kern.md`, kurz GK). Nicht gegengelesen sind die Dot-Berichte unter `erkundung/moonshots/3213-fanokern/`:
1. `chatgpt-13-3-pi-drei-nebentupel.md`: der Satz zum Auswertungsrang 3n − 1 und der ausgerichtete Binärzweig.
2. `chatgpt-13-3-pi-drei-eins-eins-eins.md`: (1,1,1) leer über Annullator und Punktträger.
3. `chatgpt-13-3-pi-drei-null-eins-eins.md` und `chatgpt-13-3-pi-drei-null-eins-eins-hebung.md`: (0,1,1) leer, erst 63 von 66 Zeilen, dann die Hebung über den Relationsraum H1 und einen Viererschnitt mit Lemma S.

Zusätzlich gibt es eine kleine Prosa-Stelle aus dem E₁₁-Umfeld: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §6, erster Absatz. Laut `opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md` ist sie die einzige Stelle aus diesem Umfeld, auf der die 13.3-Kette jetzt noch steht (PV §4, über 54 + A₁₁ + |Ω| ≥ 14).

Den dritten Zweig (0,0,1) von Opus liest Dot gesondert gegen. Er gehört nicht zu diesem Auftrag.

## Teil 1: Urteil (zuerst und vollständig)

Wie bei der Gegenlesung von π′ = 4 gibt es einen Zählteil und einen Strukturteil, jeweils mit eigenem Code dort, wo eine Zahl trägt.
- **Zählteil:**
  - Eingangsregister gegen D3 und GK;
  - Σ dim D_c je Modell;
  - die Zeilenzahlen 111, 66 und 63;
  - die Hebung der letzten drei Zeilen.
  Lass jedes `run.sh` selbst laufen und baue mindestens eine tragende Zählung unabhängig nach.
- **Strukturteil:**
  - der Hebel aus Annullator und Punktträgern bei (1,1,1) (553 M Formen: Was ist erschöpfend, was ist Normalform?);
  - der Relationsraum H1 bei (0,1,1);
  - der Satz zum Auswertungsrang 3n − 1;
  - wo f₁ ≤ 1 eingeht. Dafür gibt es jetzt `chatgpt-13-3-punktdirektheit.md`, gegengelesen in `opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md`.
- **Astra §6, erster Absatz:** Trägt der Schluss auf |Ω| ≥ 14, und mit welchen Eingängen?

Urteil je Prüfpunkt: trägt, trägt mit Korrektur (welche) oder trägt nicht (warum). Am Ende steht ein Gesamturteil zu π′ = 3 ohne (0,0,1). Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, keine ausgeführten Beweise.

## Rahmen

- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens fünf Stunden. Ist ein Prüfpunkt bis dahin offen, benennst du ihn.
- Lieferung: genau eine Datei `erkundung/moonshots/3213-fanokern/opus-gegenlesung-13-3-pi-drei.md`, dazu ein gleichnamiger Ordner für Code und Ausgaben. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
