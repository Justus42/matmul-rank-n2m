# V-A10-FQ – Die Farbmaschine über F_q und im Dreiwurzelfall ohne Fano-Ebene

- **Ziel (offen):** A₁₀ über einem weiteren Körper oder über allen Körpern ausschließen, indem man Astras Farbmaschine für F₂ hebt. Außerhalb der Stufen. Die Bezeichnungen stehen in [§1 des Berichts](../erkundung/a10-a12/fable-farben-jenseits-f2.md).
- **Idee 1 (vermutet):** Über F_q dieselbe Maschine mit q + 1 Farben und den Punkten von PG(2,q), zuerst für F₃.
- **Hindernis 1 (hergeleitet):** Drei Dinge brechen zugleich.
  - Bei vier Wurzeln spannen die gemeinsamen Eigenräume von T und N einen Block nicht mehr auf. Ein Zweierblock mit vier verschiedenen Wurzeln hat keinen gemeinsamen Eigenvektor. Die Farbzerlegung aus Astras §3 gibt es dann nicht.
  - Solche Blöcke können nur von Ω-Stellen mit mindestens vier Trägerpunkten getroffen werden. Das sind die offenen Blätter (a) und (h) der Landkarte, über F₃ schon möglich (vier Punkte je Gerade).
  - Die lokalen Kerne haben zusammen Dimension 14. Über F₂ sind das genau zwei je Punkt (sieben Punkte). In PG(2,3) gibt es 13 Punkte, und nichts ist mehr erzwungen.
- **Idee 2 (vermutet):** Den Dreiwurzelfall über beliebigem Körper als endliche Aufzählung führen. Dort gilt die Farbzerlegung (Satz 2 des Berichts), und alle bekannten Verfahren liegen dort.
- **Hindernis 2 (hergeleitet und nachgerechnet):**
  - Astras Relationen der verketteten Pfade brauchen einen festen Vektor je Punkt. Über F₂ gibt es ihn, sonst nicht. Nachgerechnet mit `erkundung/a10-a12/fable-farben-jenseits-f2/farbkontrolle.py`: Der Relationsraum der verketteten Ω-Pfade hat bei den Pappus-Verfahren über Q die Dimension 0, bei m = 13 über F₃ die Dimension 1, bei den binären Verfahren die Dimension 2. Der Relationsraum der rechten Zeilen hat überall die Dimension 2, koppelt aber die drei Farben an einem Punkt nicht.
  - Damit fehlen „eine Relation lässt höchstens eine Gerade aus“ und „lokaler Kern = Einschränkung des Relationsraums“. Beide Schlüsse benutzen die Fano-Ebene.
  - Die Punkte sind frei, die Zahl der Inzidenztypen ist nicht beschränkt.
  - Reine Zählung reicht nicht: Aus t_ν ≤ 2d_ν, den Fehlbeträgen (1, 1, 3) und „höchstens drei Stellen je h-Richtung“ folgt nur, dass nicht alle 19 Knoten eindimensional sind.
- **Idee 3 (vermutet):** Lemma F über F_q mit der q-ten Potenz retten.
- **Hindernis 3 (hergeleitet):** Auf den Y-Punkten ist das Potenzieren mit q eine Kollineation (P^{[q]} = S^{[q]}S⁻¹P). Auf Y sagt die Aussage deshalb nichts Neues, ihr Inhalt sitzt auf Ω und betrifft a_i^q, nicht a_i². Für s und L folgt nichts (wie schon in `opus-binaerer-schritt-m10-12.md` §4).
- **Was trotzdem ging (hergeleitet und nachgerechnet):** Die Maschine hängt am α-Gerüst, nicht am Körper der β und γ. Mit binären α_t schließt eine erweiterte Fano-Aufzählung A₁₀ über jedem Körper der Charakteristik 2 aus (Bericht §6, bedingt auf Astras Eingänge).
- **Folgerung (hergeleitet):** Wer die Maschine heben will, braucht einen Ersatz für die beiden Fano-Schritte im Dreiwurzelfall. Ein Nachbau über F₃ oder F₄ mit allen Farben wäre eine Aufzählung über der ganzen Landkarte und kein Nachbau von Astras Programm.
- **Runde und Datum:** Auftrag `erkundung/a10-a12/auftrag-fable-farben-jenseits-f2.md`, 20.12.2026.
