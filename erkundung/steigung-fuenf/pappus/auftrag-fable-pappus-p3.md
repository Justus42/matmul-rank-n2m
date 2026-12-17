Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable (Claude-App, Denkstufe hoch): Pappus-artige Verfahren jenseits von ⟨3,2,m⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Stand `main`.

## Frage

Bei ⟨3,2,m⟩ haben Pappus-Konfigurationen und dein Konstruktionssatz Verfahren unter 5m geliefert, bis zur Steigung 54/11 (B-043). Gibt es ein verwandtes Prinzip für **⟨4,2,m⟩** oder **⟨3,3,m⟩**, das unter den besten bekannten Obergrenzen liegt?

## Messlatte

Aus `erkundung/format-npm/chatgpt-benchmark-obergrenzen.md`, Kataloge Lille, MMC, Perminov, AlphaEvolve, Kauers–Moosbauer, Stand 17.12.2026:
- **⟨4,2,m⟩:** beste Steigung 70/11 ≈ 6,36 (bei m = 11) über jedem Körper. Hopcroft–Kerr gibt 6,5. Unsere Untergrenze ist 6m + 3.
- **⟨3,3,m⟩:** beste Steigung 20/3 ≈ 6,67 (bei 2 ≠ 0, aus ⟨3,3,6⟩ ≤ 40) und 69/10 = 6,9 über jedem Körper. Unsere Untergrenze ist 6m + 2, ab m = 148 6m + 3.
- Einzelwerte je m bis 30 stehen in derselben Datei.

Ein Treffer heißt: ein Verfahren für ein konkretes m, dessen Länge unter dem Katalogwert für dieses m liegt, oder eine Familie mit kleinerer Steigung. Die Körperbedingung ist anzugeben.

## Grundlage

- `erkundung/LANDKARTE.md` §1.3 (Pappus/G2 und Konstruktionssatz);
- `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` (dein Konstruktionssatz), `erkundung/steigung-fuenf/pappus/chatgpt-kernsatz-sternquotient.md` (Satz SQ);
- `erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md` (Verlauf, Zertifikate F27, F40, F108);
- `erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2.md`;
- `erkundung/stufe16/eintragstext-pappus.md`;
- die Barrieren unter „Sackgassen“ in LANDKARTE §1.3;
- `erkundung/ideensammlung.md`, Abschnitt „Obere Schranken für p ≥ 3 nach dem Pappus-Prinzip“. Dort steht die Gegenprobe: Der bloße Anbau einer Zeile an ⟨3,2,m⟩ gibt etwa 7m und ist zu schwach.

## Rahmen

- **Freie Wahl des Wegs:** eine Übertragung des Konstruktionssatzes, eine neue Konfiguration, oder ein Beweis bzw. starkes Indiz, dass der Mechanismus bei p ≥ 3 oder n ≥ 4 nichts unter dem Katalog liefern kann.
- Ein Format genügt. Wähle das aussichtsreichere.
- Wenn du ein explizites Verfahren angibst, liefere es als Liste von Rang-eins-Termen (α, β, γ) mit Koeffizienten in einem konkreten Körper oder als Familie in Parametern. Der Begleitchat rechnet es mit eigenen Prüfern nach.
- Kein Lean, keine Literaturrecherche über die Messlatte hinaus.

## Abbruchregel

Ist nach dem ersten Durchgang (Mechanismus übertragen, an einem kleinen m durchgerechnet) kein Weg unter den Katalog in Sicht, schreib den Bericht mit dem, woran es scheitert.

## Form

- Liefere das Ergebnis als Markdown-Datei (Bericht). Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Absätze markiert mit „hergeleitet (Prosa)“, „gerechnet (Programm)“, „übernommen (Quelle)“ oder „offen“, nie „bewiesen“ oder „gelöst“.
- Nenne den Lesestand.
