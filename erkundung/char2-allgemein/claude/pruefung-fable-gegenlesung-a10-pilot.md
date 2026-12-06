Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Fables Gegenlesung des A₁₀-Piloten und Überdeckungsplan

Gegenstand: `fable-gegenlesung-a10-pilot.md` (Fable in Claude Code, PR #604). Gelesen wird `../chatgpt-a10-pilot.md`.

**übernommen (Quelle)** — Fable urteilt bei den Kontrollpunkten 1 bis 6 **trägt**: Dreipunkt-Lemma, G1 bis G6, Vollständigkeit der Enumeration. Dazu kommt ein unabhängiger Nachbau in Python, der über alle beschrifteten Typen auch ohne Symmetriereduktion läuft und ebenfalls kein Blatt findet. G5c hat Fable auf einem zweiten Weg hergeleitet und an Stichproben über F₁₃ verglichen. Für den Ausschluss ist allein die Klassenregel tragend: Jede Stelle liegt in höchstens einer h-Paarung. G7, die Schranke von fünf Paarungen und m ≤ 13 sind entbehrlich.

Zum Überdeckungsplan (§7):
- **Neue Hilfsaussagen:** sieben, Z1 bis Z7. Sie sind nicht gegengelesen.
- **Weitere Charts:** neun Kartentypen mit Einschätzung. Eine grobe Zählung ergibt 10⁵ bis 10⁶ Zahlentypen. Einzeln ist das nicht abzuarbeiten.
- **Hoffnung:** Weil die Leere nur an lokalen Gleichheiten und der Klassenregel hängt, könnte ein Prosa-Argument die ganze Dreipunkt-Familie ohne Geraden durch P_* auf einmal erledigen.
- **Ohne gemeinsamen Gesichtspunkt** bleiben unter anderem die Lagen mit s_ω ≠ 0 im Zweig D = Fk. Dafür fehlt nach Fable ein eigener Gedanke.

**hergeleitet (Prosa)** — Die beiden C++-Programme von ChatGPT hatte der Chat schon für `../pruefung-chatgpt-a10-pilot.md` zeichengleich nachgelaufen; Fable kommt auf dieselbe Ausgabe. Fables eigene Skripte (Anhang B, C) hat der Chat nicht nachgelaufen, sie laufen mehrere Minuten.

**offen** — Z1 bis Z7 sind nicht gegengelesen. Der Pilot-Ausschluss ist damit von zwei Modellfamilien getragen, A₁₀ als Ganzes aber weit offen. Der nächste sinnvolle Schritt ist kein weiterer einzelner Chart, sondern die Suche nach dem einheitlichen Argument aus Fable §7.6.
