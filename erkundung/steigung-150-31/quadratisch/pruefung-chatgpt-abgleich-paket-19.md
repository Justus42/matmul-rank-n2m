Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPTs Aussagen-Abgleich zu Lean-Paket 19 (Bündel)

Gegenstand: `chatgpt-abgleich-paket-19.md` (ChatGPT, Auftrag `../auftrag-chatgpt-abgleich-paket-19.md`, Lesestand `main` bei `87fdc02`). Von Justus übergeben, vom Begleitchat unverändert abgelegt.

**übernommen (Quelle)** — ChatGPTs Urteile:

| Kontrollpunkt | Urteil |
|---|---|
| 1 Aussagen | stimmt überein |
| 2 Definitionen | stimmt überein |
| 3 Solution und Comparator | stimmt überein |
| 4 Fallunterscheidung und Satzköpfe | stimmt überein |
| 5 Bericht | stimmt überein im nachprüfbaren Umfang; transitiver Import-Abschluss nicht selbst nachgerechnet |

Dazu ein Zusatzhinweis zur Vorarbeit: Das Wort „stärker“ für die Steigung ab m ≥ 32 gilt für die rationalen Schranken; nach dem Aufrunden gibt es Gleichstände. ChatGPT legt seine Leseabweichungen offen: bei einigen Dateien etwas mehr Zeilen als verlangt, keine ausgeschlossene Datei geöffnet.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- Die wörtlich zitierten Satzköpfe und Zeilennummern stimmen mit meiner Lesenotiz `pruefung-paket-19.md` überein.
- Die Restklassenrechnung (k ≥ 2 aus m ≥ 12; 5·(24k + 11) = 24m + 7; 5·(24k + 16) = 24m + 8) stimmt mit meiner Rechnung.
- Zusatzhinweis nachgerechnet: 1647/340 − 24/5 = 3/68, und (3/68)·m > 7/5 genau für m ≥ 32. Für die aufgerundeten Schranken an R habe ich m = 12 bis 199 durchgerechnet: Die Steigung ist für m ≤ 31 nie besser als Yang + 1, ab 32 nie schlechter. Gleichstand gibt es unter anderem bei m = 12, 17, 33 und 46. Die Vorarbeit `erkundung/stufe14-vorbereitung.md` §1 ist entsprechend berichtigt.
- Der offene Punkt „Gleichheit der 17 Kettendateien mit einem anderen Zweig“ ist in meiner Lesenotiz zu Paket 19 bereits nachgeholt (blobgleich mit `stufe13`).

**hergeleitet (Prosa)** — Bewertung: Damit ist Punkt 3 der Reihenfolge in §4 der Vorarbeit erfüllt. Die Aussagen sind von einem Modell außerhalb der Claude-Familie gelesen, unabhängig von der Prüfung, die eine Stufe 14 nach Abschnitt 5 verlangt.

**offen** — Kein Lean- oder Comparator-Lauf, weder von ChatGPT noch vom Chat. Die Beweise der sieben Bausteine sind nicht Gegenstand. Offen bleibt Voraussetzung 1: Stufe 13 beendet, B-039 geprüft, `stufe13` auf `main`.
