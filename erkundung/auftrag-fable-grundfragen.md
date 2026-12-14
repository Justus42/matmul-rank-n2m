Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable (Claude Code): Grundfragen zu n2m

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15) und `erkundung/LANDKARTE.md`. Dann, als Ausgangspunkt:

- `erkundung/fable-musteranalyse.md` (deine eigene Musteranalyse)
- `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` und `erkundung/n2n/begleitchat-lesenotiz-moonshots.md`
- `erkundung/n2n/chatgpt-moonshot-525.md`, §6 (abstraktes Büschel, das alle Büschelbedingungen erfüllt)
- `erkundung/n2n/chatgpt-produktvariante.md` (Steigung über n + 2 über festem F_q)
- `erkundung/gemini-app-rueckmeldung-projektstand.md`

Weitere Dateien nach Bedarf; die Landkarte sagt, wo was liegt. Nenne im Bericht, was du gelesen hast. Ist die Gegenlesung `erkundung/n2n/gegenlesung-n4-alle-m.md` schon auf `main`, lies sie mit.

## Leitfrage

Warum lassen sich manche lokale Einsparungen über viele Spalten wiederholen und andere nicht? Gesucht ist eine Erklärung, die auch dann noch brauchbar ist, wenn einzelne Rangzahlen überholt werden. Die drei Fragen unten sind Zugänge. Du musst nicht alle bearbeiten; geh lieber bei einer in die Tiefe, wenn sie trägt.

## Fragen

**A. Untere Seite: vom einen Produkt zum proportionalen Aufpreis.** Der gleichmäßige Beweis für ⟨4,2,m⟩ erzwingt bei Länge 6m + 1 einen Widerspruch über den Rückkehrspann (dim U_* ≥ 5 gegen ≤ 3). Was passiert bei Länge 6m + c mit wachsendem c? Welche Ungleichung kippt zuerst, und gibt es eine Fassung, die noch bei c = εm einen Widerspruch erzwingt, mit demselben ε > 0 über jedem Körper? Über festem F_q gelingt das (Produktvariante); was dort die Körpergröße leistet, müsste über ℂ etwas anderes leisten. Mögliche Werkzeuge: die Theorie der Räume von Matrizen beschränkten Rangs, insbesondere die Arbeiten von C. de Seguins Pazzis über beliebigen Körpern (auch F₂ und Charakteristik 2), daneben Atkinson–Lloyd und Eisenbud–Harris. Die Angaben stammen aus der Gemini-App und sind nicht geprüft. Wenn es nicht geht: Welche Bedingung fehlt, und folgt sie aus der tatsächlichen Multiplikation (Brent-Gleichungen), nicht nur aus dem Büschel? Der 525-Bericht §6 zeigt, dass Büschel allein manchmal nicht reichen.

**B. Obere Seite: eine Kopplungsregel.** Deine Graph-Buchführung erklärt die bekannten Bausteine (d̄ = 0 bis 3, bis 54/11). Gesucht ist eine Regel, die vorhersagt, welche Änderung an einem Baustein Produkte spart, statt nur den 99er nachzuerklären. Ein Kandidat aus der Gemini-App: „Superatome“ aus der Hesse-Konfiguration 9₄12₃ (vier Geraden je Punkt statt drei bei Pappus 9₃; über Körpern mit dritten Einheitswurzeln, etwa F₄, F₇, ℂ), die mehr als eine Umleitung je Farbe tragen könnten, also d̄ > 3. Trägt das, oder scheitert es an der lokalen Schnittschranke? Besonders überzeugend wäre eine Regel, die auch in einem zweiten Format funktioniert, etwa bei ⟨4,2,m⟩.

**C. Verbindung.** Gibt es eine gemeinsame Größe, die auf der unteren Seite den Widerspruch trägt (Rückkehrspann, Kopplung) und auf der oberen Seite die Wiederholbarkeit einer Einsparung bestimmt? Warum ist der Aufpreis bei Länge (n + 2)m + n − 2 genau eins, und was müsste sich ändern, damit er mit m wächst?

## Rahmen

- Rechnen ist erlaubt, in Rechenblöcken zu je höchstens 30 Minuten, höchstens vier Blöcke. Ein Nichtfund ist kein Beweis, schreib ihn als Nichtfund auf.
- Kein Lean, keine neuen Fallanalysen für ⟨3,2,m⟩ bei m = 10 bis 12 oder für ⟨5,2,5⟩.
- Neue Behauptungen bitte so genau, dass ChatGPT oder Opus sie danach gezielt prüfen können.

## Form

Markdown-Datei `erkundung/fable-grundfragen.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“ oder „offen“. Am Ende eine Liste konkreter nächster Aufträge (an wen, was, Abbruchregel). Programme dürfen unter `erkundung/grundfragen-programme/` in denselben Pull Request. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
