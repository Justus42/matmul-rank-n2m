# Prüfer zu #1662: Pappus-64er / fünf 50er-Schnitte über F3

Start: `node verify.js`. Keine Downloads, keine npm-Pakete. Wegen der vollständigen Enumeration sind mehrere Minuten und je nach Node-Version ausreichend Heap nötig; bei Bedarf `node --max-old-space-size=4096 verify.js`.

Der mitgelieferte Eingabe-Commit ist 0599b77ac64d9c50a2ed6e82860221038c405ffc, Pfad lean/YangBounds/PappusData13.lean. Geprüft werden die F3-Kernresultate: Brent, volle Schnittspannen auf Breite 10–12, fünf minimale 50er-Schnitte, die Hyperebenen und 48-Räume sowie die gemeinsame Nebenklasse für vier Außenprodukte. Die Nebenrechnungen über F4/F5/F7 und der ältere bloße Auswahltest aus 52 Produkten sind nicht Bestandteil dieses Laufs.

Kein Ausschluss des allgemeinen 49ers. Die ersten Schnittränge sind Minima des *vollen* Produktraums. Ausschlüsse für alternative Produkte und bis vier Außenprodukte gelten nur an den fünf 50er-Schnitten.

Schnellere Kontrolle nur der fünf angegebenen Räume: `node quick.js`. Dieser Lauf überspringt das Auszählen sämtlicher Schnitte; für deren Vollständigkeit `node verify.js` verwenden.
