Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Gibt es in 𝔐 einen Block mit e = 4 und ℓ ≤ 27?

Dein letzter Lauf (`claude/fable-schranke-14.md`, beigelegt) hat Satz K, Satz L und fünf Bedingungen für e = 4 geliefert. Seitdem ist Folgendes passiert. Einzelheiten stehen in der beigelegten Lesenotiz §13 bis §16.

- **Gegenlesung von K und L (ChatGPT):** Beide Sätze tragen mit lokalen Reparaturen.
  - Bei K ist die pauschale Unabhängigkeit von Verlustformen mit verschiedenen Zweierträgern falsch. Gegenbeispiel: drei Terme durch dasselbe Paar reiner Punkte, λ₁₂ + λ₂₃ = λ₁₃. Addiert werden dürfen nur termdisjunkte Verlustgruppen. Die Ausschlüsse kommen damit aus.
  - V3 gilt nur als Untergrenze 2j − q − 1.
  - Zwei restunabhängige Spalten je Gerade gibt es nur, wenn am Punkt genau zwei Geraden liegen.
  - Die Zeile UP, UP, P2 wird über vier Tripeltypen geschlossen.
  - K braucht e = 2 an keiner Stelle.
  - Bei L fehlte im letzten Fall von ℓ = 13 der Zweig „kein P_i trägt α“; auch er scheitert am Budget.
- **T13 (ChatGPT, vom Begleitchat reproduziert):** Mit deinen Bedingungen, K als Eingabe, ist das Profilproblem für ℓ = 9 bis 13 vollständig aufgezählt und unerfüllbar. Ausgeschlossen wurden dabei:
  - der Fall dreimal (2, 1) bei ℓ = 12 durch erzwungene Geradenvereinigung,
  - zwei Profile bei ℓ = 13 durch das Schnittbudget.
- **T15:** Bei ℓ = 14 bestehen 41 Gradprofile, alle mit Rangsummen (5, 6, 6). Der 64er ist eines davon. Die Filter sind also nicht scharf; „bei e = 2 ist nichts mehr zu finden“ folgt aus ihnen nicht.
- **e = 4, ℓ = 27 mit GKS-Filter (ChatGPT):** 500 Kandidaten über GF(11), alle B1- und H-geprüft. 124 scheitern an GKS. Die übrigen 376 haben alle x = 3 (zwei davon vom Begleitchat nachgerechnet).
  - Ursache ist ein gesättigtes Netz aus neun Geraden. Die lokalen Räume haben eine gemeinsame Gewichtslinie J, die in jedem W_τ liegt. Die skalare Inzidenzmatrix der Normalenrelationen hat Rang 6 statt 9. Das ergibt (9 − 6)·dim J = 3 geradenübergreifende Schlupfformen.
  - GKS sieht das nicht, deine fünf Bedingungen aus §5 auch nicht.
  - Alle 500 stammen aus unmutierten Neun-Geraden-Netzen. Die Familie mit neuen Punkten lieferte keinen tragfähigen Kandidaten. Das ist eine Diagnose dieses Netzes, kein Ausschluss von (4, 27).
- Die Zeugen bei (4, 27) und (4, 26) aus dem früheren Lauf scheitern wie von dir beschrieben: an Bedingung 1 beziehungsweise 4.

Zur Einordnung: Bei e = 4 entspricht ℓ = 28 genau 64/13. Jeder Block mit ℓ ≤ 27 läge darunter, ℓ = 27 etwa bei 123/25.

## Die Frage

Gibt es in 𝔐 einen Block mit e = 4 und ℓ ≤ 27?

- Zeige entweder, dass es keinen gibt, also ℓ ≥ 28 oder allgemeiner ℓ ≥ 7e.
- Oder finde die Stelle, an der ein solcher Beweis notwendig scheitert. Leite daraus einen Bauplan ab, den ChatGPT gezielt bauen kann: Rangprofil, Inzidenz, welche Geraden ungesättigt bleiben und warum keine gemeinsame Linie entsteht.

Wie du vorgehst, entscheidest du. Brauchbar sind auch Teilergebnisse. Beispiele:

- ein Satz, der den Defekt der gemeinsamen Linie allgemein als Untergrenze für x fasst,
- der Ausschluss aller gesättigten Konfigurationen,
- ℓ ≥ 28 unter einer klar benannten Zusatzannahme.

Zweitens, kürzer: Ist der Defekt der gemeinsamen Linie ein bekanntes Phänomen? In Frage kommen gewichtete Inzidenz-Hebungen nach Whiteley oder eine Maxwell-Bilanz. Wenn ja, unter welchem Namen?

Prüfe deine Behauptungen, wo möglich, an den beigelegten Daten. Entscheidbare Rechenschritte formuliere als endliche Tests für ChatGPT, höchstens drei, jeder mit einem Ziel.

## Form

Markdown. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Das Ergebnis steht vorn. Absätze tragen die Marken „hergeleitet“, „übernommen“, „gerechnet (Hand)“, „vermutet“ oder „offen“. Nie „bewiesen“ oder „gelöst“. Am Ende eine Liste der Lücken.

## Beigelegte Dateien (unter `erkundung/steigung-fuenf/pappus/`)

1. `claude/fable-schranke-14.md` (dein letzter Lauf)
2. `begleitchat-lesenotiz-fable-dichte-bloecke.md` (Lesenotiz, besonders §13 bis §16)
3. `chatgpt-gegenlesung-satz-k-l.md`
4. `chatgpt-t13-aufzaehlung.md`
5. `chatgpt-gks27-hyperplane.md`
6. `chatgpt-gks27-best-smallcore.json` (x = 3, gesättigtes Netz)
7. `chatgpt-g2-e4-unter-28.md`
8. `chatgpt-g2-e4-coupled-11-27.json` (x = 1)
9. `chatgpt-whiteley-geradenkomponenten.md` (GKS)
10. `chatgpt-g2-unter-14-best-7-14-714.json` (64er, x = 0, zum Vergleich)
