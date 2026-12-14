Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Flip-Graph über GF(3) und GF(2) bei m = 25 bis 30 (Claude Code, 14.12.2026)

Zu PR #1164 (`erkundung/flipgraph/`, Bericht `bericht.md`, Laufprotokoll `laufprotokoll.md`). Gelesen hat der Begleitchat die Zusammenfassung der Sitzung und die Dateiliste des Pull Requests.

## Ergebnis

**übernommen (Claude Code).**

- Kein Treffer. In beiden Körpern ist die beste Länge die Startlänge: GF(3) 123, 128, 133, 138, 148 für m = 25, 26, 27, 28, 30; GF(2) je eins mehr.
- Aufwand: vier Blöcke zu je 30 Minuten auf vier Kernen, rund 37,6 Mrd. Flips, keine Subagenten, keine Fremdmodelle. Die Brent-Prüfung im Programm hat nie angeschlagen.
- Kontrollen: ⟨3,2,3⟩ von 18 auf 15 in beiden Körpern; ein eingefügter überflüssiger Summand wird über GF(3) immer entfernt, über GF(2) bei einem von vier Startwerten nicht.
- Literatur: Für m = 25 bis 30 ist kein kürzeres Verfahren veröffentlicht.

## Was der Begleitchat nachgesehen hat

**hergeleitet (Rechnung des Begleitchats).**

- **m = 29 fehlt.** Der Pull Request enthält keine Protokolle zu m = 29, die Tabelle der Sitzung auch nicht.
- **Ziele an der Untergrenze.** Nach B-043 (`lower_all`, 165m ≤ 34R über jedem Körper) gilt R(25) ≥ 122, R(26) ≥ 127, R(27) ≥ 132, R(28) ≥ 136 und R(30) ≥ 146. Die Spalte „nötig für Steigung unter 54/11“ (122, 127, 132, 137, 147) liegt bei m = 25, 26 und 27 genau auf der geprüften Untergrenze. Ein Treffer dort hätte also zugleich den exakten Rang bestimmt. Das erklärt auch, warum die Suche schwer ist: Gesucht wurden extreme Verfahren, nicht nur kürzere.
- **Der Vorschlag „direkte Suche bei m = 13 unter 64“ ist ausgeschlossen.** Nach B-043 gilt R(13) ≥ 64 über jedem Körper (aus `lower_all`: 165·13/34 > 63). Ein Verfahren mit 63 Summanden gibt es nicht. Ebenso sind 126 Summanden bei m = 26 ausgeschlossen (Untergrenze 127).

## Einschätzung

**hergeleitet (Prosa).** Das negative Ergebnis ist schwach (acht Kernstunden), aber sauber protokolliert. Weitere Laufzeit an denselben Stellen lohnt nach Ansicht des Begleitchats nicht, weil die Ziele bei m = 25 bis 27 genau auf der geprüften Untergrenze liegen. Sinnvoller wäre: m = 28 und 30 mit den schon erzeugten Startpunkten, wo das Ziel eine Einheit über der Untergrenze liegt, oder die Musteranalyse (Übergabe, Nächste Schritte 3).

**offen.** m = 29; GF(4) als Startkörper für Charakteristik 2; die nicht durchsuchten GF(3)-Startpunkte für m = 28 und 30.
