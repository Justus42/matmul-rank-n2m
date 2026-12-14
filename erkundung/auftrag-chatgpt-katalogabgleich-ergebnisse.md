Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Abgleich der geprüften Ergebnisse mit Leaps in Bounds und Lille (14.12.2026)

Geschrieben vom Begleitchat. Justus gibt den Block unten an ChatGPT weiter.

```
Repo: github.com/Justus42/matmul-rank-n2m, Zweig main, Lesestand 57b3558b (nur lesen, keine Änderung, keine Kontaktaufnahme, keine Einreichung irgendwo).

Ein Ziel: Stelle fest, welche unserer nach Abschnitt 5 geprüften Ergebnisse zum Tensorrang bei Leaps in Bounds (leapsinbounds.org) und in Sedoglavics Katalog in Lille (fmm.univ-lille.fr) schon vermerkt sind und welche dort einen Eintrag verbessern würden. Alle sechs Permutationen eines Formats gelten als dasselbe Problem (⟨3,2,m⟩ = ⟨2,3,m⟩ usw.).

Quelle für unsere Ergebnisse: Tabelle in STATUS.md (Zeilen B-034 bis B-043) mit den dort genannten Palomar-IDs; Wortlaut der Sätze in lean/MatMulRank/ChallengePappus.lean (B-043, Registrierung bei Palomar steht noch aus) und den übrigen dort verlinkten Aussagen-Dateien. Nur Status „geprüft“ zählt; alles unter erkundung/ bleibt außen vor.

Teilfrage 1: Eine Tabelle, eine Zeile je Format (mindestens ⟨2,4,4⟩, ⟨2,3,7⟩, ⟨2,3,8⟩, ⟨2,3,13⟩ bis ⟨2,3,16⟩, dazu jedes Format, für das eine geprüfte Obergrenze 5m − ⌊m/16⌋ bzw. 5m − ⌊2m/25⌋ unter der besten Katalogzahl liegt; prüfe dafür m von 3 bis 30). Spalten: unser Wert (untere/obere Schranke oder exakt, Körperbedingung, Palomar-ID oder „ausstehend“), Leaps (Schranken, Körper der Definition, ob unser Eintrag schon genannt ist), Lille (beste Produktzahl, Koeffizientenring), Folgerung (schon vermerkt / Verbesserung / kein Eintrag vorhanden). Die Familienschranken und Steigungen (B-036, B-037, B-039 bis B-042, limit_bounds) nur in einem Absatz: Gibt es auf einer der beiden Seiten einen Ort für asymptotische Schranken?

Teilfrage 2: Wie nehmen die beiden Seiten Beiträge an (Leaps: Seite „Contributions“, Zertifikatsformat; Lille: Kontakt, verlangtes Format für Verfahren, etwa explizite Koeffizienten)? Knapp, mit Link.

Abbruchregel: Findest du für ein Format eine fremde Schranke, die einer unserer geprüften Aussagen widerspricht, brich ab und melde nur diesen Fund mit Quelle. Ist eine Seite nicht erreichbar, vermerke die Lücke und schätze nichts.

Form: eine Markdown-Datei, Dateiname erkundung/chatgpt-katalogabgleich-ergebnisse.md. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Jeder Absatz trägt eine Marke: hergeleitet / übernommen (Quelle) / offen. Nie „bewiesen“ oder „gelöst“. Abrufdatum zu jedem Link.
```
