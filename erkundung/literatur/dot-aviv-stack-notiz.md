Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz: Schemata-Sammlung `aviv-stack/matmul-explicit-schemes` (Hinweis von Dot)

**übernommen (Quelle)** — Hinweis von Dot, von Justus am 11.12.2026 eingebracht, sinngemäß:

- Die Indizes der Releases bis r10 enthalten keinen Eintrag für ⟨3,2,m⟩ oder ⟨4,2,m⟩, auch nicht mit Formatpermutationen. Es gibt also kein Schema mit 44 Termen für m = 9. Fundstelle: [r10/INDEX.tsv](https://github.com/aviv-stack/matmul-explicit-schemes/blob/8fdaf94097014a4a09d933d3b27cc5d7c6c72627/r10/INDEX.tsv).
- Vier Schemata hat Dot durch Ausmultiplizieren geprüft. Zwei davon kommen mit einer Multiplikation weniger aus, als der Index angibt:
  - ⟨2,8,11⟩ mit 137 statt 138, ganzzahlig;
  - ⟨2,6,9⟩ mit 85 statt 86, über Q.
- Streicht man aus diesen beiden Schemata Koordinaten, ergeben sich bestenfalls 60 Terme für ⟨3,2,9⟩ und 32 für ⟨4,2,5⟩. Das ist nur die bekannte Obergrenze.
- Interessant ist eher die Methode: Blöcke nach einem Basiswechsel so kombinieren, dass Produkte wegfallen oder sich einen Faktor teilen. Laut Dot ist das eine Bauidee für ⟨4,2,m⟩, aber kein Grund umzupriorisieren.

**offen** — Vom Begleitchat nicht nachgeprüft. Lizenz und Herkunft der Bausteine stehen laut Dot in der [NOTICE](https://github.com/aviv-stack/matmul-explicit-schemes/blob/main/NOTICE).
