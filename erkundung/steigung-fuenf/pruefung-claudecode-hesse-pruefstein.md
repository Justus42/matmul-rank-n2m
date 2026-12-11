Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zum Hesse-Prüfstein (`claudecode-hesse-pruefstein.md` und `.py`, PR #946)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code (Sonnet). Das Programm habe ich nicht gelesen und nicht ausgeführt.

**übernommen (Quelle)** — Im lokalen Modell gibt es zur Hesse-Konfiguration Blockdaten mit zwölf unabhängigen Klassen modulo V_I. Das gilt erst ab dim W ≥ 14; für die verlangten k = 2 bis 6 gibt es aus Dimensionsgründen keine Lösung.

- Die 54 Gleichungen haben Rang 40, erwartet war 42. Der Grund für die zwei zusätzlichen Abhängigkeiten ist offen.
- Die universelle Lösung (dim W_I = 20) hat b_I = 30, σ_a = σ_c = 0, σ_b = 18 und ε = 18. Das ist das obere Ende des Fensters aus FC §5. Für 14 ≤ w ≤ 19 ist σ_a = 20 − w > 0.
- Gegenprobe mit Zufallsgeraden: über F₁₃ immer gescheitert, über F₇ dreimal bestanden mit b_I = 21. Die Gegenprobe über F₇ ist aber nicht generisch, wegen der vielen Mehrfachpunkte.
- Offengelegt:
  - Das Modell setzt V := V_I, also ist σ_c = 0 durch die Konstruktion.
  - Die Blocktreue ist als blockweise Gleichungen plus direkte Blocksumme gelesen.
  - Über F₇ und F₁₃ gibt es keine überall zulässige Karte g. Deshalb sind die σ-Werte mit Formeln berechnet und über F₄₃ direkt bestätigt.

**hergeleitet (Prosa)** — Nach Fables Deutung in FC §5 ist das der Fall „Lösung“: Auf Relationsebene und lokal schließt nichts die Hesse-Pakete aus, auch nicht der lokale Schlupf. Zwei Einschränkungen gelten: σ_c = 0 ist durch die Modellierung erzwungen, nicht gemessen, und σ_b = 18 ist lokal positiv, was global durch Terme außerhalb I ausgeglichen werden kann (FC §2, Punkt 3). Die Aussage ist also: Ein lokales Argument ohne T und N kann Hesse nicht ausschließen. Das stützt FC §3. Nach dem Plan in `claude/fable-forschungsrichtung.md` §3 folgt genau ein Beweisversuch an (NL₀) mit T-Transport. Schließt er nicht, ruht der Moonshot.

**offen** — Die zwei zusätzlichen Abhängigkeiten im Gleichungssystem, die Lesart der Blocktreue und die Frage, ob die lokalen Daten zu einem globalen V passen.
