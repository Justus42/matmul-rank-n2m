Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-a9-groebner.md` (Pull Request 745)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-a9-groebner.md`, Lesestand `d8fa5ff`. SHA-256 der Datei beginnt mit `ab63e17eeabc14f8`. Gelesen: Urteil, §0 und die Zusammenfassung im Chat. Skript, Eingabedateien und Kofaktoren nicht nachgerechnet.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein Zertifikat für Fassung V oder Fassung R als Ganzes.** Werkzeuge: Singular 4.3.2 und msolve 0.6.5, per apt installiert, Kontrollbeispiel in Charakteristik 2 bestanden.
2. **Fassung V:** 1554 Variablen und 2984 Gleichungen in der Brent-Form, 367 und 602 je Blockgestalt in der Blockform. Schon die kleinste Teilfamilie (festes Blocksystem B*, eine Ω-Gerade, freie Operatoren, 70 Variablen) schließt in 300 s nicht ab, ebenso ein von Hand eliminiertes Paarsystem mit 19 Variablen. Mit zufällig festgelegten Operatoren liegt die 1 im Ideal; das sagt über echte Lösungen nichts.
3. **Fassung R** nur unvollständig aufgestellt: Typ I bis III und (S3) bis (S20) fehlen, weil die nötigen Abschnitte nicht auf der Leseliste standen. Das System ist dadurch nur schwächer.
4. **Teilergebnis auf B*:** Mit den Prosa-Folgerungen (C6), dim D = 1 und ρ = 3 lassen sich die Operatoren eliminieren. Über jedem Körper der Charakteristik 2 hat B* genau sieben nichtdefekte Geraden und keine zwei defekten Geraden mit gleichem D⁺, also höchstens acht Ω-Geraden statt zehn. Das bestätigt `claudecode-c4-blocksysteme.md` §3.4 für alle Erweiterungskörper. Drei von vier Kartenfällen haben Kofaktoren, in Python nachgerechnet; im vierten nur die Basis [1] von msolve, Kofaktoren fehlen.
5. **Verbrauch:** zwei Rechenblöcke, etwa 25 und 17 Minuten; keine Subagenten, keine Fremdmodelle.

## Einordnung

**hergeleitet (Prosa)** —
- **Der direkte Gröbner-Weg trägt in dieser Form nicht.** Selbst kleine Teilfamilien mit freien Operatoren sind zu groß. Rechenbar wurde es erst, nachdem Prosa-Folgerungen die Operatoren eliminiert hatten.
- **Das Teilergebnis betrifft nur das Beispiel B*,** also ein einzelnes Blocksystem in einem einzelnen Spektralprofil. Für den Ausschluss von A₉ bringt es nichts Neues; es schärft nur das Gegenbeispiel aus PR #712.
- **Was bleibt:** Gröbner-Rechnungen lohnen sich auf kleinen, schon reduzierten Teilsystemen, nicht als Ersatz für die Reduktion. Ein sinnvoller Einsatz wäre später das lokale System einer einzelnen Spektralklasse, etwa der Klasse (4,12), sobald die Prosa es klein genug gemacht hat.
- **Kein Versuchseintrag jetzt:** Die Rechnung ist eine Machbarkeitsprobe, kein gescheiterter Beweisansatz. Ein Eintrag in `versuche/` wäre angebracht, wenn ein weiterer Anlauf mit eliminierten Operatoren auch nicht trägt.

**offen** — Kofaktoren für den vierten Kartenfall. Ob die Elimination der Operatoren aus R sich auf V übertragen lässt.
