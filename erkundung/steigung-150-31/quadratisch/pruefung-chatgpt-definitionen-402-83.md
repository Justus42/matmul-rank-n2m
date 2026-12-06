Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPTs Definitionsabgleich der Kette zu 402/83

Gegenstand: `chatgpt-definitionen-402-83.md` (ChatGPT, Auftrag `../auftrag-chatgpt-definitionen-402-83.md`), vom Begleitchat abgelegt. Fortsetzung von `chatgpt-abgleich-paket-17.md`.

**übernommen (Quelle)** — ChatGPT urteilt so:

| Kontrollpunkt | Urteil |
|---|---|
| Rahmen | stimmt überein |
| Defekte und DIM1/DIM2 | stimmt überein |
| Rangbrücke | stimmt überein |
| Räume | stimmt mit unschädlicher Abweichung |
| Richtungsgrößen | stimmt mit unschädlicher Abweichung |

Die beiden Abweichungen:
- **ψ ist in Lean nur auf H definiert**, nicht auf J. Alle Argumente, die die Kette einsetzt, liegen in H.
- **`GoodDirection` ist schwächer formuliert als in der Prosa.** Verlangt wird nur die Dominanz gegenüber den beiden Koordinatenrichtungen, keine globale Maximalität. Das genügt für alle Verwendungen.

Die importierten Implementierungen von `baseChange`, `removeZeroAlpha`, `scaleAlg` und die Beweiskörper von K1 und der Koszul-Kernschranke hat ChatGPT nicht erneut gelesen.

**hergeleitet (Prosa)** — Was der Chat selbst nachgesehen hat:
- **DIM1/DIM2 aus den Definitionen.** Gerechnet mit k′ = r − 3m und ρ + dim S = 3m, wie ChatGPT §3.2. Daraus folgen ρ = 6m − r + g, n = 15m − 3r + g + d + e und s = h* + 39m − 8r + 2g + 3d + 3e. Mit x = 5r − 24m ergeben sich 5s = 3m − 8x + 10g + 15d + 15e + 5h* und v = n − s = x − g − 2d − 2e − h*. Beides stimmt.
- **Die Eliminationen von §6** stimmen mit meiner Handrechnung in `pruefung-chatgpt-abgleich-paket-17.md` überein.

**offen** — Zusammen mit dem Abgleich von Paket 17 sind Aussage, Kette und Definitionen der Steigung 402/83 von einem Nicht-Claude-Modell gegen die Prosa gelesen. Noch nicht unabhängig gelesen ist die transitive Basis aus Bestandssätzen. Ebenso fehlt ein Build außerhalb von Claude Code.
