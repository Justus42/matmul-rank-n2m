Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lagebild neu, mit m > 20, Steigung, Körper und F₂-Abhängigkeitskette

**Auftragsnummer:** `opus-lagebild`. **An:** Claude Code, Opus 5.5, Effort medium. Eine einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, keine Rechenblöcke nötig. Rückfragen gehen an Justus.

**Ergebnis:** Die Datei `erkundung/lage-n2m.md` wird neu geschrieben, gemäß ihrer eigenen Kopfzeile: „wird bei Bedarf überschrieben“. Eigener Zweig, Pull Request an `main`. Der Titel ist die Auftragsnummer, ohne Ziffern, ohne Zahlwörter und ohne Urteil. Ändere keine andere Datei.

## Zweck

`erkundung/lage-n2m.md` hat den Stand vom 06.12.2026, `erkundung/LANDKARTE.md` den vom 15.12. mit Nachträgen bis zum 18.12. Seitdem sind unter anderem dazugekommen:
- A₉ (Stufe 18);
- Ivanovs Lean-Sätze für n + p ≥ 6;
- Wierengas ⟨4,4,4⟩ ≥ 40;
- der ganze F₂-Strang für m = 10 bis 13 mit dem Fanokern;
- der Grenzwert- und Körperstrang.

Justus braucht ein Lagebild, das er in fünf Minuten lesen kann.

## Inhalt

1. **Stand nach m für ⟨3,2,m⟩:** eine Tabelle von m = 7 bis m ≥ 17, mit getrennten Spalten für „Charakteristik ≠ 2“, „F₂“ und „sonstige Körperbedingungen“. Für jede Zelle gibt es eine Marke: geprüft (B-Nummer), Lean in der Erkundung, gegengelesen, gerechnet oder nur Prosa. Dazu die Fundstelle.
2. **m > 20 und die Steigung:**
   - die beste untere und obere Schranke je Körperklasse;
   - der Abstand dazwischen;
   - die Blöcke mit Ersparnis, auf denen die oberen Schranken beruhen (Breite, Ersparnis, Körperbedingung);
   - die Kandidaten für bessere untere Steigungen mit ihrem Prüfstand.
3. **Abhängigkeitskette über F₂:** Welcher Ausschluss bei m braucht welche Ränge bei kleinerem m, etwa die Induktion in Lemma S (`erkundung/a10-a12/fable-beweisarchitektur.md` §3) oder die Untergrenze 55 bei m = 11? Welche Glieder sind offen oder nur Prosa? Am besten als Liste oder Graph in Text. Nutze dafür Rang 2 der Bestandsaufnahme (`erkundung/bestandsaufnahme-werkzeuge-f2.md`).
4. **Andere Formate:**
   - ⟨n,p,m⟩ mit n + p ≥ 6 (Ivanov; unser Grenzwert- und Körperstrang);
   - ⟨4,2,m⟩, ⟨5,2,5⟩, ⟨3,3,m⟩, ⟨4,4,4⟩;
   - je eine Zeile mit dem besten Stand und der Marke.
5. **Offene Fronten:** höchstens zehn Zeilen, je mit dem laufenden oder dem nächsten Auftrag aus `erkundung/stand.yml`.
6. **Allgemeine Regeln, die das Projekt hat:** etwa Lemma S, Yang + 1, Subadditivität und Blöcke, Körperabhängigkeit. Je ein Satz und eine Fundstelle, nur was im Repo steht.

## Quellen

`STATUS.md` (Tabelle Hauptergebnisse), `erkundung/stand.yml`, `erkundung/LANDKARTE.md`, `erkundung/begleitchat-uebergabe.md`, die Lesenotizen der Begleitchats und `erkundung/bestandsaufnahme-werkzeuge-f2.md`. Lies, was du brauchst. Wo zwei Quellen sich widersprechen, nenne beide.

## Form

- Deutsch.
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Zweite Zeile: „Stand: <Datum, Uhrzeit>, gelesen auf main bei <Commit>.“
- Höchstens etwa 250 Zeilen. Tabellen sind erlaubt.
- Keine neuen mathematischen Aussagen.
- Nur die fünf Statuswörter, „geprüft“ ausschließlich mit B-Nummer aus `STATUS.md`.
