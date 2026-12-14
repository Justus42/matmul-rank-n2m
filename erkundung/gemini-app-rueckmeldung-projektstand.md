Außerhalb der Stufen, ungeprüft, kein Status.

# Rückmeldung der Gemini-App zum Projektstand und Ziele von Dot (14.12.2026)

Justus hat der Gemini-App das Projektdokument (Claude Docs, Stand 14.12., vor den Moonshots) gezeigt. Diese Notiz fasst die Antwort zusammen und ordnet sie ein. Darunter steht ein Zielvorschlag von Dot vom selben Abend. Nichts davon ist gegengelesen; die Literaturangaben sind nicht geprüft.

## 1. Gemini-App

**Redaktioneller Fund, zutreffend:** Im Abschnitt „Obere Seite“ fehlte der Block 9 auf 99 (R(⟨3,2,99⟩) ≤ 486, L ≤ 54/11). Im Dokument korrigiert.

**Risikostellen in der ⟨4,2,m⟩-Kette:** Nahtstellen zwischen den Gliedern, Charakteristik 2 im Quadrikenschluss und im gemischten Büschelkoeffizienten, Körpergröße beim Büschel, Randfälle der Fallbilanz. Einordnung: Alle vier sind durch die Gesamtlesung von Fable (`erkundung/n2n/fable-gesamtlesung-n4.md`) abgedeckt; der Rechenkörper K(z) ist unendlich, der gemischte Koeffizient braucht keine Division durch 2.

**Vorschlag Gegenprobe mit dem 32er-Verfahren für ⟨4,2,5⟩:** Das Verfahren hat Länge 6m + 2; die Normalform mit dim Q = m + 1 gehört zur Länge 6m + 1. Brauchbar nur als Nebenprobe, ob eine echte n = 4-Zerlegung einen gemeinsamen Kern D ≠ 0 hat. Das Verfahren liegt nicht im Repo (Lizenzregel 11.3).

**Literatur zu Räumen von Matrizen beschränkten Rangs (nicht geprüft):** Atkinson–Lloyd (1980) und Atkinson (1983) zu Kompressionsräumen; Meshulam (1985) und Westwick zu primitiven Räumen und Räumen konstanten Rangs; Eisenbud–Harris (1988, Adv. Math. 70) zu niedrigdimensionalen Räumen über algebraisch abgeschlossenen Körpern; C. de Seguins Pazzis (2010–2016) mit einem Neuaufbau über beliebigen Körpern, ausdrücklich auch F₂ und Charakteristik 2. Die Gleichungen Z = 0, CB = 0, CAB = 0 sind nach Gemini der übliche Schurkomplement-Kalkül auf der Determinantenvarietät.

**Erklärung für „+1“:** Bei Länge (n + 2)m + O(1) sei dim Q = m + O(1) so eng, dass große gemeinsame Kerne den Raum fast zu einem Kompressionsraum machen. Einordnung: Heuristik. Im gleichmäßigen Beweis für m ≥ 10 ist der Kern nur etwa 2m/3 groß, und der Widerspruch kommt über den Rückkehrspann.

**Graph-Buchführung ⟨3,2,m⟩:** Gemini findet sie plausibel und rechnet die bekannten Konstruktionen nach (d̄ = 0, 1, 1,5, 3). Für d̄ > 3 nennt sie zwei Wege: „Superatome“ aus einer Konfiguration mit höherem Punktgrad, etwa der Hesse-Konfiguration 9₄12₃ (über Körpern mit dritten Einheitswurzeln, etwa F₄, F₇, ℂ), oder Atome mit mehrdimensionalen Gewichten.

**Prioritäten laut Gemini:** kurzfristig Yang + 1 für n = 4 (inzwischen weitgehend überholt durch `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`), langfristig „warum +1“ zusammen mit der Körperabhängigkeit; m = 10 bis 12 und ⟨5,2,5⟩ zurückstellen.

**Übernommen in den nächsten Fable-Auftrag:** de Seguins Pazzis als Werkzeug über beliebigen Körpern; die Hesse-Konfiguration als Kandidat für Bausteine mit d̄ > 3.

## 2. Dot

Leitziel: erklären, warum sich manche lokale Einsparungen über viele Spalten wiederholen lassen und andere nicht. Das bliebe brauchbar, auch wenn einzelne Rangzahlen überholt werden.

1. Jetzt Yang + 1 für die ganze Familie absichern: n ≥ 5 über Stufe 17; für n = 4 den gleichmäßigen Beweis ab m = 10 unabhängig gegenlesen und mit den kleinen Breiten zu einem Satz zusammenziehen. A₉ (R(⟨3,2,9⟩) = 45) muss darauf nicht warten.
2. Danach aus dem einen Produkt einen proportionalen Aufpreis machen: für festes n ein ε·m mit demselben ε > 0 über jedem Körper. Maßstab: ob die Rückkehrbedingungen auch mit Spielraum noch einen Widerspruch erzwingen. ⟨5,2,5⟩ parken, bis es eine neue Bedingung aus der tatsächlichen Multiplikation gibt.
3. Konstruktionsseite: eine Kopplungsregel statt größerer Suchläufe, die vorhersagt, welche Änderung an einem Block Produkte spart, und die auch in einem zweiten Format funktioniert.

**Anmerkung des Begleitchats zu 1:** Für „alle m ≥ n ≥ 4“ ist m = 5 das schwächste Glied. R(⟨4,2,5⟩) ≥ 32 ist Prosa; offen ist dort weiter eine Gegenlesung der Gesamtfassung durch ein Nicht-ChatGPT-Modell (Landkarte, Strang 6).

Punkte 2 und 3 gehen in den Auftrag `erkundung/auftrag-fable-grundfragen.md` ein.
