Außerhalb der Stufen, ungeprüft, kein Status.

# astra-vh-14-8 · Getrennte Ränge für die zweite Relation

[Bericht §4](../erkundung/moonshots/astra-vh-14-8.md), H1, $a_Ω=4$, $u=2$.

**Versuch.** Bei sichtbarem Ausgaberang 19 muss die fehlende Spalte den Rang auf 20 erhöhen. An einem Punkt mit ausgeschöpfter Pfaddimension muss sie lokal sein. Es liegt nahe, an jedem solchen Punkt $p$ nur den Rang von $[v,R_p]$ auf mindestens 20 zu testen.

**Hindernis.** Die erste der sechs Restinstanzen hat einen Abschluss mit 101 Kandidaten. Der sichtbare Rang ist 19, die lokalen Dimensionen sind 6,5,4,6,6,6,6. Ihre Summe nach Abzug der zwei Schlüssel pro Punkt ist 25. Die sieben gemeinsamen Ränge mit der Ausgabe sind 20,20,20,20,22,20,22. Jeder Punkt bietet also für sich eine passende Spalte. Die Wahl kann vom Punkt abhängen. Die Zahlen reproduziert `local_control.py` aus dem Programmordner des Berichts.

**Fortsetzung.** Für eine gemeinsame Spalte müssen die lokalen Formen auf derselben Teilmenge übereinstimmen. Der Test in `tight.inc` schneidet die Kandidaten nach diesen Gleichheiten und verzweigt bei Bedarf zu größeren Abschlüssen.
