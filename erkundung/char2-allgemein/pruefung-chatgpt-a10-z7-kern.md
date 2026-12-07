Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum Z7-Ausschluss der Dreipunkt-Familie von A₁₀

Gegenstand: `chatgpt-a10-z7-kern.md` (ChatGPT, Auftrag `auftrag-chatgpt-a10-z7-kern.md`), vom Begleitchat abgelegt.

**übernommen (Quelle)** — ChatGPT urteilt:

1. **K(n) mit Z7 ist für n = 11 bis 14 leer.** Begründet wird das über eine vollständig aufgezählte Obermenge, die nur den aktiven Träger eines zweidimensionalen Relationsraums klassifiziert. Steigungswerte und inaktive Inzidenzen sind dabei weggelassen. Einzeln:
   - **Lokale Rangtabelle:** Eine Gruppe mit genau einer aktiven Stelle ist unmöglich.
   - **Komplementregel (C)** für Vierergruppen: [f_i] = [f_j] genau dann, wenn [h_k] = [h_l].
   - **Trägerschranken T1 bis T5,** darunter M ≥ 9 aktive Stellen und das Rangbudget 19 ≤ 2H + p + 3(11 − M).
   - **h-Gleichheiten:** Freiwillige h-Gleichheiten unter aktiven Stellen werden vollständig durchlaufen.
2. **Die drei offenen Doppelgeradenfälle für n = 13** sind auch ohne Z7 leer, mit einer neuen Skalar-zuerst-Enumeration.
3. **K₀ = 0 für n = 13 und 14** folgt aus einer Quotientenzählung: Bei dim K₀ = 1 gilt n ≥ 15. Auch n = 15 ist ausgeschlossen.
4. **Folgerung:** Die reguläre Dreipunkt-Familie ohne Rohgeraden durch P_* ist in beiden Defekthaushalten leer, unter den übernommenen Eingängen. Über größere Träger, Sonderpunkte, Rohgeraden durch P_* und den ganzen A₁₀-Zweig sagt das nichts.

**hergeleitet (Prosa)** — Nachlauf durch den Chat:
- **Programme:** `active-final.cpp` (acht Aufrufe) und `double2.cpp` (sechs Aufrufe) habe ich kompiliert und ausgeführt. Die Ausgabe ist zeichengleich mit der abgedruckten. Ich habe die Zeitgrenze von 25 bzw. 15 auf 120 Sekunden angehoben; kein Zweig erreicht sie, die Ergebnisse hängen also nicht von der Laufzeit ab.
- **T5:** Den Gedankengang habe ich nachvollzogen. Aktive Stellen sitzen nur an hohen Gruppen (Beitrag höchstens zwei) und an Paarorten (Beitrag eins). Jede inaktive Stelle erhöht an jedem ihrer drei Punkte den Rang um höchstens eins. Die Blöcke müssen zusammen Dimension 19 erreichen.
- **Einordnung:** Opus hat in der ersten Gegenlesung verlangt, nicht festgelegte h-Klassen vollständig zu ergänzen. Das deckt ChatGPT mit `req` und `opt` ab. Die Tabelle in §1.2 ist schärfer als Opus' Schwelle („höchstens zwei aktive Stellen“).

**hergeleitet (Prosa)** — Bewertung: Das ist der erste vollständige Ausschluss eines ganzen Kartentyps von A₁₀, und er kommt über ein einheitliches Argument statt über Zahlentypen. Er hängt aber an neuen, nicht gegengelesenen Schritten: (C), T1 bis T5, der Vollständigkeit der Enumeration und der Quotientenzählung §4. Die Gegenlesung durch Opus ist beauftragt (`claude/auftrag-opus-gegenlesung-a10-z7.md`).

**offen** — Nicht nachgeprüft habe ich §1.2 bis §1.4 im Einzelnen, den Code Zeile für Zeile und §4. Die übrigen Karten von A₁₀ bleiben offen: größere Träger, Sonderpunkte, P_*, Rohgeraden durch P_*, Nichtinzidenz und unreine Stellen.
