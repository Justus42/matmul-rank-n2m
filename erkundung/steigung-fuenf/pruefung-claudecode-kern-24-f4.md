Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-kern-24-f4.md` (Pull Request 776)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-kern-24-f4.md`, auf dem Zweig `claude/steigung-fuenf-auftrag-p4ka3f` bei `d07e7a8`, mit fünf Skripten und zwei Rahmendateien der HK-Kontrollen. SHA-256 des Berichts beginnt mit `3a5c613536f32745`. Gelesen: Zusammenfassung im Chat, Urteil, §2.2, §4 und §6. Skripte nicht nachgerechnet; die SAT-Läufe dauern Minuten bis zu einem vollen Rechenblock.

## Ergebnis

**übernommen (Quelle)** —
1. **Nicht entschieden:** Die Rechnung fand für den Kern m = 24, ℓ = 25 über F₄ weder einen Widerspruch noch einen Rahmen.
2. **Was die exakte Reduktion entscheidet:**
   - Kein Rahmen mit Zeilen nur in den drei F₂-rationalen y-Punkten. Grund: Die erzwungenen Teile K_12 = K_13 ≠ 0 enthalten keinen reinen Vektor. Das ist schärfer als PR #768, weil die Spalten hier über F₄ frei sind.
   - Jeder Rahmen braucht alle fünf y-Punkte, mit 8, 12, 8, 4, 4 ≤ f_y ≤ 26, 30, 26, 22, 22. Die Galois-Wirkung erlaubt o. B. d. A. f_12 ≤ f_13, mehr nicht.
   - Bis auf einen Rest der Dimension 6 zerfällt das Problem in vier gleiche lokale Stücke der Dimension 22, eines je Sechserkern. Die Einschränkung auf eine Gruppe ist ein fester exakter Sechserkern.
3. **Positivkontrolle nur eingeschränkt:** HK4 und HK5 über F₄ werden gefunden, wenn die y-Punkte auf F₂ beschränkt sind; volle Brent-Prüfung fehlerfrei. Mit allen fünf y-Punkten gibt es nach 17 bis 25 Minuten kein Ergebnis. Bei vorgegebenen Etiketten löst dieselbe Kodierung HK5 in 0,1 s. Die Schwierigkeit liegt in der Wahl der Etiketten (y_s, x_s).
4. **Größe:** Die Kern-Instanz hätte 7,9 Millionen Variablen und 31,9 Millionen Klauseln, rund 76-mal HK5. Sie wurde nicht gelöst. Claude Code hält die Entscheidung mit dieser Methode für aussichtslos und empfiehlt keinen großen Rechenlauf.
5. **Was eine Entscheidung bräuchte (§6):** zuerst eine strukturelle Aussage. Etwa: Ein Rahmen ist o. B. d. A. mit der Zerlegung V_loc ⊕ Rest verträglich. Oder eine Rangschranke für die Zerlegung Id_V = Σ M_{xy}. Erst danach wird die Rechnung klein.
6. **Verbrauch:** zwei Rechenblöcke, keine Subagenten, keine Fremdmodelle. python-sat (MIT) per pip installiert und nur aufgerufen.

## Einordnung

**hergeleitet (Prosa)** —
- **Der Test ist nicht billig, wie gedacht.** Die Methode scheitert schon an den Positivkontrollen mit allen fünf y-Punkten, und der Kern braucht nachweislich alle fünf. Ein „kein Ergebnis“ am Kern hätte also nichts bedeutet. Es war richtig, die große Instanz nicht zu starten.
- **Gewinn trotzdem:** Erstens ist F₂-Rationalität der Zeilen ausgeschlossen; jeder Rahmen müsste echte F₄-Punkte benutzen. Zweitens ist die lokale Struktur jetzt explizit (vier Stücke der Dimension 22, Rest 6).
- **Eine „ja“-Antwort bleibt unwahrscheinlich, eine „nein“-Antwort brächte für die Steigung wenig.** Ein „ja“ wäre ein Gegenbeispiel zur Hopcroft–Kerr-Aussage über F₄. Ein „nein“ zeigte nur, dass (KR) diesen einen Kern ausschließt, nicht K₀. Daher sollte kein weiterer Rechenblock ohne strukturelle Aussage laufen.
- **Die strukturelle Aussage aus Punkt 5 ist selbst ein Schritt zum skalierenden Satz.** Lassen sich Rahmen entlang direkter Summen von Blockkernen lokalisieren, wird die Frage für den Kern 25m/24 zu einer Frage an einen Sechserkern plus ein Rang-2-Paar. Das ist genau die Form, die ein Beweis von K₀ über Induktion nach Blocksummen bräuchte.

**offen** — Existenz eines Rahmens über F₄; Lokalisierbarkeit von Rahmen entlang der Zerlegung V_loc ⊕ Rest; ob die eingeschränkten Sechserkerne über F₄ einen Rahmen tragen.
