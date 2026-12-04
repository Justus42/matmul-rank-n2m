Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-35 (Lesung der zusammengeführten Fassung A7 zu N₂ = 3 in Charakteristik 2)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-35-char2-n2-drei-fassung.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C35). Die Datei ist unverändert abgelegt, so wie Justus sie übergeben hat. Gelesen hat sie der Chat außerhalb der Stufen am 04.12.2026. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis:** C35 bestätigt den größten Teil von A7. Das sind die sechs Befunde aus C33, die drei Abweichungen in A7 §12, die Teilerliste, Hilfssatz 16a, die Sonderregeln T, E1 und E2 sowie die Eingänge aus A7 §14 im Rahmen von N₂ = 3. C35 findet drei weitere Stellen und repariert jede lokal. Die Schwellen werden dabei nicht überschritten:

1. **A7 §9.3(b):** Die Ordnungen der Quartiken (1,2,2) und (2,1,2) stammen aus A4 §2.1 und C33 §5.2 und sind nicht gerechtfertigt. Ersatz durch (35.3)–(35.7):
   - Fall c₁ ≠ 0: Die Ordnungen (0,2,2) und (2,2,2) ergeben die Zahlen 8, 4, 6, 3.
   - Fall c₁ = 0: M₁ = Z(aZ + bY) ergibt |S| ≤ 2 + 2·3 = 8.
   - Claude Code hatte diese Lücke in A4 schon gemeldet. A7 hat sie aber nicht vollständig repariert.
2. **A7 §6.5, nichtkollinearer Jordan-Fall:** Der Teilbarkeitsschluss für die Gerade q₁p* überträgt sich nicht aus dem kollinearen Fall. Ein Gegenbeispiel auf Polynomebene zeigt das. Die Ersatzschranke ist on(q₁p*) ≤ 3 statt 2, siehe (35.10). Die eigene Aufzählung ergibt unverändert [8,8,7,8,9] gegen die Schwelle 10.
3. **Skript Teil E:** Der maximale GCD-Grad fehlt, weil `dmax = min(pair) − 1` gesetzt ist. Mit diesem Grad steigt bei diag, D = Z′, c₂ = 0 der Höchstwert von 7 auf 8. Das liegt unter der Schwelle 9. Satz 17, D = Z′ mit beiden Koeffizienten, bleibt genau bei 8.

C35 empfiehlt, die drei Korrekturen einzuarbeiten und das Originalskript neu laufen zu lassen. Erst danach soll freigegeben werden. ChatGPT konnte das Originalskript nicht ausführen. Die SHA-256 stimmt.

## Vom Chat nachgerechnet

- **(35.3):** M̃_i = ZY·N_i mit N₁ = M₂L̃₃ + C_{w₂} und N₂ = M₁L̃₃ + C_{w₁}. Daraus folgen N₁(q₂) = uM₂(q₂) und im Fall c₁ ≠ 0 M₂(q₂) = 0.
- **(35.5):** Der gemeinsame Teiler von F und G ist Y^a Z^b mit a ∈ {0,1} und b ∈ {0,2}.
- **Bézout-Zahlen:**
  - 16 − 4 − 4 = 8
  - 9 − 1 − 4 = 4
  - 2 + 4 = 6
  - 2 + 1 = 3
- **Fall c₁ = 0:** M₁ hat in q₂ die Ordnung 2 und verschwindet in q₃. Daher ist M₁ = Z(aZ + bY), und F = Z²(c(aZ + bY)² + αZY) mit gemischtem Koeffizienten α ≠ 0. Auf jeder der höchstens zwei Geraden liegen höchstens 3 Punkte.
- **(35.10):** 6 − ⌈4/2⌉ − 1 = 3.
- **Polynombeispiel in §4.3:** L = X + Y, Q₃ = XL, C_{v₂} = YZL. Q₃ teilt C_{v₂} nicht, denn X ∤ YZ.

## Nur gelesen

- Die Stichproben zu den Regeln T, E1 und E2.
- §6, die Eingänge.
- Die ergänzende Aufzählung im Anhang. Ihr Code steht vollständig in der Datei, gelaufen ist er im Chat nicht.

## Stand N₂ = 3

Eine zusammengeführte Fassung liegt vor, A7. Zwei Lesungen durch ein anderes Modell als den Autor gibt es: C33 zur alten Kette und C35 zu A7. Noch einzuarbeiten sind die drei lokalen Korrekturen aus C35 sowie ein neuer Lauf des Originalskripts. Bis dahin ist N₂ = 3 offen.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor. Der Lesestand nennt den Main-SHA.
