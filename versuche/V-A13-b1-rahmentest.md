Außerhalb der Stufen, ungeprüft, kein Status.

# V-A13-b1: Rahmentest mit einer Relation für den Restfall von A₁₃

- Ziel: Ausschluss von A₁₃ über F₂ mit Astras Abstieg, außerhalb der Stufen (Auftrag opus-moonshot-a13-f2). Gemeint ist der eine Restfall aus [opus-moonshot-a13-f2.md](../erkundung/a10-a12/opus-moonshot-a13-f2.md) §1.6: (m, k) = (13, 14), Farbränge (10, 7, 8), lokaler Überschuss e = (1, 0, 0), Relationskern b = 1 (hergeleitet).
- Idee: Den Kapazitätstest aus Astra §5 auf b = 1 übertragen. Notwendig sind dann: eine Relation, nach Zusammenfassung je Rahmen höchstens eine Stelle, jede getroffene Gruppe (Punkt, Farbe) mindestens zweimal getroffen, höchstens eine Gerade ohne Stelle, Farbe 0 an genau drei Punkten getroffen, S_c ≤ k − D_c^+ je Farbe, S − 2 ≤ N ≤ 14 (hergeleitet).
- Woran es scheiterte: Diese Bedingungen schließen nichts aus. Jeder Rahmen hat seinen Punkt der Farbe 0 unter den drei getroffenen Punkten, also kommen nur 18 Rahmen in Frage. Die erschöpfende Suche über alle 2¹⁸ Teilmengen findet 125 Treffer bei kollinearen und 83 bei nicht kollinearen drei Punkten (nachgerechnet, [rest_b1.py](../erkundung/a10-a12/opus-moonshot-a13-f2/rest_b1.py), [rest_b1.log](../erkundung/a10-a12/opus-moonshot-a13-f2/rest_b1.log)).
- Was man daraus lernt: Mit b = 1 ist jeder Spaltenraum 0 oder F₂, der Rahmenschnitt trägt also keine Information mehr. Der Restfall braucht ein algebraisches Argument, etwa über den Relationsraum K der Ausnahmefarbe (Dimension 2) oder über die Isomorphie ⊕_P (A/P) ⊗ D_{P,c} → E/V in der Farbe mit r_c = w_c = 7 (vermutet).
- Runde und Datum: opus-moonshot-a13-f2, 20.12.2026 (übernommen aus Auftrag und Laufumgebung).
