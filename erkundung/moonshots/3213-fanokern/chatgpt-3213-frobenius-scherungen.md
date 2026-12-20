Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: Scherungen vor dem Frobenius-Abstieg

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| 10 von 48 elementaren nichtbinären Scherungen mit Spalte 9 schließen die fehlende binäre Richtung. | nachgerechnet, vollständig in dieser Familie | Ein fester Pappus-64er über F₄, beide Orientierungen, Koeffizient ω oder ω+1 |
| Beste binäre Zerlegung im Ausdünnungsversuch: **69 Produkte**. | nachgerechnet, vollständiger Brent-Test mit Node und separat mit Python | Scherung plus zwei Diagonalskalierungen; kein neuer Rangwert, kein 64er |

Quelle: [3x2x13-r64-gf4-new.json](https://github.com/Justus42/matmul-rank-n2m/blob/e07d1b6c544df4b156bbaf45a35fc7313870edf6/erkundung/steigung-fuenf/pappus/3x2x13-r64-gf4-new.json). Keine Repo-Änderung.

## Methode und Befund

**Hergeleitet.** Ist P der F₄-Spann der Links-rechts-Produkte, dann ist der binäre Anteil der Frobenius-Summe P+P^(2) der F₂-Spann der binären Koeffizientenvektoren x,y aller Produkte x+ωy. Denn aus z und z² erhält man y=z+z² und dann x=z+ωy. Um binäre Rang-eins-Produkte zu finden, fixiert man jede der 63 linken Binärmasken a und bestimmt linear alle b mit a⊗b im binären Raum. Die 39 Brent-Ausgabescheiben müssen in der Summe dieser Fasern liegen.

Die Nichtnull-Scherungen wirken paarweise dual auf v und w. In den Programmen ist die Indexierung nullbasiert. Die kürzeste gefundene Zerlegung benutzt v₉ ← v₉+ωv₈ und w₈ ← w₈+ωw₉, gefolgt von gegenläufigen Skalierungen der v- und w-Koordinaten 3 und 1 (v mit ω+1, w mit dessen Inversen). Die transformierte F₄-Zerlegung wurde erneut am vollständigen Tensor geprüft. Der binäre Abschluss hat Dimension 80. Seine binären Rang-eins-Produkte spannen 72 Dimensionen und überdecken die 39 Zielscheiben.

**Hergeleitet.** Zur Ausdünnung wählt man eine Hyperebene durch den Zielscheibenraum. In jeder Rang-eins-Faser wird der Schnitt linear berechnet. Nur wenn die Summe der geschnittenen Fasern immer noch sämtliche Zielscheiben trägt, wird der Schritt angenommen. Für einen gewählten Rang-eins-Spann wird eine Basis gezogen, und die Ausgabefaktoren werden durch Gaußelimination rekonstruiert.

**Nachgerechnet.** Auf dem dokumentierten Lauf sinkt die Dimension 72 → 71 → 70 → 69. Der vollständige 69er liegt als `bin69.json` bei. Er ist vier Produkte länger als der bekannte binäre 65er. Die geprüften Reihen einfacher und doppelter Scherungen sowie weiterer Skalierungen und typischer Hyperplan-Suchläufe stehen in den JSON-Ausgaben. Die Paketdatei `search.js` reproduziert die 48 Scherungen an Spalte 9 und den besten Lauf; `brent.py` prüft unabhängig alle 6084 binären Koeffizienten. Weder die Ausdünnung noch die Mehrfach-Basiswechsel sind vollständig aufzählend.

## Konsequenz

Die zuvor fehlende Richtung ist keine stabile Abstiegssperre. Der Engpass ist jetzt die **Länge** des binären Produktspanns. Für einen nächsten engen Versuch würde ich den 69er als strukturierten Start gegen einen 65er stellen und gemeinsame Fasern isolieren, statt noch viele gleichartige Spaltenskalierungen zu sammeln. Der Rang 64 oder 65 bleibt offen.
