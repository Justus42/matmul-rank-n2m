# V-A10-Q4 – Rangverlust in Q4 aus den Wurzelwerten

- **Ziel (offen):** Ausschluss des Dreipunktzweigs von A₁₀ bei L = 17 in Charakteristik zwei, außerhalb der Stufen. Die Bezeichnungen stehen in [§§2–5 des Berichts](../erkundung/char2-allgemein/opus-a10-dreipunkt-q4.md).
- **Idee (vermutet):** R_ω und S_ω an den festen Wurzelwerten σ₁, σ₂ von f in jedem Rahmen in die Θ- und Quotientenbedingung Q4 einsetzen und dort einen Rangverlust finden (Vorschlag aus `chatgpt-a10-frobenius-dreipunkt-wurzeltest.md` §5).
- **Hindernis (hergeleitet):** Der Ansatz scheitert strukturell. Q4 ist eine Bedingung allein an die Ω-Daten. Die Drehung (q,p) ↦ (σ₁q+p, σ₂q+p) ist konstant und invertierbar, ändert also weder den Relationsraum noch Q4. Auf jeder Rohgeraden gibt es Punkte mit den Parametern σ₁ und σ₂. Auf Ω-Ebene ist die Wurzelbedingung deshalb leer. Ihr Inhalt steckt in den Y-Daten (Blockpunkte mit Rang-eins-Anteil).
- **Folgerung (hergeleitet):** Ein Rangverlust kann erst nach einer Kopplung mit den Blöcken entstehen. Der Bericht schließt die scharfe Lage stattdessen über die Operatoren T, N an den Außenpunkten (Eigenmarken, Satz 1).
- **Runde und Datum:** Opus-Auftrag `auftrag-opus-a10-dreipunkt-q4.md`, 17.12.2026 (Pull Request 1461). Abgelegt vom Begleitchat, weil der Auftrag dem Autor Änderungen außerhalb seiner Datei untersagte.
