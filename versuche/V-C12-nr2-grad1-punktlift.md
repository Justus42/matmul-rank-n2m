# V-C12-nr2-grad1-punktlift: Exakter Lift für Nr. 2, Grad eins, Punkt für Punkt

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-opus-c12-eingaenge.md`):** den Grad-eins-Ausschluss von C₁₂ Nr. 2 (Einzelatom) unabhängig von `lift.cpp` nachbauen. Außerhalb der Stufen.
- **Idee (hergeleitet, `erkundung/a10-a12/opus-c12-eingaenge.md` §B.1):** Für festes M, Atom und Referenz ist der Test exakt, sobald die Punktdaten Λ_{P,k} ⊂ N_P feststehen. Die Suche weist sie Punkt für Punkt zu. Unentschiedene Punkte bekommen N_P in jedem Kanal; das ist eine sichere Schranke.
- **Woran es scheiterte (nachgerechnet, `erkundung/a10-a12/opus-c12-eingaenge/lift_messung.txt`):**
  - Je Punkt gibt es 339 bzw. 18 349 Kanalzerlegungen.
  - Die Schranke schneidet erst ab dem vierten Punkt. Hochgerechnet sind es etwa 3·10¹⁰ Knoten je Klasse, ohne die Varianten von τ, υ und der Hebung.
  - Kleine Treffermengen gibt es nicht: Jedes Funktional auf dem Quotienten nach Pure trifft mindestens 16 Produkte.
- **Was man daraus lernt (vermutet):** Man muss nach Richtungen trennen, nicht nach Punkten. Der K₃-Teil des Quotienten ist eine Normalenspaltenbedingung vom Typ ⟨3,2,3⟩ und war in allen gemessenen Klassen voll. Entscheidend ist der Büschelteil V ⊗ X′. Ein Nachbau sollte zuerst die Punktdaten in den Richtungen x und x+y festlegen und den K₃-Teil danach linear behandeln.
- **Runde und Datum:** opus-c12-eingaenge, 21.12.2026.
