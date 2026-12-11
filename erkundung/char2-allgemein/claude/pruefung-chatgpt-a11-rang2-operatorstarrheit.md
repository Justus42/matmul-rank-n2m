Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a11-rang2-operatorstarrheit.md` (Globale Operatorstarrheit IV, A₁₁, Rang zwei)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Text ganz. Das Programm aus Anhang A wurde einmal neu ausgeführt.

## Inhalt

**übernommen (Quelle)** — ChatGPT setzt den eigenen Forschungsangriff fort, jetzt für den Rang-zwei-Typ der Ergänzungsmatrix M im A₁₁-Frobeniusrahmen (L = 17, Charakteristik 2). Behauptet werden:

- **R2.1:** M = ℓ·M₀ mit konstantem M₀ ist ausgeschlossen, für alle u_Ω.
- **R2.2 und R2.3:** Ist det M irreduzibel, gibt es die Normalform M = [[X₀, X₁], [X₁, X₂]]. Modulo Eichung beschreiben zwei binäre Septiken A₇ und B₇ die gemischte Präsentation exakt, und (A₇, B₇) = 0 ist ausgeschlossen.
- **R2.4 und R2.5:** ein reziproker Test für Sekanten und Tangenten. Im teilerfremden Fall gibt es höchstens 22 Sekanten und 4 Tangenten. Hat die Kurve eine gemeinsame Komponente mit ihrer Transponierten, liegen die Geraden in einem Büschel.
- **R2.6:** ein Beispiel mit A₇ = s⁷ und B₇ = t⁷. Es hat 19 zulässige Sekanten, Kubikrang 10 und Θ-Rang 12. Grad- und Θ-Filter schließen also allein nicht.
- **R2.7:** Für u_Ω = 8 ist d_q ∈ {7, 8}. Bei d_q = 7 ist der Tz-Rang genau 9, und es gilt ein rahmeninvarianter Graphentest (11).

Kein Ausschluss des Rang-zwei-Typs insgesamt und kein Ausschluss von A₁₁. Offen bleiben der glatte Koniktyp mit d_q = 8, zwei verschiedene Geraden und der nichtskalare Doppelgeradentyp.

## Im Begleitchat nachgerechnet

**hergeleitet (Prosa)**

- **R2.1, Formel (2):** Es ist D_j = Σ n_i²(A_{ji} n₂² + C_{ji} n₁²) + n₁n₂ Σ B_{ji} n_i². Der erste Teil ist in Charakteristik 2 ein Quadrat Q_j². Der zweite ist n₁n₂·R_j², wobei R_j die Wurzeln aus dem algebraischen Abschluss benutzt. Daraus folgt ∇D_j = R_j² ∇(n₁n₂), weil die Ableitung eines Quadrats null ist. Die Gradienten von D₁ und D₂ sind also überall abhängig, und jeder isolierte gemeinsame Punkt hat Schnittvielfachheit mindestens 2.
- **R2.1, Bedingung (1):** Für n ∝ (1,0,0) gilt sie trivial, sonst über P = (0, n₂, n₁), das in Charakteristik 2 auf L liegt.
- **R2.1, Tabelle:** Auf Gcd = 0 ist der Kubikrang höchstens 10 − dim P_{3−d}, außerhalb gibt es höchstens ⌊(4−d)²/2⌋ Punkte. Für d = 0, 1, 2, 3 ergibt das 8, 8, 9, 9, jeweils < 10.
- **R2.7, (10):** Die Matrix a⊗b + b⊗a ist symmetrisch, und ihre Diagonale ist in Charakteristik 2 null. Die Einträge außerhalb der Diagonale sind die Komponenten von n. Die H-Projektion von Tz hat deshalb die Koordinaten λ n_k n_j², also neun der zehn Kubikmonome; es fehlt n₀n₁n₂. Bei Kubikrang 10 haben diese neun Spalten Rang 9. Mit Q5 folgt dim Z = 3d_q − 12 ≥ 9, also d_q ∈ {7, 8}. Q5 ist hier übernommen.
- **R2.6, Programm:** Neu ausgeführt, Ausgabe zeichengleich mit Anhang B: 45 Wurzeln, 9 Fixpunkte, 19 Sekanten, Kubikrang 10, Θ-Rang 12, Paarrang 19 bzw. 12 auf der Auswahl, gemischter Tz-Rang 13 bzw. 12. Das ist ein zweiter Lauf desselben Codes, keine unabhängige Implementierung.

## Nicht nachgerechnet

**offen**

- in R2.1 der Ausschluss der Proportionalität von D₁ und D₂ über Θ und Eichung;
- R2.3, also die Eichung und der Rang 16 der Abbildung auf die Septiken;
- R2.4, die Äquivalenz für Tangenten über die doppelte Nullstelle von J₉;
- R2.5, die Klassifikation in teilerfremd, Quadrat und Graph sowie die Diagonallängen;
- die Rahmeninvarianz von (11).

**offen** — Auf den Dateinamen achten: In §0 steht, dass der Vorgängerbericht beim genannten Commit nicht vorlag. Er liegt inzwischen über PR #921 auf `main`.

## Einordnung

**hergeleitet (Prosa)** — R2.6 ist der wertvollste Befund, weil er negativ ist. Er zeigt an einem exakten Datensatz, dass zwölf Geraden mit vollem Θ-Rang lokal möglich sind. Ein Ausschluss im glatten Fall muss also den Paar- oder Operatorrang einbeziehen. Der Datensatz hat Tz-Rang 12 und schließt damit d_q = 7 aus. Der Fall d_q = 8 ist die Hauptlücke, wie der Text selbst sagt. Nächster sinnvoller Test laut Text: Katalog und Graphentest mit dem Paarraumtest Q4 verbinden. Das ist eine Rechnung über endlichen Körpern, also Arbeit für Claude Code und nicht für den ChatGPT-Chat.
